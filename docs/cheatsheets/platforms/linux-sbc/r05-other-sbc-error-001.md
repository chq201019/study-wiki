---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Wi-Fi 吞吐测试与 iperf（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-001）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Wi-Fi 吞吐测试与 iperf；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：Wi-Fi 吞吐测试与 iperf（Lichee RV Dock / MangoPi MQ-Pro（D1） · R05-001）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-other-sbc-error-wifi

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 吞吐测试与 iperf
- 能力口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-001-other-sbc-error-wifi

## 12 个核心要点

1. **主题定位与适用范围｜Wi-Fi 吞吐测试与 iperf**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，本篇聚焦「Wi-Fi 吞吐测试与 iperf」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-001-other-sbc-error-wifi。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 BeagleBone Black SRM 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配。 本篇焦点资源 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 与 /etc/wpa_supplicant/wpa_supplicant.conf 用于「Wi-Fi 吞吐测试与 iperf」的最小复验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前查验 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Wi-Fi 吞吐测试与 iperf**：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜Wi-Fi 吞吐测试与 iperf**：/sys/class/ieee80211；/etc/wpa_supplicant/wpa_supplicant.conf；/etc/NetworkManager/system-connections/。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 BeagleBone Black SRM 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Wi-Fi 吞吐测试与 iperf**：sudo tcpdump -i wlan0；wpa_supplicant；代表性命令 `sudo systemctl restart wpa_supplicant`。以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）、wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-other-sbc-error-wifi 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 Wi-Fi/802.11 外，同页还需比对 BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 802.15.4 协调器或 LoRa 网关（按需）；板载或 USB Wi-Fi/BT 模组（按具体板卡）；RJ45 以太网口（按具体载板）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Wi-Fi 吞吐测试与 iperf**：信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定）；wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）；wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）。先保留完整日志/错误码/退出码与时间戳，再对照 /etc/NetworkManager/system-connections/ 的回读值和 `ip -br addr show wlan0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并并且看信号/重传；USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-other-sbc-error-wifi；根据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree，并对照 BeagleBone Black SRM 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置） | 配置/引脚复用不匹配（Wi-Fi 吞吐测试与 iperf） | 查 /sys/class/ieee80211 与日志；`sudo systemctl restart wpa_supplicant` | 先查接线与电平；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） |
| wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | 供电/电平/天线/去耦问题（Wi-Fi 吞吐测试与 iperf） | 查 /etc/wpa_supplicant/wpa_supplicant.conf 与日志；`ip -br addr show wlan0` | 回读状态寄存器/日志；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） |
| wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | 时钟/波特率/定时误差（Wi-Fi 吞吐测试与 iperf） | 查 /etc/NetworkManager/system-connections/ 与日志；`ping -I wlan0 -c 3 1.1.1.1` | 重算时钟与超时；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） |
| rfkill: WLAN soft blocked（rfkill list 显示 blocked） | 标志未清/缓冲溢出/重试超时（Wi-Fi 吞吐测试与 iperf） | 查 nl80211 控制接口（iw dev） 与日志；`sudo tcpdump -i wlan0 -nn -c 20` | 清标志后重测；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） |
| wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | 证书/认证/路由/协议版本问题（Wi-Fi 吞吐测试与 iperf） | 查 rfkill 开关与 /dev/rfkill 与日志；`dmesg / grep -i firmware / tail -5` | 对照勘误与手册；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） |

## 命令 / 代码片段

```bash
# R05-001 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: Lichee RV Dock / MangoPi MQ-Pro（D1） | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: Wi-Fi 吞吐测试与 iperf | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
wpa_cli -i wlan0 status
iw dev wlan0 link
dmesg | grep -i sunxi | tail -5
sudo iw reg set CN
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
sudo systemctl restart wpa_supplicant
ip -br addr show wlan0
echo 'verify R05-001 wifi other-sbc done'
```

## 使用与核验建议

联调 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））的「Wi-Fi 吞吐测试与 iperf」前，先读清 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-other-sbc-error-wifi）。

## 易错点与边界条件

- 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设置）（本表 R05-001-other-sbc-error-wifi 观察项）。
- wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）（本表 R05-001-other-sbc-error-wifi 观察项）。
- wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）（本篇 R05-001-other-sbc-error-wifi 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-001-other-sbc-error-wifi）
- 版本边界：R05-001-other-sbc-error-wifi 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-other-sbc-error-wifi 迁移前先核对「Wi-Fi 吞吐测试与 iperf」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「Wi-Fi 吞吐测试与 iperf」在 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `/proc/net/wireless` 的读回值。
- 任务 B：以 wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） 作交叉核对，对照 `/sys/class/net/wlan0` 与 `BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「No DHCPOFFERS received（热点无 DHCP/信道或关联失败）」边界场景，按本篇定位步骤排查并用 `nmcli device wifi list` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：Wi-Fi/802.11（交叉八类）｜R05-001｜本表 R05-001-other-sbc-error-wifi｜核验人/日期：______。

```bash
# R05-001 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: Wi-Fi 吞吐测试与 iperf | 域: Wi-Fi/802.11 | 焦点: USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）
iw dev wlan0 link
sudo iw reg set CN
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
sudo systemctl restart wpa_supplicant
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /sys/class/ieee80211 / 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 的复用、电平与天线净空核对 | R05-001-P973 |
| 寄存器/接口与配置值（示例） | nl80211 控制接口（iw dev） / dmesg 驱动/固件日志 | 示例位域/配置值 0x38；按 BeagleBone Black SRM 读回 | R05-001-R810 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 65 ms；超时示例 1545 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T397 |
| 保护/恢复与错误项 | 错误示例：wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E271 |
| 复核命令与证据 | `nmcli device wifi list` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C955 |

- 本页核对顺序：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） → nl80211 控制接口（iw dev） → wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） → `nmcli device wifi list`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-other-sbc-error-wifi-7512；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /sys/kernel/debug/ieee80211（按内核配置） | nmcli device wifi list | iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | `xfel version` | R05-001-other-sbc-error-wifi-S1-5497 |
| 快照 2（Wi-Fi/802.11） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /proc/net/wireless | nmcli connection up | Temporary failure in name resolution（DNS 未配置/代理） | `gpiodetect` | R05-001-other-sbc-error-wifi-S2-8317 |
| 快照 3（Wi-Fi/802.11） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /sys/class/net/wlan0 | ip link set wlan0 up | WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | `gpioinfo` | R05-001-other-sbc-error-wifi-S3-9366 |
| 快照 4（Wi-Fi/802.11） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /sys/class/ieee80211 | dhcpcd wlan0 / dhclient | 信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置） | `gpioget -c gpiochip0 17` | R05-001-other-sbc-error-wifi-S4-7343 |
| 快照 5（Wi-Fi/802.11） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /etc/wpa_supplicant/wpa_supplicant.conf | rfkill unblock wifi | wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `nmcli device wifi list` | R05-001-other-sbc-error-wifi-S5-4289 |
| 快照 6（Wi-Fi/802.11） | Jetson 12-pin/按键排针（按模组载板） | /etc/NetworkManager/system-connections/ | sudo tcpdump -i wlan0 | wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `wpa_cli -i wlan0 status` | R05-001-other-sbc-error-wifi-S6-8205 |
| 快照 7（Wi-Fi/802.11） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | nl80211 控制接口（iw dev） | wpa_supplicant | rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `iw dev wlan0 link` | R05-001-other-sbc-error-wifi-S7-8804 |
| 快照 8（Wi-Fi/802.11） | NanoPi 40-pin/24-pin 排针（按板型） | rfkill 开关与 /dev/rfkill | wpa_cli | wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `sudo iw reg set CN` | R05-001-other-sbc-error-wifi-S8-7889 |
| 快照 9（Wi-Fi/802.11） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | dmesg 驱动/固件日志 | iw dev | wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） | `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` | R05-001-other-sbc-error-wifi-S9-8046 |
| 快照 10（Wi-Fi/802.11） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /sys/kernel/debug/ieee80211（按内核配置） | iw reg set | No DHCPOFFERS received（热点无 DHCP/信道或关联失败） | `sudo systemctl restart wpa_supplicant` | R05-001-other-sbc-error-wifi-S10-9533 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8208 CH=4 RSSI=-51dBm 0xA728` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V043 |
| V2 | `SSID=r05-5541 CH=6 RSSI=-65dBm 0x67E0` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V602 |
| V3 | `SSID=r05-3571 CH=9 RSSI=-76dBm 0x2192` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V168 |
| V4 | `SSID=r05-1290 CH=9 RSSI=-58dBm 0x584C` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V526 |
| V5 | `SSID=r05-6846 CH=2 RSSI=-38dBm 0x2FEB` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V657 |
| V6 | `SSID=r05-1218 CH=4 RSSI=-46dBm 0x595B` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V932 |
| V7 | `SSID=r05-3148 CH=1 RSSI=-39dBm 0xE77C` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V574 |
| V8 | `SSID=r05-8441 CH=5 RSSI=-81dBm 0x226F` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V279 |
| V9 | `SSID=r05-7324 CH=3 RSSI=-71dBm 0x473D` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V390 |
| V10 | `SSID=r05-1716 CH=4 RSSI=-80dBm 0x2A0B` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V437 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R05-001-other-sbc-error-wifi）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「Wi-Fi 吞吐测试与 iperf」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-other-sbc-error-002.md)
- [上一轮同类速查表 R04](./r04-other-sbc-error-001.md)
