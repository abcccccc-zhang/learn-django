import re
from datetime import datetime
import pytz as pytz
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from assets.models import Asset
from log_event.models import CMDLog
from utils.tools import ssh_connect_cmd_log

# 通过读取/var/log/command_history.log 里面的记录显示到页面和保存数据库  还有关于sudo的/var/log/secure
# bashrc里面添加export HISTORY_FILE=/var/log/command_history.log
# export PROMPT_COMMAND='{ date "+%Y-%m-%d %T ##### USER:$USER IP:$SSH_CLIENT PS:$SSH_TTY ppid:$PPID pwd:$PWD #### $(history 1 | { read x cmd; echo "$cmd"; })";} >>$HISTORY_FILE'
#格式固定了


def clean_cmdlog(request,asset_id):
    two_months_ago = timezone.now() - timezone.timedelta(days=60)
    # 选择两个月以外的记录
    records_to_delete = CMDLog.objects.filter(date_time__lt=two_months_ago)
    records_to_delete.delete()
    print(records_to_delete)
    asset = Asset.objects.get(id=asset_id)
    ip = asset.manage_ip
    page_obj, query, field = get_cmd_log(request, ip)
    return render(request, 'log/cmd_log.html',
                  {'page_obj': page_obj, 'query': query, 'field': field, 'asset_id': asset_id})
#CMD log
def search_cmd_log(query, field,ip):
    q_objects = Q()

    if query and field:
        q_objects |= Q(**{f'{field}__icontains': query})
    if ip:
        q_objects &= Q(host=ip)
    return CMDLog.objects.filter(q_objects)
def get_last_ssh_log_time(tag,ip):
    if tag == 0:
        last_log = CMDLog.objects.filter(host=ip).last()
    else:
        last_log = CMDLog.objects.filter(pid='sudo',host=ip).last()
    if last_log:
        return last_log.date_time
    else:
        # 如果数据库中没有日志，则返回一个合适的初始时间
        date_time_str='2022-08-25 15:51:36'
        tz = pytz.UTC  # Replace with the appropriate timezone
        naive_date_time = datetime.strptime(date_time_str, "%Y-%m-%d %H:%M:%S")
        aware_date_time = tz.localize(naive_date_time)
        return aware_date_time
def get_cmd_log(request,ip):
    query = request.GET.get('q')
    field = request.GET.get('field')
    data = search_cmd_log(query, field,ip)
    if query and field:
        filter_kwargs = {
            f'{field}__icontains': query
        }
        data = data.filter(**filter_kwargs)

    paginator = Paginator(data, 100)  # 每页显示10条数据
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return page_obj, query, field

def save_ssh_logs_to_database(data):
    for item in data:
        ssh_log = CMDLog()
        date_time_str=item["date_time"]

        ssh_log.date_time= date_time_str
        # date_time= ["date_time"],
        ssh_log.user=item["user"]
        ssh_log.ip=item["ip"]
        ssh_log.path=item["path"]
        ssh_log.pid=item["pid"]
        ssh_log.command=item["command"]
        ssh_log.save()
def update_cmdlog(request,asset_id):
    asset = Asset.objects.get(id=asset_id)
    host = asset.manage_ip
    passwd = asset.manage_passwd
    tz = pytz.UTC
    last_log_time = get_last_ssh_log_time(0,host)
    sudo_last_log_time = get_last_ssh_log_time(1,host)
    update_cmd_log("cat /var/log/command_history.log", tz, last_log_time, "USER:", host=host,passwd=passwd)
    ssh_result = ssh_connect_cmd_log(host, 22, "cat /proc/version |grep -i ubuntu", 'root',
                                     str(passwd))
    if ssh_result == 0:
        update_cmd_log("grep sudo /var/log/auth.log  | grep -vE 'PAM|pam_unix|session|cron'", tz, sudo_last_log_time,
                       "sudo", host=host,passwd=passwd)
    else:
        update_cmd_log("grep sudo /var/log/secure  | grep -vE 'PAM|pam_unix|session|cron'", tz, sudo_last_log_time,
                       "sudo", host=host,passwd=passwd)
    page_obj, query, field = get_cmd_log(request,host)
    return render(request, 'log/cmd_log.html', {'page_obj': page_obj, 'query': query, 'field': field,'asset_id':asset_id})
def cmdlog(request,asset_id):
    asset = Asset.objects.get(id=asset_id)
    ip = asset.manage_ip
    page_obj,query,field=get_cmd_log(request,ip)
    return render(request, 'log/cmd_log.html', {'page_obj': page_obj,'query':query,'field':field,'asset_id':asset_id})
def update_cmd_log(cmd,tz,last_time,key,host,passwd):
    ssh_result = ssh_connect_cmd_log(host, 22,
                                             cmd,
                                             'root', str(passwd))
    # data = []

    for line in ssh_result.split("\n"):
        ssh_log = CMDLog()
        if key in line and key == 'sudo':
                try:
                    pattern = r"(\w{3}\s+\d{1,2} \d{1,2}:\d{1,2}:\d{1,2}) .* sudo:\s+(\w+) .* TTY=(\S+) .* PWD=(\S+) .* COMMAND=(.+)"
                    match = re.match(pattern, line)
                    #conver timestamp
                    current_year = datetime.now().year
                    dateime = f"{current_year} {match.group(1)}"
                    dateime = datetime.strptime(dateime, "%Y %b %d %H:%M:%S")
                    aware_date_time = tz.localize(dateime)
                    # parts = line.replace(';', ':').split(":")
                    if aware_date_time > last_time:
                    # print(date_time)
                        ssh_log.user=match.group(2)
                        ssh_log.ip=match.group(3)
                        ssh_log.pid= 'sudo'
                        ssh_log.command=match.group(5)
                        ssh_log.host=host
                        ssh_log.date_time=aware_date_time
                        ssh_log.path=match.group(4)
                        ssh_log.save()

                except Exception as e:
                    print("异常记录", line, e)
        elif key in line and key == 'USER:':
            try:
                line = re.sub(r'\x1B\[K', '', line)
                match = re.match(r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) ##### USER:(.*?) IP:(.*?) PS:(.*?) ppid(=|:)(.*?) pwd(=|:)(.*?) ####(.*?)$"
, line)

                date_time = datetime.strptime(match.group(1), "%Y-%m-%d %H:%M:%S")
                aware_date_time = tz.localize(date_time)
                if aware_date_time > last_time:

                    ssh_log.user = match.group(2)
                    ssh_log.ip = match.group(3)
                    ssh_log.pid = match.group(6)
                    ssh_log.command = match.group(9)
                    ssh_log.host = host
                    ssh_log.date_time = aware_date_time
                    ssh_log.path = match.group(8)
                    ssh_log.save()

            except Exception as e:
                print("异常记录",line,e)
                # exit(1)
    # save_ssh_logs_to_database(data)
    return 0
#选择主机查看日志
def select_accest(request):
    # server_assets = Asset.objects.filter(asset_type='server')
    data = Asset.objects.all()

    return render(request, 'log/select_accest.html',{"page_obj":data})