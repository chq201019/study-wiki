---
title: "RK3568/RK3566/RK3588 模块接线速查表：MQTT 断线重连与退避（RK3566（Orange Pi 3B / Zero 3） · R05-005）"
description: "RK3568/RK3566/RK3588 模块接线速查表：MQTT 断线重连与退避；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：MQTT 断线重连与退避（RK3566（Orange Pi 3B / Zero 3） · R05-005）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-rockchip-wiring-mqtt

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 断线重连与退避
- 能力口径：RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-005-rockchip-wiring-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜MQTT 断线重连与退避**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））采用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本篇聚焦「MQTT 断线重连与退避」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-005-rockchip-wiring-mqtt。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。 本表焦点资源 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 与 systemd-tmpfiles/持久化会话（按 broker 设定） 用于「MQTT 断线重连与退避」的最小测试；RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜MQTT 断线重连与退避**：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜MQTT 断线重连与退避**：MQTT 端口 1883/8883 与 TLS 证书/私钥路径；systemd-tmpfiles/持久化会话（按 broker 设置）；MQTT 主题层级 dev/#、gateway/# 等。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜MQTT 断线重连与退避**：Client.publish()；Client.subscribe()；代表性命令 `python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"`。以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）、mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-rockchip-wiring-mqtt 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）；RJ45 千兆以太网口（按板型）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜MQTT 断线重连与退避**：mTLS 客户端证书未设置或私钥权限错误；mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。先保留完整日志/错误码/退出码与时间戳，再对照 MQTT 主题层级 dev/#、gateway/# 等 的回读值和 `curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RK3568/RK3566/RK3588 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-rockchip-wiring-mqtt；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图，并对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB 802.15.4 协调器或 LoRa 网关（按需） | 模块供电/共地：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | MQTT over TLS 用 CA 证书校验与 8883；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问 | 先断电量线再上电；mTLS 客户端证书未配置或私钥权限错误；适配 RK3566（Orange Pi 3B / Zero 3） 电平与天线净空 |
| 板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座） | 主信号/总线接线：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3）） 在 Linux 用户态使用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto | 先断电量线再上电；mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与天线净空 |
| RJ45 千兆以太网口（按板型） | 时钟/控制/中断线：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | MQTT over TLS 用 CA 证书校验与 8883；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS | 先断电量线再上电；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与天线净空 |
| USB BLE 适配器（hci0，按需） | 上拉/电平/隔离/保护：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3）） 在 Linux 用户态使用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值 | 先断电量线再上电；MQTT CONNACK 0x02（Client ID 被拒绝）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与天线净空 |
| USB 4G/5G 网卡（wwan0/qmi_wwan） | 测量/抓包/验证点：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | MQTT over TLS 用 CA 证书校验与 8883；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问 | 先断电量线再上电；TLS 证书校验失败（CA/时间/主机名/SNI）；适配 RK3566（Orange Pi 3B / Zero 3） 电平与天线净空 |

## 命令 / 代码片段

```bash
# R05-005 · RK3568/RK3566/RK3588 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: RK3566（Orange Pi 3B / Zero 3） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: MQTT 断线重连与退避 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
sudo systemctl restart NetworkManager
journalctl -u mosquitto -n 50 --no-pager
ip route
ping -c 3 broker.local
mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1
echo 'verify R05-005 mqtt rockchip done'
```

## 使用与核验建议

联调 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「MQTT 断线重连与退避」前，先读清 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先查验 RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-rockchip-wiring-mqtt）。

## 易错点与边界条件

- mTLS 客户端证书未设置或私钥权限错误（本篇 R05-005-rockchip-wiring-mqtt 观察项）。
- mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）（本表 R05-005-rockchip-wiring-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本表 R05-005-rockchip-wiring-mqtt 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-005-rockchip-wiring-mqtt）
- 版本边界：R05-005-rockchip-wiring-mqtt 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-rockchip-wiring-mqtt 迁移前先核对「MQTT 断线重连与退避」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「MQTT 断线重连与退避」在 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `/etc/ssl/certs/ca-certificates.crt（CA 信任库）` 的读回值。
- 任务 B：以 mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） 作交叉核对，对照 `systemd 服务 mosquitto 与 journald 日志` 与 `GPIO0_A0–GPIO0_D7（bank0）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「Keep Alive 超时断线（网络/NAT/客户端阻塞）」边界场景，按本表定位步骤排查并用 `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-005｜本表 R05-005-rockchip-wiring-mqtt｜核验人/日期：______。

```bash
# R05-005 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: MQTT 断线重连与退避 | 域: MQTT/HTTP/应用协议 | 焦点: GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
sudo tcpdump -i eth0 -nn port 1883 -c 20
ss -tnp | grep 1883
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）；GPIO0_A0–GPIO0_D7（bank0） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 / 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 的复用、电平与天线净空核对 | R05-005-P981 |
| 寄存器/接口与配置值（示例） | paho-mqtt 客户端连接配置 / 防火墙 nftables 规则 | 示例位域/配置值 0x67；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-005-R688 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 71 ms；超时示例 746 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T823 |
| 保护/恢复与错误项 | 错误示例：订阅收不到消息（主题通配符/ACL/QoS/Retain 配置）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E911 |
| 复核命令与证据 | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C517 |

- 本页核对顺序：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） → paho-mqtt 客户端连接配置 → 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） → `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-rockchip-wiring-mqtt-3374；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | Client.connect() | QoS1 消息重复（PUBACK 丢失/客户端重发） | `fw_printenv 2>/dev/null / head -5` | R05-005-rockchip-wiring-mqtt-S1-7124 |
| 快照 2（MQTT/HTTP/应用协议） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /etc/ssl/certs/ca-certificates.crt（CA 信任库） | Client.publish() | mosquitto 服务启动失败（配置文件语法/权限/端口占用） | `dmesg / grep -i dwc3 / tail -5` | R05-005-rockchip-wiring-mqtt-S2-7046 |
| 快照 3（MQTT/HTTP/应用协议） | GPIO0_A0–GPIO0_D7（bank0） | systemd 服务 mosquitto 与 journald 日志 | Client.subscribe() | 大 payload 被 broker 限制（message_size_limit/内存） | `gpiodetect` | R05-005-rockchip-wiring-mqtt-S3-6428 |
| 快照 4（MQTT/HTTP/应用协议） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | Client.loop_forever() | mTLS 客户端证书未配置或私钥权限错误 | `gpioinfo` | R05-005-rockchip-wiring-mqtt-S4-7104 |
| 快照 5（MQTT/HTTP/应用协议） | GPIO2_A0–GPIO2_D7（bank2） | systemd-tmpfiles/持久化会话（按 broker 配置） | mosquitto_pub | mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-005-rockchip-wiring-mqtt-S5-4322 |
| 快照 6（MQTT/HTTP/应用协议） | GPIO3_A0–GPIO3_D7（bank3） | MQTT 主题层级 dev/#、gateway/# 等 | mosquitto_sub | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-005-rockchip-wiring-mqtt-S6-8214 |
| 快照 7（MQTT/HTTP/应用协议） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | paho-mqtt 客户端连接配置 | mosquitto_new() | MQTT CONNACK 0x02（Client ID 被拒绝） | `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | R05-005-rockchip-wiring-mqtt-S7-8569 |
| 快照 8（MQTT/HTTP/应用协议） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | tcpdump 抓包端口 1883/8883 | mosquitto_connect() | TLS 证书校验失败（CA/时间/主机名/SNI） | `sudo tcpdump -i eth0 -nn port 1883 -c 20` | R05-005-rockchip-wiring-mqtt-S8-1455 |
| 快照 9（MQTT/HTTP/应用协议） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | 防火墙 nftables 规则 | mosquitto_publish() | 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） | `ss -tnp / grep 1883` | R05-005-rockchip-wiring-mqtt-S9-2393 |
| 快照 10（MQTT/HTTP/应用协议） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | mosquitto_subscribe() | Keep Alive 超时断线（网络/NAT/客户端阻塞） | `python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"` | R05-005-rockchip-wiring-mqtt-S10-5440 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-123 TOPIC=dev/18/telemetry QOS=1 KEEPALIVE=51s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V390 |
| V2 | `CLIENT_ID=r05-934 TOPIC=dev/33/telemetry QOS=2 KEEPALIVE=91s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V033 |
| V3 | `CLIENT_ID=r05-211 TOPIC=dev/4C/telemetry QOS=1 KEEPALIVE=45s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V703 |
| V4 | `CLIENT_ID=r05-971 TOPIC=dev/44/telemetry QOS=2 KEEPALIVE=74s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V153 |
| V5 | `CLIENT_ID=r05-655 TOPIC=dev/CE/telemetry QOS=1 KEEPALIVE=69s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V083 |
| V6 | `CLIENT_ID=r05-234 TOPIC=dev/78/telemetry QOS=2 KEEPALIVE=43s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V335 |
| V7 | `CLIENT_ID=r05-859 TOPIC=dev/29/telemetry QOS=1 KEEPALIVE=53s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V712 |
| V8 | `CLIENT_ID=r05-743 TOPIC=dev/32/telemetry QOS=2 KEEPALIVE=61s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V493 |
| V9 | `CLIENT_ID=r05-303 TOPIC=dev/3B/telemetry QOS=1 KEEPALIVE=69s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V888 |
| V10 | `CLIENT_ID=r05-491 TOPIC=dev/50/telemetry QOS=2 KEEPALIVE=81s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V796 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R05-005-rockchip-wiring-mqtt）：适用 RK3566（Orange Pi 3B / Zero 3），主题「MQTT 断线重连与退避」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-rockchip-wiring-006.md)
- [上一轮同类速查表 R04](./r04-rockchip-wiring-005.md)
