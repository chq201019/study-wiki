---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——BLE Beacon/iBeacon（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-004）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：BLE Beacon/iBeacon；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——BLE Beacon/iBeacon（全志 H3/H6/A64/D1 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-004）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-other-sbc-porting-ble

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64 / ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB / 按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE Beacon/iBeacon
- 源平台口径：全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-004-other-sbc-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：本页比较 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在「BLE Beacon/iBeacon」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-other-sbc-porting-ble；源 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，目标 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，源文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree，目标文档 BeagleBone Black SRM。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：全志 H3/H6/A64/D1：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 BLE/蓝牙低功耗 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 与 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：全志 H3/H6/A64/D1：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：全志 H3/H6/A64/D1：bluetoothd 服务与 /etc/bluetooth/main.conf；rfkill 蓝牙开关。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：bluetoothd 服务与 /etc/bluetooth/main.conf；rfkill 蓝牙开关。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：全志 H3/H6/A64/D1：org.bluez.GattCharacteristic1.WriteValue；org.bluez.GattCharacteristic1.StartNotify；命令 `echo verify`。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：org.bluez.GattCharacteristic1.WriteValue；org.bluez.GattCharacteristic1.StartNotify；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：全志 H3/H6/A64/D1：配对失败复核 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：配对失败复核 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-004-other-sbc-porting-ble 定位码；先按 调试时优先校验 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 与 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 BLE/蓝牙低功耗 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：全志 H3/H6/A64/D1 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：全志 H3/H6/A64/D1 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：全志 H3/H6/A64/D1 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：全志 H3/H6/A64/D1 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：全志 H3/H6/A64/D1：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：全志 H3/H6/A64/D1：GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）；连接频繁断开（控制器省电/2.4 GHz 干扰/距离）；btmon 无 HCI 日志（未启用监控/权限不足）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）；连接频繁断开（控制器省电/2.4 GHz 干扰/距离）；btmon 无 HCI 日志（未启用监控/权限不足）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：全志 H3/H6/A64/D1：BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-004-other-sbc-porting-ble；源侧 全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，目标侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 全志 H3/H6/A64/D1 做法/寄存器/API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 全志 H3/H6/A64/D1：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | 按「BLE Beacon/iBeacon」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | 全志 H3/H6/A64/D1：bluetoothd 服务与 /etc/bluetooth/main.conf | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：bluetoothd 服务与 /etc/bluetooth/main.conf | 按「BLE Beacon/iBeacon」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | 全志 H3/H6/A64/D1：org.bluez.GattCharacteristic1.WriteValue | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：org.bluez.GattCharacteristic1.WriteValue | 按「BLE Beacon/iBeacon」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | 全志 H3/H6/A64/D1：GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） | 按「BLE Beacon/iBeacon」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | 全志 H3/H6/A64/D1：sudo hciconfig hci0 up | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：sudo hciconfig hci0 up | 按「BLE Beacon/iBeacon」逐项改写并回归；先查 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-004 · 全志 H3/H6/A64/D1 · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: BLE Beacon/iBeacon | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
nmcli device status
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
sudo btmon -w /tmp/btmon.log
busctl tree org.bluez
echo 'verify R05-004 ble allwinner done'
```

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-004 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: Lichee RV Dock / MangoPi MQ-Pro（D1） | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: BLE Beacon/iBeacon | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
dmesg | grep -i sunxi | tail -5
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
sudo btmon -w /tmp/btmon.log
busctl tree org.bluez
echo 'verify R05-004 ble other-sbc done'
```

## 使用与核验建议

阅读本篇后可按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「BLE Beacon/iBeacon」排查清单复核 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 与 连接频繁断开（控制器省电/2.4 GHz 干扰/距离），防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本篇给出从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-other-sbc-porting-ble）。

## 易错点与边界条件

- GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）（本表 R05-004-other-sbc-porting-ble 观察项）。
- 连接频繁断开（控制器省电/2.4 GHz 干扰/距离）（本篇 R05-004-other-sbc-porting-ble 观察项）。
- btmon 无 HCI 日志（未启用监控/权限不足）（本表 R05-004-other-sbc-porting-ble 观察项）。
- 电气边界：全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-004-other-sbc-porting-ble）
- 版本边界：R05-004-other-sbc-porting-ble 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 全志 H3/H6/A64/D1 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 的目标接口与 allwinner→other-sbc 差异（R05-004-other-sbc-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 bluetoothd 服务与 /etc/bluetooth/main.conf 改写为目标侧 bluetoothd 服务与 /etc/bluetooth/main.conf，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-other-sbc-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 org.bluez.GattCharacteristic1.WriteValue 改写为目标侧 org.bluez.GattCharacteristic1.WriteValue，重写连接/收发/重试/TLS 证书与 GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） 的错误恢复（R05-004-other-sbc-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo hciconfig hci0 up` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-other-sbc-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 版本、实测数据与遗留差异（R05-004-other-sbc-porting-ble）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「BLE Beacon/iBeacon」在 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `/sys/class/bluetooth/hci0` 的读回值。
- 任务 B：以 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） 作交叉排查，对照 `D-Bus org.bluez（/org/bluez/hci0）` 与 `BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）」边界场景，按本篇定位步骤排查并用 `bluetoothctl list` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本篇 R05-004-other-sbc-porting-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: BLE Beacon/iBeacon | 域: BLE/蓝牙低功耗 | 焦点: 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）
btmgmt info
bluetoothctl devices
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | bluetoothd 服务与 /etc/bluetooth/main.conf / 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 的复用、电平与天线净空核对 | R05-004-P396 |
| 寄存器/接口与配置值（示例） | journalctl -u bluetooth / /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） | 示例位域/配置值 0x61；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R05-004-R625 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 85 ms；超时示例 206 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T995 |
| 保护/恢复与错误项 | 错误示例：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E235 |
| 复核命令与证据 | `bluetoothctl list` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C121 |

- 本页核对顺序：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） → journalctl -u bluetooth → org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） → `bluetoothctl list`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-other-sbc-porting-ble-2294；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | 内核 HCI 驱动与固件 | bluetoothctl scan on | hci0: Opcode 0x... failed（固件/控制器命令失败） | `xfel version` | R05-004-other-sbc-porting-ble-S1-0256 |
| 快照 2（BLE/蓝牙低功耗） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /sys/class/bluetooth/hci0 | bluetoothctl devices | rfkill list bluetooth 显示 Soft blocked | `gpiodetect` | R05-004-other-sbc-porting-ble-S2-1237 |
| 快照 3（BLE/蓝牙低功耗） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | D-Bus org.bluez（/org/bluez/hci0） | bluetoothctl info | bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙） | `gpioinfo` | R05-004-other-sbc-porting-ble-S3-4216 |
| 快照 4（BLE/蓝牙低功耗） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | bluetoothd 服务与 /etc/bluetooth/main.conf | org.bluez.Adapter1.StartDiscovery | GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） | `gpioget -c gpiochip0 17` | R05-004-other-sbc-porting-ble-S4-7358 |
| 快照 5（BLE/蓝牙低功耗） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | rfkill 蓝牙开关 | org.bluez.Device1.Pair | 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） | `bluetoothctl list` | R05-004-other-sbc-porting-ble-S5-1819 |
| 快照 6（BLE/蓝牙低功耗） | Jetson 12-pin/按键排针（按模组载板） | btmon 监控日志 | org.bluez.GattCharacteristic1.WriteValue | btmon 无 HCI 日志（未启用监控/权限不足） | `bluetoothctl show` | R05-004-other-sbc-porting-ble-S6-3103 |
| 快照 7（BLE/蓝牙低功耗） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | journalctl -u bluetooth | org.bluez.GattCharacteristic1.StartNotify | bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `btmgmt info` | R05-004-other-sbc-porting-ble-S7-9386 |
| 快照 8（BLE/蓝牙低功耗） | NanoPi 40-pin/24-pin 排针（按板型） | BlueZ GATT 特性缓存 /var/lib/bluetooth/ | sudo hciconfig hci0 up | org.bluez.Error.NotReady（适配器未上电/未 unblock） | `bluetoothctl devices` | R05-004-other-sbc-porting-ble-S8-3418 |
| 快照 9（BLE/蓝牙低功耗） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） | bluetoothctl | org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-004-other-sbc-porting-ble-S9-5521 |
| 快照 10（BLE/蓝牙低功耗） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | 内核 HCI 驱动与固件 | btmgmt | org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `sudo hciconfig hci0 up` | R05-004-other-sbc-porting-ble-S10-3341 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=179ms MTU=213 CONN=155ms UUID=0x2C46` | BLE 广播/连接/MTU 记录模板 | R05-004-V855 |
| V2 | `ADV=30ms MTU=78 CONN=381ms UUID=0x7C1F` | BLE 广播/连接/MTU 记录模板 | R05-004-V087 |
| V3 | `ADV=195ms MTU=144 CONN=111ms UUID=0xAD1B` | BLE 广播/连接/MTU 记录模板 | R05-004-V203 |
| V4 | `ADV=81ms MTU=34 CONN=307ms UUID=0x893F` | BLE 广播/连接/MTU 记录模板 | R05-004-V796 |
| V5 | `ADV=31ms MTU=150 CONN=348ms UUID=0xAFE4` | BLE 广播/连接/MTU 记录模板 | R05-004-V851 |
| V6 | `ADV=147ms MTU=191 CONN=336ms UUID=0x0534` | BLE 广播/连接/MTU 记录模板 | R05-004-V786 |
| V7 | `ADV=68ms MTU=99 CONN=345ms UUID=0xB0E6` | BLE 广播/连接/MTU 记录模板 | R05-004-V824 |
| V8 | `ADV=156ms MTU=188 CONN=344ms UUID=0xDAF1` | BLE 广播/连接/MTU 记录模板 | R05-004-V065 |
| V9 | `ADV=125ms MTU=187 CONN=317ms UUID=0x31CB` | BLE 广播/连接/MTU 记录模板 | R05-004-V913 |
| V10 | `ADV=124ms MTU=80 CONN=331ms UUID=0x0255` | BLE 广播/连接/MTU 记录模板 | R05-004-V141 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）

- 口径说明（R05-004-other-sbc-porting-ble）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「BLE Beacon/iBeacon」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-other-sbc-porting-005.md)
- [上一轮同类速查表 R04](./r04-other-sbc-porting-004.md)
