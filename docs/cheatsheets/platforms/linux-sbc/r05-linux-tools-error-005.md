---
title: "Linux pinmux/设备树/工具 错误码速查表：iperf3 吞吐与丢包（Device Tree Compiler（dtc 1.7.x） · R05-005）"
description: "Linux pinmux/设备树/工具 错误码速查表：iperf3 吞吐与丢包；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/linux-tools"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 错误码速查表：iperf3 吞吐与丢包（Device Tree Compiler（dtc 1.7.x） · R05-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-linux-tools-error-network

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：iperf3 吞吐与丢包
- 能力口径：Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-005-linux-tools-error-network

## 12 个核心要点

1. **主题定位与适用范围｜iperf3 吞吐与丢包**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））采用 Linux 6.6 LTS，本页聚焦「iperf3 吞吐与丢包」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-005-linux-tools-error-network。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。 本篇焦点资源 USB 802.15.4 协调器（wpan0，otbr-agent） 与 ip route / 路由表与策略路由 用于「iperf3 吞吐与丢包」的最小测试；Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 网络命名空间 /var/run/netns/ 或 ip netns 与 Network is unreachable（无默认路由/接口未 up/策略路由错） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜iperf3 吞吐与丢包**：USB 802.15.4 协调器（wpan0，otbr-agent）；USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）。板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜iperf3 吞吐与丢包**：/proc/net/tcp、/proc/net/udp、/proc/net/route；ip route / 路由表与策略路由；resolv.conf 与 systemd-resolved 设置。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜iperf3 吞吐与丢包**：connect()；bind()；代表性命令 `ethtool --version`。以 Linux 6.6 LTS 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 网络命名空间 /var/run/netns/ 或 ip netns、Network is unreachable（无默认路由/接口未 up/策略路由错） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-linux-tools-error-network 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 TCP/UDP/IP/网络调试 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB BLE 适配器（hci0，BlueZ 支持）；USB 以太网/4G 网卡（eth0/wwan0，按驱动）；USB 802.15.4 协调器（otbr-agent）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜iperf3 吞吐与丢包**：IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）；Network is unreachable（无默认路由/接口未 up/策略路由错）；Temporary failure in name resolution（DNS 未设置/resolved 未运行）。先保留完整日志/错误码/退出码与时间戳，再对照 resolv.conf 与 systemd-resolved 设置 的回读值和 `tcpdump --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口；Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 网络命名空间 /var/run/netns/ 或 ip netns 与 Network is unreachable（无默认路由/接口未 up/策略路由错）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-linux-tools-error-network；根据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree，并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） | 配置/引脚复用不匹配（iperf3 吞吐与丢包） | 查 /proc/net/tcp、/proc/net/udp、/proc/net/route 与日志；`ethtool --version` | 先查接线与电平；USB 802.15.4 协调器（wpan0，otbr-agent） |
| Network is unreachable（无默认路由/接口未 up/策略路由错） | 供电/电平/天线/去耦问题（iperf3 吞吐与丢包） | 查 ip route / 路由表与策略路由 与日志；`tcpdump --version` | 回读状态寄存器/日志；USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） |
| Temporary failure in name resolution（DNS 未配置/resolved 未运行） | 时钟/波特率/定时误差（iperf3 吞吐与丢包） | 查 resolv.conf 与 systemd-resolved 配置 与日志；`ip -V` | 重算时钟与超时；板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） |
| Connection refused（对端未监听/端口映射/防火墙 REJECT） | 标志未清/缓冲溢出/重试超时（iperf3 吞吐与丢包） | 查 nftables 规则集 /etc/nftables.conf 与日志；`openssl version` | 清标志后重测；3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） |
| Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | 证书/认证/路由/协议版本问题（iperf3 吞吐与丢包） | 查 systemd-networkd .network/.netdev 配置 与日志；`nft --version` | 对照勘误与手册；调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） |

## 命令 / 代码片段

```bash
# R05-005 · Linux pinmux/设备树/工具 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: Device Tree Compiler（dtc 1.7.x） | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: iperf3 吞吐与丢包 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
sudo nft list ruleset
sudo tc qdisc show dev eth0
ip netns list
echo 'verify R05-005 network linux-tools done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「iperf3 吞吐与丢包」时，把 网络命名空间 /var/run/netns/ 或 ip netns 作为入口、Network is unreachable（无默认路由/接口未 up/策略路由错） 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-linux-tools-error-network）。

## 易错点与边界条件

- IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）（本篇 R05-005-linux-tools-error-network 观察项）。
- Network is unreachable（无默认路由/接口未 up/策略路由错）（本篇 R05-005-linux-tools-error-network 观察项）。
- Temporary failure in name resolution（DNS 未设定/resolved 未运行）（本表 R05-005-linux-tools-error-network 观察项）。
- 复现边界：R05-005 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-005-linux-tools-error-network）
- 版本边界：R05-005-linux-tools-error-network 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-linux-tools-error-network 迁移前先核对「iperf3 吞吐与丢包」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 网络命名空间 /var/run/netns/ 或 ip netns 与 Network is unreachable（无默认路由/接口未 up/策略路由错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「iperf3 吞吐与丢包」在 网络命名空间 /var/run/netns/ 或 ip netns 上搭建最小测试，记录 `ss -lntup` 的输出，并复核 `网络命名空间 /var/run/netns/ 或 ip netns` 的读回值。
- 任务 B：以 Network is unreachable（无默认路由/接口未 up/策略路由错） 作交叉查验，对照 `journalctl/dmesg 网络驱动日志` 与 `USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「tcpdump: eth0: That device is not up（接口未启用/名称错）」边界场景，按本表定位步骤排查并用 `resolvectl query example.com` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-005｜本篇 R05-005-linux-tools-error-network｜核验人/日期：______。

```bash
# R05-005 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: iperf3 吞吐与丢包 | 域: TCP/UDP/IP/网络调试 | 焦点: 网络命名空间 /var/run/netns/ 或 ip netns
wpa_cli -v
iw --version
bluetoothctl --version
ethtool --version
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）；3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | /proc/net/tcp、/proc/net/udp、/proc/net/route / USB 802.15.4 协调器（wpan0，otbr-agent） 的复用、电平与天线净空核对 | R05-005-P893 |
| 寄存器/接口与配置值（示例） | ip route / 路由表与策略路由 / nftables 规则集 /etc/nftables.conf | 示例位域/配置值 0x51；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R05-005-R432 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 63 ms；超时示例 1169 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T804 |
| 保护/恢复与错误项 | 错误示例：Network is unreachable（无默认路由/接口未 up/策略路由错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E415 |
| 复核命令与证据 | `resolvectl query example.com` | Device Tree Compiler（dtc 1.7.x）；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C223 |

- 本页核对顺序：USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） → ip route / 路由表与策略路由 → Network is unreachable（无默认路由/接口未 up/策略路由错） → `resolvectl query example.com`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-linux-tools-error-network-9370；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB 802.15.4 协调器（wpan0，otbr-agent）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | nftables 规则集 /etc/nftables.conf | tcpdump -i eth0 -nn | Network is unreachable（无默认路由/接口未 up/策略路由错） | `ip -br addr` | R05-005-linux-tools-error-network-S1-3062 |
| 快照 2（TCP/UDP/IP/网络调试） | USB 802.15.4 协调器（wpan0，otbr-agent） | systemd-networkd .network/.netdev 配置 | nft list ruleset | Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `ip route` | R05-005-linux-tools-error-network-S2-7729 |
| 快照 3（TCP/UDP/IP/网络调试） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | tcpdump/tshark 抓包与 pcap 文件 | iperf3 -c | Connection refused（对端未监听/端口映射/防火墙 REJECT） | `ss -lntup` | R05-005-linux-tools-error-network-S3-2700 |
| 快照 4（TCP/UDP/IP/网络调试） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | tc qdisc/netem 弱网规则 | tc qdisc add dev eth0 root netem delay 50ms | Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `ping -c 3 1.1.1.1` | R05-005-linux-tools-error-network-S4-0612 |
| 快照 5（TCP/UDP/IP/网络调试） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | 网络命名空间 /var/run/netns/ 或 ip netns | socket() | ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） | `resolvectl query example.com` | R05-005-linux-tools-error-network-S5-4742 |
| 快照 6（TCP/UDP/IP/网络调试） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | journalctl/dmesg 网络驱动日志 | connect() | tcpdump: eth0: That device is not up（接口未启用/名称错） | `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com` | R05-005-linux-tools-error-network-S6-0512 |
| 快照 7（TCP/UDP/IP/网络调试） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | /sys/class/net/ 与 /proc/net/dev | bind() | iperf3: unable to connect to server（端口/防火墙/路由） | `wpa_cli -v` | R05-005-linux-tools-error-network-S7-6674 |
| 快照 8（TCP/UDP/IP/网络调试） | USB BLE 适配器接口（hci0，BlueZ 支持） | /proc/net/tcp、/proc/net/udp、/proc/net/route | listen() | nft: syntax error（规则语法/内核模块/权限） | `iw --version` | R05-005-linux-tools-error-network-S8-1140 |
| 快照 9（TCP/UDP/IP/网络调试） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | ip route / 路由表与策略路由 | accept() | tc netem 不生效（qdisc 已存在/接口名错/未加 root） | `bluetoothctl --version` | R05-005-linux-tools-error-network-S9-7409 |
| 快照 10（TCP/UDP/IP/网络调试） | USB 802.15.4 协调器（wpan0，otbr-agent） | resolv.conf 与 systemd-resolved 配置 | send() | socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接） | `ethtool --version` | R05-005-linux-tools-error-network-S10-1518 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=136ms MSS=836 RTO=1791ms LOSS=2% 0x08` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V543 |
| V2 | `RTT=121ms MSS=1227 RTO=1542ms LOSS=2% 0x33` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V456 |
| V3 | `RTT=152ms MSS=978 RTO=1447ms LOSS=1% 0xD1` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V712 |
| V4 | `RTT=83ms MSS=883 RTO=446ms LOSS=0% 0x71` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V190 |
| V5 | `RTT=168ms MSS=782 RTO=1200ms LOSS=2% 0x48` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V144 |
| V6 | `RTT=67ms MSS=636 RTO=657ms LOSS=1% 0xC4` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V926 |
| V7 | `RTT=101ms MSS=993 RTO=1516ms LOSS=1% 0xDE` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V132 |
| V8 | `RTT=98ms MSS=952 RTO=311ms LOSS=1% 0x2E` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V836 |
| V9 | `RTT=57ms MSS=647 RTO=896ms LOSS=1% 0x0B` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V323 |
| V10 | `RTT=112ms MSS=1232 RTO=1421ms LOSS=3% 0x19` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V438 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R05-005-linux-tools-error-network）：适用 Device Tree Compiler（dtc 1.7.x），主题「iperf3 吞吐与丢包」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-linux-tools-error-006.md)
- [上一轮同类速查表 R04](./r04-linux-tools-error-005.md)
