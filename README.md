# 今日事一站知API服务器

## 项目开发

### 环境准备

mysql 8.0 以上

redis 6.0 以上

##### redis windows 安装

下载地址：https://github.com/redis-windows/redis-windows


![image](./doc/image/redis-1.png)

选择Releases 最新版本

![image](./doc/image/redis-2.png)

下载框选版本，并解压至你指定的目录下

![image](./doc/image/redis-3.png)

根据README.zh_CN.md文件中的说明，运行服务

![image](./doc/image/redis-4.png)

最后，请把redis-server设置为开机自启

### 项目拉取
```bash
git clone https://gitee.com/jiunian3419/hot-spot-api-service.git

cd hot-spot-api-service
```

### 生成虚拟环境
```bash
python -m venv venv
```

### 激活虚拟环境
```bash
./venv/Scripts/activate
# 或者 可能版本不同，指令有所不同
./venv/bin/activate
```

### 安装依赖
```bash
pip install -r requirements.txt
```

### 数据库配置
在`config.py`中配置数据库连接信息

![image](./doc/image/db-1.png)

只要MYSQL数据库中建库即可，Flask会自动建表
```sql
CREATE DATABASE IF NOT EXISTS hot_spot DEFAULT CHARSET utf8mb4 COLLATE utf8mb4_general_ci;
```
REDIS端口默认为`6379`，图片中为`63799`，请根据实际情况修改

### 邮箱服务配置
创建.env文件，配置邮箱服务和密钥

```bash
EMAIL_SMTP_SERVER= # 邮箱服务器地址 qq邮箱为smtp.qq.com 
EMAIL_SMTP_PORT= # 邮箱服务器端口 qq邮箱为465
EMAIL_SENDER= # 发送邮箱地址
EMAIL_PASSWORD= # 发送邮箱的授权码

SECRET_KEY= # 你的密钥，用于加密，相对复杂即可
```

### 启动服务
```bash
python app.py
```

访问地址：http://127.0.0.1:5000

### 测试成功
访问 http://127.0.0.1:5000/crawler/zhihu

![image](./doc/image/test-1.png)

若出现如图所示，则表示服务启动成功

### 注意事项
- 运行时，请确保mysql和redis服务都已启动
- 确保自己在虚拟环境中运行，即命令行前面有(venv)

  ![image](./doc/image/venv-1.jpg)

- 开发时请启动debug模式，[启动教程](https://blog.csdn.net/QAQterrible/article/details/114435486?fromshare=blogdetail&sharetype=blogdetail&sharerId=114435486&sharerefer=PC&sharesource=m0_74187645&sharefrom=from_link)

- 请保证拥有版本号为[136.0.7103.93]的谷歌浏览器