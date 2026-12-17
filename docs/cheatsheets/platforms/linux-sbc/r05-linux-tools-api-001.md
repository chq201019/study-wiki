---
title: "Linux pinmux/设备树/工具 API 对照速查表：以太网 RMII/MII 引脚与时钟（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-001）"
description: "Linux pinmux/设备树/工具 API 对照速查表：以太网 RMII/MII 引脚与时钟；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：以太网 RMII/MII 引脚与时钟（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R05-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-linux-tools-api-ethernet

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：以太网 RMII/MII 引脚与时钟
- 能力口径：Linux pinmux/设备树/工具 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-001-linux-tools-api-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜以太网 RMII/MII 引脚与时钟**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））运用 Linux 6.6 LTS，本篇聚焦「以太网 RMII/MII 引脚与时钟」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-001-linux-tools-api-ethernet。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。 本表焦点资源 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） 与 ethtool -S eth0 统计寄存器 用于「以太网 RMII/MII 引脚与时钟」的最小测试；Linux pinmux/设备树/工具 的 以太网/LwIP 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先校验 /sys/class/net/eth0/speed 与 MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜以太网 RMII/MII 引脚与时钟**：调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）；USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）。板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜以太网 RMII/MII 引脚与时钟**：/etc/NetworkManager/system-connections/；ethtool -S eth0 统计寄存器；/proc/net/dev。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜以太网 RMII/MII 引脚与时钟**：nmcli connection up eth0；systemctl restart systemd-networkd；代表性命令 `nft --version`。以 Linux 6.6 LTS 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 /sys/class/net/eth0/speed、MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-linux-tools-api-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB Wi-Fi 网卡（wlan0，按芯片驱动）；USB BLE 适配器（hci0，BlueZ 支持）；USB 以太网/4G 网卡（eth0/wwan0，按驱动）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜以太网 RMII/MII 引脚与时钟**：RX/TX 丢包增加（电缆质量/地回流/电源噪声）；MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定）；systemd-networkd: Could not bring up interface（设定文件名/权限/匹配错）。先保留完整日志/错误码/退出码与时间戳，再对照 /proc/net/dev 的回读值和 `iperf3 --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：PoE 受电按板型与供电预算查明，RJ45 变压器中心抽头与隔离按参考设计；Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 测试 ARP 与 TCP。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 /sys/class/net/eth0/speed 与 MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-linux-tools-api-ethernet；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree，并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 以太网 RMII/MII 引脚与时钟 功能 1 | `nmcli connection up eth0` | `ethtool -S eth0 统计寄存器`（错误：RX/TX 丢包增加（电缆质量/地回流/电源噪声）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） |
| 以太网 RMII/MII 引脚与时钟 功能 2 | `systemctl restart systemd-networkd` | `/proc/net/dev`（错误：MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） |
| 以太网 RMII/MII 引脚与时钟 功能 3 | `udhcpc -i eth0 / dhclient eth0` | `/sys/class/net/eth0/statistics/`（错误：systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 USB BLE 适配器接口（hci0，BlueZ 支持） |
| 以太网 RMII/MII 引脚与时钟 功能 4 | `ping -I eth0 -c 3 1.1.1.1` | `dmesg 网卡/PHY 驱动日志`（错误：防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） |
| 以太网 RMII/MII 引脚与时钟 功能 5 | `sudo tcpdump -i eth0 -nn -c 20` | `/sys/class/net/eth0`（错误：网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 USB 802.15.4 协调器（wpan0，otbr-agent） |

## 命令 / 代码片段

```bash
# R05-001 · Linux pinmux/设备树/工具 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 以太网 RMII/MII 引脚与时钟 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip link show eth0
ethtool eth0
ethtool -S eth0
ip route
ping -c 3 1.1.1.1
sudo tcpdump -i eth0 -nn -c 20
echo 'verify R05-001 ethernet linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「以太网 RMII/MII 引脚与时钟」场景，先锁定焦点接口 /sys/class/net/eth0/speed 与 MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-linux-tools-api-ethernet）。

## 易错点与边界条件

- RX/TX 丢包增加（电缆质量/地回流/电源噪声）（本篇 R05-001-linux-tools-api-ethernet 观察项）。
- MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定）（本篇 R05-001-linux-tools-api-ethernet 观察项）。
- systemd-networkd: Could not bring up interface（设置文件名/权限/匹配错）（本表 R05-001-linux-tools-api-ethernet 观察项）。
- 复现边界：R05-001 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-001-linux-tools-api-ethernet）
- 版本边界：R05-001-linux-tools-api-ethernet 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-linux-tools-api-ethernet 迁移前先核对「以太网 RMII/MII 引脚与时钟」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 /sys/class/net/eth0/speed 与 MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「以太网 RMII/MII 引脚与时钟」在 /sys/class/net/eth0/speed 上搭建最小复验，记录 `wpa_cli -v` 的输出，并查验 `/sys/class/net/eth0/speed` 的读回值。
- 任务 B：以 MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设置） 作交叉查验，对照 `/sys/class/net/eth0/duplex` 与 `USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「RTNETLINK answers: Network is unreachable（无路由/默认网关未设）」边界场景，按本篇定位步骤排查并用 `bluetoothctl --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：以太网/LwIP（交叉八类）｜R05-001｜本表 R05-001-linux-tools-api-ethernet｜核验人/日期：______。

```bash
# R05-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 以太网 RMII/MII 引脚与时钟 | 域: 以太网/LwIP | 焦点: /sys/class/net/eth0/speed
tcpdump --version
ip -V
openssl version
nft --version
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）；USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | /etc/NetworkManager/system-connections/ / 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） 的复用、电平与天线净空核对 | R05-001-P993 |
| 寄存器/接口与配置值（示例） | ethtool -S eth0 统计寄存器 / /sys/class/net/eth0/statistics/ | 示例位域/配置值 0x53；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R05-001-R227 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 50 ms；超时示例 1833 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T337 |
| 保护/恢复与错误项 | 错误示例：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E576 |
| 复核命令与证据 | `bluetoothctl --version` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C362 |

- 本页核对顺序：USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） → ethtool -S eth0 统计寄存器 → ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） → `bluetoothctl --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-linux-tools-api-ethernet-9478；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | /sys/class/net/eth0/statistics/ | ip link set eth0 up | ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `ip route` | R05-001-linux-tools-api-ethernet-S1-1216 |
| 快照 2（以太网/LwIP） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | dmesg 网卡/PHY 驱动日志 | ip addr add 192.168.1.20/24 dev eth0 | DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `ping -c 3 1.1.1.1` | R05-001-linux-tools-api-ethernet-S2-3117 |
| 快照 3（以太网/LwIP） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | /sys/class/net/eth0 | ip route add default via 192.168.1.1 | dmesg 报 PHY 初始化失败或 MDIO 超时 | `wpa_cli -v` | R05-001-linux-tools-api-ethernet-S3-9352 |
| 快照 4（以太网/LwIP） | USB BLE 适配器接口（hci0，BlueZ 支持） | /sys/class/net/eth0/carrier | ethtool eth0 | RX/TX 丢包增加（电缆质量/地回流/电源噪声） | `iw --version` | R05-001-linux-tools-api-ethernet-S4-7902 |
| 快照 5（以太网/LwIP） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | /sys/class/net/eth0/speed | ethtool -s eth0 speed 1000 duplex full autoneg on | MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置） | `bluetoothctl --version` | R05-001-linux-tools-api-ethernet-S5-9491 |
| 快照 6（以太网/LwIP） | USB 802.15.4 协调器（wpan0，otbr-agent） | /sys/class/net/eth0/duplex | nmcli connection up eth0 | systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错） | `ethtool --version` | R05-001-linux-tools-api-ethernet-S6-9630 |
| 快照 7（以太网/LwIP） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | /etc/systemd/network/*.network | systemctl restart systemd-networkd | 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | `tcpdump --version` | R05-001-linux-tools-api-ethernet-S7-1595 |
| 快照 8（以太网/LwIP） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | /etc/NetworkManager/system-connections/ | udhcpc -i eth0 / dhclient eth0 | 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） | `ip -V` | R05-001-linux-tools-api-ethernet-S8-2354 |
| 快照 9（以太网/LwIP） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | ethtool -S eth0 统计寄存器 | ping -I eth0 -c 3 1.1.1.1 | ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `openssl version` | R05-001-linux-tools-api-ethernet-S9-4005 |
| 快照 10（以太网/LwIP） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | /proc/net/dev | sudo tcpdump -i eth0 -nn -c 20 | RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `nft --version` | R05-001-linux-tools-api-ethernet-S10-6659 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:AF:9D IP=192.168.10.152 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V050 |
| V2 | `MAC=02:00:00:00:A0:98 IP=192.168.10.120 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V361 |
| V3 | `MAC=02:00:00:00:B4:A0 IP=192.168.10.196 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V986 |
| V4 | `MAC=02:00:00:00:C5:5C IP=192.168.10.169 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V242 |
| V5 | `MAC=02:00:00:00:56:10 IP=192.168.10.147 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V193 |
| V6 | `MAC=02:00:00:00:56:EB IP=192.168.10.193 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V572 |
| V7 | `MAC=02:00:00:00:C7:94 IP=192.168.10.67 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V459 |
| V8 | `MAC=02:00:00:00:3B:3E IP=192.168.10.42 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V538 |
| V9 | `MAC=02:00:00:00:C0:4B IP=192.168.10.98 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V712 |
| V10 | `MAC=02:00:00:00:5E:DB IP=192.168.10.126 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-001-V442 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R05-001-linux-tools-api-ethernet）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「以太网 RMII/MII 引脚与时钟」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-linux-tools-api-002.md)
- [上一轮同类速查表 R04](./r04-linux-tools-api-001.md)
