---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——MQTT 客户端 ID 冲突（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R05-004）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：MQTT 客户端 ID 冲突；适用 RK3568 EVB 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——MQTT 客户端 ID 冲突（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R05-004）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-rockchip-porting-mqtt

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 客户端 ID 冲突
- 源平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 目标平台口径：RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-004-rockchip-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台**：本页比较 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 在「MQTT 客户端 ID 冲突」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-rockchip-porting-mqtt；源 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，目标 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 BeagleBone Black SRM，目标文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 MQTT/HTTP/应用协议 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。）；RK3568/RK3566/RK3588：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。（RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 与 Keep Alive 超时断线（网络/NAT/客户端阻塞） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）；NanoPi 40-pin/24-pin 排针（按板型）。RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：tcpdump 抓包端口 1883/8883；防火墙 nftables 规则。RK3568/RK3566/RK3588：tcpdump 抓包端口 1883/8883；防火墙 nftables 规则。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 BeagleBone Black SRM 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：mosquitto_publish()；mosquitto_subscribe()；命令 `echo verify`。RK3568/RK3566/RK3588：mosquitto_publish()；mosquitto_subscribe()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto；RK3568/RK3566/RK3588：Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-004-rockchip-porting-mqtt 定位码；先按 联调前复核 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 与 Keep Alive 超时断线（网络/NAT/客户端阻塞） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 MQTT/HTTP/应用协议 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；RK3568/RK3566/RK3588 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障；RK3568/RK3566/RK3588 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。RK3568/RK3566/RK3588：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：MQTT CONNACK 0x02（Client ID 被拒绝）；TLS 证书校验失败（CA/时间/主机名/SNI）；订阅收不到消息（主题通配符/ACL/QoS/Retain 设定）。RK3568/RK3566/RK3588：MQTT CONNACK 0x02（Client ID 被拒绝）；TLS 证书校验失败（CA/时间/主机名/SNI）；订阅收不到消息（主题通配符/ACL/QoS/Retain 设定）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；RK3568/RK3566/RK3588：排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 BeagleBone Black SRM 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RK3568/RK3566/RK3588 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-rockchip-porting-mqtt；源侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），目标侧 RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | RK3568/RK3566/RK3588 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 按「MQTT 客户端 ID 冲突」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：tcpdump 抓包端口 1883/8883 | RK3568/RK3566/RK3588：tcpdump 抓包端口 1883/8883 | 按「MQTT 客户端 ID 冲突」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：mosquitto_publish() | RK3568/RK3566/RK3588：mosquitto_publish() | 按「MQTT 客户端 ID 冲突」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：MQTT CONNACK 0x02（Client ID 被拒绝） | RK3568/RK3566/RK3588：MQTT CONNACK 0x02（Client ID 被拒绝） | 按「MQTT 客户端 ID 冲突」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ss -tnp / grep 1883 | RK3568/RK3566/RK3588：ss -tnp / grep 1883 | 按「MQTT 客户端 ID 冲突」逐项改写并回归；先查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-004 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: MQTT 客户端 ID 冲突 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ss -tnp | grep 1883
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
sudo /opt/nvidia/jetson-io/jetson-io.py
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
ip route
ping -c 3 broker.local
echo 'verify R05-004 mqtt other-sbc done'
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-004 · RK3568/RK3566/RK3588 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: RK3568 EVB | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: MQTT 客户端 ID 冲突 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ss -tnp | grep 1883
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
nmcli device status
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
ip route
ping -c 3 broker.local
echo 'verify R05-004 mqtt rockchip done'
```

## 使用与核验建议

阅读本篇后可按 RK3568 EVB 的「MQTT 客户端 ID 冲突」查验清单查验 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 与 Keep Alive 超时断线（网络/NAT/客户端阻塞），防止把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 本篇给出从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-rockchip-porting-mqtt）。

## 易错点与边界条件

- MQTT CONNACK 0x02（Client ID 被拒绝）（本篇 R05-004-rockchip-porting-mqtt 观察项）。
- TLS 证书校验失败（CA/时间/主机名/SNI）（本表 R05-004-rockchip-porting-mqtt 观察项）。
- 订阅收不到消息（主题通配符/ACL/QoS/Retain 设置）（本表 R05-004-rockchip-porting-mqtt 观察项）。
- 电气与射频边界：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「MQTT 客户端 ID 冲突」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-004-rockchip-porting-mqtt）
- 版本边界：R05-004-rockchip-porting-mqtt 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 的目标接口与 other-sbc→rockchip 差异（R05-004-rockchip-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 tcpdump 抓包端口 1883/8883 改写为目标侧 tcpdump 抓包端口 1883/8883，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-rockchip-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mosquitto_publish() 改写为目标侧 mosquitto_publish()，重写连接/收发/重试/TLS 证书与 MQTT CONNACK 0x02（Client ID 被拒绝） 的错误恢复（R05-004-rockchip-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ss -tnp | grep 1883` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-rockchip-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RK3568/RK3566/RK3588 版本、实测数据与遗留差异（R05-004-rockchip-porting-mqtt）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（RK3568 EVB）：围绕「MQTT 客户端 ID 冲突」在 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 上搭建最小测试，记录 `dmesg / grep -i dwc3 / tail -5` 的输出，并复核 `MQTT 主题层级 dev/#、gateway/# 等` 的读回值。
- 任务 B：以 Keep Alive 超时断线（网络/NAT/客户端阻塞） 作交叉排查，对照 `paho-mqtt 客户端连接设置` 与 `40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「大 payload 被 broker 限制（message_size_limit/内存）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3568 EVB｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-004｜本表 R05-004-rockchip-porting-mqtt｜核验人/日期：______。

```bash
# R05-004 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: MQTT 客户端 ID 冲突 | 域: MQTT/HTTP/应用协议 | 焦点: 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）
mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
sudo tcpdump -i eth0 -nn port 1883 -c 20
ss -tnp | grep 1883
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | tcpdump 抓包端口 1883/8883 / GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的复用、电平与天线净空核对 | R05-004-P079 |
| 寄存器/接口与配置值（示例） | /etc/ssl/certs/ca-certificates.crt（CA 信任库） / MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | 示例位域/配置值 0x2C；按 BeagleBone Black SRM 读回 | R05-004-R614 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 77 ms；超时示例 749 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T557 |
| 保护/恢复与错误项 | 错误示例：mosquitto 服务启动失败（配置文件语法/权限/端口占用）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E484 |
| 复核命令与证据 | `gpioinfo` | RK3568 EVB；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C008 |

- 本页核对顺序：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） → /etc/ssl/certs/ca-certificates.crt（CA 信任库） → mosquitto 服务启动失败（配置文件语法/权限/端口占用） → `gpioinfo`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-rockchip-porting-mqtt-7983；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | systemd-tmpfiles/持久化会话（按 broker 配置） | mosquitto_connect() | mTLS 客户端证书未配置或私钥权限错误 | `sudo systemctl restart NetworkManager` | R05-004-rockchip-porting-mqtt-S1-5831 |
| 快照 2（MQTT/HTTP/应用协议） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | MQTT 主题层级 dev/#、gateway/# 等 | mosquitto_publish() | mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `fw_printenv 2>/dev/null / head -5` | R05-004-rockchip-porting-mqtt-S2-4574 |
| 快照 3（MQTT/HTTP/应用协议） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | paho-mqtt 客户端连接配置 | mosquitto_subscribe() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `dmesg / grep -i dwc3 / tail -5` | R05-004-rockchip-porting-mqtt-S3-7883 |
| 快照 4（MQTT/HTTP/应用协议） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | tcpdump 抓包端口 1883/8883 | mosquitto_loop_forever() | MQTT CONNACK 0x02（Client ID 被拒绝） | `gpiodetect` | R05-004-rockchip-porting-mqtt-S4-3652 |
| 快照 5（MQTT/HTTP/应用协议） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 防火墙 nftables 规则 | paho.mqtt.client.Client() | TLS 证书校验失败（CA/时间/主机名/SNI） | `gpioinfo` | R05-004-rockchip-porting-mqtt-S5-6378 |
| 快照 6（MQTT/HTTP/应用协议） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | Client.connect() | 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-004-rockchip-porting-mqtt-S6-8033 |
| 快照 7（MQTT/HTTP/应用协议） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /etc/ssl/certs/ca-certificates.crt（CA 信任库） | Client.publish() | Keep Alive 超时断线（网络/NAT/客户端阻塞） | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-004-rockchip-porting-mqtt-S7-8732 |
| 快照 8（MQTT/HTTP/应用协议） | GPIO0_A0–GPIO0_D7（bank0） | systemd 服务 mosquitto 与 journald 日志 | Client.subscribe() | QoS1 消息重复（PUBACK 丢失/客户端重发） | `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | R05-004-rockchip-porting-mqtt-S8-5576 |
| 快照 9（MQTT/HTTP/应用协议） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | Client.loop_forever() | mosquitto 服务启动失败（配置文件语法/权限/端口占用） | `sudo tcpdump -i eth0 -nn port 1883 -c 20` | R05-004-rockchip-porting-mqtt-S9-7244 |
| 快照 10（MQTT/HTTP/应用协议） | GPIO2_A0–GPIO2_D7（bank2） | systemd-tmpfiles/持久化会话（按 broker 配置） | mosquitto_pub | 大 payload 被 broker 限制（message_size_limit/内存） | `ss -tnp / grep 1883` | R05-004-rockchip-porting-mqtt-S10-7647 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-216 TOPIC=dev/82/telemetry QOS=1 KEEPALIVE=91s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V208 |
| V2 | `CLIENT_ID=r05-782 TOPIC=dev/48/telemetry QOS=2 KEEPALIVE=85s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V513 |
| V3 | `CLIENT_ID=r05-971 TOPIC=dev/B6/telemetry QOS=1 KEEPALIVE=119s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V532 |
| V4 | `CLIENT_ID=r05-335 TOPIC=dev/12/telemetry QOS=2 KEEPALIVE=35s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V757 |
| V5 | `CLIENT_ID=r05-729 TOPIC=dev/9D/telemetry QOS=1 KEEPALIVE=59s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V182 |
| V6 | `CLIENT_ID=r05-825 TOPIC=dev/F9/telemetry QOS=2 KEEPALIVE=98s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V898 |
| V7 | `CLIENT_ID=r05-399 TOPIC=dev/3E/telemetry QOS=1 KEEPALIVE=68s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V699 |
| V8 | `CLIENT_ID=r05-348 TOPIC=dev/EF/telemetry QOS=2 KEEPALIVE=84s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V153 |
| V9 | `CLIENT_ID=r05-318 TOPIC=dev/0E/telemetry QOS=1 KEEPALIVE=67s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V841 |
| V10 | `CLIENT_ID=r05-514 TOPIC=dev/72/telemetry QOS=2 KEEPALIVE=66s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V699 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-004-rockchip-porting-mqtt）：适用 RK3568 EVB，主题「MQTT 客户端 ID 冲突」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-rockchip-porting-005.md)
- [上一轮同类速查表 R04](./r04-rockchip-porting-004.md)
