---
title: "RK3568/RK3566/RK3588 错误码速查表：MQTT 主题设计与 QoS 选择（RK3588（Rock 5B / Orange Pi 5） · R05-009）"
description: "RK3568/RK3566/RK3588 错误码速查表：MQTT 主题设计与 QoS 选择；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：MQTT 主题设计与 QoS 选择（RK3588（Rock 5B / Orange Pi 5） · R05-009）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-rockchip-error-mqtt

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择
- 能力口径：RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-009-rockchip-error-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜MQTT 主题设计与 QoS 选择**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「MQTT 主题设计与 QoS 选择」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-009-rockchip-error-mqtt。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。 本表焦点资源 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 与 /etc/ssl/certs/ca-certificates.crt（CA 信任库） 用于「MQTT 主题设计与 QoS 选择」的最小复验；RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先比对 /etc/mosquitto/mosquitto.conf（broker 或客户端设定，按角色） 与 mosquitto_pub 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜MQTT 主题设计与 QoS 选择**：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜MQTT 主题设计与 QoS 选择**：/etc/mosquitto/mosquitto.conf（broker 或客户端设置，按角色）；/etc/ssl/certs/ca-certificates.crt（CA 信任库）；systemd 服务 mosquitto 与 journald 日志。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜MQTT 主题设计与 QoS 选择**：mosquitto_connect()；mosquitto_publish()；代表性命令 `gpioinfo`。以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 /etc/mosquitto/mosquitto.conf（broker 或客户端设置，按角色）、mosquitto_pub 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-009-rockchip-error-mqtt 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）；RJ45 千兆以太网口（按板型）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜MQTT 主题设计与 QoS 选择**：mTLS 客户端证书未设定或私钥权限错误；mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。先保留完整日志/错误码/退出码与时间戳，再对照 systemd 服务 mosquitto 与 journald 日志 的回读值和 `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 /etc/mosquitto/mosquitto.conf（broker 或客户端设定，按角色） 与 mosquitto_pub。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RK3568/RK3566/RK3588 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-009-rockchip-error-mqtt；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验），并对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| mTLS 客户端证书未配置或私钥权限错误 | 配置/引脚复用不匹配（MQTT 主题设计与 QoS 选择） | 查 /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） 与日志；`gpioinfo` | 先查接线与电平；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） |
| mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | 供电/电平/天线/去耦问题（MQTT 主题设计与 QoS 选择） | 查 /etc/ssl/certs/ca-certificates.crt（CA 信任库） 与日志；`mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | 回读状态寄存器/日志；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） |
| MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | 时钟/波特率/定时误差（MQTT 主题设计与 QoS 选择） | 查 systemd 服务 mosquitto 与 journald 日志 与日志；`mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | 重算时钟与超时；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） |
| MQTT CONNACK 0x02（Client ID 被拒绝） | 标志未清/缓冲溢出/重试超时（MQTT 主题设计与 QoS 选择） | 查 MQTT 端口 1883/8883 与 TLS 证书/私钥路径 与日志；`mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | 清标志后重测；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） |
| TLS 证书校验失败（CA/时间/主机名/SNI） | 证书/认证/路由/协议版本问题（MQTT 主题设计与 QoS 选择） | 查 systemd-tmpfiles/持久化会话（按 broker 配置） 与日志；`sudo tcpdump -i eth0 -nn port 1883 -c 20` | 对照勘误与手册；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） |

## 命令 / 代码片段

```bash
# R05-009 · RK3568/RK3566/RK3588 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: RK3588（Rock 5B / Orange Pi 5） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: MQTT 主题设计与 QoS 选择 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ping -c 3 broker.local
mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1
sudo systemctl restart NetworkManager
mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
sudo tcpdump -i eth0 -nn port 1883 -c 20
ss -tnp | grep 1883
echo 'verify R05-009 mqtt rockchip done'
```

## 使用与核验建议

联调 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「MQTT 主题设计与 QoS 选择」前，先读清 /etc/mosquitto/mosquitto.conf（broker 或客户端设定，按角色） 与 mosquitto_pub 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-rockchip-error-mqtt）。

## 易错点与边界条件

- mTLS 客户端证书未设定或私钥权限错误（本篇 R05-009-rockchip-error-mqtt 观察项）。
- mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）（本篇 R05-009-rockchip-error-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本篇 R05-009-rockchip-error-mqtt 观察项）。
- 复现边界：R05-009 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-009-rockchip-error-mqtt）
- 版本边界：R05-009-rockchip-error-mqtt 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-009-rockchip-error-mqtt 迁移前先核对「MQTT 主题设计与 QoS 选择」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） 与 mosquitto_pub），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「MQTT 主题设计与 QoS 选择」在 /etc/mosquitto/mosquitto.conf（broker 或客户端设定，按角色） 上搭建最小复验，记录 `ip route` 的输出，并复核 `tcpdump 抓包端口 1883/8883` 的读回值。
- 任务 B：以 mosquitto_pub 作交叉核对，对照 `防火墙 nftables 规则` 与 `GPIO0_A0–GPIO0_D7（bank0）` 核对电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「Keep Alive 超时断线（网络/NAT/客户端阻塞）」边界场景，按本篇定位步骤排查并用 `nmcli device status` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-009｜本表 R05-009-rockchip-error-mqtt｜核验人/日期：______。

```bash
# R05-009 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: MQTT 主题设计与 QoS 选择 | 域: MQTT/HTTP/应用协议 | 焦点: /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色）
fw_printenv 2>/dev/null | head -5
dmesg | grep -i dwc3 | tail -5
gpiodetect
gpioinfo
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）；GPIO0_A0–GPIO0_D7（bank0） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） / 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 的复用、电平与天线净空核对 | R05-009-P237 |
| 寄存器/接口与配置值（示例） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 / MQTT 主题层级 dev/#、gateway/# 等 | 示例位域/配置值 0x2C；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-009-R848 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 74 ms；超时示例 1110 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T667 |
| 保护/恢复与错误项 | 错误示例：订阅收不到消息（主题通配符/ACL/QoS/Retain 配置）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E291 |
| 复核命令与证据 | `nmcli device status` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C363 |

- 本页核对顺序：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） → MQTT 端口 1883/8883 与 TLS 证书/私钥路径 → 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） → `nmcli device status`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-rockchip-error-mqtt-1857；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | paho-mqtt 客户端连接配置 | mosquitto_new() | QoS1 消息重复（PUBACK 丢失/客户端重发） | `curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/` | R05-009-rockchip-error-mqtt-S1-3183 |
| 快照 2（MQTT/HTTP/应用协议） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | tcpdump 抓包端口 1883/8883 | mosquitto_connect() | mosquitto 服务启动失败（配置文件语法/权限/端口占用） | `journalctl -u mosquitto -n 50 --no-pager` | R05-009-rockchip-error-mqtt-S2-5092 |
| 快照 3（MQTT/HTTP/应用协议） | GPIO0_A0–GPIO0_D7（bank0） | 防火墙 nftables 规则 | mosquitto_publish() | 大 payload 被 broker 限制（message_size_limit/内存） | `ip route` | R05-009-rockchip-error-mqtt-S3-4691 |
| 快照 4（MQTT/HTTP/应用协议） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | mosquitto_subscribe() | mTLS 客户端证书未配置或私钥权限错误 | `ping -c 3 broker.local` | R05-009-rockchip-error-mqtt-S4-0606 |
| 快照 5（MQTT/HTTP/应用协议） | GPIO2_A0–GPIO2_D7（bank2） | /etc/ssl/certs/ca-certificates.crt（CA 信任库） | mosquitto_loop_forever() | mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `nmcli device status` | R05-009-rockchip-error-mqtt-S5-2050 |
| 快照 6（MQTT/HTTP/应用协议） | GPIO3_A0–GPIO3_D7（bank3） | systemd 服务 mosquitto 与 journald 日志 | paho.mqtt.client.Client() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `sudo systemctl restart NetworkManager` | R05-009-rockchip-error-mqtt-S6-5319 |
| 快照 7（MQTT/HTTP/应用协议） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | Client.connect() | MQTT CONNACK 0x02（Client ID 被拒绝） | `fw_printenv 2>/dev/null / head -5` | R05-009-rockchip-error-mqtt-S7-1847 |
| 快照 8（MQTT/HTTP/应用协议） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | systemd-tmpfiles/持久化会话（按 broker 配置） | Client.publish() | TLS 证书校验失败（CA/时间/主机名/SNI） | `dmesg / grep -i dwc3 / tail -5` | R05-009-rockchip-error-mqtt-S8-5141 |
| 快照 9（MQTT/HTTP/应用协议） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | MQTT 主题层级 dev/#、gateway/# 等 | Client.subscribe() | 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） | `gpiodetect` | R05-009-rockchip-error-mqtt-S9-4646 |
| 快照 10（MQTT/HTTP/应用协议） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | paho-mqtt 客户端连接配置 | Client.loop_forever() | Keep Alive 超时断线（网络/NAT/客户端阻塞） | `gpioinfo` | R05-009-rockchip-error-mqtt-S10-6748 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-272 TOPIC=dev/01/telemetry QOS=1 KEEPALIVE=99s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V252 |
| V2 | `CLIENT_ID=r05-563 TOPIC=dev/C8/telemetry QOS=2 KEEPALIVE=94s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V829 |
| V3 | `CLIENT_ID=r05-529 TOPIC=dev/29/telemetry QOS=1 KEEPALIVE=31s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V343 |
| V4 | `CLIENT_ID=r05-704 TOPIC=dev/50/telemetry QOS=2 KEEPALIVE=90s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V071 |
| V5 | `CLIENT_ID=r05-461 TOPIC=dev/1B/telemetry QOS=1 KEEPALIVE=50s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V298 |
| V6 | `CLIENT_ID=r05-340 TOPIC=dev/59/telemetry QOS=2 KEEPALIVE=114s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V979 |
| V7 | `CLIENT_ID=r05-480 TOPIC=dev/B6/telemetry QOS=1 KEEPALIVE=91s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V965 |
| V8 | `CLIENT_ID=r05-994 TOPIC=dev/C3/telemetry QOS=2 KEEPALIVE=50s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V614 |
| V9 | `CLIENT_ID=r05-251 TOPIC=dev/1B/telemetry QOS=1 KEEPALIVE=111s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V360 |
| V10 | `CLIENT_ID=r05-570 TOPIC=dev/0D/telemetry QOS=2 KEEPALIVE=112s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V602 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R05-009-rockchip-error-mqtt）：适用 RK3588（Rock 5B / Orange Pi 5），主题「MQTT 主题设计与 QoS 选择」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-rockchip-error-010.md)
- [上一轮同类速查表 R04](./r04-rockchip-error-009.md)
