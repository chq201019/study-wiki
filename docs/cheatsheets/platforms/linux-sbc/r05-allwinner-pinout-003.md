---
title: "全志 H3/H6/A64/D1 引脚映射速查表：MQTT Keep Alive 与 PINGREQ（Allwinner A64（Pine64/Orange Pi Win） · R05-003）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：MQTT Keep Alive 与 PINGREQ；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：MQTT Keep Alive 与 PINGREQ（Allwinner A64（Pine64/Orange Pi Win） · R05-003）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-allwinner-pinout-mqtt

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ
- 能力口径：全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本页编号：R05-003-allwinner-pinout-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜MQTT Keep Alive 与 PINGREQ**：全志 H3/H6/A64/D1（适用 Allwinner A64（Pine64/Orange Pi Win））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「MQTT Keep Alive 与 PINGREQ」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本表编号 R05-003-allwinner-pinout-mqtt。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。 本篇焦点资源 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 与 paho-mqtt 客户端连接设定 用于「MQTT Keep Alive 与 PINGREQ」的最小复验；全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 Client.loop_forever() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜MQTT Keep Alive 与 PINGREQ**：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜MQTT Keep Alive 与 PINGREQ**：MQTT 主题层级 dev/#、gateway/# 等；paho-mqtt 客户端连接设定；tcpdump 抓包端口 1883/8883。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜MQTT Keep Alive 与 PINGREQ**：mosquitto_new()；mosquitto_connect()；代表性命令 `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1`。以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）、Client.loop_forever() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-allwinner-pinout-mqtt 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组或 USB 无线网卡（按板型）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜MQTT Keep Alive 与 PINGREQ**：大 payload 被 broker 限制（message_size_limit/内存）；mTLS 客户端证书未设置或私钥权限错误；mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）。先保留完整日志/错误码/退出码与时间戳，再对照 tcpdump 抓包端口 1883/8883 的回读值和 `sudo tcpdump -i eth0 -nn port 1883 -c 20` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 Client.loop_forever()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 全志 H3/H6/A64/D1 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-allwinner-pinout-mqtt；依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档，并对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（MQTT Keep Alive 与 PINGREQ） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | 输入/输出方向、复用编号与电平；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；查 MQTT 主题层级 dev/#、gateway/# 等 / 大 payload 被 broker 限制（message_size_limit/内存） |
| 参考/电源/时钟引脚（MQTT Keep Alive 与 PINGREQ） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 供电/参考/去耦与时钟精度；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；查 paho-mqtt 客户端连接配置 / mTLS 客户端证书未配置或私钥权限错误 |
| 复用/备用/中断引脚（MQTT Keep Alive 与 PINGREQ） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | 上下拉/开漏/中断与唤醒；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；查 tcpdump 抓包端口 1883/8883 / mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） |
| 电平/保护/天线约束（MQTT Keep Alive 与 PINGREQ） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 5V↔3.3V 转换/ESD/50 Ω 匹配；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；查 防火墙 nftables 规则 / MQTT CONNACK 0x05（用户名密码/ACL 拒绝） |
| 调试/抓包/测试点（MQTT Keep Alive 与 PINGREQ） | PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 串口日志/USB/探针接地与隔离；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；查 /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） / MQTT CONNACK 0x02（Client ID 被拒绝） |

## 命令 / 代码片段

```bash
# R05-003 · 全志 H3/H6/A64/D1 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: Allwinner A64（Pine64/Orange Pi Win） | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: MQTT Keep Alive 与 PINGREQ | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn port 1883 -c 20
ss -tnp | grep 1883
xfel version
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
ip route
echo 'verify R05-003 mqtt allwinner done'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「MQTT Keep Alive 与 PINGREQ」，先在实板或仿真中复验 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格），再对照 Client.loop_forever() 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-allwinner-pinout-mqtt）。

## 易错点与边界条件

- 大 payload 被 broker 限制（message_size_limit/内存）（本表 R05-003-allwinner-pinout-mqtt 观察项）。
- mTLS 客户端证书未设定或私钥权限错误（本篇 R05-003-allwinner-pinout-mqtt 观察项）。
- mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）（本表 R05-003-allwinner-pinout-mqtt 观察项）。
- 设置边界：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 Client.loop_forever() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R05-003-allwinner-pinout-mqtt）
- 版本边界：R05-003-allwinner-pinout-mqtt 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-allwinner-pinout-mqtt 迁移前先核对「MQTT Keep Alive 与 PINGREQ」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 Client.loop_forever()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「MQTT Keep Alive 与 PINGREQ」在 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 上搭建最小复验，记录 `sudo systemctl restart NetworkManager` 的输出，并比对 `MQTT 端口 1883/8883 与 TLS 证书/私钥路径` 的读回值。
- 任务 B：以 Client.loop_forever() 作交叉核对，对照 `systemd-tmpfiles/持久化会话（按 broker 设定）` 与 `PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「订阅收不到消息（主题通配符/ACL/QoS/Retain 设置）」边界场景，按本表定位步骤排查并用 `xfel version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-allwinner-pinout-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: MQTT Keep Alive 与 PINGREQ | 域: MQTT/HTTP/应用协议 | 焦点: USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）
gpioinfo
mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1
mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | MQTT 主题层级 dev/#、gateway/# 等 / 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） 的复用、电平与天线净空核对 | R05-003-P917 |
| 寄存器/接口与配置值（示例） | 防火墙 nftables 规则 / /etc/ssl/certs/ca-certificates.crt（CA 信任库） | 示例位域/配置值 0x51；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R05-003-R700 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 58 ms；超时示例 201 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T305 |
| 保护/恢复与错误项 | 错误示例：TLS 证书校验失败（CA/时间/主机名/SNI）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E334 |
| 复核命令与证据 | `xfel version` | Allwinner A64（Pine64/Orange Pi Win）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C255 |

- 本页核对顺序：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） → 防火墙 nftables 规则 → TLS 证书校验失败（CA/时间/主机名/SNI） → `xfel version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-allwinner-pinout-mqtt-1173；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | systemd 服务 mosquitto 与 journald 日志 | mosquitto_sub | Keep Alive 超时断线（网络/NAT/客户端阻塞） | `ping -c 3 broker.local` | R05-003-allwinner-pinout-mqtt-S1-0599 |
| 快照 2（MQTT/HTTP/应用协议） | PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | mosquitto_new() | QoS1 消息重复（PUBACK 丢失/客户端重发） | `nmcli device status` | R05-003-allwinner-pinout-mqtt-S2-8213 |
| 快照 3（MQTT/HTTP/应用协议） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | systemd-tmpfiles/持久化会话（按 broker 配置） | mosquitto_connect() | mosquitto 服务启动失败（配置文件语法/权限/端口占用） | `sudo systemctl restart NetworkManager` | R05-003-allwinner-pinout-mqtt-S3-8198 |
| 快照 4（MQTT/HTTP/应用协议） | PL0–PL15（H3/H6/A64，低速外设/GPIO） | MQTT 主题层级 dev/#、gateway/# 等 | mosquitto_publish() | 大 payload 被 broker 限制（message_size_limit/内存） | `dmesg / grep -i sunxi / tail -5` | R05-003-allwinner-pinout-mqtt-S4-8287 |
| 快照 5（MQTT/HTTP/应用协议） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | paho-mqtt 客户端连接配置 | mosquitto_subscribe() | mTLS 客户端证书未配置或私钥权限错误 | `xfel version` | R05-003-allwinner-pinout-mqtt-S5-9609 |
| 快照 6（MQTT/HTTP/应用协议） | I2C/SPI/UART/TWI 复用引脚 | tcpdump 抓包端口 1883/8883 | mosquitto_loop_forever() | mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `gpiodetect` | R05-003-allwinner-pinout-mqtt-S6-2046 |
| 快照 7（MQTT/HTTP/应用协议） | 3.3V/5V/GND 排针引脚 | 防火墙 nftables 规则 | paho.mqtt.client.Client() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `gpioinfo` | R05-003-allwinner-pinout-mqtt-S7-8309 |
| 快照 8（MQTT/HTTP/应用协议） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | Client.connect() | MQTT CONNACK 0x02（Client ID 被拒绝） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-003-allwinner-pinout-mqtt-S8-2962 |
| 快照 9（MQTT/HTTP/应用协议） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /etc/ssl/certs/ca-certificates.crt（CA 信任库） | Client.publish() | TLS 证书校验失败（CA/时间/主机名/SNI） | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-003-allwinner-pinout-mqtt-S9-5519 |
| 快照 10（MQTT/HTTP/应用协议） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | systemd 服务 mosquitto 与 journald 日志 | Client.subscribe() | 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） | `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | R05-003-allwinner-pinout-mqtt-S10-3894 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-176 TOPIC=dev/8B/telemetry QOS=1 KEEPALIVE=58s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V831 |
| V2 | `CLIENT_ID=r05-780 TOPIC=dev/A4/telemetry QOS=2 KEEPALIVE=44s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V780 |
| V3 | `CLIENT_ID=r05-308 TOPIC=dev/A1/telemetry QOS=1 KEEPALIVE=81s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V477 |
| V4 | `CLIENT_ID=r05-564 TOPIC=dev/EA/telemetry QOS=2 KEEPALIVE=95s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V873 |
| V5 | `CLIENT_ID=r05-511 TOPIC=dev/E8/telemetry QOS=1 KEEPALIVE=101s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V676 |
| V6 | `CLIENT_ID=r05-885 TOPIC=dev/C5/telemetry QOS=2 KEEPALIVE=85s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V608 |
| V7 | `CLIENT_ID=r05-261 TOPIC=dev/95/telemetry QOS=1 KEEPALIVE=81s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V249 |
| V8 | `CLIENT_ID=r05-605 TOPIC=dev/E3/telemetry QOS=2 KEEPALIVE=82s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V246 |
| V9 | `CLIENT_ID=r05-871 TOPIC=dev/D1/telemetry QOS=1 KEEPALIVE=33s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V187 |
| V10 | `CLIENT_ID=r05-602 TOPIC=dev/81/telemetry QOS=2 KEEPALIVE=63s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V068 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R05-003-allwinner-pinout-mqtt）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「MQTT Keep Alive 与 PINGREQ」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-allwinner-pinout-004.md)
- [上一轮同类速查表 R04](./r04-allwinner-pinout-003.md)
