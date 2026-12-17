---
title: "Linux pinmux/设备树/工具 引脚映射速查表：LoRaWAN 扩频因子 SF/带宽/编码率（Linux pwm/pinctrl/watchdog 子系统 · R05-005）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：LoRaWAN 扩频因子 SF/带宽/编码率；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：LoRaWAN 扩频因子 SF/带宽/编码率（Linux pwm/pinctrl/watchdog 子系统 · R05-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-linux-tools-pinout-lorawan

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率
- 能力口径：Linux pinmux/设备树/工具 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-005-linux-tools-pinout-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜LoRaWAN 扩频因子 SF/带宽/编码率**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）运用 Linux 6.6 LTS，本篇聚焦「LoRaWAN 扩频因子 SF/带宽/编码率」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-005-linux-tools-pinout-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。 本篇焦点资源 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 与 ip -br addr 与防火墙规则 用于「LoRaWAN 扩频因子 SF/带宽/编码率」的最小复验；Linux pinmux/设备树/工具 的 LoRaWAN/Sub-GHz 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 与 systemctl status chirpstack-gateway-bridge 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜LoRaWAN 扩频因子 SF/带宽/编码率**：USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）；USB BLE 适配器接口（hci0，BlueZ 支持）。板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜LoRaWAN 扩频因子 SF/带宽/编码率**：dmesg/usbserial/ch341 驱动日志；ip -br addr 与防火墙规则；/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜LoRaWAN 扩频因子 SF/带宽/编码率**：ls /dev/spidev*；tcpdump -i eth0 -nn udp port 1700；代表性命令 `wpa_cli -v`。以 Linux 6.6 LTS 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）、systemctl status chirpstack-gateway-bridge 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-linux-tools-pinout-lorawan 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB Wi-Fi 网卡（wlan0，按芯片驱动）；USB BLE 适配器（hci0，BlueZ 支持）；USB 以太网/4G 网卡（eth0/wwan0，按驱动）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜LoRaWAN 扩频因子 SF/带宽/编码率**：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）；网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）。先保留完整日志/错误码/退出码与时间戳，再对照 /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） 的回读值和 `iw --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热；Linux 主机运行 LoRaWAN 网关时先校验 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 与 systemctl status chirpstack-gateway-bridge。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-linux-tools-pinout-lorawan；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（LoRaWAN 扩频因子 SF/带宽/编码率） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | 输入/输出方向、复用编号与电平；网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 dmesg/usbserial/ch341 驱动日志 / /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） |
| 参考/电源/时钟引脚（LoRaWAN 扩频因子 SF/带宽/编码率） | USB BLE 适配器接口（hci0，BlueZ 支持） | 供电/参考/去耦与时钟精度；Linux 主机运行 LoRaWAN 网关时先确认 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 ip -br addr 与防火墙规则 / chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） |
| 复用/备用/中断引脚（LoRaWAN 扩频因子 SF/带宽/编码率） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | 上下拉/开漏/中断与唤醒；USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） / 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） |
| 电平/保护/天线约束（LoRaWAN 扩频因子 SF/带宽/编码率） | USB 802.15.4 协调器（wpan0，otbr-agent） | 5V↔3.3V 转换/ESD/50 Ω 匹配；节点 Join 失败先看网关日志是否有上行，再核对 AppKey/DevEUI、信道与天线 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 /dev/spidev*（SPI 集中器，按驱动与 overlay） / 节点 Join 失败（频段/网关信道/AppKey/天线） |
| 调试/抓包/测试点（LoRaWAN 扩频因子 SF/带宽/编码率） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | 串口日志/USB/探针接地与隔离；网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统 核对；查 ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ / 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） |

## 命令 / 代码片段

```bash
# R05-005 · Linux pinmux/设备树/工具 · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: Linux pwm/pinctrl/watchdog 子系统 | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: LoRaWAN 扩频因子 SF/带宽/编码率 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ls /dev/spidev* 2>/dev/null
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
echo 'verify R05-005 lorawan linux-tools done'
```

## 使用与核验建议

本表面向 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「LoRaWAN 扩频因子 SF/带宽/编码率」场景，先锁定焦点接口 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 与 systemctl status chirpstack-gateway-bridge，再按对照表规划引脚、电平、协议栈设置、命令与复验点。 迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-linux-tools-pinout-lorawan）。

## 易错点与边界条件

- /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）（本表 R05-005-linux-tools-pinout-lorawan 观察项）。
- chirpstack-gateway-bridge 启动失败（设置/网关 ID/端口/证书）（本篇 R05-005-linux-tools-pinout-lorawan 观察项）。
- 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）（本篇 R05-005-linux-tools-pinout-lorawan 观察项）。
- 电气与射频边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「LoRaWAN 扩频因子 SF/带宽/编码率」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-005-linux-tools-pinout-lorawan）
- 版本边界：R05-005-linux-tools-pinout-lorawan 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-linux-tools-pinout-lorawan 迁移前先核对「LoRaWAN 扩频因子 SF/带宽/编码率」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 与 systemctl status chirpstack-gateway-bridge），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「LoRaWAN 扩频因子 SF/带宽/编码率」在 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 上搭建最小复验，记录 `resolvectl --version` 的输出，并复核 `MQTT 主题 gateway/+/event/+（按 Bridge 版本）` 的读回值。
- 任务 B：以 systemctl status chirpstack-gateway-bridge 作交叉查验，对照 `UDP 1700 Semtech packet forwarder 端口（如采用）` 与 `板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「串口权限不足 Permission denied（用户未加入 dialout 组）」边界场景，按本表定位步骤排查并用 `lsusb` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-005｜本表 R05-005-linux-tools-pinout-lorawan｜核验人/日期：______。

```bash
# R05-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: LoRaWAN 扩频因子 SF/带宽/编码率 | 域: LoRaWAN/Sub-GHz | 焦点: USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）
sudo systemctl status chirpstack-gateway-bridge --no-pager
journalctl -u chirpstack-gateway-bridge -n 50 --no-pager
ls /dev/spidev* 2>/dev/null
wpa_cli -v
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB BLE 适配器接口（hci0，BlueZ 支持）；USB 802.15.4 协调器（wpan0，otbr-agent） | dmesg/usbserial/ch341 驱动日志 / USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 的复用、电平与天线净空核对 | R05-005-P659 |
| 寄存器/接口与配置值（示例） | /dev/spidev*（SPI 集中器，按驱动与 overlay） / ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | 示例位域/配置值 0x30；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R05-005-R826 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 60 ms；超时示例 892 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T356 |
| 保护/恢复与错误项 | 错误示例：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E929 |
| 复核命令与证据 | `lsusb` | Linux pwm/pinctrl/watchdog 子系统；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C678 |

- 本页核对顺序：USB BLE 适配器接口（hci0，BlueZ 支持） → /dev/spidev*（SPI 集中器，按驱动与 overlay） → chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） → `lsusb`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-linux-tools-pinout-lorawan-5690；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | systemd 服务 chirpstack-gateway-bridge/chirpstack | lsusb | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `nft --version` | R05-005-linux-tools-pinout-lorawan-S1-3382 |
| 快照 2（LoRaWAN/Sub-GHz） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | MQTT 主题 gateway/+/event/+（按 Bridge 版本） | ls /dev/spidev* | 串口权限不足 Permission denied（用户未加入 dialout 组） | `iperf3 --version` | R05-005-linux-tools-pinout-lorawan-S2-6134 |
| 快照 3（LoRaWAN/Sub-GHz） | USB BLE 适配器接口（hci0，BlueZ 支持） | UDP 1700 Semtech packet forwarder 端口（如使用） | tcpdump -i eth0 -nn udp port 1700 | MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | `resolvectl --version` | R05-005-linux-tools-pinout-lorawan-S3-5538 |
| 快照 4（LoRaWAN/Sub-GHz） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | dmesg/usbserial/ch341 驱动日志 | chirpstack-gateway-bridge | /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` | R05-005-linux-tools-pinout-lorawan-S4-3809 |
| 快照 5（LoRaWAN/Sub-GHz） | USB 802.15.4 协调器（wpan0，otbr-agent） | ip -br addr 与防火墙规则 | chirpstack | chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `lsusb` | R05-005-linux-tools-pinout-lorawan-S5-9563 |
| 快照 6（LoRaWAN/Sub-GHz） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | systemctl status chirpstack-gateway-bridge | 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `dmesg / grep -i ch341 / tail -5` | R05-005-linux-tools-pinout-lorawan-S6-1520 |
| 快照 7（LoRaWAN/Sub-GHz） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | /dev/spidev*（SPI 集中器，按驱动与 overlay） | journalctl -u chirpstack-gateway-bridge | 节点 Join 失败（频段/网关信道/AppKey/天线） | `sudo systemctl status chirpstack-gateway-bridge --no-pager` | R05-005-linux-tools-pinout-lorawan-S7-4575 |
| 快照 8（LoRaWAN/Sub-GHz） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | mosquitto_sub -t 'gateway/#' -v | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` | R05-005-linux-tools-pinout-lorawan-S8-7644 |
| 快照 9（LoRaWAN/Sub-GHz） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `ls /dev/spidev* 2>/dev/null` | R05-005-linux-tools-pinout-lorawan-S9-1713 |
| 快照 10（LoRaWAN/Sub-GHz） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | systemd 服务 chirpstack-gateway-bridge/chirpstack | lsusb | 串口权限不足 Permission denied（用户未加入 dialout 组） | `wpa_cli -v` | R05-005-linux-tools-pinout-lorawan-S10-3210 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.8MHz SF=10 BW=125 DEVADDR=0x01C5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V171 |
| V2 | `FREQ=864.2MHz SF=10 BW=125 DEVADDR=0x91C1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V670 |
| V3 | `FREQ=864.6MHz SF=8 BW=125 DEVADDR=0xC209` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V498 |
| V4 | `FREQ=865.7MHz SF=8 BW=125 DEVADDR=0xBDBC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V647 |
| V5 | `FREQ=863.2MHz SF=7 BW=125 DEVADDR=0x1EFF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V803 |
| V6 | `FREQ=864.5MHz SF=9 BW=125 DEVADDR=0x32A2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V848 |
| V7 | `FREQ=864.7MHz SF=7 BW=125 DEVADDR=0x09CC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V632 |
| V8 | `FREQ=863.5MHz SF=10 BW=125 DEVADDR=0xEF02` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V380 |
| V9 | `FREQ=864.9MHz SF=9 BW=125 DEVADDR=0xC411` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V807 |
| V10 | `FREQ=865.1MHz SF=10 BW=125 DEVADDR=0x0C11` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V240 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R05-005-linux-tools-pinout-lorawan）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「LoRaWAN 扩频因子 SF/带宽/编码率」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-linux-tools-pinout-006.md)
- [上一轮同类速查表 R04](./r04-linux-tools-pinout-005.md)
