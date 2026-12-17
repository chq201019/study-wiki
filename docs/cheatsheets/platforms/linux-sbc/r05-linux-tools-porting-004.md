---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——LwIP UDP 与广播（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 · R05-004）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：LwIP UDP 与广播；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——LwIP UDP 与广播（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 · R05-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-linux-tools-porting-ethernet

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm） / ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5 / 主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：LwIP UDP 与广播
- 源平台口径：RK3568/RK3566/RK3588 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 目标平台口径：Linux pinmux/设备树/工具 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-004-linux-tools-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台**：本篇比较 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 在「LwIP UDP 与广播」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-linux-tools-porting-ethernet；源 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，目标 SDK 基线 Linux 6.6 LTS，源文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree，目标文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RK3568/RK3566/RK3588：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。（RK3568/RK3566/RK3588 的 以太网/LwIP 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）；Linux pinmux/设备树/工具：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。（Linux pinmux/设备树/工具 的 以太网/LwIP 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：RK3568/RK3566/RK3588：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。Linux pinmux/设备树/工具：3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力查验）；调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）。RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RK3568/RK3566/RK3588：/sys/class/net/eth0/statistics/；dmesg 网卡/PHY 驱动日志。Linux pinmux/设备树/工具：/sys/class/net/eth0/statistics/；dmesg 网卡/PHY 驱动日志。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RK3568/RK3566/RK3588：ping -I eth0 -c 3 1.1.1.1；sudo tcpdump -i eth0 -nn -c 20；命令 `echo verify`。Linux pinmux/设备树/工具：ping -I eth0 -c 3 1.1.1.1；sudo tcpdump -i eth0 -nn -c 20；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：RK3568/RK3566/RK3588：Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 复验 ARP 与 TCP；Linux pinmux/设备树/工具：Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 复验 ARP 与 TCP。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-004-linux-tools-porting-ethernet 定位码；先按 调试时优先查明 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 以太网/LwIP 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；Linux pinmux/设备树/工具 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Linux pinmux/设备树/工具 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：RK3568/RK3566/RK3588 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；Linux pinmux/设备树/工具 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；Linux pinmux/设备树/工具 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：RK3568/RK3566/RK3588 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；Linux pinmux/设备树/工具 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：RK3568/RK3566/RK3588 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；Linux pinmux/设备树/工具 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：RK3568/RK3566/RK3588 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障；Linux pinmux/设备树/工具 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RK3568/RK3566/RK3588：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。Linux pinmux/设备树/工具：USB 802.15.4 协调器（otbr-agent）；USB/串口 LoRa 网关（ChirpStack/AT 模组）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RK3568/RK3566/RK3588：防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）；网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）；ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）。Linux pinmux/设备树/工具：防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）；网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）；ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RK3568/RK3566/RK3588：千兆需 Cat5e+ 与四对线，100M 高发于线序/变压器/对端设定；Linux pinmux/设备树/工具：千兆需 Cat5e+ 与四对线，100M 高发于线序/变压器/对端设定。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 Linux pinmux/设备树/工具 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-linux-tools-porting-ethernet；源侧 RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，目标侧 Linux pinmux/设备树/工具 依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RK3568/RK3566/RK3588 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RK3568/RK3566/RK3588：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | Linux pinmux/设备树/工具：3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | 按「LwIP UDP 与广播」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | RK3568/RK3566/RK3588：/sys/class/net/eth0/statistics/ | Linux pinmux/设备树/工具：/sys/class/net/eth0/statistics/ | 按「LwIP UDP 与广播」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | RK3568/RK3566/RK3588：ping -I eth0 -c 3 1.1.1.1 | Linux pinmux/设备树/工具：ping -I eth0 -c 3 1.1.1.1 | 按「LwIP UDP 与广播」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | RK3568/RK3566/RK3588：防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | Linux pinmux/设备树/工具：防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | 按「LwIP UDP 与广播」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | RK3568/RK3566/RK3588：sudo tcpdump -i eth0 -nn -c 20 | Linux pinmux/设备树/工具：openssl version | 按「LwIP UDP 与广播」逐项改写并回归；先查 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-004 · RK3568/RK3566/RK3588 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: LwIP UDP 与广播 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip route
ping -c 3 1.1.1.1
nmcli device status
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
nmcli device status
sudo systemctl status systemd-networkd --no-pager
echo 'verify R05-004 ethernet rockchip done'
```

### Linux pinmux/设备树/工具 侧片段

```bash
# R05-004 · Linux pinmux/设备树/工具 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: Linux pwm/pinctrl/watchdog 子系统 | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: LwIP UDP 与广播 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip route
ping -c 3 1.1.1.1
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
nmcli device status
sudo systemctl status systemd-networkd --no-pager
echo 'verify R05-004 ethernet linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「LwIP UDP 与广播」，先在实板或仿真中复验 USB BLE 适配器接口（hci0，BlueZ 支持），再对照 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） 与下方表格完成无线/网络链路复核。 本篇给出从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-linux-tools-porting-ethernet）。

## 易错点与边界条件

- 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）（本篇 R05-004-linux-tools-porting-ethernet 观察项）。
- 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）（本表 R05-004-linux-tools-porting-ethernet 观察项）。
- ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）（本表 R05-004-linux-tools-porting-ethernet 观察项）。
- 设置边界：USB BLE 适配器接口（hci0，BlueZ 支持） 与 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本表 R05-004-linux-tools-porting-ethernet）
- 版本边界：R05-004-linux-tools-porting-ethernet 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USB BLE 适配器接口（hci0，BlueZ 支持） 的目标接口与 rockchip→linux-tools 差异（R05-004-linux-tools-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 /sys/class/net/eth0/statistics/ 改写为目标侧 /sys/class/net/eth0/statistics/，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-linux-tools-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 ping -I eth0 -c 3 1.1.1.1 改写为目标侧 ping -I eth0 -c 3 1.1.1.1，重写连接/收发/重试/TLS 证书与 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） 的错误恢复（R05-004-linux-tools-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openssl version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-linux-tools-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R05-004-linux-tools-porting-ethernet）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「LwIP UDP 与广播」在 USB BLE 适配器接口（hci0，BlueZ 支持） 上搭建最小测试，记录 `ping -c 3 1.1.1.1` 的输出，并复核 `/etc/NetworkManager/system-connections/` 的读回值。
- 任务 B：以 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） 作交叉排查，对照 `ethtool -S eth0 统计寄存器` 与 `USB 802.15.4 协调器（wpan0，otbr-agent）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「dmesg 报 PHY 初始化失败或 MDIO 超时」边界场景，按本表定位步骤排查并用 `iw --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：以太网/LwIP（交叉八类）｜R05-004｜本表 R05-004-linux-tools-porting-ethernet｜核验人/日期：______。

```bash
# R05-004 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: LwIP UDP 与广播 | 域: 以太网/LwIP | 焦点: USB BLE 适配器接口（hci0，BlueZ 支持）
ethtool --version
tcpdump --version
ip -V
openssl version
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）；USB BLE 适配器接口（hci0，BlueZ 支持） | /sys/class/net/eth0/statistics/ / 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） 的复用、电平与天线净空核对 | R05-004-P642 |
| 寄存器/接口与配置值（示例） | dmesg 网卡/PHY 驱动日志 / /sys/class/net/eth0/carrier | 示例位域/配置值 0x1E；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-004-R225 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 82 ms；超时示例 1577 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T818 |
| 保护/恢复与错误项 | 错误示例：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E085 |
| 复核命令与证据 | `iw --version` | Linux pwm/pinctrl/watchdog 子系统；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C195 |

- 本页核对顺序：调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） → dmesg 网卡/PHY 驱动日志 → DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） → `iw --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-linux-tools-porting-ethernet-6132；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | /sys/class/net/eth0/carrier | ethtool eth0 | RX/TX 丢包增加（电缆质量/地回流/电源噪声） | `ethtool -S eth0` | R05-004-linux-tools-porting-ethernet-S1-5859 |
| 快照 2（以太网/LwIP） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | /sys/class/net/eth0/speed | ethtool -s eth0 speed 1000 duplex full autoneg on | MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置） | `ip route` | R05-004-linux-tools-porting-ethernet-S2-1790 |
| 快照 3（以太网/LwIP） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | /sys/class/net/eth0/duplex | nmcli connection up eth0 | systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错） | `ping -c 3 1.1.1.1` | R05-004-linux-tools-porting-ethernet-S3-9630 |
| 快照 4（以太网/LwIP） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | /etc/systemd/network/*.network | systemctl restart systemd-networkd | 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | `wpa_cli -v` | R05-004-linux-tools-porting-ethernet-S4-1495 |
| 快照 5（以太网/LwIP） | USB BLE 适配器接口（hci0，BlueZ 支持） | /etc/NetworkManager/system-connections/ | udhcpc -i eth0 / dhclient eth0 | 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） | `iw --version` | R05-004-linux-tools-porting-ethernet-S5-8167 |
| 快照 6（以太网/LwIP） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | ethtool -S eth0 统计寄存器 | ping -I eth0 -c 3 1.1.1.1 | ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `bluetoothctl --version` | R05-004-linux-tools-porting-ethernet-S6-3864 |
| 快照 7（以太网/LwIP） | USB 802.15.4 协调器（wpan0，otbr-agent） | /proc/net/dev | sudo tcpdump -i eth0 -nn -c 20 | RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `ethtool --version` | R05-004-linux-tools-porting-ethernet-S7-4340 |
| 快照 8（以太网/LwIP） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | /sys/class/net/eth0/statistics/ | ip link set eth0 up | ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `tcpdump --version` | R05-004-linux-tools-porting-ethernet-S8-0323 |
| 快照 9（以太网/LwIP） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | dmesg 网卡/PHY 驱动日志 | ip addr add 192.168.1.20/24 dev eth0 | DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `ip -V` | R05-004-linux-tools-porting-ethernet-S9-5901 |
| 快照 10（以太网/LwIP） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | /sys/class/net/eth0 | ip route add default via 192.168.1.1 | dmesg 报 PHY 初始化失败或 MDIO 超时 | `openssl version` | R05-004-linux-tools-porting-ethernet-S10-7468 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:A6:89 IP=192.168.10.146 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V606 |
| V2 | `MAC=02:00:00:00:6C:B2 IP=192.168.10.177 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V103 |
| V3 | `MAC=02:00:00:00:24:0B IP=192.168.10.44 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V195 |
| V4 | `MAC=02:00:00:00:A0:23 IP=192.168.10.70 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V666 |
| V5 | `MAC=02:00:00:00:F3:D7 IP=192.168.10.185 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V412 |
| V6 | `MAC=02:00:00:00:E5:C3 IP=192.168.10.66 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V208 |
| V7 | `MAC=02:00:00:00:D2:C0 IP=192.168.10.67 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V536 |
| V8 | `MAC=02:00:00:00:84:83 IP=192.168.10.110 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V425 |
| V9 | `MAC=02:00:00:00:02:79 IP=192.168.10.78 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V772 |
| V10 | `MAC=02:00:00:00:9E:2C IP=192.168.10.27 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V422 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）

- 口径说明（R05-004-linux-tools-porting-ethernet）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「LwIP UDP 与广播」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-linux-tools-porting-005.md)
- [上一轮同类速查表 R04](./r04-linux-tools-porting-004.md)
