---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：LwIP 内存与 pbuf 调优（Allwinner A64（Pine64/Orange Pi Win） · R05-007）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：LwIP 内存与 pbuf 调优；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：LwIP 内存与 pbuf 调优（Allwinner A64（Pine64/Orange Pi Win） · R05-007）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-allwinner-peripheral-network

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：LwIP 内存与 pbuf 调优
- 能力口径：全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本页编号：R05-007-allwinner-peripheral-network

## 12 个核心要点

1. **主题定位与适用范围｜LwIP 内存与 pbuf 调优**：全志 H3/H6/A64/D1（适用 Allwinner A64（Pine64/Orange Pi Win））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「LwIP 内存与 pbuf 调优」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本表编号 R05-007-allwinner-peripheral-network。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。 本表焦点资源 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 与 网络命名空间 /var/run/netns/ 或 ip netns 用于「LwIP 内存与 pbuf 调优」的最小复验；全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 I2C/SPI/UART/TWI 复用引脚 与 accept() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜LwIP 内存与 pbuf 调优**：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；I2C/SPI/UART/TWI 复用引脚。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜LwIP 内存与 pbuf 调优**：tc qdisc/netem 弱网规则；网络命名空间 /var/run/netns/ 或 ip netns；journalctl/dmesg 网络驱动日志。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜LwIP 内存与 pbuf 调优**：poll()；setsockopt()；代表性命令 `sudo systemctl restart NetworkManager`。以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 I2C/SPI/UART/TWI 复用引脚、accept() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-allwinner-peripheral-network 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜LwIP 内存与 pbuf 调优**：tcpdump: eth0: That device is not up（接口未启用/名称错）；iperf3: unable to connect to server（端口/防火墙/路由）；nft: syntax error（规则语法/内核模块/权限）。先保留完整日志/错误码/退出码与时间戳，再对照 journalctl/dmesg 网络驱动日志 的回读值和 `dmesg | grep -i sunxi | tail -5` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：ss -lntup 看监听，tcpdump 并且抓两端校验包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包测试重连；systemd-networkd 与 NetworkManager 以免并且管理同一接口，代理需并且处理 HTTP_PROXY/no_proxy 与 TLS 证书。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 I2C/SPI/UART/TWI 复用引脚 与 accept()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 全志 H3/H6/A64/D1 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-allwinner-peripheral-network；依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree，并对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| tc qdisc/netem 弱网规则 | 控制器实例/模式寄存器（LwIP 内存与 pbuf 调优） | ss -lntup 看监听，tcpdump 同时抓两端确认包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包验证重连 | 先时钟/复位再配置；查 网络命名空间 /var/run/netns/ 或 ip netns 与 tcpdump: eth0: That device is not up（接口未启用/名称错）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |
| 网络命名空间 /var/run/netns/ 或 ip netns | 状态/错误/中断标志（LwIP 内存与 pbuf 调优） | systemd-networkd 与 NetworkManager 避免同时管理同一接口，代理需同时处理 HTTP_PROXY/no_proxy 与 TLS 证书 | 先时钟/复位再配置；查 journalctl/dmesg 网络驱动日志 与 iperf3: unable to connect to server（端口/防火墙/路由）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |
| journalctl/dmesg 网络驱动日志 | 数据/缓冲/队列接口（LwIP 内存与 pbuf 调优） | 容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口 | 先时钟/复位再配置；查 /sys/class/net/ 与 /proc/net/dev 与 nft: syntax error（规则语法/内核模块/权限）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |
| /sys/class/net/ 与 /proc/net/dev | 时钟/复位/引脚复用配置（LwIP 内存与 pbuf 调优） | Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序 | 先时钟/复位再配置；查 /proc/net/tcp、/proc/net/udp、/proc/net/route 与 tc netem 不生效（qdisc 已存在/接口名错/未加 root）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |
| /proc/net/tcp、/proc/net/udp、/proc/net/route | 安全/校准/低功耗配置（LwIP 内存与 pbuf 调优） | ss -lntup 看监听，tcpdump 同时抓两端确认包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包验证重连 | 先时钟/复位再配置；查 ip route / 路由表与策略路由 与 socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |

## 命令 / 代码片段

```bash
# R05-007 · 全志 H3/H6/A64/D1 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: Allwinner A64（Pine64/Orange Pi Win） | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: LwIP 内存与 pbuf 调优 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
iperf3 -c 192.168.1.10 -t 5
sudo nft list ruleset
xfel version
sudo tc qdisc show dev eth0
ip netns list
sudo journalctl -u systemd-networkd -n 50 --no-pager
ip -br addr
echo 'verify R05-007 network allwinner done'
```

## 使用与核验建议

阅读本表后可按 Allwinner A64（Pine64/Orange Pi Win） 的「LwIP 内存与 pbuf 调优」查验清单复核 I2C/SPI/UART/TWI 复用引脚 与 accept()，防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 迁移到同系列相邻型号或其他平台前，先复核 全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-allwinner-peripheral-network）。

## 易错点与边界条件

- tcpdump: eth0: That device is not up（接口未启用/名称错）（本表 R05-007-allwinner-peripheral-network 观察项）。
- iperf3: unable to connect to server（端口/防火墙/路由）（本表 R05-007-allwinner-peripheral-network 观察项）。
- nft: syntax error（规则语法/内核模块/权限）（本表 R05-007-allwinner-peripheral-network 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C/SPI/UART/TWI 复用引脚 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-007-allwinner-peripheral-network）
- 版本边界：R05-007-allwinner-peripheral-network 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-allwinner-peripheral-network 迁移前先核对「LwIP 内存与 pbuf 调优」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 I2C/SPI/UART/TWI 复用引脚 与 accept()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「LwIP 内存与 pbuf 调优」在 I2C/SPI/UART/TWI 复用引脚 上搭建最小复验，记录 `sudo tcpdump -i eth0 -nn -c 20` 的输出，并查验 `nftables 规则集 /etc/nftables.conf` 的读回值。
- 任务 B：以 accept() 作交叉排查，对照 `systemd-networkd .network/.netdev 设定` 与 `USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）` 排查电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）」边界场景，按本篇定位步骤排查并用 `sudo nft list ruleset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-007｜本表 R05-007-allwinner-peripheral-network｜核验人/日期：______。

```bash
# R05-007 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: LwIP 内存与 pbuf 调优 | 域: TCP/UDP/IP/网络调试 | 焦点: I2C/SPI/UART/TWI 复用引脚
ip netns list
sudo journalctl -u systemd-networkd -n 50 --no-pager
nmcli device status
sudo systemctl restart NetworkManager
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | tc qdisc/netem 弱网规则 / 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 的复用、电平与天线净空核对 | R05-007-P955 |
| 寄存器/接口与配置值（示例） | 网络命名空间 /var/run/netns/ 或 ip netns / /sys/class/net/ 与 /proc/net/dev | 示例位域/配置值 0x32；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R05-007-R093 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 24 ms；超时示例 1915 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T649 |
| 保护/恢复与错误项 | 错误示例：iperf3: unable to connect to server（端口/防火墙/路由）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E278 |
| 复核命令与证据 | `sudo nft list ruleset` | Allwinner A64（Pine64/Orange Pi Win）；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C316 |

- 本页核对顺序：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） → 网络命名空间 /var/run/netns/ 或 ip netns → iperf3: unable to connect to server（端口/防火墙/路由） → `sudo nft list ruleset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-allwinner-peripheral-network-7441；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | /sys/class/net/ 与 /proc/net/dev | bind() | iperf3: unable to connect to server（端口/防火墙/路由） | `resolvectl query example.com` | R05-007-allwinner-peripheral-network-S1-7807 |
| 快照 2（TCP/UDP/IP/网络调试） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /proc/net/tcp、/proc/net/udp、/proc/net/route | listen() | nft: syntax error（规则语法/内核模块/权限） | `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com` | R05-007-allwinner-peripheral-network-S2-4671 |
| 快照 3（TCP/UDP/IP/网络调试） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | ip route / 路由表与策略路由 | accept() | tc netem 不生效（qdisc 已存在/接口名错/未加 root） | `sudo tcpdump -i eth0 -nn -c 20` | R05-007-allwinner-peripheral-network-S3-6450 |
| 快照 4（TCP/UDP/IP/网络调试） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | resolv.conf 与 systemd-resolved 配置 | send() | socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接） | `iperf3 -c 192.168.1.10 -t 5` | R05-007-allwinner-peripheral-network-S4-1256 |
| 快照 5（TCP/UDP/IP/网络调试） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | nftables 规则集 /etc/nftables.conf | recv() | ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） | `sudo nft list ruleset` | R05-007-allwinner-peripheral-network-S5-3287 |
| 快照 6（TCP/UDP/IP/网络调试） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | systemd-networkd .network/.netdev 配置 | poll() | IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） | `sudo tc qdisc show dev eth0` | R05-007-allwinner-peripheral-network-S6-9988 |
| 快照 7（TCP/UDP/IP/网络调试） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | tcpdump/tshark 抓包与 pcap 文件 | setsockopt() | Network is unreachable（无默认路由/接口未 up/策略路由错） | `ip netns list` | R05-007-allwinner-peripheral-network-S7-8924 |
| 快照 8（TCP/UDP/IP/网络调试） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | tc qdisc/netem 弱网规则 | getaddrinfo() | Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `sudo journalctl -u systemd-networkd -n 50 --no-pager` | R05-007-allwinner-peripheral-network-S8-8098 |
| 快照 9（TCP/UDP/IP/网络调试） | PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 网络命名空间 /var/run/netns/ 或 ip netns | ip -br addr | Connection refused（对端未监听/端口映射/防火墙 REJECT） | `nmcli device status` | R05-007-allwinner-peripheral-network-S9-1357 |
| 快照 10（TCP/UDP/IP/网络调试） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | journalctl/dmesg 网络驱动日志 | ip route | Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `sudo systemctl restart NetworkManager` | R05-007-allwinner-peripheral-network-S10-3296 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=59ms MSS=1088 RTO=1269ms LOSS=0% 0xDA` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V935 |
| V2 | `RTT=13ms MSS=705 RTO=1635ms LOSS=1% 0x14` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V908 |
| V3 | `RTT=170ms MSS=1071 RTO=1456ms LOSS=2% 0x65` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V009 |
| V4 | `RTT=176ms MSS=892 RTO=897ms LOSS=0% 0x55` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V563 |
| V5 | `RTT=177ms MSS=1233 RTO=860ms LOSS=3% 0x6A` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V505 |
| V6 | `RTT=158ms MSS=1196 RTO=1333ms LOSS=3% 0x16` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V035 |
| V7 | `RTT=121ms MSS=769 RTO=1748ms LOSS=2% 0x80` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V044 |
| V8 | `RTT=54ms MSS=1184 RTO=1777ms LOSS=4% 0xC6` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V575 |
| V9 | `RTT=109ms MSS=1213 RTO=604ms LOSS=4% 0xD0` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V585 |
| V10 | `RTT=138ms MSS=940 RTO=469ms LOSS=3% 0x84` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V080 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R05-007-allwinner-peripheral-network）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「LwIP 内存与 pbuf 调优」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-allwinner-periph-008.md)
- [上一轮同类速查表 R04](./r04-allwinner-periph-007.md)
