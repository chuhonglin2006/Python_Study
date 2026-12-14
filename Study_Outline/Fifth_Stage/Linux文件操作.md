# Linux文件操作

## 1.基础前置说明

#### 1.1.路径分类

绝对路径：从 / （更目录）开始，如 /home/test/file.xtx

相对路径：相对于当前目录， ./ （当前目录）../ （上一级目录）

#### 1.2.权限标识

r：只读    w：写    x：执行

## 2.目录操作

```bash
# 查看当前目录
pwd


# 列出目录内容
ls # 简易显示
ls -lh # 详细显示
ls -a # 显示隐藏文件
l /目录 # 查看指定目录


# 切换目录
cd /目录 # 切换到指定目录
cd 文件夹 # 进入文件夹
cd .. # 返回上一级
cd ~ # 返回用户家目录
cd - # 返回上一次所在目录·


# 创建文件夹
mkdir 文件夹名称 # 创建单文件夹
mkdir -p a/b/c # 递归创建多级目录
mkdir dir_1 dir_2 dir_3 # 一次性创建多个目录 
rmdir 文件夹名称 # 删除指定文件夹


# 创建文件
touch 1.txt # 创建单个文件
touch a.txt b.txt c.txt # 批量创建


# 删除文件
rm 1.txt # 删除文件
rm -f 1.txt # 强制删除
rm -r dir_1 # 删除文件夹
rm -rf dir_1 # 强制递归删除


# 复制文件
cp a.txt b.txt # 复制文件
cp a.txt /home/ # 复制文件到
cp -r dir_1 dir_2 # 复制文件夹
cp -rf dir_1 /home/ # 复制文件夹到


#移动文件
mv 0ld_name.txt new_name.txt # 重命名文件
mv 1.txt /home/test/ # 移动文件
mv dir_1 /home/ # 移动文件夹
```

## 3.文件查看

```bash
# 读取文件
cat test.txt # 读取文件内容
cat 1.txt 2.txt # 合并输出多个文件
cat > new.txt # 写入内容 Ctrl+X退出


# 分页查看文件内容
less/more text.txt # 空格下一页，b上一页，q退出


# 查看文件前N行
head test.txt # 查看文件前10行
head -N test.txt # 查看文件前N行

# 查看文件末尾
tail test.txt # 查看末尾10行
tail -N test.txt # 查看末尾N行
tail -f log.txt # 实时监控文件新增内容 
```

## 4.文件编辑

```bash
# 写入/追加内容
echo "Hello Linux" > test.txt # 覆盖写入
echo "Hello Linux" >> test.txt # 追加内容


# 编辑文件
nano test.txt # 编辑文件
```

## 5.查找文件

```bash
# 在当前目录查找文件
find . -name "文件名"

# 模糊匹配所有文件
find /home -name "文件名"

# 查找大于100Mb的文件
find / -size +100M


# 查找文件内文本内容
grep "关键词" 文件名 # 在文件内容中查找关键词
grep -r "关键词" /home # 递归搜索目录下全部文件
grep -i "关键词" 文件名 # 忽略大小写匹配  
```

## 6.解压/压缩文件

```bash
# 打包压缩tar/gz
tar -zcvf 打包后的文件.tar/gz 待打包文件

# 解压tar/gz
tar -zxvf 压缩文件
```
