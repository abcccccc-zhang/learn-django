# 登陆装饰器
import jwt
import paramiko as paramiko
from django.shortcuts import redirect
from jwt import exceptions
from django.http import HttpResponse, HttpResponseRedirect
from functools import wraps
from django.urls import reverse
def login_required(func):
    @wraps(func)    # 保留原函数信息，重要
    def wrapper(request, *args, **kwargs):
        tocken = request.session.get('token')
        print("检查token")
        # 解密
        salt = 'asdpokqpmdwq514s1a6wd456w'
        payload = None
        msg = None
        algorithms = ['HS256']
        try:
            payload = jwt.decode(tocken, salt, algorithms=algorithms)
        except exceptions.ExpiredSignatureError:
            msg = "tocken失效"
            return redirect(reverse('login:login'))
        except jwt.DecodeError:
            msg = "认证失败"
            return redirect(reverse('login:login'))
        except jwt.InvalidTokenError:
            msg = "非法"
            return redirect(reverse('login:login'))
        if not payload:
            return HttpResponse({'code': 1001, 'erroe': msg})
        print(payload['user_id'], payload['username'])
        return func(request, *args, **kwargs)
    return wrapper


def check_status(ip):

    result= {'':''};

    return result;


def ssh_creaccount(ip, port=22, userinfo={}):
    try:
        # 创建一个SSH客户端
        ssh_client = paramiko.SSHClient()

        # 自动添加服务器的主机密钥（在生产环境中不安全）
        ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        # 连接到SSH服务器
        ssh_client.connect(ip, port, userinfo)
        print("SSH连接成功！")
        for user in userinfo:
            stdin, stdout, stderr = ssh_client.exec_command("./adduser.sh ")

        # 读取并打印命令执行结果
        print(stdout)
        result=stdout.read().decode()
        print(result)
        # print(stderr.read().decode())
        exit_code = stdout.channel.recv_exit_status()
        print("命令退出代码：", exit_code)
        # 关闭SSH连接
        ssh_client.close()

    except paramiko.AuthenticationException as auth_ex:
        print("认证失败：", auth_ex)
    except paramiko.SSHException as ssh_ex:
        print("SSH连接失败：", ssh_ex)
    except Exception as ex:
        print("错误：", ex)
    return result

    return 0

def ssh_connect_cmd_log(hostname, port=22,cmd="", username="", password=""):
    try:
        # 创建一个SSH客户端
        ssh_client = paramiko.SSHClient()

        # 自动添加服务器的主机密钥（在生产环境中不安全）
        ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        # 连接到SSH服务器
        ssh_client.connect(hostname, port, username, password)
        print("SSH连接成功！")
        stdin, stdout, stderr = ssh_client.exec_command(cmd)
        # 读取并打印命令执行结果
        result=stdout.read().decode()
        # print(stderr.read().decode())
        exit_code = stdout.channel.recv_exit_status()
        print("命令退出代码：", exit_code)
        # 关闭SSH连接
        ssh_client.close()

    except paramiko.AuthenticationException as auth_ex:
        print("认证失败：", auth_ex)
    except paramiko.SSHException as ssh_ex:
        print("SSH连接失败：", ssh_ex)
    except Exception as ex:
        print("错误：", ex)
    return result
