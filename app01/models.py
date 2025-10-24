from django.core.validators import MaxValueValidator
from django.db import models

# Create your models here.
#继承了models.Model
class UserInfo(models.Model):
    name = models.CharField(max_length=32)
    password = models.CharField(max_length=64)
    age = models.IntegerField(validators=[MaxValueValidator(4)])


    # options = {
    #     'charset': 'utf8',
    #     'use_unicode': True,
    # }
    ''' 翻译  类名相当于表名
    create table app01_userinfo(
    #默认生成一个ID 自动加了这个id
        id bigint auto_increment primary key,
        name varchar(32),
        age int,
        password varchar(64)
    )
    '''
# #新增数据  insert into app01_User(age) values("2")
# UserInfo.objects.create(age="1",name="ahaha",passwd="123456")
# #删除 过滤age=1的然后删除
# UserInfo.objects.filter(age=1).delete()
# #UserInfo.objects.all().delete() 这张表所有数据删掉
# #获取数据 list = [行（对象），行，行] 实际是QuerySet类型
# list=UserInfo.objects.all()
# list=UserInfo.objects.filter(age=2) #虽然得到一行数据，但是里面也是对象，还是需要for，不过你可以list[0].name试试
# list=UserInfo.objects.filter(age=2).first()  #list.name拿具体的数据
# #取对象 for obj in list:
# #  print(obj.name,obj.age)
# #更新
# UserInfo.objects.all().update(name="asd")  #全部name修改为asd
# UserInfo.objects.filter(age=2).update(name="asd")  #age=2的name改成asd