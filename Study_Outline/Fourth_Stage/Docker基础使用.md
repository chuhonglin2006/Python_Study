# Docker基础使用

## 1.什么是Docker

Docker是一个  一次打包，到处运行  的容器化技术，解决了在我的电脑能跑，在其他电脑上跑不了的问题

## 2.三个核心概念

1.镜像：只读的模板，包含程序运行时需要的所有东西

2.容器：镜像的运行实列，可读可写，每个容器都是独立的沙箱环境

3.仓库：存放和分发镜像的地方

## 3.基础命令

#### 3.1.镜像操作

```bash
# 1. 搜索镜像（从Docker Hub）
docker search nginx

# 2. 下载镜像（默认拉取latest最新版）
docker pull nginx
# 下载指定版本镜像
docker pull nginx:1.27.0
docker pull mysql:8.0

# 3. 查看本地所有镜像
docker images
# 只显示镜像ID
docker images -q

# 4. 删除镜像
docker rmi 镜像ID/镜像名
# 强制删除（即使有容器在使用）
docker rmi -f 镜像ID

# 5. 导出镜像为文件（分享给别人）
docker save -o nginx.tar nginx:1.27.0

# 6. 从文件导入镜像
docker load -i nginx.tar
```

#### 3.2.容器操作

```bash
# 1. 运行容器
# 基本格式：docker run [参数] 镜像名 [命令]
docker run -d -p 8080:80 --name mynginx nginx
# -d：后台运行容器（守护进程模式）
# -p 宿主机端口:容器端口：端口映射，把容器的端口暴露给宿主机访问
# --name：容器名
# -it：交互运行（进入容器内部）
# --rm：容器停止后删除

# 2. 查看运行中的容器
docker ps
# 查看所有容器（包括停止的）
docker ps -a

# 3. 停止容器
docker stop 容器ID/容器名
# 强制停止（相当于杀进程）
docker kill 容器ID/容器名

# 4. 启动已停止的容器
docker start 容器ID/容器名
# 重启容器
docker restart 容器ID/容器名

# 5. 删除容器
docker rm 容器ID/容器名
# 强制删除运行中的容器
docker rm -f 容器ID/容器名
# 批量删除所有停止的容器
docker container prune

# 6. 进入运行中的容器（调试必备）
docker exec -it mynginx bash
# 退出容器：输入 exit 回车（不会停止容器）

# 7. 查看容器日志（排查问题必备）
docker logs 容器ID/容器名
# 实时查看日志（tail -f效果）
docker logs -f 容器ID/容器名
# 查看最近100行日志
docker logs --tail 100 容器ID/容器名

# 8. 查看容器详细信息（IP、端口、挂载等）
docker inspect 容器ID/容器名
```

## 4.数据持久化

Dockerd的容器是临时的，容器内所有的修改在容器删除后都会消失，要保存数据需要使用数据持久化

#### 4.1.数据卷

Docker管理的存储，安全，性能好，适合生产环境

```bash
# 创建数据卷
docker volume create myvolume

# 查看所有数据卷
docker volume ls

# 查看数据卷详细信息（宿主机存放路径）
docker volume inspect myvolume

# 删除指定数据卷
docker volume rm <卷名>

# 运行容器时挂载数据卷
docker run -d -v myvolume:/容器内路径 镜像名
```

#### 4.2.绑定挂载

直接挂载宿主机的目录到容器，适合开发环境

```bash
docker run -d \
  --name my-nginx \
  -p 8080:80 \
  -v /home/chl/html:/usr/share/nginx/html \
  nginx:latest
```

## 5.Dockerfile

Dockerfile是一个文本文件，包含构建镜像的所有指令，让你自己把程序打包成Docker镜像

打包一个Python Fastapi应用

1.创建main.py文件

2.创建requirements.txt文件

3.创建并且编写Dockerfile文件（无后缀名）

4.构建镜像

```bash
# 构建镜像，-t指定镜像名和标签
docker build -t my_project:1.0 .
```

#### Dockerfile编写:

```dockerfile
# 1.基础镜像
FROM python:3.12-slim

# 2.设置工作目录
WORKDIR /app

# 3.复制依赖文件到工作目录
COPY requirements.txt .

# 4.安装依赖
RUN pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 5.复制应用代码到工作目录
COPY ..

# 6.暴露容器端口
EXPOSE 8000

#7.容器启动时执行的命令
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 6.Docker Compose

实际开发中，一个应用由多个服务构成，一个一个启动太麻烦，Docker Compose可以用一个yaml文件定义所有服务，一键启动和关闭

#### 1.创建docker-compose.yml文件

```yml
version: '3.8'

services:
  # Web服务
  web:
    build: .  # 用当前目录的Dockerfile构建镜像
    ports:
      - "5000:5000"
    depends_on:  # 依赖db服务，先启动db再启动web
      - db
    environment:
      - DB_HOST=db
      - DB_USER=root
      - DB_PASSWORD=123456

  # 数据库服务
  db:
    image: mysql:8.0
    ports:
      - "3306:3306"
    environment:
      - MYSQL_ROOT_PASSWORD=123456
    volumes:
      - mysql_data:/var/lib/mysql  # 数据持久化

volumes:
  mysql_data:  # 声明数据卷
```

#### 2.一键启动所有服务

```bash
docker compose up -d
```

#### 3。常用Compose指令

```bash
# 查看运行中的服务
docker compose ps

# 查看服务日志
docker compose logs web
docker compose logs -f db

# 停止所有服务
docker compose stop

# 停止并删除所有服务、容器、网络
docker compose down
# 同时删除数据卷（慎用！会删除数据库数据）
docker compose down -v
```
