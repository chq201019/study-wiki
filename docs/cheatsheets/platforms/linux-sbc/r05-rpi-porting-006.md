---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——802.15.4 信道与发射功率（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R05-006）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：802.15.4 信道与发射功率；适用 Raspberry Pi 4B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——802.15.4 信道与发射功率（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R05-006）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-rpi-porting-thread

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：802.15.4 信道与发射功率
- 源平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-006-rpi-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台**：本篇比较 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 在「802.15.4 信道与发射功率」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-006-rpi-porting-thread；源 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，目标 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 BeagleBone Black SRM，目标文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）；树莓派 3/4/5/Zero：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 /var/lib/otbr/（按安装） 与 ot-ctl dataset init new 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。树莓派 3/4/5/Zero：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ot-ctl 控制套接字；/var/lib/otbr/（按安装）。树莓派 3/4/5/Zero：ot-ctl 控制套接字；/var/lib/otbr/（按安装）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 BeagleBone Black SRM 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ot-ctl netdata show；ot-ctl dataset init new；命令 `echo verify`。树莓派 3/4/5/Zero：ot-ctl netdata show；ot-ctl dataset init new；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级；树莓派 3/4/5/Zero：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-006-rpi-porting-thread 定位码；先按 实板测试重点 /var/lib/otbr/（按安装） 与 ot-ctl dataset init new 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Thread/Zigbee/802.15.4 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；树莓派 3/4/5/Zero 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障；树莓派 3/4/5/Zero 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。树莓派 3/4/5/Zero：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）；IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）；节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）。树莓派 3/4/5/Zero：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）；IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）；节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer；树莓派 3/4/5/Zero：节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 BeagleBone Black SRM 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 树莓派 3/4/5/Zero 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-006-rpi-porting-thread；源侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），目标侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | 树莓派 3/4/5/Zero 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | 树莓派 3/4/5/Zero：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | 按「802.15.4 信道与发射功率」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ot-ctl 控制套接字 | 树莓派 3/4/5/Zero：ot-ctl 控制套接字 | 按「802.15.4 信道与发射功率」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ot-ctl netdata show | 树莓派 3/4/5/Zero：ot-ctl netdata show | 按「802.15.4 信道与发射功率」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | 树莓派 3/4/5/Zero：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | 按「802.15.4 信道与发射功率」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：nmcli device status | 树莓派 3/4/5/Zero：raspi-config nonint get_wifi_country | 按「802.15.4 信道与发射功率」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-006 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: 802.15.4 信道与发射功率 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
sudo nvpmodel -q
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
ip -br addr
ip -6 route
echo 'verify R05-006 thread other-sbc done'
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-006 · 树莓派 3/4/5/Zero · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: Raspberry Pi 4B | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 802.15.4 信道与发射功率 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
vcgencmd get_throttled
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
ip -br addr
ip -6 route
echo 'verify R05-006 thread rpi done'
```

## 使用与核验建议

阅读本表后可按 Raspberry Pi 4B 的「802.15.4 信道与发射功率」查验清单查验 /var/lib/otbr/（按安装） 与 ot-ctl dataset init new，以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页给出从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-rpi-porting-thread）。

## 易错点与边界条件

- Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）（本表 R05-006-rpi-porting-thread 观察项）。
- IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）（本篇 R05-006-rpi-porting-thread 观察项）。
- 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）（本篇 R05-006-rpi-porting-thread 观察项）。
- 设定边界：/var/lib/otbr/（按安装） 与 ot-ctl dataset init new 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R05-006-rpi-porting-thread）
- 版本边界：R05-006-rpi-porting-thread 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 /var/lib/otbr/（按安装） 的目标接口与 other-sbc→rpi 差异（R05-006-rpi-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 ot-ctl 控制套接字 改写为目标侧 ot-ctl 控制套接字，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-rpi-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 ot-ctl netdata show 改写为目标侧 ot-ctl netdata show，重写连接/收发/重试/TLS 证书与 Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） 的错误恢复（R05-006-rpi-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `raspi-config nonint get_wifi_country` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-rpi-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 树莓派 3/4/5/Zero 版本、实测数据与遗留差异（R05-006-rpi-porting-thread）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（Raspberry Pi 4B）：围绕「802.15.4 信道与发射功率」在 /var/lib/otbr/（按安装） 上搭建最小测试，记录 `ot-ctl thread ifconfig up` 的输出，并比对 `防火墙对 UDP 19788/5353 等规则` 的读回值。
- 任务 B：以 ot-ctl dataset init new 作交叉排查，对照 `/sys/class/net/wpan0` 与 `USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「边界路由器回程网络断开导致 Thread 断网」边界场景，按本篇定位步骤排查并用 `sudo otbr-agent -I wpan0 -B wlan0 -v` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-006｜本篇 R05-006-rpi-porting-thread｜核验人/日期：______。

```bash
# R05-006 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 802.15.4 信道与发射功率 | 域: Thread/Zigbee/802.15.4 | 焦点: /var/lib/otbr/（按安装）
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
raspi-config nonint get_wifi_country
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | ot-ctl 控制套接字 / USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 的复用、电平与天线净空核对 | R05-006-P517 |
| 寄存器/接口与配置值（示例） | /var/lib/otbr/（按安装） / avahi/mDNS（_meshcop._udp、_matter._tcp） | 示例位域/配置值 0x27；按 BeagleBone Black SRM 读回 | R05-006-R330 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 45 ms；超时示例 510 ms；速率档位示例 150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T684 |
| 保护/恢复与错误项 | 错误示例：Matter 配网超时（设备未进入配网模式/蓝牙辅助失败）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E222 |
| 复核命令与证据 | `sudo otbr-agent -I wpan0 -B wlan0 -v` | Raspberry Pi 4B；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C148 |

- 本页核对顺序：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） → /var/lib/otbr/（按安装） → Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） → `sudo otbr-agent -I wpan0 -B wlan0 -v`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-rpi-porting-thread-6339；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | avahi/mDNS（_meshcop._udp、_matter._tcp） | sudo otbr-agent -I wpan0 -B wlan0 -v | 多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级） | `ip -6 route` | R05-006-rpi-porting-thread-S1-8503 |
| 快照 2（Thread/Zigbee/802.15.4） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | dmesg ieee802154/驱动日志 | ip -6 route | otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ot-ctl state` | R05-006-rpi-porting-thread-S2-7264 |
| 快照 3（Thread/Zigbee/802.15.4） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | journalctl -u otbr-agent | sudo tcpdump -i wpan0 | ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `ot-ctl thread ifconfig up` | R05-006-rpi-porting-thread-S3-9694 |
| 快照 4（Thread/Zigbee/802.15.4） | 物理 1/17：3.3V | USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0 | ot-ctl state | Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `ot-ctl netdata show` | R05-006-rpi-porting-thread-S4-8126 |
| 快照 5（Thread/Zigbee/802.15.4） | 物理 2/4：5V | 防火墙对 UDP 19788/5353 等规则 | ot-ctl thread ifconfig up | IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `sudo otbr-agent -I wpan0 -B wlan0 -v` | R05-006-rpi-porting-thread-S5-7602 |
| 快照 6（Thread/Zigbee/802.15.4） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/class/net/wpan0 | ot-ctl netdata show | 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） | `sudo systemctl status otbr-agent --no-pager` | R05-006-rpi-porting-thread-S6-8878 |
| 快照 7（Thread/Zigbee/802.15.4） | 物理 7：GPIO4（1-Wire/普通 IO） | otbr-agent 服务与 /etc/otbr/ | ot-ctl dataset init new | mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | `dmesg / grep -i ieee802154 / tail -5` | R05-006-rpi-porting-thread-S7-4683 |
| 快照 8（Thread/Zigbee/802.15.4） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | ot-ctl 控制套接字 | ot-ctl dataset commit active | wpan0 收包失败（USB 协调器供电/驱动/固件版本） | `sudo tcpdump -i wpan0 -nn -c 20` | R05-006-rpi-porting-thread-S8-9094 |
| 快照 9（Thread/Zigbee/802.15.4） | 物理 11/13：GPIO17/GPIO27 | /var/lib/otbr/（按安装） | ot-ctl ifconfig up | Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） | `journalctl -u otbr-agent -n 50 --no-pager` | R05-006-rpi-porting-thread-S9-8240 |
| 快照 10（Thread/Zigbee/802.15.4） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | ip -6 route / ip -6 addr | ot-ctl thread start | 边界路由器回程网络断开导致 Thread 断网 | `raspi-config nonint get_wifi_country` | R05-006-rpi-porting-thread-S10-8273 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=21 PAN=0x0774 ROLE=child SED=2 POLL=779ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V338 |
| V2 | `CH=24 PAN=0x46F0 ROLE=child SED=4 POLL=581ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V091 |
| V3 | `CH=26 PAN=0xBF88 ROLE=child SED=2 POLL=577ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V237 |
| V4 | `CH=20 PAN=0x42B5 ROLE=child SED=2 POLL=738ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V534 |
| V5 | `CH=24 PAN=0x85CD ROLE=child SED=3 POLL=121ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V949 |
| V6 | `CH=17 PAN=0x8C84 ROLE=child SED=2 POLL=849ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V103 |
| V7 | `CH=24 PAN=0x5D74 ROLE=child SED=2 POLL=600ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V954 |
| V8 | `CH=20 PAN=0xCBF6 ROLE=child SED=1 POLL=589ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V177 |
| V9 | `CH=19 PAN=0x8606 ROLE=child SED=2 POLL=987ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V933 |
| V10 | `CH=20 PAN=0x96B0 ROLE=child SED=4 POLL=326ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V497 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-006-rpi-porting-thread）：适用 Raspberry Pi 4B，主题「802.15.4 信道与发射功率」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-rpi-porting-007.md)
- [上一轮同类速查表 R04](./r04-rpi-porting-006.md)
