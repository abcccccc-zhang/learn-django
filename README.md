# CMDB_Django_Demo_python

#### 介绍
一个python框架django写的cmdb demo，有用户管理日志审计资产添加功能，有空的话会添加docker安装的方式，现在只有源码。
有时间可能继续完善的。有时间的话。。。。。

联系邮箱294943664@qq.com

效果图：
![输入图片说明](6f684a6720f9ecb4f7022ca23cf5e8a.jpg)
![输入图片说明](af54583c6c3e75c2b49c40fb9e3d894.png)
#### 软件架构
软件架构说明


#### 安装教程

1.  git pull ,根据你的mysql地址，修改DjangoProject里面setting里面的信息。
2.  docker build 安装即可。 然后docker run -d  -p 8000:8000 xxxxxx
3.  安装mysql  docker run -p 3306:3306 --name mysql -v /mysql/data:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=* -d mysql 
INSERT INTO login_user (username, password, email, sex, status, create_time, phone, user_degreed, uid) 
VALUES ('admin', '123456', 'admin@example.com', 'Male', 1, NOW(), '12345678901', 0,0);
插入admin用户信息
4. 创建数据库完成。create database django_stu default charset utf8 collate utf8_general_ci;

通过docker_compose 安装。
 docker-compose.yaml文件写好了
 运行docker-compose up -d 就可以了。
#### 使用说明

1.  访问网址8000端口。



#### 特技

1.  使用 Readme\_XXX.md 来支持不同的语言，例如 Readme\_en.md, Readme\_zh.md
2.  Gitee 官方博客 [blog.gitee.com](https://blog.gitee.com)
3.  你可以 [https://gitee.com/explore](https://gitee.com/explore) 这个地址来了解 Gitee 上的优秀开源项目
4.  [GVP](https://gitee.com/gvp) 全称是 Gitee 最有价值开源项目，是综合评定出的优秀开源项目
5.  Gitee 官方提供的使用手册 [https://gitee.com/help](https://gitee.com/help)
6.  Gitee 封面人物是一档用来展示 Gitee 会员风采的栏目 [https://gitee.com/gitee-stars/](https://gitee.com/gitee-stars/)
