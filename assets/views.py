import json

import jwt
import pytz
from django.core.paginator import Paginator
from django.forms import model_to_dict
from django.http import JsonResponse
from django.shortcuts import render
from datetime import datetime
from assets.models import *
from utils.tools import login_required

# 这里写复杂了，可以优化的

#转换时间格式
def conver_time(time):
    tz = pytz.UTC
    naive_date_time = datetime.strptime(time, "%Y-%m-%d")
    aware_date_time = tz.localize(naive_date_time)
    # aware_date_time = tz.localize(time)
    return aware_date_time
#assets数据库
def assets(assets_data,updatetime,typename):
    asset = Asset()
    current_time = conver_time(datetime.now().strftime("%Y-%m-%d"))
    try:
        pur_time=conver_time(assets_data["purchase_day"])
        exper_time=conver_time(assets_data["expire_day"])
        asset.expire_day = exper_time
        asset.purchase_day = pur_time
    except Exception:
        print("日期格式错误")
    try:
        if updatetime != None:
            asset.m_time = updatetime
        asset.asset_type=assets_data["asset_type"]
        # asset.asset_status=assets_data["asset_status"]
        asset.name=assets_data["asset_name"]
        asset.sn=assets_data["asset_sn"]
        # asset.asset_type_choice=assets_data["asset_type_choice"]
        #管理人

        asset.admin=assets_data["asset_admin"]
        #所属业务线，外键id
        # asset.business_unit=assets_data["business_id"]
        asset.c_time=current_time
        asset.m_time=current_time
        asset.manage_ip=assets_data["manage_ip"]
        asset.price=assets_data["price"]
        asset.memo=assets_data["asset_memo"]
        asset.manage_passwd=assets_data["manage_passwd"]

        #server
        print("add,asset")
        asset.save()
        NICs(assets_data,asset)
        Cpus(assets_data,asset)
        Rams(assets_data,asset)
        Disks(assets_data,asset)
        Manufacturers(assets_data, asset)
        type = {
            'server': servers,
            'networkdevice': networkdeivces,
            'storagedevice': storagedevices,
            'securitydevice': securitydevices

        }
        asset_type = type[typename]
        asset_type(assets_data,asset)
        return 0
    #制造商id
    # asset.manufacturer=assets_data["manu_id"]
    except Exception as e:
        print("参数异常",e)
        return e
def update_assets(asset,assets_data,updatetime,typename):
    current_time = conver_time(datetime.now().strftime("%Y-%m-%d"))
    try:
        pur_time = conver_time(assets_data["purchase_day"])
        exper_time = conver_time(assets_data["expire_day"])
        asset.expire_day = exper_time
        asset.purchase_day = pur_time
    except Exception:
        print("日期格式错误")
    try:
        if updatetime != None:
            asset.m_time = updatetime
        asset.asset_type = assets_data["asset_type"]
        # asset.asset_status=assets_data["asset_status"]
        asset.name = assets_data["asset_name"]
        asset.sn = assets_data["asset_sn"]
        # asset.asset_type_choice=assets_data["asset_type_choice"]
        # 管理人

        asset.admin = assets_data["asset_admin"]
        # 所属业务线，外键id
        # asset.business_unit=assets_data["business_id"]
        asset.m_time = current_time
        asset.manage_ip = assets_data["manage_ip"]
        asset.price = assets_data["price"]
        asset.memo = assets_data["asset_memo"]
        asset.manage_passwd = assets_data["manage_passwd"]

        # server
        print("add,asset")
        asset.save()
        ram=RAM.objects.get(asset=asset)
        ram.ram_sn = assets_data["ram_sn"]
        ram.ram_model = assets_data["ram_model"]
        ram.ram_manufacturer = assets_data["ram_manufacturer"]
        ram.ram_slot = assets_data["ram_slot"]
        ram.ram_capacity = assets_data["ram_size"]
        ram.save()
        nic=NIC.objects.get(asset=asset)
        nic.nic_name = assets_data["nic_name"]
        nic.nic_model = assets_data["nic_model"]
        nic.nic_mac = assets_data["nic_mac"]
        nic.nic_ip_address = assets_data["nic_ip"]
        nic.nic_net_mask = assets_data["nic_mask"]
        nic.bonding = assets_data["nic_bonding"]
        nic.save()
        cpu=CPU.objects.get(asset=asset)
        cpu.cpu_count = assets_data["cpu_count"]
        cpu.cpu_model = assets_data["cpu_model"]
        cpu.cpu_core_count = assets_data["cpu_logic_count"]
        cpu.save()
        manufacturer=Manufacturer.objects.get(asset=asset)
        manufacturer.manu_name = assets_data["manu_name"]
        manufacturer.manu_telephone = assets_data["support_phone"]
        manufacturer.save()
        disk = Disk.objects.get(asset=asset)
        disk.disk_sn = assets_data["disk_sn"]
        disk.disk_slot = assets_data["disk_slot"]
        disk.disk_model = assets_data["disk_model"]
        disk.disk_manufacturer = assets_data["disk_manufacturer"]
        disk.disk_capacity = assets_data["disk_size"]
        disk.disk_interface_type = assets_data["disk_interface_type"]
        disk.save()

        type = {
            'server': servers_update,
            'networkdevice': networkdeivces_update,
            'storagedevice': storagedevices_update,
            'securitydevice': securitydevices_update

        }
        asset_type = type[typename]
        asset_type(assets_data, asset)
        return 0
    # 制造商id
    # asset.manufacturer=assets_data["manu_id"]
    except Exception as e:
        print("参数异常", e)
        return e

#server
def servers(server_data,asset):
    print("server111")
    server=Server()
    #assets key id
    server.asset=asset
    server.model=server_data["server_model"]
    server.raid_type=server_data["server_raid_type"]
    server.os_release=server_data["server_os_release"]
    server.save()
#安全设备
def securitydevices(SecD_data,asset):
    securitydevice=SecurityDevice()
    securitydevice.asset=asset
    securitydevice.sub_asset_type=SecD_data["storage_option"]
    securitydevice.model=SecD_data["secur_type"]
    securitydevice.save()
#存储设备
def storagedevices(StorD_data,asset):
    storagedevice=StorageDevice()
    storagedevice.asset=asset
    storagedevice.model=StorD_data["storage_type"]
    storagedevice.sub_asset_type=StorD_data["storage_option"]
    storagedevice.save()
#网络设备
def networkdeivces(NetD_data,asset):
    networkdeivce=NetworkDevice()
    networkdeivce.asset=asset
    networkdeivce.sub_asset_type=NetD_data["nettype_option"]
    networkdeivce.vlan_ip=NetD_data["net_device_ip"]
    networkdeivce.firmware=NetD_data["net_firmware"]
    networkdeivce.device_detail=NetD_data["net_detail"]
    networkdeivce.save()

#server
def servers_update(server_data,asset):
    print("server111")
    server=Server.objects.get(asset=asset)
    server.model=server_data["server_model"]
    server.raid_type=server_data["server_raid_type"]
    server.os_release=server_data["server_os_release"]
    server.save()
#安全设备
def securitydevices_update(SecD_data,asset):
    securitydevice=SecurityDevice.objects.get(asset=asset)
    securitydevice.sub_asset_type=SecD_data["storage_option"]
    securitydevice.model=SecD_data["secur_type"]
    securitydevice.save()
#存储设备
def storagedevices_update(StorD_data,asset):
    storagedevice=StorageDevice.objects.get(asset=asset)
    storagedevice.model=StorD_data["storage_type"]
    storagedevice.sub_asset_type=StorD_data["storage_option"]
    storagedevice.save()
#网络设备
def networkdeivces_update(NetD_data,asset):
    networkdeivce=NetworkDevice.objects.get(asset=asset)
    networkdeivce.sub_asset_type=NetD_data["nettype_option"]
    networkdeivce.vlan_ip=NetD_data["net_device_ip"]
    networkdeivce.firmware=NetD_data["net_firmware"]
    networkdeivce.device_detail=NetD_data["net_detail"]
    networkdeivce.save()
#CPU
def Cpus(Cpu_data,asset):
    cpu=CPU()
    cpu.asset=asset
    cpu.cpu_count=Cpu_data["cpu_count"]
    cpu.cpu_model=Cpu_data["cpu_model"]
    cpu.cpu_core_count=Cpu_data["cpu_logic_count"]
    cpu.save()
#RAM
def Rams(Ram_data,asset):
    ram=RAM()
    ram.asset=asset
    ram.ram_sn=Ram_data["ram_sn"]
    ram.ram_model=Ram_data["ram_model"]
    ram.ram_manufacturer=Ram_data["ram_manufacturer"]
    ram.ram_slot=Ram_data["ram_slot"]
    ram.ram_capacity=Ram_data["ram_size"]
    ram.save()
#Disk
def Disks(Disk_data,asset):
    disk=Disk()
    disk.asset=asset
    disk.disk_sn=Disk_data["disk_sn"]
    disk.disk_slot=Disk_data["disk_slot"]
    disk.disk_model=Disk_data["disk_model"]
    disk.disk_manufacturer=Disk_data["disk_manufacturer"]
    disk.disk_capacity=Disk_data["disk_size"]
    disk.disk_interface_type=Disk_data["disk_interface_type"]
    disk.save()
#NIC
def NICs(Nic_data,asset):
    nic=NIC()
    nic.asset=asset
    nic.nic_name=Nic_data["nic_name"]
    nic.nic_model=Nic_data["nic_model"]
    nic.nic_mac=Nic_data["nic_mac"]
    nic.nic_ip_address=Nic_data["nic_ip"]
    nic.nic_net_mask=Nic_data["nic_mask"]
    nic.bonding=Nic_data["nic_bonding"]
    nic.save()
#Manufacturer
def Manufacturers(Manu_data,asset):
    manufacturer=Manufacturer()
    manufacturer.asset=asset
    manufacturer.manu_name=Manu_data["manu_name"]
    manufacturer.manu_telephone=Manu_data["support_phone"]
    manufacturer.save()
    return manufacturer

def Eventlogs(event_data,asset):
    event=EventLog()
    event.asset=event_data["assets_id"]
    event.event_type=event_data["event_type"]
    event.detail=event_data["detail"]
    event.date=event_data["date"]
    event.address=event_data["address"]
    event.memo=event_data["memo"]
    event.save()

@login_required
def add_hardware_assets(request):
    tocken = request.session.get('token')
    print("检查token")
    # 解密
    salt = 'asdpokqpmdwq514s1a6wd456w'
    payload = None
    algorithms = ['HS256']
    payload = jwt.decode(tocken, salt, algorithms=algorithms)
    #新增前提 所属业务线   制造商  资产管理员
    #前端获取参数，后给对应的表添加数据，然后获得id，
    # KEY 值完全对应,前端写多个map
    if request.method == "POST":
        post_data = json.loads(request.body.decode('utf-8'))  # 解析JSON数据
        assets_data=post_data.get("map1")
        assets_data["asset_type"]=post_data.get("settype")
        user=User.objects.get(username=payload['username'])
        assets_data["asset_admin"]=user
        jude=assets(assets_data, None,post_data.get("settype"))
        if jude == 0 :
            return JsonResponse({'success': True})
        else:
            return JsonResponse({'data': jude})
    return render(request, 'assets/test.html')

def del_hardware_assets(request,asset_id):
    try:
        Asset.objects.filter(id=asset_id).delete()  # 删除id为4的Asset对象
        print("Asset删除成功",asset_id)
    except Exception as e:
        print("删除Asset时发生错误:", str(e),asset_id)
    return JsonResponse({'data': True})

def update_hardware_assets(request,asset_id):
    tocken = request.session.get('token')
    salt = 'asdpokqpmdwq514s1a6wd456w'
    payload = None
    algorithms = ['HS256']
    payload = jwt.decode(tocken, salt, algorithms=algorithms)
    asset = Asset.objects.get(id=asset_id)
    asset_data = {}
    fields = asset._meta.get_fields()
    print(fields)
    if request.method == "GET":
        for field in fields:
            try:
                field_name = field.name  # 获取字段名
                if field.is_relation:
                    if isinstance(field, models.ManyToOneRel):
                        related_objects = getattr(asset, f"{field.name}_set").all()
                        for related_object in related_objects:
                            related_object_dict = model_to_dict(related_object)
                            for key, value in related_object_dict.items():
                                print(f"{field.name}.{key}:!!!!!!!! {value}")
                                asset_data[key] = value
                else:
                    field_value = getattr(asset, field_name)  # 获取字段值
                    asset_data[field_name] = field_value  # 将字段名和字段值添加到字典中
                    print(f"{field_name}:****** {field_value}")
            except Exception as e:
                try:
                    print(e, "error---", field_name)
                    field_value = getattr(asset, field_name)
                    field_dict = vars(field_value)  # 或者使用 server_data.__dict__
                    for key, value in field_dict.items():
                        print(f"{key}:------ {value}")
                        asset_data[key] = value
                        asset_data["asset_type"]=field_name
                        #这里获取type然后给前端
                    continue
                except Exception as e:
                    print(e, "error---", field_name)
                    continue
        response_data = {
            'status': 'success',
            'assets_obj': asset_data
        }
        return render(request, 'assets/assets_update.html',response_data)
    post_data = json.loads(request.body.decode('utf-8'))  # 解析JSON数据
    user = User.objects.get(username=payload['username'])
    assets_data=post_data.get("map1")
    assets_data["asset_type"]=post_data.get("settype")
    ram=RAM.objects.get(asset=asset)
    print(ram)
    assets_data["asset_admin"] = user
    jude=update_assets(asset,assets_data, None,post_data.get("settype"))
    if jude == 0 :
        return JsonResponse({'success': True})
    else:
        return JsonResponse({'data': jude})

def detail_hardware_assets(request,asset_id):
    exclude_attrs = ['model', '_hints', 'instance', 'field', 'core_filters',
                     'id', 'asset_id','_state','password','nickname','email','phone','sex','user_degreed','null','None','none']
    asset_data = {}  # 创建一个字典用于存储字段名和字段值
    asset = Asset.objects.get(id=asset_id)  # 查询id为1的资产数据
    # 使用循环检查并获取不为空的关联字段数据

    fields = asset._meta.get_fields()
    print(fields)
    for field in fields:
        try:
            field_name = field.name  # 获取字段名
            if  field.is_relation:
                if isinstance(field, models.ManyToOneRel):
                    related_objects = getattr(asset, f"{field.name}_set").all()
                    for related_object in related_objects:
                        related_object_dict = model_to_dict(related_object)
                        for key, value in related_object_dict.items():
                            if key not in exclude_attrs and value not in exclude_attrs:
                                print(f"{field.name}.{key}:!!!!!!!! {value}")
                                asset_data[key] = value
            else:
                field_value = getattr(asset, field_name)  # 获取字段值
                if field_name not in exclude_attrs and field_value not in exclude_attrs:
                    asset_data[field_name] = field_value  # 将字段名和字段值添加到字典中
                print(f"{field_name}:****** {field_value}")
        except Exception as e:
            try:
                print(e,"error---",field_name)
                field_value = getattr(asset, field_name)
                field_dict = vars(field_value)  # 或者使用 server_data.__dict__
                for key, value in field_dict.items():
                    if key not in exclude_attrs and value not in exclude_attrs:
                        print(f"{key}:------ {value}")
                        asset_data[key] = value
                continue
            except Exception as e:
                print(e,"error---",field_name)
                continue
        except Exception as e:
            print(e, "error---", field_name)

    response_data = {
        'status': 'success',
        'data': asset_data
    }
    return JsonResponse(response_data)

@login_required
def get_hardware_assets(request):
    data = Asset.objects.all()
    print(data)
    return render(request, 'assets/index.html',{"page_obj":data})