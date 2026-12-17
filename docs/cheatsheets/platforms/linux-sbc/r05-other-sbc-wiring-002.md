---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：MQTT SUBSCRIBE 与主题通配符（NanoPi NEO3/R6S · R05-002）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：MQTT SUBSCRIBE 与主题通配符；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：MQTT SUBSCRIBE 与主题通配符（NanoPi NEO3/R6S · R05-002）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-other-sbc-wiring-mqtt

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符
- 能力口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-002-other-sbc-wiring-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜MQTT SUBSCRIBE 与主题通配符**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，本篇聚焦「MQTT SUBSCRIBE 与主题通配符」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本表编号 R05-002-other-sbc-wiring-mqtt。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 BeagleBone Black SRM 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。 本表焦点资源 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 MQTT 端口 1883/8883 与 TLS 证书/私钥路径 用于「MQTT SUBSCRIBE 与主题通配符」的最小复验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 MQTT/HTTP/应用协议 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先查明 systemd 服务 mosquitto 与 journald 日志 与 Client.connect() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜MQTT SUBSCRIBE 与主题通配符**：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）。3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜MQTT SUBSCRIBE 与主题通配符**：systemd 服务 mosquitto 与 journald 日志；MQTT 端口 1883/8883 与 TLS 证书/私钥路径；systemd-tmpfiles/持久化会话（按 broker 设置）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 BeagleBone Black SRM 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜MQTT SUBSCRIBE 与主题通配符**：mosquitto_subscribe()；mosquitto_loop_forever()；代表性命令 `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1`。以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 systemd 服务 mosquitto 与 journald 日志、Client.connect() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-other-sbc-wiring-mqtt 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）；板载或 USB Wi-Fi/BT 模组（按具体板卡）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜MQTT SUBSCRIBE 与主题通配符**：TLS 证书校验失败（CA/时间/主机名/SNI）；订阅收不到消息（主题通配符/ACL/QoS/Retain 设定）；Keep Alive 超时断线（网络/NAT/客户端阻塞）。先保留完整日志/错误码/退出码与时间戳，再对照 systemd-tmpfiles/持久化会话（按 broker 设定） 的回读值和 `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 systemd 服务 mosquitto 与 journald 日志 与 Client.connect()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-other-sbc-wiring-mqtt；根据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree，并对照 BeagleBone Black SRM 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB 4G/5G 网卡（wwan0/qmi_wwan） | 模块供电/共地：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S） 在 Linux 用户态使用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值 | 先断电量线再上电；TLS 证书校验失败（CA/时间/主机名/SNI）；适配 NanoPi NEO3/R6S 电平与天线净空 |
| USB 802.15.4 协调器或 LoRa 网关（按需） | 主信号/总线接线：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | MQTT over TLS 用 CA 证书校验与 8883；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问 | 先断电量线再上电；订阅收不到消息（主题通配符/ACL/QoS/Retain 配置）；适配 NanoPi NEO3/R6S 电平与天线净空 |
| 板载或 USB Wi-Fi/BT 模组（按具体板卡） | 时钟/控制/中断线：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S） 在 Linux 用户态使用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto | 先断电量线再上电；Keep Alive 超时断线（网络/NAT/客户端阻塞）；适配 NanoPi NEO3/R6S 电平与天线净空 |
| RJ45 以太网口（按具体载板） | 上拉/电平/隔离/保护：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | MQTT over TLS 用 CA 证书校验与 8883；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS | 先断电量线再上电；QoS1 消息重复（PUBACK 丢失/客户端重发）；适配 NanoPi NEO3/R6S 电平与天线净空 |
| USB BLE 适配器（hci0，按需） | 测量/抓包/验证点：Jetson 12-pin/按键排针（按模组载板） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NanoPi NEO3/R6S） 在 Linux 用户态使用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值 | 先断电量线再上电；mosquitto 服务启动失败（配置文件语法/权限/端口占用）；适配 NanoPi NEO3/R6S 电平与天线净空 |

## 命令 / 代码片段

```bash
# R05-002 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: NanoPi NEO3/R6S | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: MQTT SUBSCRIBE 与主题通配符 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
sudo tcpdump -i eth0 -nn port 1883 -c 20
armbian-config --help 2>/dev/null | head -5
ss -tnp | grep 1883
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
echo 'verify R05-002 mqtt other-sbc done'
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「MQTT SUBSCRIBE 与主题通配符」，先在实板或仿真中测试 systemd 服务 mosquitto 与 journald 日志，再对照 Client.connect() 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-other-sbc-wiring-mqtt）。

## 易错点与边界条件

- TLS 证书校验失败（CA/时间/主机名/SNI）（本表 R05-002-other-sbc-wiring-mqtt 观察项）。
- 订阅收不到消息（主题通配符/ACL/QoS/Retain 设置）（本表 R05-002-other-sbc-wiring-mqtt 观察项）。
- Keep Alive 超时断线（网络/NAT/客户端阻塞）（本表 R05-002-other-sbc-wiring-mqtt 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 systemd 服务 mosquitto 与 journald 日志 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-002-other-sbc-wiring-mqtt）
- 版本边界：R05-002-other-sbc-wiring-mqtt 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-other-sbc-wiring-mqtt 迁移前先核对「MQTT SUBSCRIBE 与主题通配符」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 systemd 服务 mosquitto 与 journald 日志 与 Client.connect()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（NanoPi NEO3/R6S）：围绕「MQTT SUBSCRIBE 与主题通配符」在 systemd 服务 mosquitto 与 journald 日志 上搭建最小复验，记录 `nmcli device status` 的输出，并复核 `/etc/mosquitto/mosquitto.conf（broker 或客户端设置，按角色）` 的读回值。
- 任务 B：以 Client.connect() 作交叉查验，对照 `/etc/ssl/certs/ca-certificates.crt（CA 信任库）` 与 `Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「mTLS 客户端证书未设置或私钥权限错误」边界场景，按本表定位步骤排查并用 `armbian-config --help 2>/dev/null / head -5` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-002｜本表 R05-002-other-sbc-wiring-mqtt｜核验人/日期：______。

```bash
# R05-002 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: MQTT SUBSCRIBE 与主题通配符 | 域: MQTT/HTTP/应用协议 | 焦点: systemd 服务 mosquitto 与 journald 日志
gpioinfo
gpioget -c gpiochip0 17
mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1
mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | systemd 服务 mosquitto 与 journald 日志 / USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的复用、电平与天线净空核对 | R05-002-P301 |
| 寄存器/接口与配置值（示例） | MQTT 主题层级 dev/#、gateway/# 等 / tcpdump 抓包端口 1883/8883 | 示例位域/配置值 0x52；按 BeagleBone Black SRM 读回 | R05-002-R494 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 43 ms；超时示例 648 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T658 |
| 保护/恢复与错误项 | 错误示例：大 payload 被 broker 限制（message_size_limit/内存）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E921 |
| 复核命令与证据 | `armbian-config --help 2>/dev/null / head -5` | NanoPi NEO3/R6S；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C748 |

- 本页核对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → MQTT 主题层级 dev/#、gateway/# 等 → 大 payload 被 broker 限制（message_size_limit/内存） → `armbian-config --help 2>/dev/null / head -5`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-other-sbc-wiring-mqtt-5410；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 防火墙 nftables 规则 | mosquitto_publish() | mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `ip route` | R05-002-other-sbc-wiring-mqtt-S1-9811 |
| 快照 2（MQTT/HTTP/应用协议） | Jetson 12-pin/按键排针（按模组载板） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | mosquitto_subscribe() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `ping -c 3 broker.local` | R05-002-other-sbc-wiring-mqtt-S2-2168 |
| 快照 3（MQTT/HTTP/应用协议） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | /etc/ssl/certs/ca-certificates.crt（CA 信任库） | mosquitto_loop_forever() | MQTT CONNACK 0x02（Client ID 被拒绝） | `nmcli device status` | R05-002-other-sbc-wiring-mqtt-S3-2746 |
| 快照 4（MQTT/HTTP/应用协议） | NanoPi 40-pin/24-pin 排针（按板型） | systemd 服务 mosquitto 与 journald 日志 | paho.mqtt.client.Client() | TLS 证书校验失败（CA/时间/主机名/SNI） | `dmesg / grep -i wifi / tail -5` | R05-002-other-sbc-wiring-mqtt-S4-1474 |
| 快照 5（MQTT/HTTP/应用协议） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | Client.connect() | 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） | `armbian-config --help 2>/dev/null / head -5` | R05-002-other-sbc-wiring-mqtt-S5-4681 |
| 快照 6（MQTT/HTTP/应用协议） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | systemd-tmpfiles/持久化会话（按 broker 配置） | Client.publish() | Keep Alive 超时断线（网络/NAT/客户端阻塞） | `gpiodetect` | R05-002-other-sbc-wiring-mqtt-S6-4632 |
| 快照 7（MQTT/HTTP/应用协议） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | MQTT 主题层级 dev/#、gateway/# 等 | Client.subscribe() | QoS1 消息重复（PUBACK 丢失/客户端重发） | `gpioinfo` | R05-002-other-sbc-wiring-mqtt-S7-3347 |
| 快照 8（MQTT/HTTP/应用协议） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | paho-mqtt 客户端连接配置 | Client.loop_forever() | mosquitto 服务启动失败（配置文件语法/权限/端口占用） | `gpioget -c gpiochip0 17` | R05-002-other-sbc-wiring-mqtt-S8-1211 |
| 快照 9（MQTT/HTTP/应用协议） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | tcpdump 抓包端口 1883/8883 | mosquitto_pub | 大 payload 被 broker 限制（message_size_limit/内存） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-002-other-sbc-wiring-mqtt-S9-4078 |
| 快照 10（MQTT/HTTP/应用协议） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 防火墙 nftables 规则 | mosquitto_sub | mTLS 客户端证书未配置或私钥权限错误 | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-002-other-sbc-wiring-mqtt-S10-2391 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-925 TOPIC=dev/2F/telemetry QOS=1 KEEPALIVE=43s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V648 |
| V2 | `CLIENT_ID=r05-785 TOPIC=dev/F2/telemetry QOS=2 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V223 |
| V3 | `CLIENT_ID=r05-833 TOPIC=dev/EF/telemetry QOS=1 KEEPALIVE=40s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V918 |
| V4 | `CLIENT_ID=r05-141 TOPIC=dev/6C/telemetry QOS=2 KEEPALIVE=90s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V118 |
| V5 | `CLIENT_ID=r05-380 TOPIC=dev/87/telemetry QOS=1 KEEPALIVE=119s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V877 |
| V6 | `CLIENT_ID=r05-430 TOPIC=dev/54/telemetry QOS=2 KEEPALIVE=103s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V909 |
| V7 | `CLIENT_ID=r05-549 TOPIC=dev/0C/telemetry QOS=1 KEEPALIVE=50s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V536 |
| V8 | `CLIENT_ID=r05-623 TOPIC=dev/5E/telemetry QOS=2 KEEPALIVE=81s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V458 |
| V9 | `CLIENT_ID=r05-480 TOPIC=dev/06/telemetry QOS=1 KEEPALIVE=84s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V953 |
| V10 | `CLIENT_ID=r05-871 TOPIC=dev/64/telemetry QOS=2 KEEPALIVE=64s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V521 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R05-002-other-sbc-wiring-mqtt）：适用 NanoPi NEO3/R6S，主题「MQTT SUBSCRIBE 与主题通配符」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-other-sbc-wiring-003.md)
- [上一轮同类速查表 R04](./r04-other-sbc-wiring-002.md)
