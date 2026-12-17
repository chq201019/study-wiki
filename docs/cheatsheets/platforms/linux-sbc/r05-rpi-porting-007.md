---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——LoRa 点对点/中继（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R05-007）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：LoRa 点对点/中继；适用 Raspberry Pi 3B+ 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——LoRa 点对点/中继（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R05-007）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-rpi-porting-lorawan

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRa 点对点/中继
- 源平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-007-rpi-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台**：本页比较 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 在「LoRa 点对点/中继」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-007-rpi-porting-lorawan；源 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，目标 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 BeagleBone Black SRM，目标文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）；树莓派 3/4/5/Zero：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。（树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 dmesg/usbserial/ch341 驱动日志 与 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）。树莓派 3/4/5/Zero：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；物理 1/17：3.3V。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）；/dev/spidev*（SPI 集中器，按驱动与 overlay）。树莓派 3/4/5/Zero：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）；/dev/spidev*（SPI 集中器，按驱动与 overlay）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 BeagleBone Black SRM 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：chirpstack-gateway-bridge；chirpstack；命令 `echo verify`。树莓派 3/4/5/Zero：chirpstack-gateway-bridge；chirpstack；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电；树莓派 3/4/5/Zero：USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-007-rpi-porting-lorawan 定位码；先按 先复核 dmesg/usbserial/ch341 驱动日志 与 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 LoRaWAN/Sub-GHz 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；树莓派 3/4/5/Zero 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常；树莓派 3/4/5/Zero 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。树莓派 3/4/5/Zero：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）；/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）。树莓派 3/4/5/Zero：MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）；/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：节点 Join 失败先看网关日志是否有上行，再比对 AppKey/DevEUI、信道与天线；树莓派 3/4/5/Zero：节点 Join 失败先看网关日志是否有上行，再比对 AppKey/DevEUI、信道与天线。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 BeagleBone Black SRM 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 树莓派 3/4/5/Zero 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-007-rpi-porting-lorawan；源侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），目标侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | 树莓派 3/4/5/Zero 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 树莓派 3/4/5/Zero：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 按「LoRa 点对点/中继」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | 树莓派 3/4/5/Zero：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | 按「LoRa 点对点/中继」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：chirpstack-gateway-bridge | 树莓派 3/4/5/Zero：chirpstack-gateway-bridge | 按「LoRa 点对点/中继」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | 树莓派 3/4/5/Zero：MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | 按「LoRa 点对点/中继」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ip -br addr | 树莓派 3/4/5/Zero：ip -br addr | 按「LoRa 点对点/中继」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-007 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: LoRa 点对点/中继 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
sudo /opt/nvidia/jetson-io/jetson-io.py
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
lsusb
dmesg | grep -i ch341 | tail -5
echo 'verify R05-007 lorawan other-sbc done'
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-007 · 树莓派 3/4/5/Zero · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: Raspberry Pi 3B+ | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: LoRa 点对点/中继 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
dmesg | grep -i brcmfmac | tail -5
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
lsusb
dmesg | grep -i ch341 | tail -5
echo 'verify R05-007 lorawan rpi done'
```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 3B+ 的「LoRa 点对点/中继」排查清单复核 dmesg/usbserial/ch341 驱动日志 与 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误），以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页给出从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-rpi-porting-lorawan）。

## 易错点与边界条件

- MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）（本表 R05-007-rpi-porting-lorawan 观察项）。
- /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）（本表 R05-007-rpi-porting-lorawan 观察项）。
- chirpstack-gateway-bridge 启动失败（设置/网关 ID/端口/证书）（本篇 R05-007-rpi-porting-lorawan 观察项）。
- 复现边界：R05-007 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-007-rpi-porting-lorawan）
- 版本边界：R05-007-rpi-porting-lorawan 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 dmesg/usbserial/ch341 驱动日志 的目标接口与 other-sbc→rpi 差异（R05-007-rpi-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） 改写为目标侧 /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-rpi-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 chirpstack-gateway-bridge 改写为目标侧 chirpstack-gateway-bridge，重写连接/收发/重试/TLS 证书与 MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） 的错误恢复（R05-007-rpi-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ip -br addr` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-rpi-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 树莓派 3/4/5/Zero 版本、实测数据与遗留差异（R05-007-rpi-porting-lorawan）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（Raspberry Pi 3B+）：围绕「LoRa 点对点/中继」在 dmesg/usbserial/ch341 驱动日志 上搭建最小测试，记录 `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` 的输出，并比对 `dmesg/usbserial/ch341 驱动日志` 的读回值。
- 任务 B：以 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） 作交叉排查，对照 `ip -br addr 与防火墙规则` 与 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 排查电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位）」边界场景，按本表定位步骤排查并用 `dmesg / grep -i ch341 / tail -5` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-007｜本表 R05-007-rpi-porting-lorawan｜核验人/日期：______。

```bash
# R05-007 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: LoRa 点对点/中继 | 域: LoRaWAN/Sub-GHz | 焦点: dmesg/usbserial/ch341 驱动日志
journalctl -u chirpstack-gateway-bridge -n 50 --no-pager
ls /dev/spidev* 2>/dev/null
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200
ip -br addr
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） / USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的复用、电平与天线净空核对 | R05-007-P763 |
| 寄存器/接口与配置值（示例） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 / MQTT 主题 gateway/+/event/+（按 Bridge 版本） | 示例位域/配置值 0x27；按 BeagleBone Black SRM 读回 | R05-007-R652 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 1849 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T106 |
| 保护/恢复与错误项 | 错误示例：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E428 |
| 复核命令与证据 | `dmesg / grep -i ch341 / tail -5` | Raspberry Pi 3B+；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C653 |

- 本页核对顺序：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） → ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 → /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） → `dmesg / grep -i ch341 / tail -5`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-rpi-porting-lorawan-1971；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | UDP 1700 Semtech packet forwarder 端口（如使用） | tcpdump -i eth0 -nn udp port 1700 | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `sudo systemctl restart bluetooth` | R05-007-rpi-porting-lorawan-S1-4892 |
| 快照 2（LoRaWAN/Sub-GHz） | 物理 7：GPIO4（1-Wire/普通 IO） | dmesg/usbserial/ch341 驱动日志 | chirpstack-gateway-bridge | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `gpiodetect` | R05-007-rpi-porting-lorawan-S2-1091 |
| 快照 3（LoRaWAN/Sub-GHz） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | ip -br addr 与防火墙规则 | chirpstack | 串口权限不足 Permission denied（用户未加入 dialout 组） | `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` | R05-007-rpi-porting-lorawan-S3-6806 |
| 快照 4（LoRaWAN/Sub-GHz） | 物理 11/13：GPIO17/GPIO27 | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | systemctl status chirpstack-gateway-bridge | MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | `lsusb` | R05-007-rpi-porting-lorawan-S4-0158 |
| 快照 5（LoRaWAN/Sub-GHz） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | /dev/spidev*（SPI 集中器，按驱动与 overlay） | journalctl -u chirpstack-gateway-bridge | /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `dmesg / grep -i ch341 / tail -5` | R05-007-rpi-porting-lorawan-S5-8316 |
| 快照 6（LoRaWAN/Sub-GHz） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | mosquitto_sub -t 'gateway/#' -v | chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `sudo systemctl status chirpstack-gateway-bridge --no-pager` | R05-007-rpi-porting-lorawan-S6-7811 |
| 快照 7（LoRaWAN/Sub-GHz） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` | R05-007-rpi-porting-lorawan-S7-7413 |
| 快照 8（LoRaWAN/Sub-GHz） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | systemd 服务 chirpstack-gateway-bridge/chirpstack | lsusb | 节点 Join 失败（频段/网关信道/AppKey/天线） | `ls /dev/spidev* 2>/dev/null` | R05-007-rpi-porting-lorawan-S8-0264 |
| 快照 9（LoRaWAN/Sub-GHz） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | MQTT 主题 gateway/+/event/+（按 Bridge 版本） | ls /dev/spidev* | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | R05-007-rpi-porting-lorawan-S9-2012 |
| 快照 10（LoRaWAN/Sub-GHz） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | UDP 1700 Semtech packet forwarder 端口（如使用） | tcpdump -i eth0 -nn udp port 1700 | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `ip -br addr` | R05-007-rpi-porting-lorawan-S10-6278 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.9MHz SF=11 BW=125 DEVADDR=0x3CCD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V036 |
| V2 | `FREQ=865.6MHz SF=7 BW=125 DEVADDR=0xF8F0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V281 |
| V3 | `FREQ=865.7MHz SF=7 BW=125 DEVADDR=0xAB53` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V192 |
| V4 | `FREQ=863.9MHz SF=8 BW=125 DEVADDR=0x3F27` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V206 |
| V5 | `FREQ=865.9MHz SF=8 BW=125 DEVADDR=0x5D45` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V451 |
| V6 | `FREQ=865.2MHz SF=7 BW=125 DEVADDR=0x449C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V866 |
| V7 | `FREQ=864.7MHz SF=10 BW=125 DEVADDR=0x0E97` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V502 |
| V8 | `FREQ=863.4MHz SF=7 BW=125 DEVADDR=0x58BC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V471 |
| V9 | `FREQ=863.4MHz SF=10 BW=125 DEVADDR=0xA3A1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V719 |
| V10 | `FREQ=863.1MHz SF=9 BW=125 DEVADDR=0x94D8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V760 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-007-rpi-porting-lorawan）：适用 Raspberry Pi 3B+，主题「LoRa 点对点/中继」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-rpi-porting-008.md)
- [上一轮同类速查表 R04](./r04-rpi-porting-007.md)
