from time import sleep

from django.core.paginator import Paginator
from django.db.models import Q
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.shortcuts import render, redirect
import jwt
from jwt import exceptions

from assets.models import Asset
from login.models import User
import datetime
# from utils.tools import login_required, ssh_connect, ssh_connect_cmd_log
from django.urls import reverse

from utils.tools import ssh_connect_cmd_log

# 用户管理，没用django自带的
def users_list(request):
    if request.method == "GET":
        data = User.objects.all().order_by('uid')
        query = request.GET.get('q')  # 获取搜索关键字
        field = request.GET.get('field')  # 获取选择的字段
        if query and field:
            # 根据选择的字段构建查询条件
            filter_kwargs = {
                f'{field}__icontains': query
            }
            data = data.filter(**filter_kwargs)
        print('user_list')
        paginator = Paginator(data, 10)  # 每页显示10条数据
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        return render(request, 'access/user_list.html', {'page_obj': page_obj,'query':query})

def users_add(request):

    if request.method == 'POST':
        #request.is_ajax()被弃用了
        #def is_ajax(request):
    #return request.META.get('HTTP_X_REQUESTED_WITH') == 'XMLHttpRequest'
        # 处理 POST 请求和 Ajax 请求  'name': name,
        postinfo=request.POST
        userinfo = User()
        userinfo.username=postinfo.get('name')
        userinfo.nickname=postinfo.get('pkname')
        userinfo.password=postinfo.get('passwd')
        userinfo.email=postinfo.get('email')
        userinfo.phone=postinfo.get('phone')
        time_obj = datetime.datetime.now()
        current_time = time_obj.strftime("%B %d, %Y - %H:%M:%S")
        userinfo.create_time=current_time
        userinfo.save()

        data = {'success': True, 'message': '提交成功'}

        return JsonResponse(data)
    else:
        # 处理 GET 请求或其他情况
        return render(request, 'access/user_add.html')

def users_update(request, user_id):
    user = User.objects.get(id=user_id)
    if request.method == 'POST':
        # 处理表单提交逻辑
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.nickname = request.POST.get('name_cn')
        user.password = request.POST.get('password')
        user.phone = request.POST.get('phone')
        # 更新其他用户信息字段
        user.save()
        print(user.username,user.email)
        return JsonResponse({'success': True})
    context = {
        'user_obj': user
    }
    return render(request, 'access/user_update.html',context)

def add_service(request):
    if request.method == "POST":
        userid=request.POST.getlist('selected_users')
        print(userid)
        user_data = User.objects.filter(id__in=userid)
        print(user_data)
        data = Asset.objects.all()

        return render(request, 'access/add_service.html', {'userdata': user_data,"assets":data})

def add_service_account(request):

    if request.method == "POST":
        userids=request.POST.getlist('selected_users',[])
        server_id=request.POST.getlist('selected_assets',[])
        service_type = request.POST.getlist('account_type', [])
        uid = request.POST.get('uid')
        meg=[]
        try:
            for userid in userids:
                for sid in server_id:
                # print(int(i))
                    asset = Asset.objects.get(id=sid)
                    user_data = User.objects.get(id=userid)
                    passowrd = user_data.password
                    username = user_data.username
                    meg.append(ssh_connect_cmd_log(hostname=asset.manage_ip,cmd=f"cd /root/ && ./adduser.sh -u {username}"
                                                                     f" -p {passowrd} -i {uid} -t all"))

            print(server_id, service_type)
            data = {'success': True, 'message': '提交成功:'+meg}
            return JsonResponse(data)
        except Exception as e:
            data = {'success': True, 'message': '提交失败，请联系管理员或检查-----'+e}
            return JsonResponse(data)
    else:
        # 处理 GET 请求或其他情况
        return render(request, 'access/user_add.html')

