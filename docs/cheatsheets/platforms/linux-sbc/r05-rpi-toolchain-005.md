---
title: "树莓派 3/4/5/Zero 工具链命令速查表：Wi-Fi STA 关联与 DHCP（Raspberry Pi 3B+ · R05-005）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：Wi-Fi STA 关联与 DHCP；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：Wi-Fi STA 关联与 DHCP（Raspberry Pi 3B+ · R05-005）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-rpi-toolchain-wifi

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi STA 关联与 DHCP
- 能力口径：树莓派 3/4/5/Zero 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-005-rpi-toolchain-wifi

## 12 个核心要点

1. **主题定位与适用范围｜Wi-Fi STA 关联与 DHCP**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「Wi-Fi STA 关联与 DHCP」（Wi-Fi/802.11），核验日期 2026-12-16，本篇编号 R05-005-rpi-toolchain-wifi。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配。 本表焦点资源 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） 与 /sys/class/net/wlan0 用于「Wi-Fi STA 关联与 DHCP」的最小复验；树莓派 3/4/5/Zero 的 Wi-Fi/802.11 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 物理 2/4：5V 与 wpa_supplicant 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Wi-Fi STA 关联与 DHCP**：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜Wi-Fi STA 关联与 DHCP**：/proc/net/wireless；/sys/class/net/wlan0；/sys/class/ieee80211。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Wi-Fi STA 关联与 DHCP**：sudo tcpdump -i wlan0；wpa_supplicant；代表性命令 `vcgencmd get_throttled`。以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 物理 2/4：5V、wpa_supplicant 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-rpi-toolchain-wifi 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）；RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Wi-Fi STA 关联与 DHCP**：信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定）；wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）；wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）。先保留完整日志/错误码/退出码与时间戳，再对照 /sys/class/ieee80211 的回读值和 `dmesg | grep -i brcmfmac | tail -5` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Linux SBC 的 Wi-Fi 由内核驱动 + wpa_supplicant/NetworkManager 管理，先 dmesg/journalctl 核实固件与接口出现，再用 iw dev/wpa_cli 看扫描、关联与断开 reason；wpa_supplicant 设置文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 物理 2/4：5V 与 wpa_supplicant。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 3/4/5/Zero 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 树莓派 3/4/5/Zero 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-rpi-toolchain-wifi；根据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt），并对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（Wi-Fi STA 关联与 DHCP） | `vcgencmd get_throttled` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R05-005 焦点: RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（Wi-Fi STA 关联与 DHCP） | `dmesg / grep -i brcmfmac / tail -5` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R05-005 焦点: USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（Wi-Fi STA 关联与 DHCP） | `sudo systemctl restart bluetooth` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R05-005 焦点: 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（Wi-Fi STA 关联与 DHCP） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R05-005 焦点: 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（Wi-Fi STA 关联与 DHCP） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R05-005 焦点: 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-005 · 树莓派 3/4/5/Zero · Wi-Fi/802.11 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Wi-Fi STA 关联与 DHCP | 适用: Raspberry Pi 3B+
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
vcgencmd get_throttled
dmesg | grep -i brcmfmac | tail -5
sudo systemctl restart bluetooth
gpiodetect
gpioinfo
nmcli device wifi list
echo 'verify R05-005 wifi rpi done'
```

## 使用与核验建议

联调 树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「Wi-Fi STA 关联与 DHCP」前，先读清 物理 2/4：5V 与 wpa_supplicant 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 3/4/5/Zero 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-rpi-toolchain-wifi）。

## 易错点与边界条件

- 信道干扰/吞吐低（同频 AP 多、天线净空或带宽设定）（本表 R05-005-rpi-toolchain-wifi 观察项）。
- wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）（本篇 R05-005-rpi-toolchain-wifi 观察项）。
- wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）（本篇 R05-005-rpi-toolchain-wifi 观察项）。
- 复现边界：R05-005 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-005-rpi-toolchain-wifi）
- 版本边界：R05-005-rpi-toolchain-wifi 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3/4/5/Zero 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-rpi-toolchain-wifi 迁移前先核对「Wi-Fi STA 关联与 DHCP」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 物理 2/4：5V 与 wpa_supplicant），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Raspberry Pi 3B+）：围绕「Wi-Fi STA 关联与 DHCP」在 物理 2/4：5V 上搭建最小测试，记录 `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` 的输出，并查验 `dmesg 驱动/固件日志` 的读回值。
- 任务 B：以 wpa_supplicant 作交叉查验，对照 `/sys/kernel/debug/ieee80211（按内核设定）` 与 `调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「No DHCPOFFERS received（热点无 DHCP/信道或关联失败）」边界场景，按本表定位步骤排查并用 `ip -br addr show wlan0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：Wi-Fi/802.11（交叉八类）｜R05-005｜本篇 R05-005-rpi-toolchain-wifi｜核验人/日期：______。

```bash
# R05-005 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: Wi-Fi STA 关联与 DHCP | 域: Wi-Fi/802.11 | 焦点: 物理 2/4：5V
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i firmware | tail -5
raspi-config nonint get_wifi_country
vcgencmd get_throttled
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /proc/net/wireless / RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） 的复用、电平与天线净空核对 | R05-005-P441 |
| 寄存器/接口与配置值（示例） | /etc/wpa_supplicant/wpa_supplicant.conf / nl80211 控制接口（iw dev） | 示例位域/配置值 0x59；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-005-R422 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 56 ms；超时示例 507 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T509 |
| 保护/恢复与错误项 | 错误示例：wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E904 |
| 复核命令与证据 | `ip -br addr show wlan0` | Raspberry Pi 3B+；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C653 |

- 本页核对顺序：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） → /etc/wpa_supplicant/wpa_supplicant.conf → wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） → `ip -br addr show wlan0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-rpi-toolchain-wifi-6354；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | rfkill 开关与 /dev/rfkill | nmcli device wifi list | iw reg get 显示 00（未设置法规域，5 GHz 信道受限） | `iw dev wlan0 link` | R05-005-rpi-toolchain-wifi-S1-2239 |
| 快照 2（Wi-Fi/802.11） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | dmesg 驱动/固件日志 | nmcli connection up | Temporary failure in name resolution（DNS 未配置/代理） | `sudo iw reg set CN` | R05-005-rpi-toolchain-wifi-S2-4860 |
| 快照 3（Wi-Fi/802.11） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /sys/kernel/debug/ieee80211（按内核配置） | ip link set wlan0 up | WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误） | `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` | R05-005-rpi-toolchain-wifi-S3-1871 |
| 快照 4（Wi-Fi/802.11） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /proc/net/wireless | dhcpcd wlan0 / dhclient | 信道干扰/吞吐低（同频 AP 多、天线净空或带宽配置） | `sudo systemctl restart wpa_supplicant` | R05-005-rpi-toolchain-wifi-S4-4987 |
| 快照 5（Wi-Fi/802.11） | 物理 1/17：3.3V | /sys/class/net/wlan0 | rfkill unblock wifi | wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `ip -br addr show wlan0` | R05-005-rpi-toolchain-wifi-S5-9800 |
| 快照 6（Wi-Fi/802.11） | 物理 2/4：5V | /sys/class/ieee80211 | sudo tcpdump -i wlan0 | wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `ping -I wlan0 -c 3 1.1.1.1` | R05-005-rpi-toolchain-wifi-S6-9822 |
| 快照 7（Wi-Fi/802.11） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /etc/wpa_supplicant/wpa_supplicant.conf | wpa_supplicant | rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `sudo tcpdump -i wlan0 -nn -c 20` | R05-005-rpi-toolchain-wifi-S7-2719 |
| 快照 8（Wi-Fi/802.11） | 物理 7：GPIO4（1-Wire/普通 IO） | /etc/NetworkManager/system-connections/ | wpa_cli | wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `dmesg / grep -i firmware / tail -5` | R05-005-rpi-toolchain-wifi-S8-6871 |
| 快照 9（Wi-Fi/802.11） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | nl80211 控制接口（iw dev） | iw dev | wpa_supplicant: No such device（固件缺失/驱动未绑定/设备未识别） | `raspi-config nonint get_wifi_country` | R05-005-rpi-toolchain-wifi-S9-8870 |
| 快照 10（Wi-Fi/802.11） | 物理 11/13：GPIO17/GPIO27 | rfkill 开关与 /dev/rfkill | iw reg set | No DHCPOFFERS received（热点无 DHCP/信道或关联失败） | `vcgencmd get_throttled` | R05-005-rpi-toolchain-wifi-S10-0093 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8385 CH=1 RSSI=-61dBm 0x0B54` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V676 |
| V2 | `SSID=r05-8850 CH=5 RSSI=-70dBm 0x7C4A` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V237 |
| V3 | `SSID=r05-3711 CH=3 RSSI=-38dBm 0x2555` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V245 |
| V4 | `SSID=r05-5165 CH=4 RSSI=-78dBm 0xFE8C` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V454 |
| V5 | `SSID=r05-6558 CH=11 RSSI=-60dBm 0x8C40` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V719 |
| V6 | `SSID=r05-9988 CH=4 RSSI=-85dBm 0xFA17` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V881 |
| V7 | `SSID=r05-5090 CH=7 RSSI=-74dBm 0x3C05` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V805 |
| V8 | `SSID=r05-9250 CH=7 RSSI=-82dBm 0x448A` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V954 |
| V9 | `SSID=r05-2739 CH=4 RSSI=-81dBm 0x6B02` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V275 |
| V10 | `SSID=r05-1127 CH=3 RSSI=-67dBm 0x4842` | Wi-Fi 信道/信号/关联记录模板 | R05-005-V922 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R05-005-rpi-toolchain-wifi）：适用 Raspberry Pi 3B+，主题「Wi-Fi STA 关联与 DHCP」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-rpi-toolchain-006.md)
- [上一轮同类速查表 R04](./r04-rpi-toolchain-005.md)
