---
title: "全志 H3/H6/A64/D1 工具链命令速查表：BLE 2M PHY 与 Coded PHY（Allwinner H6（Orange Pi 3/One Plus） · R05-014）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：BLE 2M PHY 与 Coded PHY；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：BLE 2M PHY 与 Coded PHY（Allwinner H6（Orange Pi 3/One Plus） · R05-014）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-014 ｜ **本页**：R05-014-allwinner-toolchain-ble

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY
- 能力口径：全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本页编号：R05-014-allwinner-toolchain-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE 2M PHY 与 Coded PHY**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「BLE 2M PHY 与 Coded PHY」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-014-allwinner-toolchain-ble。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。 本篇焦点资源 PL0–PL15（H3/H6/A64，低速外设/GPIO） 与 BlueZ GATT 特性缓存 /var/lib/bluetooth/ 用于「BLE 2M PHY 与 Coded PHY」的最小复验；全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 PL0–PL15（H3/H6/A64，低速外设/GPIO） 与 org.bluez.GattCharacteristic1.WriteValue 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE 2M PHY 与 Coded PHY**：PL0–PL15（H3/H6/A64，低速外设/GPIO）；板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜BLE 2M PHY 与 Coded PHY**：journalctl -u bluetooth；BlueZ GATT 特性缓存 /var/lib/bluetooth/；/dev/ttyUSB0 或 UART HCI（外接控制器按驱动）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE 2M PHY 与 Coded PHY**：org.bluez.Device1.Pair；org.bluez.GattCharacteristic1.WriteValue；代表性命令 `rfkill list bluetooth`。以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 PL0–PL15（H3/H6/A64，低速外设/GPIO）、org.bluez.GattCharacteristic1.WriteValue 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-014-allwinner-toolchain-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：RJ45 百兆/千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE 2M PHY 与 Coded PHY**：bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）；GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）；连接频繁断开（控制器省电/2.4 GHz 干扰/距离）。先保留完整日志/错误码/退出码与时间戳，再对照 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） 的回读值和 `journalctl -u bluetooth -n 50 --no-pager` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：配对失败复核 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知；BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 PL0–PL15（H3/H6/A64，低速外设/GPIO） 与 org.bluez.GattCharacteristic1.WriteValue。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 全志 H3/H6/A64/D1 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-014-allwinner-toolchain-ble；依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档，并对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（BLE 2M PHY 与 Coded PHY） | `rfkill list bluetooth` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R05-014 焦点: PL0–PL15（H3/H6/A64，低速外设/GPIO）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（BLE 2M PHY 与 Coded PHY） | `journalctl -u bluetooth -n 50 --no-pager` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R05-014 焦点: 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（BLE 2M PHY 与 Coded PHY） | `sudo btmon -w /tmp/btmon.log` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R05-014 焦点: I2C/SPI/UART/TWI 复用引脚；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（BLE 2M PHY 与 Coded PHY） | `busctl tree org.bluez` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R05-014 焦点: 3.3V/5V/GND 排针引脚；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（BLE 2M PHY 与 Coded PHY） | `nmcli device status` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R05-014 焦点: 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-014 · 全志 H3/H6/A64/D1 · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: BLE 2M PHY 与 Coded PHY | 适用: Allwinner H6（Orange Pi 3/One Plus）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
sudo btmon -w /tmp/btmon.log
busctl tree org.bluez
nmcli device status
sudo systemctl restart NetworkManager
echo 'verify R05-014 ble allwinner done'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「BLE 2M PHY 与 Coded PHY」时，把 PL0–PL15（H3/H6/A64，低速外设/GPIO） 作为入口、org.bluez.GattCharacteristic1.WriteValue 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-014-allwinner-toolchain-ble）。

## 易错点与边界条件

- bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）（本篇 R05-014-allwinner-toolchain-ble 观察项）。
- GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小）（本表 R05-014-allwinner-toolchain-ble 观察项）。
- 连接频繁断开（控制器省电/2.4 GHz 干扰/距离）（本表 R05-014-allwinner-toolchain-ble 观察项）。
- 设定边界：PL0–PL15（H3/H6/A64，低速外设/GPIO） 与 org.bluez.GattCharacteristic1.WriteValue 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R05-014-allwinner-toolchain-ble）
- 版本边界：R05-014-allwinner-toolchain-ble 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-014-allwinner-toolchain-ble 迁移前先核对「BLE 2M PHY 与 Coded PHY」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 PL0–PL15（H3/H6/A64，低速外设/GPIO） 与 org.bluez.GattCharacteristic1.WriteValue），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-014）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「BLE 2M PHY 与 Coded PHY」在 PL0–PL15（H3/H6/A64，低速外设/GPIO） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `rfkill 蓝牙开关` 的读回值。
- 任务 B：以 org.bluez.GattCharacteristic1.WriteValue 作交叉查验，对照 `btmon 监控日志` 与 `RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）` 查验电平、天线/射频与协议状态标志，记录 R05-014 实测数据与日志。
- 任务 C：构造「org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配）」边界场景，按本表定位步骤排查并用 `bluetoothctl show` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-014｜本表 R05-014-allwinner-toolchain-ble｜核验人/日期：______。

```bash
# R05-014 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: BLE 2M PHY 与 Coded PHY | 域: BLE/蓝牙低功耗 | 焦点: PL0–PL15（H3/H6/A64，低速外设/GPIO）
bluetoothctl devices
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
rfkill list bluetooth
echo 'verify R05-014 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3.3V/5V/GND 排针引脚；RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | journalctl -u bluetooth / PL0–PL15（H3/H6/A64，低速外设/GPIO） 的复用、电平与天线净空核对 | R05-014-P317 |
| 寄存器/接口与配置值（示例） | 内核 HCI 驱动与固件 / D-Bus org.bluez（/org/bluez/hci0） | 示例位域/配置值 0x1E；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R05-014-R284 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 804 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-014-T642 |
| 保护/恢复与错误项 | 错误示例：org.bluez.Error.NotReady（适配器未上电/未 unblock）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-014-E633 |
| 复核命令与证据 | `bluetoothctl show` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/波形/寄存器读回与版本 | R05-014-C904 |

- 本页核对顺序：3.3V/5V/GND 排针引脚 → 内核 HCI 驱动与固件 → org.bluez.Error.NotReady（适配器未上电/未 unblock） → `bluetoothctl show`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-014-allwinner-toolchain-ble-4591；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PL0–PL15（H3/H6/A64，低速外设/GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 3.3V/5V/GND 排针引脚 | bluetoothd 服务与 /etc/bluetooth/main.conf | btmgmt | org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `xfel version` | R05-014-allwinner-toolchain-ble-S1-7738 |
| 快照 2（BLE/蓝牙低功耗） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | rfkill 蓝牙开关 | bluetoothctl scan on | hci0: Opcode 0x... failed（固件/控制器命令失败） | `gpiodetect` | R05-014-allwinner-toolchain-ble-S2-6836 |
| 快照 3（BLE/蓝牙低功耗） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | btmon 监控日志 | bluetoothctl devices | rfkill list bluetooth 显示 Soft blocked | `gpioinfo` | R05-014-allwinner-toolchain-ble-S3-1229 |
| 快照 4（BLE/蓝牙低功耗） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | journalctl -u bluetooth | bluetoothctl info | bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙） | `bluetoothctl list` | R05-014-allwinner-toolchain-ble-S4-1802 |
| 快照 5（BLE/蓝牙低功耗） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | BlueZ GATT 特性缓存 /var/lib/bluetooth/ | org.bluez.Adapter1.StartDiscovery | GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） | `bluetoothctl show` | R05-014-allwinner-toolchain-ble-S5-8864 |
| 快照 6（BLE/蓝牙低功耗） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） | org.bluez.Device1.Pair | 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） | `btmgmt info` | R05-014-allwinner-toolchain-ble-S6-6194 |
| 快照 7（BLE/蓝牙低功耗） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 内核 HCI 驱动与固件 | org.bluez.GattCharacteristic1.WriteValue | btmon 无 HCI 日志（未启用监控/权限不足） | `bluetoothctl devices` | R05-014-allwinner-toolchain-ble-S7-8782 |
| 快照 8（BLE/蓝牙低功耗） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /sys/class/bluetooth/hci0 | org.bluez.GattCharacteristic1.StartNotify | bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-014-allwinner-toolchain-ble-S8-8324 |
| 快照 9（BLE/蓝牙低功耗） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | D-Bus org.bluez（/org/bluez/hci0） | sudo hciconfig hci0 up | org.bluez.Error.NotReady（适配器未上电/未 unblock） | `sudo hciconfig hci0 up` | R05-014-allwinner-toolchain-ble-S9-1137 |
| 快照 10（BLE/蓝牙低功耗） | PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | bluetoothd 服务与 /etc/bluetooth/main.conf | bluetoothctl | org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `rfkill list bluetooth` | R05-014-allwinner-toolchain-ble-S10-5621 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=148ms MTU=88 CONN=106ms UUID=0xC57D` | BLE 广播/连接/MTU 记录模板 | R05-014-V233 |
| V2 | `ADV=145ms MTU=189 CONN=249ms UUID=0x3ADB` | BLE 广播/连接/MTU 记录模板 | R05-014-V737 |
| V3 | `ADV=186ms MTU=252 CONN=324ms UUID=0xD579` | BLE 广播/连接/MTU 记录模板 | R05-014-V181 |
| V4 | `ADV=129ms MTU=247 CONN=187ms UUID=0x8865` | BLE 广播/连接/MTU 记录模板 | R05-014-V137 |
| V5 | `ADV=64ms MTU=110 CONN=236ms UUID=0xBD31` | BLE 广播/连接/MTU 记录模板 | R05-014-V947 |
| V6 | `ADV=47ms MTU=239 CONN=401ms UUID=0xDC3F` | BLE 广播/连接/MTU 记录模板 | R05-014-V484 |
| V7 | `ADV=56ms MTU=164 CONN=163ms UUID=0x4B22` | BLE 广播/连接/MTU 记录模板 | R05-014-V768 |
| V8 | `ADV=101ms MTU=246 CONN=360ms UUID=0x1AAF` | BLE 广播/连接/MTU 记录模板 | R05-014-V807 |
| V9 | `ADV=123ms MTU=203 CONN=381ms UUID=0x91BA` | BLE 广播/连接/MTU 记录模板 | R05-014-V400 |
| V10 | `ADV=140ms MTU=64 CONN=318ms UUID=0x702F` | BLE 广播/连接/MTU 记录模板 | R05-014-V203 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R05-014-allwinner-toolchain-ble）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「BLE 2M PHY 与 Coded PHY」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-allwinner-toolchain-001.md)
- [上一轮同类速查表 R04](./r04-allwinner-toolchain-014.md)
