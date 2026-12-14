# Linux进程管理

## 1.查看进程信息

```bash
# 查看瞬间状态的进程
ps aux # 查看当前所有进程的瞬间状态
ps aux | grep 进程名 # 查找指定进行


# 实时监控进程
top -d 1 # 查看实时进行每隔1s刷新一次
top -u root # 只显示某个用户的进程
top -p 1234 # 指定pid


# 以树形结构展示进程
pstree # 显示所有进程树
pstree -p # 展示pid
pstree -u root # 指定用户


# 查找进程
pgrep -l nginx # 根据进程名查找pid
```

## 2.控制进程

```bash
# 终止进程
kill 进程  # 正常终止进程
kill -9 进程 # 强制终止进程


# 批量杀死进程
killall  进程名 # 杀死所有同名进程
killall -9 进程名 # 强制杀死所有同名进程
pkill 进程名 # 按名称模糊匹配杀死
pkill -u root # 杀死指定用户的所有进程


# 设置进程优先级（-20：最高 19：最低 默认0，普通用户只能降优先级，root可调大）
renice -n 5 -p  pid # 修改运行程序的优先级
renice +10 -u 用户 # 降低某个用户所有进程的优先级
 

# 前后台管理
sleep 300 & # 末尾加 & 放入后台运行
jobs -l(pid) # 列出后台任务和状态
fg %任务编号 # 将后台任务调回前台
bg %任务编号 # 将前台暂停的任务放回后台继续运行 
```

## 3.监控与排查

```bash
lsof -p pid # 查看某个进程打开的文件
lsof -i :80 # 查看哪个进程占用了端口
lsof -u root # 查看用户打开的文件夹
```
