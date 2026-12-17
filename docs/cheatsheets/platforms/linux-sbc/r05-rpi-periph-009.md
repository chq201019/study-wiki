---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：LoRaWAN 确认帧 ACK 与重传（Raspberry Pi CM4 · R05-009）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：LoRaWAN 确认帧 ACK 与重传；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：LoRaWAN 确认帧 ACK 与重传（Raspberry Pi CM4 · R05-009）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-rpi-peripheral-lorawan

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 确认帧 ACK 与重传
- 能力口径：树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-009-rpi-peripheral-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜LoRaWAN 查明帧 ACK 与重传**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「LoRaWAN 查明帧 ACK 与重传」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本表编号 R05-009-rpi-peripheral-lorawan。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。 本篇焦点资源 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 与 /dev/spidev*（SPI 集中器，按驱动与 overlay） 用于「LoRaWAN 核实帧 ACK 与重传」的最小测试；树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先比对 ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/ 与 systemctl status chirpstack-gateway-bridge 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜LoRaWAN 校验帧 ACK 与重传**：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 7：GPIO4（1-Wire/普通 IO）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜LoRaWAN 校验帧 ACK 与重传**：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）；/dev/spidev*（SPI 集中器，按驱动与 overlay）；ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜LoRaWAN 核实帧 ACK 与重传**：chirpstack-gateway-bridge；chirpstack；代表性命令 `sudo systemctl restart bluetooth`。以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/、systemctl status chirpstack-gateway-bridge 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-009-rpi-peripheral-lorawan 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 LoRaWAN/Sub-GHz 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）；板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜LoRaWAN 查明帧 ACK 与重传**：串口权限不足 Permission denied（用户未加入 dialout 组）；MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）；/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）。先保留完整日志/错误码/退出码与时间戳，再对照 ChirpStack Gateway Bridge 设定 /etc/chirpstack-gateway-bridge/ 的回读值和 `gpiodetect` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热；Linux 主机运行 LoRaWAN 网关时先查明 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/ 与 systemctl status chirpstack-gateway-bridge。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 树莓派 3/4/5/Zero 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-009-rpi-peripheral-lorawan；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验），并对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | 控制器实例/模式寄存器（LoRaWAN 确认帧 ACK 与重传） | 网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热 | 先时钟/复位再配置；查 /dev/spidev*（SPI 集中器，按驱动与 overlay） 与 串口权限不足 Permission denied（用户未加入 dialout 组）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| /dev/spidev*（SPI 集中器，按驱动与 overlay） | 状态/错误/中断标志（LoRaWAN 确认帧 ACK 与重传） | Linux 主机运行 LoRaWAN 网关时先确认 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信 | 先时钟/复位再配置；查 ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ 与 MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | 数据/缓冲/队列接口（LoRaWAN 确认帧 ACK 与重传） | USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电 | 先时钟/复位再配置；查 ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 与 /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | 时钟/复位/引脚复用配置（LoRaWAN 确认帧 ACK 与重传） | 节点 Join 失败先看网关日志是否有上行，再核对 AppKey/DevEUI、信道与天线 | 先时钟/复位再配置；查 systemd 服务 chirpstack-gateway-bridge/chirpstack 与 chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |
| systemd 服务 chirpstack-gateway-bridge/chirpstack | 安全/校准/低功耗配置（LoRaWAN 确认帧 ACK 与重传） | 网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热 | 先时钟/复位再配置；查 MQTT 主题 gateway/+/event/+（按 Bridge 版本） 与 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）；SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 |

## 命令 / 代码片段

```bash
# R05-009 · 树莓派 3/4/5/Zero · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: Raspberry Pi CM4 | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: LoRaWAN 确认帧 ACK 与重传 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
sudo systemctl restart bluetooth
lsusb
dmesg | grep -i ch341 | tail -5
sudo systemctl status chirpstack-gateway-bridge --no-pager
journalctl -u chirpstack-gateway-bridge -n 50 --no-pager
echo 'verify R05-009 lorawan rpi done'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「LoRaWAN 校验帧 ACK 与重传」，先在实板或仿真中测试 ChirpStack Gateway Bridge 设定 /etc/chirpstack-gateway-bridge/，再对照 systemctl status chirpstack-gateway-bridge 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-rpi-peripheral-lorawan）。

## 易错点与边界条件

- 串口权限不足 Permission denied（用户未加入 dialout 组）（本篇 R05-009-rpi-peripheral-lorawan 观察项）。
- MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）（本篇 R05-009-rpi-peripheral-lorawan 观察项）。
- /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）（本表 R05-009-rpi-peripheral-lorawan 观察项）。
- 设置边界：ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/ 与 systemctl status chirpstack-gateway-bridge 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R05-009-rpi-peripheral-lorawan）
- 版本边界：R05-009-rpi-peripheral-lorawan 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-009-rpi-peripheral-lorawan 迁移前先核对「LoRaWAN 确认帧 ACK 与重传」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ 与 systemctl status chirpstack-gateway-bridge），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（Raspberry Pi CM4）：围绕「LoRaWAN 校验帧 ACK 与重传」在 ChirpStack Gateway Bridge 设定 /etc/chirpstack-gateway-bridge/ 上搭建最小复验，记录 `ip -br addr` 的输出，并复核 `dmesg/usbserial/ch341 驱动日志` 的读回值。
- 任务 B：以 systemctl status chirpstack-gateway-bridge 作交叉查验，对照 `ip -br addr 与防火墙规则` 与 `RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）` 查验电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载）」边界场景，按本篇定位步骤排查并用 `mosquitto_sub -h localhost -t 'gateway/#' -v -C 1` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-009｜本表 R05-009-rpi-peripheral-lorawan｜核验人/日期：______。

```bash
# R05-009 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: LoRaWAN 确认帧 ACK 与重传 | 域: LoRaWAN/Sub-GHz | 焦点: ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/
vcgencmd get_throttled
dmesg | grep -i brcmfmac | tail -5
sudo systemctl restart wpa_supplicant
sudo systemctl restart bluetooth
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 物理 11/13：GPIO17/GPIO27；RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） / 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的复用、电平与天线净空核对 | R05-009-P800 |
| 寄存器/接口与配置值（示例） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 / MQTT 主题 gateway/+/event/+（按 Bridge 版本） | 示例位域/配置值 0x3F；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-009-R773 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 1319 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T045 |
| 保护/恢复与错误项 | 错误示例：MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E224 |
| 复核命令与证据 | `mosquitto_sub -h localhost -t 'gateway/#' -v -C 1` | Raspberry Pi CM4；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C611 |

- 本页核对顺序：物理 11/13：GPIO17/GPIO27 → ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 → MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） → `mosquitto_sub -h localhost -t 'gateway/#' -v -C 1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-rpi-peripheral-lorawan-2414；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | 物理 11/13：GPIO17/GPIO27 | UDP 1700 Semtech packet forwarder 端口（如使用） | tcpdump -i eth0 -nn udp port 1700 | 节点 Join 失败（频段/网关信道/AppKey/天线） | `ls /dev/spidev* 2>/dev/null` | R05-009-rpi-peripheral-lorawan-S1-3740 |
| 快照 2（LoRaWAN/Sub-GHz） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | dmesg/usbserial/ch341 驱动日志 | chirpstack-gateway-bridge | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | R05-009-rpi-peripheral-lorawan-S2-6402 |
| 快照 3（LoRaWAN/Sub-GHz） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | ip -br addr 与防火墙规则 | chirpstack | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `ip -br addr` | R05-009-rpi-peripheral-lorawan-S3-0982 |
| 快照 4（LoRaWAN/Sub-GHz） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | systemctl status chirpstack-gateway-bridge | 串口权限不足 Permission denied（用户未加入 dialout 组） | `sudo tcpdump -i eth0 -nn udp port 1700 -c 20` | R05-009-rpi-peripheral-lorawan-S4-9071 |
| 快照 5（LoRaWAN/Sub-GHz） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /dev/spidev*（SPI 集中器，按驱动与 overlay） | journalctl -u chirpstack-gateway-bridge | MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | `mosquitto_sub -h localhost -t 'gateway/#' -v -C 1` | R05-009-rpi-peripheral-lorawan-S5-6471 |
| 快照 6（LoRaWAN/Sub-GHz） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | mosquitto_sub -t 'gateway/#' -v | /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `raspi-config nonint get_wifi_country` | R05-009-rpi-peripheral-lorawan-S6-8333 |
| 快照 7（LoRaWAN/Sub-GHz） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `vcgencmd get_throttled` | R05-009-rpi-peripheral-lorawan-S7-1145 |
| 快照 8（LoRaWAN/Sub-GHz） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | systemd 服务 chirpstack-gateway-bridge/chirpstack | lsusb | 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `dmesg / grep -i brcmfmac / tail -5` | R05-009-rpi-peripheral-lorawan-S8-3084 |
| 快照 9（LoRaWAN/Sub-GHz） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | MQTT 主题 gateway/+/event/+（按 Bridge 版本） | ls /dev/spidev* | 节点 Join 失败（频段/网关信道/AppKey/天线） | `sudo systemctl restart wpa_supplicant` | R05-009-rpi-peripheral-lorawan-S9-7486 |
| 快照 10（LoRaWAN/Sub-GHz） | 物理 1/17：3.3V | UDP 1700 Semtech packet forwarder 端口（如使用） | tcpdump -i eth0 -nn udp port 1700 | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `sudo systemctl restart bluetooth` | R05-009-rpi-peripheral-lorawan-S10-7849 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.1MHz SF=8 BW=125 DEVADDR=0xCDA2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V643 |
| V2 | `FREQ=863.2MHz SF=11 BW=125 DEVADDR=0x02BE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V245 |
| V3 | `FREQ=864.2MHz SF=9 BW=125 DEVADDR=0x29E4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V476 |
| V4 | `FREQ=864.6MHz SF=9 BW=125 DEVADDR=0xE602` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V050 |
| V5 | `FREQ=865.5MHz SF=7 BW=125 DEVADDR=0x76CD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V784 |
| V6 | `FREQ=864.3MHz SF=7 BW=125 DEVADDR=0x6EA5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V620 |
| V7 | `FREQ=865.2MHz SF=8 BW=125 DEVADDR=0x40AC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V004 |
| V8 | `FREQ=864.1MHz SF=7 BW=125 DEVADDR=0xD778` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V007 |
| V9 | `FREQ=863.4MHz SF=8 BW=125 DEVADDR=0x34C4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V118 |
| V10 | `FREQ=863.5MHz SF=7 BW=125 DEVADDR=0xF8A3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V891 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R05-009-rpi-peripheral-lorawan）：适用 Raspberry Pi CM4，主题「LoRaWAN 确认帧 ACK 与重传」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-rpi-periph-010.md)
- [上一轮同类速查表 R04](./r04-rpi-periph-009.md)
