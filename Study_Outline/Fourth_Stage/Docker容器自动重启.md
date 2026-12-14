# Docker容器自动重启

## 1.重启策略

no：不自动重启（默认）

on-failure：仅在非0退出码时重启

unless-stopped：除非手动停止，否则总是重启

always：总是自动重启

## 2.创建容器时设置重启方式

1.Docker run命令

```bash
docker run -d --restart-重启策略 --name mynginx nginx
```

2.Docker Compose方式

```yml
version: '3.8'

services:
  nginx:
    image: nginx
    container_name: mynginx
    restart: 重启策略
    ports:
      - "80:80"
```

## 3.修改运行中容器重启策略

```bash
# 查看当前重启策略
docker inspect --format='{{.HostConfig.RestartPolicy.Name}}' 容器名

# 修改
docker update --restart=重启策略 容器名
```

## 4.常用管理命名

```bash
# 查看容器重启次数
docker inspect --format='{{.RestartCount}}' 容器名

# 查看详细重启信息
docker inspect 容器名 | grep -A 5 "RestartPolicy"

# 查看容器退出原因
docker inspect 容器名 | grep -A 3 "State"

# 查看容器日志（排查为什么重启）
docker logs --tail 100 容器名
```
