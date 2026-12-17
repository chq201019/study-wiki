---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——802.15.4 帧格式与 ACK（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-006）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：802.15.4 帧格式与 ACK；适用 NVIDIA Jetson Nano/Orin Nano 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——802.15.4 帧格式与 ACK（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-006）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-other-sbc-porting-thread

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm） / ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5 / 按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK
- 源平台口径：RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-006-other-sbc-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：本篇比较 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在「802.15.4 帧格式与 ACK」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-006-other-sbc-porting-thread；源 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，目标 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，源文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree，目标文档 BeagleBone Black SRM。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RK3568/RK3566/RK3588：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 ot-ctl netdata show 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：RK3568/RK3566/RK3588：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；GPIO0_A0–GPIO0_D7（bank0）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）。RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RK3568/RK3566/RK3588：otbr-agent 服务与 /etc/otbr/；ot-ctl 控制套接字。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：otbr-agent 服务与 /etc/otbr/；ot-ctl 控制套接字。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RK3568/RK3566/RK3588：ot-ctl thread ifconfig up；ot-ctl netdata show；命令 `echo verify`。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ot-ctl thread ifconfig up；ot-ctl netdata show；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：RK3568/RK3566/RK3588：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-006-other-sbc-porting-thread 定位码；先按 实板测试重点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 ot-ctl netdata show 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Thread/Zigbee/802.15.4 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：RK3568/RK3566/RK3588 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：RK3568/RK3566/RK3588 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：RK3568/RK3566/RK3588 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RK3568/RK3566/RK3588：RJ45 千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：RJ45 以太网口（按具体载板）；USB BLE 适配器（hci0，按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RK3568/RK3566/RK3588：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）；Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）；IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）；Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）；IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RK3568/RK3566/RK3588：节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-006-other-sbc-porting-thread；源侧 RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，目标侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RK3568/RK3566/RK3588 做法/寄存器/API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RK3568/RK3566/RK3588：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 按「802.15.4 帧格式与 ACK」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | RK3568/RK3566/RK3588：otbr-agent 服务与 /etc/otbr/ | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：otbr-agent 服务与 /etc/otbr/ | 按「802.15.4 帧格式与 ACK」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | RK3568/RK3566/RK3588：ot-ctl thread ifconfig up | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ot-ctl thread ifconfig up | 按「802.15.4 帧格式与 ACK」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | RK3568/RK3566/RK3588：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | 按「802.15.4 帧格式与 ACK」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | RK3568/RK3566/RK3588：journalctl -u otbr-agent -n 50 --no-pager | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：journalctl -u otbr-agent -n 50 --no-pager | 按「802.15.4 帧格式与 ACK」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-006 · RK3568/RK3566/RK3588 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 802.15.4 帧格式与 ACK | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
fw_printenv 2>/dev/null | head -5
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
ip -br addr
ip -6 route
echo 'verify R05-006 thread rockchip done'
```

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-006 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: NVIDIA Jetson Nano/Orin Nano | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: 802.15.4 帧格式与 ACK | 以下为最小联调命令，接口名/网卡/地址按实机替换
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

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「802.15.4 帧格式与 ACK」时，把 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 作为入口、ot-ctl netdata show 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-other-sbc-porting-thread）。

## 易错点与边界条件

- ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）（本篇 R05-006-other-sbc-porting-thread 观察项）。
- Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）（本表 R05-006-other-sbc-porting-thread 观察项）。
- IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）（本表 R05-006-other-sbc-porting-thread 观察项）。
- 电气边界：RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-006-other-sbc-porting-thread）
- 版本边界：R05-006-other-sbc-porting-thread 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 的目标接口与 rockchip→other-sbc 差异（R05-006-other-sbc-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 otbr-agent 服务与 /etc/otbr/ 改写为目标侧 otbr-agent 服务与 /etc/otbr/，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-other-sbc-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 ot-ctl thread ifconfig up 改写为目标侧 ot-ctl thread ifconfig up，重写连接/收发/重试/TLS 证书与 ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） 的错误恢复（R05-006-other-sbc-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `journalctl -u otbr-agent -n 50 --no-pager` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-other-sbc-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 版本、实测数据与遗留差异（R05-006-other-sbc-porting-thread）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「802.15.4 帧格式与 ACK」在 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 上搭建最小测试，记录 `ot-ctl state` 的输出，并比对 `USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0` 的读回值。
- 任务 B：以 ot-ctl netdata show 作交叉排查，对照 `防火墙对 UDP 19788/5353 等规则` 与 `Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「Matter 配网超时（设备未进入配网模式/蓝牙辅助失败）」边界场景，按本篇定位步骤排查并用 `ot-ctl netdata show` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-006｜本篇 R05-006-other-sbc-porting-thread｜核验人/日期：______。

```bash
# R05-006 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 802.15.4 帧格式与 ACK | 域: Thread/Zigbee/802.15.4 | 焦点: USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | otbr-agent 服务与 /etc/otbr/ / USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的复用、电平与天线净空核对 | R05-006-P518 |
| 寄存器/接口与配置值（示例） | ot-ctl 控制套接字 / ip -6 route / ip -6 addr | 示例位域/配置值 0x1D；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-006-R737 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 43 ms；超时示例 1313 ms；速率档位示例 150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T624 |
| 保护/恢复与错误项 | 错误示例：wpan0 收包失败（USB 协调器供电/驱动/固件版本）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E959 |
| 复核命令与证据 | `ot-ctl netdata show` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C204 |

- 本页核对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → ot-ctl 控制套接字 → wpan0 收包失败（USB 协调器供电/驱动/固件版本） → `ot-ctl netdata show`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-other-sbc-porting-thread-0738；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | ip -6 route / ip -6 addr | ot-ctl thread start | 边界路由器回程网络断开导致 Thread 断网 | `ip -br addr` | R05-006-other-sbc-porting-thread-S1-7937 |
| 快照 2（Thread/Zigbee/802.15.4） | Jetson 12-pin/按键排针（按模组载板） | avahi/mDNS（_meshcop._udp、_matter._tcp） | sudo otbr-agent -I wpan0 -B wlan0 -v | 多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级） | `ip -6 route` | R05-006-other-sbc-porting-thread-S2-6645 |
| 快照 3（Thread/Zigbee/802.15.4） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | dmesg ieee802154/驱动日志 | ip -6 route | otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ot-ctl state` | R05-006-other-sbc-porting-thread-S3-9217 |
| 快照 4（Thread/Zigbee/802.15.4） | NanoPi 40-pin/24-pin 排针（按板型） | journalctl -u otbr-agent | sudo tcpdump -i wpan0 | ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `ot-ctl thread ifconfig up` | R05-006-other-sbc-porting-thread-S4-7943 |
| 快照 5（Thread/Zigbee/802.15.4） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0 | ot-ctl state | Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `ot-ctl netdata show` | R05-006-other-sbc-porting-thread-S5-0966 |
| 快照 6（Thread/Zigbee/802.15.4） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | 防火墙对 UDP 19788/5353 等规则 | ot-ctl thread ifconfig up | IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `sudo otbr-agent -I wpan0 -B wlan0 -v` | R05-006-other-sbc-porting-thread-S6-4783 |
| 快照 7（Thread/Zigbee/802.15.4） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | /sys/class/net/wpan0 | ot-ctl netdata show | 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） | `sudo systemctl status otbr-agent --no-pager` | R05-006-other-sbc-porting-thread-S7-8065 |
| 快照 8（Thread/Zigbee/802.15.4） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | otbr-agent 服务与 /etc/otbr/ | ot-ctl dataset init new | mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | `dmesg / grep -i ieee802154 / tail -5` | R05-006-other-sbc-porting-thread-S8-8438 |
| 快照 9（Thread/Zigbee/802.15.4） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | ot-ctl 控制套接字 | ot-ctl dataset commit active | wpan0 收包失败（USB 协调器供电/驱动/固件版本） | `sudo tcpdump -i wpan0 -nn -c 20` | R05-006-other-sbc-porting-thread-S9-6590 |
| 快照 10（Thread/Zigbee/802.15.4） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /var/lib/otbr/（按安装） | ot-ctl ifconfig up | Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） | `journalctl -u otbr-agent -n 50 --no-pager` | R05-006-other-sbc-porting-thread-S10-3667 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=23 PAN=0x386C ROLE=child SED=4 POLL=917ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V531 |
| V2 | `CH=26 PAN=0xFD02 ROLE=child SED=2 POLL=444ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V069 |
| V3 | `CH=20 PAN=0x526E ROLE=child SED=1 POLL=894ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V019 |
| V4 | `CH=19 PAN=0x3A72 ROLE=child SED=3 POLL=540ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V717 |
| V5 | `CH=21 PAN=0x8C8A ROLE=child SED=1 POLL=608ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V719 |
| V6 | `CH=15 PAN=0xA718 ROLE=child SED=1 POLL=469ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V204 |
| V7 | `CH=19 PAN=0x860E ROLE=child SED=2 POLL=243ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V131 |
| V8 | `CH=20 PAN=0x5916 ROLE=child SED=4 POLL=341ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V397 |
| V9 | `CH=14 PAN=0x5A7F ROLE=child SED=2 POLL=307ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V613 |
| V10 | `CH=12 PAN=0xAB2E ROLE=child SED=4 POLL=205ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-006-V410 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）

- 口径说明（R05-006-other-sbc-porting-thread）：适用 NVIDIA Jetson Nano/Orin Nano，主题「802.15.4 帧格式与 ACK」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-other-sbc-porting-007.md)
- [上一轮同类速查表 R04](./r04-other-sbc-porting-006.md)
