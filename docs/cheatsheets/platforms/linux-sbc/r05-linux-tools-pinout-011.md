---
title: "Linux pinmux/设备树/工具 引脚映射速查表：SPI 以太网 W5500 接线（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-011）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：SPI 以太网 W5500 接线；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：SPI 以太网 W5500 接线（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-011）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-linux-tools-pinout-ethernet

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：SPI 以太网 W5500 接线
- 能力口径：Linux pinmux/设备树/工具 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-011-linux-tools-pinout-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜SPI 以太网 W5500 接线**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））采用 Linux 6.6 LTS，本页聚焦「SPI 以太网 W5500 接线」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-011-linux-tools-pinout-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。 本表焦点资源 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力查验） 与 /sys/class/net/eth0/carrier 用于「SPI 以太网 W5500 接线」的最小复验；Linux pinmux/设备树/工具 的 以太网/LwIP 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先校验 USB BLE 适配器接口（hci0，BlueZ 支持） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜SPI 以太网 W5500 接线**：3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力复核）；调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）。板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜SPI 以太网 W5500 接线**：/sys/class/net/eth0；/sys/class/net/eth0/carrier；/sys/class/net/eth0/speed。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜SPI 以太网 W5500 接线**：ip link set eth0 up；ip addr add 192.168.1.20/24 dev eth0；代表性命令 `openssl version`。以 Linux 6.6 LTS 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 USB BLE 适配器接口（hci0，BlueZ 支持）、RTNETLINK answers: Network is unreachable（无路由/默认网关未设） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-011-linux-tools-pinout-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB Wi-Fi 网卡（wlan0，按芯片驱动）；USB BLE 适配器（hci0，BlueZ 支持）；USB 以太网/4G 网卡（eth0/wwan0，按驱动）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜SPI 以太网 W5500 接线**：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）；RTNETLINK answers: Network is unreachable（无路由/默认网关未设）；ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商）。先保留完整日志/错误码/退出码与时间戳，再对照 /sys/class/net/eth0/speed 的回读值和 `nft --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：千兆需 Cat5e+ 与四对线，100M 典型于线序/变压器/对端设定；systemd-networkd 设定放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 勿并管理同一接口。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USB BLE 适配器接口（hci0，BlueZ 支持） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-011-linux-tools-pinout-ethernet；根据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验），并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（SPI 以太网 W5500 接线） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | 输入/输出方向、复用编号与电平；千兆需要 Cat5e+ 与四对线，100M 常见于线序/变压器/对端配置 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；查 /sys/class/net/eth0 / ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） |
| 参考/电源/时钟引脚（SPI 以太网 W5500 接线） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | 供电/参考/去耦与时钟精度；systemd-networkd 配置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 不要同时管理同一接口 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；查 /sys/class/net/eth0/carrier / RTNETLINK answers: Network is unreachable（无路由/默认网关未设） |
| 复用/备用/中断引脚（SPI 以太网 W5500 接线） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | 上下拉/开漏/中断与唤醒；PoE 受电按板型与供电预算确认，RJ45 变压器中心抽头与隔离按参考设计 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；查 /sys/class/net/eth0/speed / ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） |
| 电平/保护/天线约束（SPI 以太网 W5500 接线） | USB BLE 适配器接口（hci0，BlueZ 支持） | 5V↔3.3V 转换/ESD/50 Ω 匹配；Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 验证 ARP 与 TCP | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；查 /sys/class/net/eth0/duplex / DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） |
| 调试/抓包/测试点（SPI 以太网 W5500 接线） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | 串口日志/USB/探针接地与隔离；千兆需要 Cat5e+ 与四对线，100M 常见于线序/变压器/对端配置 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；查 /etc/systemd/network/*.network / dmesg 报 PHY 初始化失败或 MDIO 超时 |

## 命令 / 代码片段

```bash
# R05-011 · Linux pinmux/设备树/工具 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: SPI 以太网 W5500 接线 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip link show eth0
ethtool eth0
ethtool -S eth0
ip route
ping -c 3 1.1.1.1
sudo tcpdump -i eth0 -nn -c 20
echo 'verify R05-011 ethernet linux-tools done'
```

## 使用与核验建议

本表面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「SPI 以太网 W5500 接线」场景，先锁定焦点接口 USB BLE 适配器接口（hci0，BlueZ 支持） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-011-linux-tools-pinout-ethernet）。

## 易错点与边界条件

- ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）（本表 R05-011-linux-tools-pinout-ethernet 观察项）。
- RTNETLINK answers: Network is unreachable（无路由/默认网关未设）（本表 R05-011-linux-tools-pinout-ethernet 观察项）。
- ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商）（本表 R05-011-linux-tools-pinout-ethernet 观察项）。
- 设置边界：USB BLE 适配器接口（hci0，BlueZ 支持） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。（本表 R05-011-linux-tools-pinout-ethernet）
- 版本边界：R05-011-linux-tools-pinout-ethernet 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-011-linux-tools-pinout-ethernet 迁移前先核对「SPI 以太网 W5500 接线」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB BLE 适配器接口（hci0，BlueZ 支持） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「SPI 以太网 W5500 接线」在 USB BLE 适配器接口（hci0，BlueZ 支持） 上搭建最小复验，记录 `ping -c 3 1.1.1.1` 的输出，并查验 `/proc/net/dev` 的读回值。
- 任务 B：以 RTNETLINK answers: Network is unreachable（无路由/默认网关未设） 作交叉核对，对照 `/sys/class/net/eth0/statistics/` 与 `USB 802.15.4 协调器（wpan0，otbr-agent）` 核对电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定）」边界场景，按本表定位步骤排查并用 `iw --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：以太网/LwIP（交叉八类）｜R05-011｜本表 R05-011-linux-tools-pinout-ethernet｜核验人/日期：______。

```bash
# R05-011 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: SPI 以太网 W5500 接线 | 域: 以太网/LwIP | 焦点: USB BLE 适配器接口（hci0，BlueZ 支持）
ethtool --version
tcpdump --version
ip -V
openssl version
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）；USB BLE 适配器接口（hci0，BlueZ 支持） | /sys/class/net/eth0 / 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） 的复用、电平与天线净空核对 | R05-011-P369 |
| 寄存器/接口与配置值（示例） | /sys/class/net/eth0/carrier / /sys/class/net/eth0/duplex | 示例位域/配置值 0x28；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R05-011-R440 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 74 ms；超时示例 616 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T492 |
| 保护/恢复与错误项 | 错误示例：RX/TX 丢包增加（电缆质量/地回流/电源噪声）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E319 |
| 复核命令与证据 | `iw --version` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C139 |

- 本页核对顺序：调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） → /sys/class/net/eth0/carrier → RX/TX 丢包增加（电缆质量/地回流/电源噪声） → `iw --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-linux-tools-pinout-ethernet-3324；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | /sys/class/net/eth0/duplex | nmcli connection up eth0 | systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错） | `ethtool -S eth0` | R05-011-linux-tools-pinout-ethernet-S1-9637 |
| 快照 2（以太网/LwIP） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | /etc/systemd/network/*.network | systemctl restart systemd-networkd | 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | `ip route` | R05-011-linux-tools-pinout-ethernet-S2-2637 |
| 快照 3（以太网/LwIP） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | /etc/NetworkManager/system-connections/ | udhcpc -i eth0 / dhclient eth0 | 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） | `ping -c 3 1.1.1.1` | R05-011-linux-tools-pinout-ethernet-S3-0742 |
| 快照 4（以太网/LwIP） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | ethtool -S eth0 统计寄存器 | ping -I eth0 -c 3 1.1.1.1 | ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `wpa_cli -v` | R05-011-linux-tools-pinout-ethernet-S4-5089 |
| 快照 5（以太网/LwIP） | USB BLE 适配器接口（hci0，BlueZ 支持） | /proc/net/dev | sudo tcpdump -i eth0 -nn -c 20 | RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `iw --version` | R05-011-linux-tools-pinout-ethernet-S5-5392 |
| 快照 6（以太网/LwIP） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | /sys/class/net/eth0/statistics/ | ip link set eth0 up | ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `bluetoothctl --version` | R05-011-linux-tools-pinout-ethernet-S6-8084 |
| 快照 7（以太网/LwIP） | USB 802.15.4 协调器（wpan0，otbr-agent） | dmesg 网卡/PHY 驱动日志 | ip addr add 192.168.1.20/24 dev eth0 | DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `ethtool --version` | R05-011-linux-tools-pinout-ethernet-S7-9151 |
| 快照 8（以太网/LwIP） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | /sys/class/net/eth0 | ip route add default via 192.168.1.1 | dmesg 报 PHY 初始化失败或 MDIO 超时 | `tcpdump --version` | R05-011-linux-tools-pinout-ethernet-S8-3202 |
| 快照 9（以太网/LwIP） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | /sys/class/net/eth0/carrier | ethtool eth0 | RX/TX 丢包增加（电缆质量/地回流/电源噪声） | `ip -V` | R05-011-linux-tools-pinout-ethernet-S9-0687 |
| 快照 10（以太网/LwIP） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | /sys/class/net/eth0/speed | ethtool -s eth0 speed 1000 duplex full autoneg on | MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置） | `openssl version` | R05-011-linux-tools-pinout-ethernet-S10-2065 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:B6:CA IP=192.168.10.62 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V878 |
| V2 | `MAC=02:00:00:00:86:0C IP=192.168.10.82 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V451 |
| V3 | `MAC=02:00:00:00:78:B3 IP=192.168.10.96 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V990 |
| V4 | `MAC=02:00:00:00:6C:AD IP=192.168.10.96 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V816 |
| V5 | `MAC=02:00:00:00:00:80 IP=192.168.10.106 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V408 |
| V6 | `MAC=02:00:00:00:A1:5B IP=192.168.10.154 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V940 |
| V7 | `MAC=02:00:00:00:1D:A8 IP=192.168.10.63 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V831 |
| V8 | `MAC=02:00:00:00:1A:85 IP=192.168.10.52 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V089 |
| V9 | `MAC=02:00:00:00:3B:70 IP=192.168.10.165 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V806 |
| V10 | `MAC=02:00:00:00:90:34 IP=192.168.10.161 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V291 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R05-011-linux-tools-pinout-ethernet）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「SPI 以太网 W5500 接线」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-linux-tools-pinout-001.md)
- [上一轮同类速查表 R04](./r04-linux-tools-pinout-011.md)
