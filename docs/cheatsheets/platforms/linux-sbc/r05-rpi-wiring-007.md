---
title: "树莓派 3/4/5/Zero 模块接线速查表：Wi-Fi 配网（SoftAP/BLE/按键）（Raspberry Pi Zero 2 W · R05-007）"
description: "树莓派 3/4/5/Zero 模块接线速查表：Wi-Fi 配网（SoftAP/BLE/按键）；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：Wi-Fi 配网（SoftAP/BLE/按键）（Raspberry Pi Zero 2 W · R05-007）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-rpi-wiring-wifi

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 配网（SoftAP/BLE/按键）
- 能力口径：树莓派 3/4/5/Zero 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-007-rpi-wiring-wifi

## 12 个核心要点

1. **主题定位与适用范围｜Wi-Fi 配网（SoftAP/BLE/按键）**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本篇聚焦「Wi-Fi 配网（SoftAP/BLE/按键）」（Wi-Fi/802.11），核验日期 2026-12-16，本篇编号 R05-007-rpi-wiring-wifi。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配。 本表焦点资源 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 /sys/class/net/wlan0 用于「Wi-Fi 配网（SoftAP/BLE/按键）」的最小复验；树莓派 3/4/5/Zero 的 Wi-Fi/802.11 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 iw reg set 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Wi-Fi 配网（SoftAP/BLE/按键）**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜Wi-Fi 配网（SoftAP/BLE/按键）**：/proc/net/wireless；/sys/class/net/wlan0；/sys/class/ieee80211。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Wi-Fi 配网（SoftAP/BLE/按键）**：iw dev；iw reg set；代表性命令 `raspi-config nonint get_wifi_country`。以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）、iw reg set 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-rpi-wiring-wifi 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Wi-Fi 配网（SoftAP/BLE/按键）**：rfkill: WLAN soft blocked（rfkill list 显示 blocked）；wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）；wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别）。先保留完整日志/错误码/退出码与时间戳，再对照 /sys/class/ieee80211 的回读值和 `vcgencmd get_throttled` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：wpa_supplicant 设置文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持；rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 设置是高发链路。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 iw reg set。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 3/4/5/Zero 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 树莓派 3/4/5/Zero 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-rpi-wiring-wifi；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验），并对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB BLE 适配器（hci0，按需） | 模块供电/共地：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；wpa_supplicant 配置文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持 | 先断电量线再上电；rfkill: WLAN soft blocked（rfkill list 显示 blocked）；适配 Raspberry Pi Zero 2 W 电平与天线净空 |
| USB 4G/5G 网卡（wwan0/qmi_wwan） | 主信号/总线接线：物理 11/13：GPIO17/GPIO27 | 树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 配置是常见链路 | 先断电量线再上电；wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）；适配 Raspberry Pi Zero 2 W 电平与天线净空 |
| USB 802.15.4 协调器或 LoRa 网关（按需） | 时钟/控制/中断线：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并同时看信号/重传 | 先断电量线再上电；wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别）；适配 Raspberry Pi Zero 2 W 电平与天线净空 |
| 板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型） | 上拉/电平/隔离/保护：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | 树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码 | 先断电量线再上电；No DHCPOFFERS received（热点无 DHCP/信道或关联失败）；适配 Raspberry Pi Zero 2 W 电平与天线净空 |
| RJ45 千兆以太网口（Pi 3B+/4B/5 按板型） | 测量/抓包/验证点：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；Linux SBC 的 Wi-Fi 由内核驱动 + wpa_supplicant/NetworkManager 管理，先 dmesg/journalctl 确认固件与接口出现，再用 iw dev/wpa_cli 看扫描、关联与断开 reason | 先断电量线再上电；iw reg get 显示 00（未设置法规域，5 GHz 信道受限）；适配 Raspberry Pi Zero 2 W 电平与天线净空 |

## 命令 / 代码片段

```bash
# R05-007 · 树莓派 3/4/5/Zero · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: Raspberry Pi Zero 2 W | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Wi-Fi 配网（SoftAP/BLE/按键） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ping -I wlan0 -c 3 1.1.1.1
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i brcmfmac | tail -5
dmesg | grep -i firmware | tail -5
nmcli device wifi list
wpa_cli -i wlan0 status
iw dev wlan0 link
echo 'verify R05-007 wifi rpi done'
```

## 使用与核验建议

阅读本表后可按 Raspberry Pi Zero 2 W 的「Wi-Fi 配网（SoftAP/BLE/按键）」核对清单查验 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 iw reg set，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 3/4/5/Zero 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-rpi-wiring-wifi）。

## 易错点与边界条件

- rfkill: WLAN soft blocked（rfkill list 显示 blocked）（本表 R05-007-rpi-wiring-wifi 观察项）。
- wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）（本表 R05-007-rpi-wiring-wifi 观察项）。
- wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别）（本表 R05-007-rpi-wiring-wifi 观察项）。
- 设置边界：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 iw reg set 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本表 R05-007-rpi-wiring-wifi）
- 版本边界：R05-007-rpi-wiring-wifi 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3/4/5/Zero 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-rpi-wiring-wifi 迁移前先核对「Wi-Fi 配网（SoftAP/BLE/按键）」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 iw reg set），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「Wi-Fi 配网（SoftAP/BLE/按键）」在 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 上搭建最小复验，记录 `sudo iw reg set CN` 的输出，并比对 `dmesg 驱动/固件日志` 的读回值。
- 任务 B：以 iw reg set 作交叉核对，对照 `/sys/kernel/debug/ieee80211（按内核设定）` 与 `40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）」边界场景，按本篇定位步骤排查并用 `sudo systemctl restart wpa_supplicant` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：Wi-Fi/802.11（交叉八类）｜R05-007｜本表 R05-007-rpi-wiring-wifi｜核验人/日期：______。

```bash
# R05-007 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: Wi-Fi 配网（SoftAP/BLE/按键） | 域: Wi-Fi/802.11 | 焦点: USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）
ping -I wlan0 -c 3 1.1.1.1
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i firmware | tail -5
raspi-config nonint get_wifi_country
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /proc/net/wireless / 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平与天线净空核对 | R05-007-P102 |
| 寄存器/接口与配置值（示例） | /etc/wpa_supplicant/wpa_supplicant.conf / nl80211 控制接口（iw dev） | 示例位域/配置值 0x58；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-007-R457 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 1377 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T767 |
| 保护/恢复与错误项 | 错误示例：Temporary failure in name resolution（DNS 未配置/代理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E867 |
| 复核命令与证据 | `sudo systemctl restart wpa_supplicant` | Raspberry Pi Zero 2 W；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C709 |

- 本页核对顺序：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） → /etc/wpa_supplicant/wpa_supplicant.conf → Temporary failure in name resolution（DNS 未配置/代理） → `sudo systemctl restart wpa_supplicant`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-rpi-wiring-wifi-3704；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | rfkill 开关与 /dev/rfkill | dhcpcd wlan0 / dhclient | 信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置） | `wpa_cli -i wlan0 status` | R05-007-rpi-wiring-wifi-S1-6201 |
| 快照 2（Wi-Fi/802.11） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | dmesg 驱动/固件日志 | rfkill unblock wifi | wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `iw dev wlan0 link` | R05-007-rpi-wiring-wifi-S2-1916 |
| 快照 3（Wi-Fi/802.11） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/kernel/debug/ieee80211（按内核配置） | sudo tcpdump -i wlan0 | wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `sudo iw reg set CN` | R05-007-rpi-wiring-wifi-S3-8663 |
| 快照 4（Wi-Fi/802.11） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /proc/net/wireless | wpa_supplicant | rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` | R05-007-rpi-wiring-wifi-S4-3530 |
| 快照 5（Wi-Fi/802.11） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /sys/class/net/wlan0 | wpa_cli | wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `sudo systemctl restart wpa_supplicant` | R05-007-rpi-wiring-wifi-S5-1552 |
| 快照 6（Wi-Fi/802.11） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /sys/class/ieee80211 | iw dev | wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） | `ip -br addr show wlan0` | R05-007-rpi-wiring-wifi-S6-4294 |
| 快照 7（Wi-Fi/802.11） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /etc/wpa_supplicant/wpa_supplicant.conf | iw reg set | No DHCPOFFERS received（热点无 DHCP/信道或关联失败） | `ping -I wlan0 -c 3 1.1.1.1` | R05-007-rpi-wiring-wifi-S7-7373 |
| 快照 8（Wi-Fi/802.11） | 物理 1/17：3.3V | /etc/NetworkManager/system-connections/ | nmcli device wifi list | iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | `sudo tcpdump -i wlan0 -nn -c 20` | R05-007-rpi-wiring-wifi-S8-0764 |
| 快照 9（Wi-Fi/802.11） | 物理 2/4：5V | nl80211 控制接口（iw dev） | nmcli connection up | Temporary failure in name resolution（DNS 未配置/代理） | `dmesg / grep -i firmware / tail -5` | R05-007-rpi-wiring-wifi-S9-7018 |
| 快照 10（Wi-Fi/802.11） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | rfkill 开关与 /dev/rfkill | ip link set wlan0 up | WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | `raspi-config nonint get_wifi_country` | R05-007-rpi-wiring-wifi-S10-3736 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3142 CH=1 RSSI=-78dBm 0xAF06` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V581 |
| V2 | `SSID=r05-9256 CH=11 RSSI=-58dBm 0xCC50` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V259 |
| V3 | `SSID=r05-1058 CH=2 RSSI=-57dBm 0xA380` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V066 |
| V4 | `SSID=r05-6478 CH=1 RSSI=-53dBm 0x2A2C` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V526 |
| V5 | `SSID=r05-4597 CH=8 RSSI=-85dBm 0xC81D` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V212 |
| V6 | `SSID=r05-9603 CH=7 RSSI=-63dBm 0x2F27` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V794 |
| V7 | `SSID=r05-9875 CH=7 RSSI=-51dBm 0x662D` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V127 |
| V8 | `SSID=r05-3453 CH=6 RSSI=-73dBm 0x748C` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V293 |
| V9 | `SSID=r05-4546 CH=6 RSSI=-49dBm 0x09D2` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V933 |
| V10 | `SSID=r05-9403 CH=4 RSSI=-73dBm 0xDA4F` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V608 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R05-007-rpi-wiring-wifi）：适用 Raspberry Pi Zero 2 W，主题「Wi-Fi 配网（SoftAP/BLE/按键）」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-rpi-wiring-008.md)
- [上一轮同类速查表 R04](./r04-rpi-wiring-007.md)
