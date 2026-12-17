---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——DNS 解析与缓存（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R05-001）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：DNS 解析与缓存；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 Linux pinmux/设备树/工具——DNS 解析与缓存（树莓派 3/4/5/Zero → Linux pinmux/设备树/工具 · R05-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-linux-tools-porting-network

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53） / ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB / 主机/开发板 Linux 内存（不涉及 MCU 存储）；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：DNS 解析与缓存
- 源平台口径：树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 目标平台口径：Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-001-linux-tools-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台**：本篇比较 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 在「DNS 解析与缓存」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-linux-tools-porting-network；源 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK 基线 Linux 6.6 LTS，源文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt），目标文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：树莓派 3/4/5/Zero：采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。（树莓派 3/4/5/Zero 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）；Linux pinmux/设备树/工具：） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。（Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 物理 1/17：3.3V 与 socket() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：树莓派 3/4/5/Zero：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）。Linux pinmux/设备树/工具：USB BLE 适配器接口（hci0，BlueZ 支持）；USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager）。树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：树莓派 3/4/5/Zero：systemd-networkd .network/.netdev 设置；tcpdump/tshark 抓包与 pcap 文件。Linux pinmux/设备树/工具：systemd-networkd .network/.netdev 设置；tcpdump/tshark 抓包与 pcap 文件。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：树莓派 3/4/5/Zero：curl -sS -o /dev/null -w '%&#123;http_code&#125;'；tcpdump -i eth0 -nn；命令 `echo verify`。Linux pinmux/设备树/工具：curl -sS -o /dev/null -w '%&#123;http_code&#125;'；tcpdump -i eth0 -nn；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：树莓派 3/4/5/Zero：容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口；Linux pinmux/设备树/工具：容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-001-linux-tools-porting-network 定位码；先按 设定前排查 物理 1/17：3.3V 与 socket() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TCP/UDP/IP/网络调试 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；Linux pinmux/设备树/工具 ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Linux pinmux/设备树/工具 ） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Linux pinmux/设备树/工具 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：树莓派 3/4/5/Zero 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；Linux pinmux/设备树/工具 ） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；Linux pinmux/设备树/工具 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：树莓派 3/4/5/Zero 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；Linux pinmux/设备树/工具 ） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：树莓派 3/4/5/Zero 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；Linux pinmux/设备树/工具 ） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：树莓派 3/4/5/Zero：板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）；RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）。Linux pinmux/设备树/工具：USB Wi-Fi 网卡（wlan0，按芯片驱动）；USB BLE 适配器（hci0，BlueZ 支持）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：树莓派 3/4/5/Zero：Temporary failure in name resolution（DNS 未设置/resolved 未运行）；Connection refused（对端未监听/端口映射/防火墙 REJECT）；Connection timed out（路由丢弃/防火墙 DROP/对端不可达）。Linux pinmux/设备树/工具：Temporary failure in name resolution（DNS 未设置/resolved 未运行）；Connection refused（对端未监听/端口映射/防火墙 REJECT）；Connection timed out（路由丢弃/防火墙 DROP/对端不可达）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 3/4/5/Zero：Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；Linux pinmux/设备树/工具：Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 Linux pinmux/设备树/工具 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-linux-tools-porting-network；源侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），目标侧 Linux pinmux/设备树/工具 依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 树莓派 3/4/5/Zero 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 树莓派 3/4/5/Zero：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | Linux pinmux/设备树/工具：USB BLE 适配器接口（hci0，BlueZ 支持） | 按「DNS 解析与缓存」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | 树莓派 3/4/5/Zero：systemd-networkd .network/.netdev 配置 | Linux pinmux/设备树/工具：systemd-networkd .network/.netdev 配置 | 按「DNS 解析与缓存」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | 树莓派 3/4/5/Zero：curl -sS -o /dev/null -w '%&#123;http_code&#125;' | Linux pinmux/设备树/工具：curl -sS -o /dev/null -w '%&#123;http_code&#125;' | 按「DNS 解析与缓存」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | 树莓派 3/4/5/Zero：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | Linux pinmux/设备树/工具：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | 按「DNS 解析与缓存」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | 树莓派 3/4/5/Zero：sudo tc qdisc show dev eth0 | Linux pinmux/设备树/工具：resolvectl --version | 按「DNS 解析与缓存」逐项改写并回归；先查 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-001 · 树莓派 3/4/5/Zero · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: DNS 解析与缓存 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip route
ss -lntup
vcgencmd get_throttled
ping -c 3 1.1.1.1
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
echo 'verify R05-001 network rpi done'
```

### Linux pinmux/设备树/工具 侧片段

```bash
# R05-001 · Linux pinmux/设备树/工具 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: Linux 6.6 LTS（sysfs GPIO 弃用） | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: DNS 解析与缓存 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip route
ss -lntup
ping -c 3 1.1.1.1
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
echo 'verify R05-001 network linux-tools done'
```

## 使用与核验建议

本表面向 Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））的「DNS 解析与缓存」场景，先锁定焦点接口 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 与 socket()，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本篇给出从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-linux-tools-porting-network）。

## 易错点与边界条件

- Temporary failure in name resolution（DNS 未设置/resolved 未运行）（本篇 R05-001-linux-tools-porting-network 观察项）。
- Connection refused（对端未监听/端口映射/防火墙 REJECT）（本表 R05-001-linux-tools-porting-network 观察项）。
- Connection timed out（路由丢弃/防火墙 DROP/对端不可达）（本表 R05-001-linux-tools-porting-network 观察项）。
- 电气边界：树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-001-linux-tools-porting-network）
- 版本边界：R05-001-linux-tools-porting-network 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 树莓派 3/4/5/Zero 与 Linux pinmux/设备树/工具 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 的目标接口与 rpi→linux-tools 差异（R05-001-linux-tools-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 systemd-networkd .network/.netdev 配置 改写为目标侧 systemd-networkd .network/.netdev 配置，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-linux-tools-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 curl -sS -o /dev/null -w '%&#123;http_code&#125;' 改写为目标侧 curl -sS -o /dev/null -w '%&#123;http_code&#125;'，重写连接/收发/重试/TLS 证书与 Temporary failure in name resolution（DNS 未配置/resolved 未运行） 的错误恢复（R05-001-linux-tools-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `resolvectl --version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-linux-tools-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R05-001-linux-tools-porting-network）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「DNS 解析与缓存」在 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 上搭建最小测试，记录 `bluetoothctl --version` 的输出，并比对 `ip route / 路由表与策略路由` 的读回值。
- 任务 B：以 socket() 作交叉排查，对照 `resolv.conf 与 systemd-resolved 设置` 与 `3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力比对）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「nft: syntax error（规则语法/内核模块/权限）」边界场景，按本篇定位步骤排查并用 `tcpdump --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本表 R05-001-linux-tools-porting-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: DNS 解析与缓存 | 域: TCP/UDP/IP/网络调试 | 焦点: USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）
openssl version
nft --version
iperf3 --version
resolvectl --version
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager）；USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | systemd-networkd .network/.netdev 配置 / USB BLE 适配器接口（hci0，BlueZ 支持） 的复用、电平与天线净空核对 | R05-001-P014 |
| 寄存器/接口与配置值（示例） | tcpdump/tshark 抓包与 pcap 文件 / 网络命名空间 /var/run/netns/ 或 ip netns | 示例位域/配置值 0x29；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-001-R189 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 54 ms；超时示例 1886 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T100 |
| 保护/恢复与错误项 | 错误示例：Connection refused（对端未监听/端口映射/防火墙 REJECT）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E966 |
| 复核命令与证据 | `tcpdump --version` | Linux 6.6 LTS（sysfs GPIO 弃用）；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C870 |

- 本页核对顺序：USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） → tcpdump/tshark 抓包与 pcap 文件 → Connection refused（对端未监听/端口映射/防火墙 REJECT） → `tcpdump --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-linux-tools-porting-network-7729；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB BLE 适配器接口（hci0，BlueZ 支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | 网络命名空间 /var/run/netns/ 或 ip netns | ip -br addr | Connection refused（对端未监听/端口映射/防火墙 REJECT） | `wpa_cli -v` | R05-001-linux-tools-porting-network-S1-8306 |
| 快照 2（TCP/UDP/IP/网络调试） | USB BLE 适配器接口（hci0，BlueZ 支持） | journalctl/dmesg 网络驱动日志 | ip route | Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `iw --version` | R05-001-linux-tools-porting-network-S2-9735 |
| 快照 3（TCP/UDP/IP/网络调试） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | /sys/class/net/ 与 /proc/net/dev | ss -lntup | ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） | `bluetoothctl --version` | R05-001-linux-tools-porting-network-S3-6531 |
| 快照 4（TCP/UDP/IP/网络调试） | USB 802.15.4 协调器（wpan0，otbr-agent） | /proc/net/tcp、/proc/net/udp、/proc/net/route | ping -c 3 | tcpdump: eth0: That device is not up（接口未启用/名称错） | `ethtool --version` | R05-001-linux-tools-porting-network-S4-9915 |
| 快照 5（TCP/UDP/IP/网络调试） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | ip route / 路由表与策略路由 | resolvectl query | iperf3: unable to connect to server（端口/防火墙/路由） | `tcpdump --version` | R05-001-linux-tools-porting-network-S5-8174 |
| 快照 6（TCP/UDP/IP/网络调试） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | resolv.conf 与 systemd-resolved 配置 | curl -sS -o /dev/null -w '%&#123;http_code&#125;' | nft: syntax error（规则语法/内核模块/权限） | `ip -V` | R05-001-linux-tools-porting-network-S6-0207 |
| 快照 7（TCP/UDP/IP/网络调试） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | nftables 规则集 /etc/nftables.conf | tcpdump -i eth0 -nn | tc netem 不生效（qdisc 已存在/接口名错/未加 root） | `openssl version` | R05-001-linux-tools-porting-network-S7-6877 |
| 快照 8（TCP/UDP/IP/网络调试） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | systemd-networkd .network/.netdev 配置 | nft list ruleset | socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接） | `nft --version` | R05-001-linux-tools-porting-network-S8-9643 |
| 快照 9（TCP/UDP/IP/网络调试） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | tcpdump/tshark 抓包与 pcap 文件 | iperf3 -c | ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） | `iperf3 --version` | R05-001-linux-tools-porting-network-S9-1903 |
| 快照 10（TCP/UDP/IP/网络调试） | USB BLE 适配器接口（hci0，BlueZ 支持） | tc qdisc/netem 弱网规则 | tc qdisc add dev eth0 root netem delay 50ms | IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） | `resolvectl --version` | R05-001-linux-tools-porting-network-S10-1321 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=70ms MSS=924 RTO=428ms LOSS=0% 0xAE` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V394 |
| V2 | `RTT=29ms MSS=764 RTO=495ms LOSS=1% 0x83` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V594 |
| V3 | `RTT=49ms MSS=831 RTO=916ms LOSS=1% 0x47` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V576 |
| V4 | `RTT=116ms MSS=1252 RTO=1796ms LOSS=4% 0xC1` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V029 |
| V5 | `RTT=177ms MSS=1232 RTO=534ms LOSS=0% 0xC0` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V464 |
| V6 | `RTT=157ms MSS=870 RTO=1505ms LOSS=4% 0x05` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V182 |
| V7 | `RTT=155ms MSS=941 RTO=1369ms LOSS=3% 0x36` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V514 |
| V8 | `RTT=46ms MSS=805 RTO=1048ms LOSS=2% 0xE4` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V992 |
| V9 | `RTT=90ms MSS=1384 RTO=1107ms LOSS=3% 0xDB` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V070 |
| V10 | `RTT=129ms MSS=543 RTO=488ms LOSS=0% 0x2F` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V997 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）

- 口径说明（R05-001-linux-tools-porting-network）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「DNS 解析与缓存」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-linux-tools-porting-002.md)
- [上一轮同类速查表 R04](./r04-linux-tools-porting-001.md)
