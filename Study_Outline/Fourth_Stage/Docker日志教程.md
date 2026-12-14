# Docker日志教程

## 1.基本查看日志

```bash
# 查看容器日志
docker logs 容器名

# 查看实时日志
docker logs -f 容器名

# 查看最后x行日志
docker logs -tail 行数 容器名

# 查看指定时间后的日志
docker logs --since 年-月-日T时:分:秒 容器名

# 查看最近x分钟的日志
docker logs --since 时间 容器名

# 查看指定时间段内的日志
docker logs --since 年-月-日T时:分:秒 --until 年-月-日T时:分:秒 容器名

# 显示时间戳
docker logs -t 容器名
```

## 2.查看日志大小和路径

```bash
# 查看日志具体路径
docker inspect --format='{{.LogPath}}' 容器名

# 查看日志大小
sudo ls -lh $(docker inspect --format='{{.LogPath}}' 容器名)
```

## 3.配置日志

#### 1.启动时配置

```bash
docker run -d \
  --name web-demo \
  --log-driver json-file \ # 格式
  --log-opt max-size=10m \ # 日志最大占用空间
  --log-opt max-file=3 \ # 最多保留轮转文件个数
  --restart=unless-stopped \
  nginx
```

#### 2.Dcoker Compose

```yml
version: '3.8'

services:
  web-demo:
    image: nginx
    container_name: web-demo
    restart: unless-stopped
    logging:
      driver: "json-file"  # 格式
      options:
        max-size: "10m"   # 日志最大占用空间
        max-file: "3"   # 最多保留轮转文件个数
    ports:
      - "80:80"
```

## 4.日志的清理

```bash
# 清空指定日志
sudo truncate -s 0 $(docker inspect --format='{{.LogPath}}' 容器名)

# 清空所有日志
sudo sh -c 'truncate -s 0 /var/lib/docker/containers/*/*-json.log'

# 定时清理日志
# 1.添加Crontab定时任务
sudo crontab -e
# 添加规则
# 每天凌晨 3 点清理
0 3 * * * /usr/local/bin/clean-docker-logs.sh

# 每 6 小时清理一次
0 */6 * * * /usr/local/bin/clean-docker-logs.sh

# 每天中午和午夜各清理一次
0 0,12 * * * /usr/local/bin/clean-docker-logs.sh

# 每周一凌晨 3 点清理
0 3 * * 1 /usr/local/bin/clean-docker-logs.sh
```

## 5.导出日志

```bash
# 导出单个容器日志
docker logs 容器名 > log.log
```
