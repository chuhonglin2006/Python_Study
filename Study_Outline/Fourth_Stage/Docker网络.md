# Docker网络

## 1.Docker网络原理

Docker网络本质是基于Linux内核技术实现的虚拟网络体系，核心依赖三大内核组件

1.网络命名空间：每个容器都有独立的网络栈：网卡，路由表，防火墙规则，实现容器之间的网络隔离

2.veth pair：一头插在容器的网络空间，一头连接在虚拟网桥上，是容器与外界通信的”网线”

3.虚拟网桥：把所有容器的veth接口汇聚起来，实现同一网桥下的容器二层互通

每个容器都有自己的网络房间，通过虚拟网线连接到Docker的虚拟交换机上，再通过宿主机的防火墙规则访问外网

## 2.Docker六大内置网络驱动

Docker网络采用可插拔的驱动设计，内置6种主流驱动

| 网络驱动               | 隔离等级 | 性能损耗 | 核心适用场景             |
| ------------------ | ---- | ---- | ------------------ |
| **bridge**         | 中等   | 中等   | 单主机容器通信，开发 / 生产最常用 |
| **host**           | 极低   | 几乎无  | 高性能需求场景，网络栈无需隔离    |
| **container**      | 中等   | 低    | Sidecar 边车模式，共享网络栈 |
| **none**           | 极高   | -    | 高安全敏感场景，完全断网       |
| **overlay**        | 中等   | 较高   | 多主机集群，跨节点容器通信      |
| **macvlan/ipvlan** | 高    | 极低   | 遗留系统迁移，容器直连物理网络    |

#### 2.1.Bridge 桥接模式

这是Docker默认的网络模式，分为默认bridge和自定义bridge模式

工作原理：

1.Docker启动时会自动创建一个名为docker0的虚拟网桥，默认网段 172.17.0.0/16

2.每个新容器创建时，都会生成一对veth虚拟网卡，一端在容器内叫eth0，一端连接在docker0网桥上

3.容器通过docker0的网关访问外网，通过iptables做SNAT地址转换

缺点：

1.无内置DNS服发现：容器之间只能通过IP通信，重启后IP会变，直接失效

2.网络隔离差：所有容器都在同一个大网段，任意容器之间都能互通，不安全

3.配置不灵活：无法自定义网段，网关，IP分配规则

#### 2.2.使用自定义bridge网络

1.内置DNS解析，直接使用容器名/服务名通信，不用关心IP变化

2.网络隔离：不同业务使用不同网络，实现安全隔离

3.灵活配置：可自定义网段，网关，MTU，IP范围等

```bash
# 创建birdge 自动分配
docker network create my_app_net

# 手动指定
docker network create \
--driver bridge \   # 指定网络网络驱动类型
--subnet=172.20.0.0/16 \  # 自定义网络的子网范围
--gateway=172.20.0.254 \  # 指定网关地址
--ip-range=172.20.1.0/24 \  # 实际分配给容器的 IP 范围
my_custom_net  # 网络名称
```

#### 2.3.Host主机模式

工作原理：直接取消容器的网络过滤，容器共享宿主机的网络命名空间，容器没有独立IP，直接使用宿主机的IP和所有端口

```bash
# 启动host模式的nginx，直接占用宿主机的80端口
docker run -d --name ngonx_host --network host nginx

# 直接访问宿主机80端口可以看到nginx页面
```

优点：性能拉满，缺点：隔离性差，端口易冲突

#### 2.4.Container模式

工作原理：让容器复用另一个已有容器的全部网络配置，两个容器共用一个网络命名空间，共享同一个IP，端口，网卡

特点：两个容器可以通过localhost互相访问，节省网络资源，通信延迟低

```bash
# 先启动一个主容器
docker run -d --name main_app nginx

# 在启动一个工具容器，共享main_app的nginx
docker run -d --name tool --network container:main_app busybox sleep 3600

# 在tool里面访问localhost能直接打到main_app里面的nginx
docker exec tool wget -qO- http://127.0.0.1:80
```

#### 2.5.None模式

 工作原理：容器只有一个回环接口lo，没有网卡，IP，路由，完全与外界断开网络连接

```bash
docker run -it --name no_net --network none alpine
# 进入容器内执行 ip a 只能看到lo接口，无法访问网络
```

## 3.网络操作命令

#### 3.1.网络基础管理

```bash
# 1. 查看所有网络
docker network ls

# 2. 查看网络详细信息（网段、网关、连接的容器）
docker network inspect 网络名

# 3. 创建网络（默认bridge驱动）
docker network create 网络名

# 4. 删除网络（只能删除没有容器连接的网络）
docker network rm 网络名

# 5. 批量删除所有未使用的网络
docker network prune
```

#### 3.2.容器与网络的交互

```bash
# 1. 启动容器时指定网络
docker run -d --name app --network my-net nginx

# 2. 给运行中的容器加入新网络（一个容器可以连多个网络）
docker network connect 网络名 容器名

# 3. 给容器指定固定IP加入网络
docker network connect --ip 172.20.0.100 my-net 容器名

# 4. 让容器断开某个网络
docker network disconnect 网络名 容器名
```

# 
