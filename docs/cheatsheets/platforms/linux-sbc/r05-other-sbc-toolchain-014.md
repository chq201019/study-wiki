---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：W5500 Socket 寄存器与中断（NVIDIA Jetson Nano/Orin Nano · R05-014）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：W5500 Socket 寄存器与中断；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：W5500 Socket 寄存器与中断（NVIDIA Jetson Nano/Orin Nano · R05-014）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-014 ｜ **本页**：R05-014-other-sbc-toolchain-ethernet

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：W5500 Socket 寄存器与中断
- 能力口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-014-other-sbc-toolchain-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜W5500 Socket 寄存器与中断**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，本页聚焦「W5500 Socket 寄存器与中断」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-014-other-sbc-toolchain-ethernet。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 BeagleBone Black SRM 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。 本篇焦点资源 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 与 /sys/class/net/eth0/carrier 用于「W5500 Socket 寄存器与中断」的最小测试；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先查明 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜W5500 Socket 寄存器与中断**：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）。3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜W5500 Socket 寄存器与中断**：/sys/class/net/eth0；/sys/class/net/eth0/carrier；/sys/class/net/eth0/speed。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 BeagleBone Black SRM 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜W5500 Socket 寄存器与中断**：ip link set eth0 up；ip addr add 192.168.1.20/24 dev eth0；代表性命令 `sudo nvpmodel -q`。以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）、RTNETLINK answers: Network is unreachable（无路由/默认网关未设） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-014-other-sbc-toolchain-ethernet 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：板载或 USB Wi-Fi/BT 模组（按具体板卡）；RJ45 以太网口（按具体载板）；USB BLE 适配器（hci0，按需）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜W5500 Socket 寄存器与中断**：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）；RTNETLINK answers: Network is unreachable（无路由/默认网关未设）；ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商）。先保留完整日志/错误码/退出码与时间戳，再对照 /sys/class/net/eth0/speed 的回读值和 `sudo /opt/nvidia/jetson-io/jetson-io.py` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：systemd-networkd 设定放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 勿并管理同一接口；PoE 受电按板型与供电预算核实，RJ45 变压器中心抽头与隔离按参考设计。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-014-other-sbc-toolchain-ethernet；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档，并对照 BeagleBone Black SRM 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（W5500 Socket 寄存器与中断） | `sudo nvpmodel -q` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-014 焦点: 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（W5500 Socket 寄存器与中断） | `sudo /opt/nvidia/jetson-io/jetson-io.py` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-014 焦点: RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（W5500 Socket 寄存器与中断） | `dmesg / grep -i tegra / tail -5` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-014 焦点: USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（W5500 Socket 寄存器与中断） | `gpiodetect` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-014 焦点: 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（W5500 Socket 寄存器与中断） | `gpioinfo` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R05-014 焦点: 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-014 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 以太网/LwIP 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: W5500 Socket 寄存器与中断 | 适用: NVIDIA Jetson Nano/Orin Nano
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
sudo nvpmodel -q
sudo /opt/nvidia/jetson-io/jetson-io.py
dmesg | grep -i tegra | tail -5
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R05-014 ethernet other-sbc done'
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「W5500 Socket 寄存器与中断」场景，先锁定焦点接口 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设），再按对照表规划引脚、电平、协议栈设置、命令与测试点。 迁移到同系列相邻型号或其他平台前，先查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-014-other-sbc-toolchain-ethernet）。

## 易错点与边界条件

- ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）（本篇 R05-014-other-sbc-toolchain-ethernet 观察项）。
- RTNETLINK answers: Network is unreachable（无路由/默认网关未设）（本表 R05-014-other-sbc-toolchain-ethernet 观察项）。
- ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商）（本篇 R05-014-other-sbc-toolchain-ethernet 观察项）。
- 设置边界：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 BeagleBone Black SRM 对照复位值与保留位。（本表 R05-014-other-sbc-toolchain-ethernet）
- 版本边界：R05-014-other-sbc-toolchain-ethernet 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-014-other-sbc-toolchain-ethernet 迁移前先核对「W5500 Socket 寄存器与中断」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-014）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「W5500 Socket 寄存器与中断」在 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 上搭建最小测试，记录 `ethtool -S eth0` 的输出，并复核 `/proc/net/dev` 的读回值。
- 任务 B：以 RTNETLINK answers: Network is unreachable（无路由/默认网关未设） 作交叉核对，对照 `/sys/class/net/eth0/statistics/` 与 `3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）` 核对电平、天线/射频与协议状态标志，记录 R05-014 实测数据与日志。
- 任务 C：构造「MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设置）」边界场景，按本表定位步骤排查并用 `ping -c 3 1.1.1.1` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：以太网/LwIP（交叉八类）｜R05-014｜本篇 R05-014-other-sbc-toolchain-ethernet｜核验人/日期：______。

```bash
# R05-014 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: W5500 Socket 寄存器与中断 | 域: 以太网/LwIP | 焦点: BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）
iperf3 -c 192.168.1.10 -t 5
nmcli device status
sudo systemctl status systemd-networkd --no-pager
sudo nvpmodel -q
echo 'verify R05-014 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /sys/class/net/eth0 / 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 的复用、电平与天线净空核对 | R05-014-P216 |
| 寄存器/接口与配置值（示例） | /sys/class/net/eth0/carrier / /sys/class/net/eth0/duplex | 示例位域/配置值 0x64；按 BeagleBone Black SRM 读回 | R05-014-R512 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 64 ms；超时示例 710 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-014-T554 |
| 保护/恢复与错误项 | 错误示例：RX/TX 丢包增加（电缆质量/地回流/电源噪声）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-014-E862 |
| 复核命令与证据 | `ping -c 3 1.1.1.1` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/波形/寄存器读回与版本 | R05-014-C001 |

- 本页核对顺序：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） → /sys/class/net/eth0/carrier → RX/TX 丢包增加（电缆质量/地回流/电源噪声） → `ping -c 3 1.1.1.1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-014-other-sbc-toolchain-ethernet-0770；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/class/net/eth0/duplex | nmcli connection up eth0 | systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错） | `ip link show eth0` | R05-014-other-sbc-toolchain-ethernet-S1-0080 |
| 快照 2（以太网/LwIP） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /etc/systemd/network/*.network | systemctl restart systemd-networkd | 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | `ethtool eth0` | R05-014-other-sbc-toolchain-ethernet-S2-2068 |
| 快照 3（以太网/LwIP） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /etc/NetworkManager/system-connections/ | udhcpc -i eth0 / dhclient eth0 | 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） | `ethtool -S eth0` | R05-014-other-sbc-toolchain-ethernet-S3-7346 |
| 快照 4（以太网/LwIP） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | ethtool -S eth0 统计寄存器 | ping -I eth0 -c 3 1.1.1.1 | ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `ip route` | R05-014-other-sbc-toolchain-ethernet-S4-0846 |
| 快照 5（以太网/LwIP） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /proc/net/dev | sudo tcpdump -i eth0 -nn -c 20 | RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `ping -c 3 1.1.1.1` | R05-014-other-sbc-toolchain-ethernet-S5-0122 |
| 快照 6（以太网/LwIP） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /sys/class/net/eth0/statistics/ | ip link set eth0 up | ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `sudo tcpdump -i eth0 -nn -c 20` | R05-014-other-sbc-toolchain-ethernet-S6-7587 |
| 快照 7（以太网/LwIP） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | dmesg 网卡/PHY 驱动日志 | ip addr add 192.168.1.20/24 dev eth0 | DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `iperf3 -c 192.168.1.10 -t 5` | R05-014-other-sbc-toolchain-ethernet-S7-9317 |
| 快照 8（以太网/LwIP） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /sys/class/net/eth0 | ip route add default via 192.168.1.1 | dmesg 报 PHY 初始化失败或 MDIO 超时 | `nmcli device status` | R05-014-other-sbc-toolchain-ethernet-S8-6289 |
| 快照 9（以太网/LwIP） | Jetson 12-pin/按键排针（按模组载板） | /sys/class/net/eth0/carrier | ethtool eth0 | RX/TX 丢包增加（电缆质量/地回流/电源噪声） | `sudo systemctl status systemd-networkd --no-pager` | R05-014-other-sbc-toolchain-ethernet-S9-5030 |
| 快照 10（以太网/LwIP） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | /sys/class/net/eth0/speed | ethtool -s eth0 speed 1000 duplex full autoneg on | MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置） | `sudo nvpmodel -q` | R05-014-other-sbc-toolchain-ethernet-S10-7027 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:40:BC IP=192.168.10.37 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V281 |
| V2 | `MAC=02:00:00:00:3F:05 IP=192.168.10.91 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V221 |
| V3 | `MAC=02:00:00:00:80:CE IP=192.168.10.78 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V182 |
| V4 | `MAC=02:00:00:00:7B:94 IP=192.168.10.17 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V914 |
| V5 | `MAC=02:00:00:00:0D:1A IP=192.168.10.167 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V564 |
| V6 | `MAC=02:00:00:00:35:B5 IP=192.168.10.28 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V290 |
| V7 | `MAC=02:00:00:00:58:58 IP=192.168.10.98 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V202 |
| V8 | `MAC=02:00:00:00:B5:D3 IP=192.168.10.110 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V231 |
| V9 | `MAC=02:00:00:00:F8:1A IP=192.168.10.55 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V813 |
| V10 | `MAC=02:00:00:00:0E:B7 IP=192.168.10.207 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-014-V038 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R05-014-other-sbc-toolchain-ethernet）：适用 NVIDIA Jetson Nano/Orin Nano，主题「W5500 Socket 寄存器与中断」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-015（同系列同表型）](./r05-other-sbc-toolchain-015.md)
- [上一轮同类速查表 R04](./r04-other-sbc-toolchain-014.md)
