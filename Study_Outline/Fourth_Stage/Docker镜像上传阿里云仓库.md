# Docker镜像上传阿里云仓库

## 1.Docker中登录阿里云镜像仓库

```bash
docker login --username=阿里云账号 控制台公网地址
```

## 2.给镜像打上标签

```bash
docker tag 本地镜像名:版本 公网地址/命名空间/仓库名称:版本
```

## 3.推送到阿里云仓库

```bash
docker push 公网地址/命名空间/仓库名称:版本
```

## 4.拉取镜像

#### 1.私有仓库

```bash
# 先登录
docker login --username=阿里云账号 控制台公网地址

# 拉取镜像
docker pull 公网地址/命名空间/仓库名称:版本
```

#### 2.公开仓库

```bash
# 拉取镜像
docker pull 公网地址/命名空间/仓库名称:版本
```
