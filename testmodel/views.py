from asyncio import events

from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.shortcuts import render

# Create your views here.
import psutil
from django.http import JsonResponse
from .models import NetworkData, NetworkConnection
import psutil
import paramiko
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import NetworkConnection

# 这里是查看网络连接数的，可以改一下选择对应的资产绑定对应ip和账号密码
def get_network_connections():
    ssh_client = paramiko.SSHClient()
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh_client.connect('ip', username='asset_id.useraccount', password='asset_id')

    stdin, stdout, stderr = ssh_client.exec_command('sudo ss -natup| tail -n +2 | sort -k 7')
    output = stdout.read().decode('utf-8')
    ssh_client.close()
    connections = []
    for line in output.strip().split('\n'):
        cols = line.split()
        print(cols)
        connections.append({
            "protocol": cols[0],
            "local_address": cols[4],
            "remote_address": cols[5],
            "Recv-Q": cols[2],
            "Send-Q": cols[3],
            "State":cols[1],

        })

    return connections
def return_ajax(request):
    data=get_network_connections()
    return JsonResponse({"data": data})
def network_data(request):
    page_obj = get_network_connections()
    # 返回 JSON 响应
    return render(request, 'monitor_panel.html')
    # return render(request, 'test.html')