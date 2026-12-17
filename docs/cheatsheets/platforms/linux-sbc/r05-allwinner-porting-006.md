---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——Wi-Fi 天线匹配与净空（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R05-006）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：Wi-Fi 天线匹配与净空；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——Wi-Fi 天线匹配与净空（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R05-006）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-allwinner-porting-wifi

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 天线匹配与净空
- 源平台口径：RK3568/RK3566/RK3588 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：全志 H3/H6/A64/D1 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本页编号：R05-006-allwinner-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台**：本页比较 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 在「Wi-Fi 天线匹配与净空」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-006-allwinner-porting-wifi；源 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，目标 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree，目标文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RK3568/RK3566/RK3588：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配。（RK3568/RK3566/RK3588 的 Wi-Fi/802.11 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）；全志 H3/H6/A64/D1：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配。（全志 H3/H6/A64/D1 的 Wi-Fi/802.11 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 与 Temporary failure in name resolution（DNS 未设定/代理） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）。全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚；3.3V/5V/GND 排针引脚。RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RK3568/RK3566/RK3588：/etc/wpa_supplicant/wpa_supplicant.conf；/etc/NetworkManager/system-connections/。全志 H3/H6/A64/D1：/etc/wpa_supplicant/wpa_supplicant.conf；/etc/NetworkManager/system-connections/。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RK3568/RK3566/RK3588：ip link set wlan0 up；dhcpcd wlan0 / dhclient；命令 `echo verify`。全志 H3/H6/A64/D1：ip link set wlan0 up；dhcpcd wlan0 / dhclient；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：RK3568/RK3566/RK3588：板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并并看信号/重传；全志 H3/H6/A64/D1：板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并并看信号/重传。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-006-allwinner-porting-wifi 定位码；先按 调试时优先校验 GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） 与 Temporary failure in name resolution（DNS 未设定/代理） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；全志 H3/H6/A64/D1 ） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；全志 H3/H6/A64/D1 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：RK3568/RK3566/RK3588 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；全志 H3/H6/A64/D1 ） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；全志 H3/H6/A64/D1 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：RK3568/RK3566/RK3588 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；全志 H3/H6/A64/D1 ） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：RK3568/RK3566/RK3588 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；全志 H3/H6/A64/D1 ） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：RK3568/RK3566/RK3588 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障；全志 H3/H6/A64/D1 ） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RK3568/RK3566/RK3588：RJ45 千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。全志 H3/H6/A64/D1：RJ45 百兆/千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RK3568/RK3566/RK3588：iw reg get 显示 00（未设置法规域，5 GHz 信道受限）；Temporary failure in name resolution（DNS 未设置/代理）；WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）。全志 H3/H6/A64/D1：iw reg get 显示 00（未设置法规域，5 GHz 信道受限）；Temporary failure in name resolution（DNS 未设置/代理）；WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RK3568/RK3566/RK3588：USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码；全志 H3/H6/A64/D1：USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 全志 H3/H6/A64/D1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-006-allwinner-porting-wifi；源侧 RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，目标侧 全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RK3568/RK3566/RK3588 做法/寄存器/API | 全志 H3/H6/A64/D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | RK3568/RK3566/RK3588：/etc/wpa_supplicant/wpa_supplicant.conf | 全志 H3/H6/A64/D1：/etc/wpa_supplicant/wpa_supplicant.conf | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | RK3568/RK3566/RK3588：ip link set wlan0 up | 全志 H3/H6/A64/D1：ip link set wlan0 up | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | RK3568/RK3566/RK3588：iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | 全志 H3/H6/A64/D1：iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | RK3568/RK3566/RK3588：nmcli device wifi list | 全志 H3/H6/A64/D1：nmcli device wifi list | 按「Wi-Fi 天线匹配与净空」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-006 · RK3568/RK3566/RK3588 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Wi-Fi 天线匹配与净空 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip -br addr show wlan0
ping -I wlan0 -c 3 1.1.1.1
fw_printenv 2>/dev/null | head -5
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i firmware | tail -5
nmcli device wifi list
wpa_cli -i wlan0 status
echo 'verify R05-006 wifi rockchip done'
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-006 · 全志 H3/H6/A64/D1 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: Allwinner H6（Orange Pi 3/One Plus） | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: Wi-Fi 天线匹配与净空 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip -br addr show wlan0
ping -I wlan0 -c 3 1.1.1.1
dmesg | grep -i sunxi | tail -5
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i firmware | tail -5
nmcli device wifi list
wpa_cli -i wlan0 status
echo 'verify R05-006 wifi allwinner done'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「Wi-Fi 天线匹配与净空」时，把 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 作为入口、Temporary failure in name resolution（DNS 未设置/代理） 作为交叉排查项，按对照表与代码片段做最小联调。 本篇给出从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-allwinner-porting-wifi）。

## 易错点与边界条件

- iw reg get 显示 00（未设置法规域，5 GHz 信道受限）（本表 R05-006-allwinner-porting-wifi 观察项）。
- Temporary failure in name resolution（DNS 未设定/代理）（本表 R05-006-allwinner-porting-wifi 观察项）。
- WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）（本表 R05-006-allwinner-porting-wifi 观察项）。
- 电气与射频边界：RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Wi-Fi 天线匹配与净空」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-006-allwinner-porting-wifi）
- 版本边界：R05-006-allwinner-porting-wifi 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 的目标接口与 rockchip→allwinner 差异（R05-006-allwinner-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 /etc/wpa_supplicant/wpa_supplicant.conf 改写为目标侧 /etc/wpa_supplicant/wpa_supplicant.conf，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-allwinner-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 ip link set wlan0 up 改写为目标侧 ip link set wlan0 up，重写连接/收发/重试/TLS 证书与 iw reg get 显示 00（未设置法规域，5 GHz 信道受限） 的错误恢复（R05-006-allwinner-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nmcli device wifi list` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-allwinner-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 全志 H3/H6/A64/D1 版本、实测数据与遗留差异（R05-006-allwinner-porting-wifi）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「Wi-Fi 天线匹配与净空」在 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 上搭建最小测试，记录 `dmesg / grep -i firmware / tail -5` 的输出，并复核 `/sys/class/net/wlan0` 的读回值。
- 任务 B：以 Temporary failure in name resolution（DNS 未设置/代理） 作交叉核对，对照 `/sys/class/ieee80211` 与 `40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）` 核对电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「rfkill: WLAN soft blocked（rfkill list 显示 blocked）」边界场景，按本表定位步骤排查并用 `sudo systemctl restart NetworkManager` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：Wi-Fi/802.11（交叉八类）｜R05-006｜本篇 R05-006-allwinner-porting-wifi｜核验人/日期：______。

```bash
# R05-006 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: Wi-Fi 天线匹配与净空 | 域: Wi-Fi/802.11 | 焦点: PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）
xfel version
gpiodetect
gpioinfo
nmcli device wifi list
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /etc/wpa_supplicant/wpa_supplicant.conf / I2C/SPI/UART/TWI 复用引脚 的复用、电平与天线净空核对 | R05-006-P291 |
| 寄存器/接口与配置值（示例） | rfkill 开关与 /dev/rfkill / /sys/kernel/debug/ieee80211（按内核配置） | 示例位域/配置值 0x44；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-006-R474 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 45 ms；超时示例 1189 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T193 |
| 保护/恢复与错误项 | 错误示例：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E623 |
| 复核命令与证据 | `sudo systemctl restart NetworkManager` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C298 |

- 本页核对顺序：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） → rfkill 开关与 /dev/rfkill → wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） → `sudo systemctl restart NetworkManager`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-allwinner-porting-wifi-2269；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 I2C/SPI/UART/TWI 复用引脚。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /proc/net/wireless | wpa_cli | wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `ping -I wlan0 -c 3 1.1.1.1` | R05-006-allwinner-porting-wifi-S1-7953 |
| 快照 2（Wi-Fi/802.11） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | /sys/class/net/wlan0 | iw dev | wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） | `sudo tcpdump -i wlan0 -nn -c 20` | R05-006-allwinner-porting-wifi-S2-2097 |
| 快照 3（Wi-Fi/802.11） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/class/ieee80211 | iw reg set | No DHCPOFFERS received（热点无 DHCP/信道或关联失败） | `dmesg / grep -i firmware / tail -5` | R05-006-allwinner-porting-wifi-S3-9784 |
| 快照 4（Wi-Fi/802.11） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /etc/wpa_supplicant/wpa_supplicant.conf | nmcli device wifi list | iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | `nmcli device status` | R05-006-allwinner-porting-wifi-S4-1297 |
| 快照 5（Wi-Fi/802.11） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /etc/NetworkManager/system-connections/ | nmcli connection up | Temporary failure in name resolution（DNS 未配置/代理） | `sudo systemctl restart NetworkManager` | R05-006-allwinner-porting-wifi-S5-1544 |
| 快照 6（Wi-Fi/802.11） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | nl80211 控制接口（iw dev） | ip link set wlan0 up | WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | `dmesg / grep -i sunxi / tail -5` | R05-006-allwinner-porting-wifi-S6-4247 |
| 快照 7（Wi-Fi/802.11） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | rfkill 开关与 /dev/rfkill | dhcpcd wlan0 / dhclient | 信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置） | `xfel version` | R05-006-allwinner-porting-wifi-S7-7643 |
| 快照 8（Wi-Fi/802.11） | PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | dmesg 驱动/固件日志 | rfkill unblock wifi | wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `gpiodetect` | R05-006-allwinner-porting-wifi-S8-1064 |
| 快照 9（Wi-Fi/802.11） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | /sys/kernel/debug/ieee80211（按内核配置） | sudo tcpdump -i wlan0 | wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `gpioinfo` | R05-006-allwinner-porting-wifi-S9-1452 |
| 快照 10（Wi-Fi/802.11） | PL0–PL15（H3/H6/A64，低速外设/GPIO） | /proc/net/wireless | wpa_supplicant | rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `nmcli device wifi list` | R05-006-allwinner-porting-wifi-S10-2207 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-7942 CH=7 RSSI=-50dBm 0x01F2` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V473 |
| V2 | `SSID=r05-6090 CH=5 RSSI=-44dBm 0x2FE1` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V833 |
| V3 | `SSID=r05-3920 CH=10 RSSI=-39dBm 0xC50A` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V424 |
| V4 | `SSID=r05-7214 CH=5 RSSI=-57dBm 0xBAA3` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V985 |
| V5 | `SSID=r05-1344 CH=1 RSSI=-89dBm 0x7C81` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V547 |
| V6 | `SSID=r05-9517 CH=11 RSSI=-61dBm 0x7D36` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V807 |
| V7 | `SSID=r05-8979 CH=5 RSSI=-80dBm 0xB667` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V923 |
| V8 | `SSID=r05-6046 CH=2 RSSI=-50dBm 0x67AB` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V039 |
| V9 | `SSID=r05-4860 CH=5 RSSI=-81dBm 0xF43D` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V191 |
| V10 | `SSID=r05-1725 CH=3 RSSI=-76dBm 0xA085` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V066 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-006-allwinner-porting-wifi）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「Wi-Fi 天线匹配与净空」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-allwinner-porting-007.md)
- [上一轮同类速查表 R04](./r04-allwinner-porting-006.md)
