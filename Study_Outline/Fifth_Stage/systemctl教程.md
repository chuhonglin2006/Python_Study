# systemctl教程

## 1.什么是systemctl

systemctl是Linux中用来管理systemd的命令行工具，用来负责启动，停止，监控各种服务

每一个被管理的服务，设备，挂载点，都被称为一个unit（单元），最常见的是  .service  单元

## 2.基本语法

```bash
sudo systemctl 命令 服务名
```

```bash
# 启动
sudo systemctl start nginx # 启动nginx
sudo systemctl stop nginx  # 关闭nginx
sudo systemctl reload nginx # 重新加载配置，不中断服务
systemctl status nginx # 查看服务状态

# 开机自启
sudo systemctl enable nginx # 设置开机自启动
sudo systemctl disable nginx # 取消开机自启动
systemctl is-enable nginx # 查看服务是否开机自启动
systemctl is-active nginx # 查看服务是否在运行

# 查看服务
systemctl list-units --type=service # 列出所有在运行的服务
systemctl list-units --type=service --all # 列出所有服务
systemctl list-units-files --type=service # 列出所有服务以及开机自启状态
systemctl --failed # 查看启动失败的服务]

# 查看日志
journalctl -u nginx # 查看最近的日志
journalctl -u nginx -f # 查看实时日志

```




