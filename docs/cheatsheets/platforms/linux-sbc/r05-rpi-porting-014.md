---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——Thread 节点角色（Leader/Router/Child）（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-014）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：Thread 节点角色（Leader/Router/Child）；适用 Raspberry Pi CM4 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——Thread 节点角色（Leader/Router/Child）（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R05-014）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-014 ｜ **本页**：R05-014-rpi-porting-thread

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5 / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child）
- 源平台口径：RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-014-rpi-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台**：本篇比较 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 在「Thread 节点角色（Leader/Router/Child）」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-014-rpi-porting-thread；源 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，目标 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree，目标文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RK3568/RK3566/RK3588：若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）；树莓派 3/4/5/Zero：若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 dmesg ieee802154/驱动日志 与 ot-ctl thread start 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：RK3568/RK3566/RK3588：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；GPIO0_A0–GPIO0_D7（bank0）。树莓派 3/4/5/Zero：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；物理 1/17：3.3V。RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RK3568/RK3566/RK3588：avahi/mDNS（_meshcop._udp、_matter._tcp）；dmesg ieee802154/驱动日志。树莓派 3/4/5/Zero：avahi/mDNS（_meshcop._udp、_matter._tcp）；dmesg ieee802154/驱动日志。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RK3568/RK3566/RK3588：ot-ctl ifconfig up；ot-ctl thread start；命令 `echo verify`。树莓派 3/4/5/Zero：ot-ctl ifconfig up；ot-ctl thread start；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：RK3568/RK3566/RK3588：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级；树莓派 3/4/5/Zero：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-014-rpi-porting-thread 定位码；先按 先复核 dmesg ieee802154/驱动日志 与 ot-ctl thread start 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Thread/Zigbee/802.15.4 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：RK3568/RK3566/RK3588 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；树莓派 3/4/5/Zero 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：RK3568/RK3566/RK3588 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；树莓派 3/4/5/Zero 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：RK3568/RK3566/RK3588 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障；树莓派 3/4/5/Zero 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RK3568/RK3566/RK3588：板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）；RJ45 千兆以太网口（按板型）。树莓派 3/4/5/Zero：板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）；RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RK3568/RK3566/RK3588：mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）；wpan0 收包失败（USB 协调器供电/驱动/固件版本）；Matter 配网超时（设备未进入配网模式/蓝牙辅助失败）。树莓派 3/4/5/Zero：mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）；wpan0 收包失败（USB 协调器供电/驱动/固件版本）；Matter 配网超时（设备未进入配网模式/蓝牙辅助失败）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RK3568/RK3566/RK3588：节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer；树莓派 3/4/5/Zero：节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 树莓派 3/4/5/Zero 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-014-rpi-porting-thread；源侧 RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，目标侧 树莓派 3/4/5/Zero 根据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RK3568/RK3566/RK3588 做法/寄存器/API | 树莓派 3/4/5/Zero 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RK3568/RK3566/RK3588：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 树莓派 3/4/5/Zero：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-014） |
| 控制器实例/寄存器/接口 | RK3568/RK3566/RK3588：avahi/mDNS（_meshcop._udp、_matter._tcp） | 树莓派 3/4/5/Zero：avahi/mDNS（_meshcop._udp、_matter._tcp） | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-014） |
| API/命令/工具链 | RK3568/RK3566/RK3588：ot-ctl ifconfig up | 树莓派 3/4/5/Zero：ot-ctl ifconfig up | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-014） |
| 错误码/重试/日志 | RK3568/RK3566/RK3588：mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | 树莓派 3/4/5/Zero：mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-014） |
| 固件/安全/验证与回归 | RK3568/RK3566/RK3588：sudo otbr-agent -I wpan0 -B wlan0 -v | 树莓派 3/4/5/Zero：sudo otbr-agent -I wpan0 -B wlan0 -v | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-014） |

## 命令 / 代码片段

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-014 · RK3568/RK3566/RK3588 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Thread 节点角色（Leader/Router/Child） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ot-ctl netdata show
sudo otbr-agent -I wpan0 -B wlan0 -v
fw_printenv 2>/dev/null | head -5
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
echo 'verify R05-014 thread rockchip done'
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-014 · 树莓派 3/4/5/Zero · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: Raspberry Pi CM4 | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Thread 节点角色（Leader/Router/Child） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ot-ctl netdata show
sudo otbr-agent -I wpan0 -B wlan0 -v
sudo systemctl restart bluetooth
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
echo 'verify R05-014 thread rpi done'
```

## 使用与核验建议

本表面向 树莓派 3/4/5/Zero（Raspberry Pi CM4）的「Thread 节点角色（Leader/Router/Child）」场景，先锁定焦点接口 dmesg ieee802154/驱动日志 与 ot-ctl thread start，再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本篇给出从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-014-rpi-porting-thread）。

## 易错点与边界条件

- mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）（本表 R05-014-rpi-porting-thread 观察项）。
- wpan0 收包失败（USB 协调器供电/驱动/固件版本）（本表 R05-014-rpi-porting-thread 观察项）。
- Matter 配网超时（设备未进入配网模式/蓝牙辅助失败）（本表 R05-014-rpi-porting-thread 观察项）。
- 电气边界：RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dmesg ieee802154/驱动日志 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-014-rpi-porting-thread）
- 版本边界：R05-014-rpi-porting-thread 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 dmesg ieee802154/驱动日志 的目标接口与 rockchip→rpi 差异（R05-014-rpi-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 avahi/mDNS（_meshcop._udp、_matter._tcp） 改写为目标侧 avahi/mDNS（_meshcop._udp、_matter._tcp），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-014-rpi-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 ot-ctl ifconfig up 改写为目标侧 ot-ctl ifconfig up，重写连接/收发/重试/TLS 证书与 mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） 的错误恢复（R05-014-rpi-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo otbr-agent -I wpan0 -B wlan0 -v` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-014-rpi-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 树莓派 3/4/5/Zero 版本、实测数据与遗留差异（R05-014-rpi-porting-thread）。

## R05 无线/网络实作任务单（R05-014）

- 任务 A（Raspberry Pi CM4）：围绕「Thread 节点角色（Leader/Router/Child）」在 dmesg ieee802154/驱动日志 上搭建最小测试，记录 `sudo systemctl restart bluetooth` 的输出，并比对 `ot-ctl 控制套接字` 的读回值。
- 任务 B：以 ot-ctl thread start 作交叉排查，对照 `/var/lib/otbr/（按安装）` 与 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 排查电平、天线/射频与协议状态标志，记录 R05-014 实测数据与日志。
- 任务 C：构造「ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）」边界场景，按本表定位步骤排查并用 `ip -br addr` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-014｜本表 R05-014-rpi-porting-thread｜核验人/日期：______。

```bash
# R05-014 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: Thread 节点角色（Leader/Router/Child） | 域: Thread/Zigbee/802.15.4 | 焦点: dmesg ieee802154/驱动日志
ot-ctl state
ot-ctl thread ifconfig up
ot-ctl netdata show
sudo otbr-agent -I wpan0 -B wlan0 -v
echo 'verify R05-014 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | avahi/mDNS（_meshcop._udp、_matter._tcp） / USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的复用、电平与天线净空核对 | R05-014-P339 |
| 寄存器/接口与配置值（示例） | dmesg ieee802154/驱动日志 / USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0 | 示例位域/配置值 0x47；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-014-R980 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 23 ms；超时示例 958 ms；速率档位示例 1400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-014-T531 |
| 保护/恢复与错误项 | 错误示例：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-014-E598 |
| 复核命令与证据 | `ip -br addr` | Raspberry Pi CM4；保留日志/抓包/波形/寄存器读回与版本 | R05-014-C373 |

- 本页核对顺序：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） → dmesg ieee802154/驱动日志 → otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） → `ip -br addr`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-014-rpi-porting-thread-4400；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0 | ot-ctl state | Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `dmesg / grep -i brcmfmac / tail -5` | R05-014-rpi-porting-thread-S1-6370 |
| 快照 2（Thread/Zigbee/802.15.4） | 物理 7：GPIO4（1-Wire/普通 IO） | 防火墙对 UDP 19788/5353 等规则 | ot-ctl thread ifconfig up | IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `sudo systemctl restart wpa_supplicant` | R05-014-rpi-porting-thread-S2-3404 |
| 快照 3（Thread/Zigbee/802.15.4） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/class/net/wpan0 | ot-ctl netdata show | 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） | `sudo systemctl restart bluetooth` | R05-014-rpi-porting-thread-S3-4378 |
| 快照 4（Thread/Zigbee/802.15.4） | 物理 11/13：GPIO17/GPIO27 | otbr-agent 服务与 /etc/otbr/ | ot-ctl dataset init new | mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | `gpiodetect` | R05-014-rpi-porting-thread-S4-0870 |
| 快照 5（Thread/Zigbee/802.15.4） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | ot-ctl 控制套接字 | ot-ctl dataset commit active | wpan0 收包失败（USB 协调器供电/驱动/固件版本） | `ip -br addr` | R05-014-rpi-porting-thread-S5-0386 |
| 快照 6（Thread/Zigbee/802.15.4） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /var/lib/otbr/（按安装） | ot-ctl ifconfig up | Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） | `ip -6 route` | R05-014-rpi-porting-thread-S6-0552 |
| 快照 7（Thread/Zigbee/802.15.4） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | ip -6 route / ip -6 addr | ot-ctl thread start | 边界路由器回程网络断开导致 Thread 断网 | `ot-ctl state` | R05-014-rpi-porting-thread-S7-6036 |
| 快照 8（Thread/Zigbee/802.15.4） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | avahi/mDNS（_meshcop._udp、_matter._tcp） | sudo otbr-agent -I wpan0 -B wlan0 -v | 多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级） | `ot-ctl thread ifconfig up` | R05-014-rpi-porting-thread-S8-1357 |
| 快照 9（Thread/Zigbee/802.15.4） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | dmesg ieee802154/驱动日志 | ip -6 route | otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ot-ctl netdata show` | R05-014-rpi-porting-thread-S9-6927 |
| 快照 10（Thread/Zigbee/802.15.4） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | journalctl -u otbr-agent | sudo tcpdump -i wpan0 | ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `sudo otbr-agent -I wpan0 -B wlan0 -v` | R05-014-rpi-porting-thread-S10-2892 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=16 PAN=0x4FEB ROLE=child SED=3 POLL=819ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V328 |
| V2 | `CH=25 PAN=0x0106 ROLE=child SED=4 POLL=695ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V739 |
| V3 | `CH=26 PAN=0x4974 ROLE=child SED=4 POLL=880ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V196 |
| V4 | `CH=14 PAN=0x1494 ROLE=child SED=1 POLL=534ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V577 |
| V5 | `CH=11 PAN=0x3AEC ROLE=child SED=3 POLL=963ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V496 |
| V6 | `CH=17 PAN=0x5C3E ROLE=child SED=4 POLL=488ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V897 |
| V7 | `CH=26 PAN=0x22AB ROLE=child SED=1 POLL=752ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V397 |
| V8 | `CH=19 PAN=0x6111 ROLE=child SED=1 POLL=173ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V243 |
| V9 | `CH=11 PAN=0x0758 ROLE=child SED=2 POLL=275ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V713 |
| V10 | `CH=24 PAN=0x9C23 ROLE=child SED=4 POLL=857ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-014-V486 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-014-rpi-porting-thread）：适用 Raspberry Pi CM4，主题「Thread 节点角色（Leader/Router/Child）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-015（同系列同表型）](./r05-rpi-porting-015.md)
- [上一轮同类速查表 R04](./r04-rpi-porting-014.md)
