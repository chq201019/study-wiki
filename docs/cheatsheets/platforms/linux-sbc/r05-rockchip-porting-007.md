---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——Wi-Fi WPA2/WPA3 认证（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R05-007）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：Wi-Fi WPA2/WPA3 认证；适用 RK3588（Rock 5B / Orange Pi 5） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——Wi-Fi WPA2/WPA3 认证（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R05-007）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-rockchip-porting-wifi

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi WPA2/WPA3 认证
- 源平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：RK3568/RK3566/RK3588 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-007-rockchip-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台**：本篇比较 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 在「Wi-Fi WPA2/WPA3 认证」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-007-rockchip-porting-wifi；源 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，目标 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 BeagleBone Black SRM，目标文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）；RK3568/RK3566/RK3588：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配。（RK3568/RK3566/RK3588 的 Wi-Fi/802.11 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 与 WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：nl80211 控制接口（iw dev）；rfkill 开关与 /dev/rfkill。RK3568/RK3566/RK3588：nl80211 控制接口（iw dev）；rfkill 开关与 /dev/rfkill。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 BeagleBone Black SRM 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：dhcpcd wlan0 / dhclient；rfkill unblock wifi；命令 `echo verify`。RK3568/RK3566/RK3588：dhcpcd wlan0 / dhclient；rfkill unblock wifi；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：wpa_supplicant 设定文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持；RK3568/RK3566/RK3588：wpa_supplicant 设定文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-007-rockchip-porting-wifi 定位码；先按 写代码前先锁定 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 与 WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；RK3568/RK3566/RK3588 ） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；RK3568/RK3566/RK3588 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；RK3568/RK3566/RK3588 ） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；RK3568/RK3566/RK3588 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；RK3568/RK3566/RK3588 ） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；RK3568/RK3566/RK3588 ） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障；RK3568/RK3566/RK3588 ） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。RK3568/RK3566/RK3588：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Temporary failure in name resolution（DNS 未设置/代理）；WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）；信道干扰/吞吐低（同频 AP 多、天线净空或带宽设置）。RK3568/RK3566/RK3588：Temporary failure in name resolution（DNS 未设置/代理）；WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）；信道干扰/吞吐低（同频 AP 多、天线净空或带宽设置）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 设置是高发链路；RK3568/RK3566/RK3588：rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 设置是高发链路。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 BeagleBone Black SRM 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RK3568/RK3566/RK3588 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-007-rockchip-porting-wifi；源侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），目标侧 RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | RK3568/RK3566/RK3588 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 按「Wi-Fi WPA2/WPA3 认证」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：nl80211 控制接口（iw dev） | RK3568/RK3566/RK3588：nl80211 控制接口（iw dev） | 按「Wi-Fi WPA2/WPA3 认证」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：dhcpcd wlan0 / dhclient | RK3568/RK3566/RK3588：dhcpcd wlan0 / dhclient | 按「Wi-Fi WPA2/WPA3 认证」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Temporary failure in name resolution（DNS 未配置/代理） | RK3568/RK3566/RK3588：Temporary failure in name resolution（DNS 未配置/代理） | 按「Wi-Fi WPA2/WPA3 认证」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：wpa_cli -i wlan0 status | RK3568/RK3566/RK3588：wpa_cli -i wlan0 status | 按「Wi-Fi WPA2/WPA3 认证」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-007 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: Wi-Fi WPA2/WPA3 认证 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ping -I wlan0 -c 3 1.1.1.1
sudo tcpdump -i wlan0 -nn -c 20
sudo /opt/nvidia/jetson-io/jetson-io.py
dmesg | grep -i firmware | tail -5
nmcli device wifi list
wpa_cli -i wlan0 status
iw dev wlan0 link
echo 'verify R05-007 wifi other-sbc done'
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-007 · RK3568/RK3566/RK3588 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: RK3588（Rock 5B / Orange Pi 5） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Wi-Fi WPA2/WPA3 认证 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ping -I wlan0 -c 3 1.1.1.1
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i dwc3 | tail -5
dmesg | grep -i firmware | tail -5
nmcli device wifi list
wpa_cli -i wlan0 status
iw dev wlan0 link
echo 'verify R05-007 wifi rockchip done'
```

## 使用与核验建议

阅读本篇后可按 RK3588（Rock 5B / Orange Pi 5） 的「Wi-Fi WPA2/WPA3 认证」排查清单复核 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 与 WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误），防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本篇给出从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-rockchip-porting-wifi）。

## 易错点与边界条件

- Temporary failure in name resolution（DNS 未设定/代理）（本篇 R05-007-rockchip-porting-wifi 观察项）。
- WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）（本篇 R05-007-rockchip-porting-wifi 观察项）。
- 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设置）（本表 R05-007-rockchip-porting-wifi 观察项）。
- 电气边界：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-007-rockchip-porting-wifi）
- 版本边界：R05-007-rockchip-porting-wifi 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 的目标接口与 other-sbc→rockchip 差异（R05-007-rockchip-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 nl80211 控制接口（iw dev） 改写为目标侧 nl80211 控制接口（iw dev），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-rockchip-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 dhcpcd wlan0 / dhclient 改写为目标侧 dhcpcd wlan0 / dhclient，重写连接/收发/重试/TLS 证书与 Temporary failure in name resolution（DNS 未配置/代理） 的错误恢复（R05-007-rockchip-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `wpa_cli -i wlan0 status` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-rockchip-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RK3568/RK3566/RK3588 版本、实测数据与遗留差异（R05-007-rockchip-porting-wifi）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「Wi-Fi WPA2/WPA3 认证」在 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 上搭建最小测试，记录 `nmcli device status` 的输出，并比对 `/etc/wpa_supplicant/wpa_supplicant.conf` 的读回值。
- 任务 B：以 WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） 作交叉核对，对照 `/etc/NetworkManager/system-connections/` 与 `GPIO2_A0–GPIO2_D7（bank2）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）」边界场景，按本表定位步骤排查并用 `fw_printenv 2>/dev/null / head -5` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：Wi-Fi/802.11（交叉八类）｜R05-007｜本篇 R05-007-rockchip-porting-wifi｜核验人/日期：______。

```bash
# R05-007 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: Wi-Fi WPA2/WPA3 认证 | 域: Wi-Fi/802.11 | 焦点: 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）
gpiodetect
gpioinfo
nmcli device wifi list
wpa_cli -i wlan0 status
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO0_A0–GPIO0_D7（bank0）；GPIO2_A0–GPIO2_D7（bank2） | nl80211 控制接口（iw dev） / 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） 的复用、电平与天线净空核对 | R05-007-P498 |
| 寄存器/接口与配置值（示例） | /sys/kernel/debug/ieee80211（按内核配置） / /sys/class/net/wlan0 | 示例位域/配置值 0x38；按 BeagleBone Black SRM 读回 | R05-007-R669 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 93 ms；超时示例 345 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T682 |
| 保护/恢复与错误项 | 错误示例：rfkill: WLAN soft blocked（rfkill list 显示 blocked）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E096 |
| 复核命令与证据 | `fw_printenv 2>/dev/null / head -5` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C464 |

- 本页核对顺序：GPIO0_A0–GPIO0_D7（bank0） → /sys/kernel/debug/ieee80211（按内核配置） → rfkill: WLAN soft blocked（rfkill list 显示 blocked） → `fw_printenv 2>/dev/null / head -5`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-rockchip-porting-wifi-2768；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | GPIO0_A0–GPIO0_D7（bank0） | /sys/class/ieee80211 | iw dev | wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） | `sudo tcpdump -i wlan0 -nn -c 20` | R05-007-rockchip-porting-wifi-S1-9132 |
| 快照 2（Wi-Fi/802.11） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /etc/wpa_supplicant/wpa_supplicant.conf | iw reg set | No DHCPOFFERS received（热点无 DHCP/信道或关联失败） | `dmesg / grep -i firmware / tail -5` | R05-007-rockchip-porting-wifi-S2-8746 |
| 快照 3（Wi-Fi/802.11） | GPIO2_A0–GPIO2_D7（bank2） | /etc/NetworkManager/system-connections/ | nmcli device wifi list | iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | `nmcli device status` | R05-007-rockchip-porting-wifi-S3-6299 |
| 快照 4（Wi-Fi/802.11） | GPIO3_A0–GPIO3_D7（bank3） | nl80211 控制接口（iw dev） | nmcli connection up | Temporary failure in name resolution（DNS 未配置/代理） | `sudo systemctl restart NetworkManager` | R05-007-rockchip-porting-wifi-S4-2543 |
| 快照 5（Wi-Fi/802.11） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | rfkill 开关与 /dev/rfkill | ip link set wlan0 up | WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | `fw_printenv 2>/dev/null / head -5` | R05-007-rockchip-porting-wifi-S5-4106 |
| 快照 6（Wi-Fi/802.11） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | dmesg 驱动/固件日志 | dhcpcd wlan0 / dhclient | 信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置） | `dmesg / grep -i dwc3 / tail -5` | R05-007-rockchip-porting-wifi-S6-0712 |
| 快照 7（Wi-Fi/802.11） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | /sys/kernel/debug/ieee80211（按内核配置） | rfkill unblock wifi | wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `gpiodetect` | R05-007-rockchip-porting-wifi-S7-2084 |
| 快照 8（Wi-Fi/802.11） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /proc/net/wireless | sudo tcpdump -i wlan0 | wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `gpioinfo` | R05-007-rockchip-porting-wifi-S8-8188 |
| 快照 9（Wi-Fi/802.11） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | /sys/class/net/wlan0 | wpa_supplicant | rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `nmcli device wifi list` | R05-007-rockchip-porting-wifi-S9-7158 |
| 快照 10（Wi-Fi/802.11） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/class/ieee80211 | wpa_cli | wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `wpa_cli -i wlan0 status` | R05-007-rockchip-porting-wifi-S10-4097 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3566 CH=3 RSSI=-76dBm 0xA7C8` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V018 |
| V2 | `SSID=r05-7711 CH=9 RSSI=-74dBm 0x044E` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V436 |
| V3 | `SSID=r05-9326 CH=7 RSSI=-69dBm 0xDEB9` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V727 |
| V4 | `SSID=r05-5349 CH=2 RSSI=-72dBm 0x230F` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V142 |
| V5 | `SSID=r05-3404 CH=5 RSSI=-79dBm 0x9DA3` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V302 |
| V6 | `SSID=r05-3332 CH=1 RSSI=-42dBm 0x5ED2` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V780 |
| V7 | `SSID=r05-2064 CH=8 RSSI=-78dBm 0xBA0F` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V125 |
| V8 | `SSID=r05-7397 CH=11 RSSI=-79dBm 0x4E1E` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V073 |
| V9 | `SSID=r05-5783 CH=1 RSSI=-60dBm 0xCD7B` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V483 |
| V10 | `SSID=r05-1144 CH=4 RSSI=-63dBm 0x0F65` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V032 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-007-rockchip-porting-wifi）：适用 RK3588（Rock 5B / Orange Pi 5），主题「Wi-Fi WPA2/WPA3 认证」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-rockchip-porting-008.md)
- [上一轮同类速查表 R04](./r04-rockchip-porting-007.md)
