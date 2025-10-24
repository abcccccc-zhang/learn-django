from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect
from jwt import exceptions
import jwt
from .models import User, LoginLog
import datetime
from utils.tools import login_required
from django.urls import reverse

def login_event_log(user, event_type, detail, address, useragent):
    event = LoginLog()
    event.user = user
    event.event_type = event_type
    event.detail = detail
    event.address = address
    event.useragent = useragent
    event.save()



def login(request):
    if request.method == "GET":
        tocken = request.session.get('token')
        if tocken != None:
            print(tocken)
            # 解密
            salt = 'asdpokqpmdwq514s1a6wd456w'
            payload = None
            msg = None
            algorithms = ['HS256']
            try:
                payload = jwt.decode(tocken, salt, algorithms=algorithms)
            except exceptions.ExpiredSignatureError:
                msg = "登录过期，请重新登录"
                request.session.flush()
                return render(request, 'login/login.html',{"error_mesg":msg})
                print(msg)
            except jwt.DecodeError:
                request.session.flush()
                msg = "认证失败"
                return render(request, 'login/login.html',{"error_mesg":msg})
                print(msg)
            except jwt.InvalidTokenError:
                request.session.flush()
                msg = "非法"
                return render(request, 'login/login.html',{"error_mesg":msg})
            if not payload:
                return HttpResponse({'code': 1001, 'erroe': msg})
            print(payload['user_id'], payload['username'])
            return render(request,'access/index.html')
        else:
            return render(request,'login/login.html')
    print(request.POST.get("csrfmiddlewaretoken"))
    username_post=request.POST.get('user')
    print(username_post)
    passwd=request.POST.get('pwd')
    try:
        user= User.objects.get(username=username_post)
        if user.password != passwd:
            error_message = '密码错误'
            return render(request, 'access/login.html', {"error_mesg": error_message})
    except BaseException:
        error_message = '用户不存在!'
        return render(request, 'login/login.html',{"error_mesg":error_message})
    login_event_log(user,1,'用户 {} 登录'.format(username_post),request.META.get('REMOTE_ADDR', None), request.META.get('HTTP_USER_AGENT', None))
    salt='asdpokqpmdwq514s1a6wd456w'
    #构建heander 不写默认也是这样
    headers={
        'typ':'jwt',
        'alg':'HS256'

    }
    #构造payload  ，用户自己定义
    payload={
        'user_id': user.id,
        'username': user.username,
        'nickname': user.nickname,
        'islogin': 1,
        'exp': datetime.datetime.utcnow()+datetime.timedelta(minutes=300) #超时时间
    }
    tocken_result = jwt.encode(payload=payload,key=salt,algorithm="HS256",headers=headers)
    request.session['token'] = tocken_result
    if user.user_degreed == 0:
        # return HttpResponseRedirect('/index/')
        return render(request,'access/index.html')
@login_required
def index(request):
    print('index')
    return render(request,'access/index.html')

def logout(request):
    request.session.flush()
    #request.session['token'] = {'none'}
    print('logout')
    return redirect(reverse('login:login'))