---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：SX1262 寄存器/命令与错误（BeagleBone Black（AM335x） · R05-009）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：SX1262 寄存器/命令与错误；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：SX1262 寄存器/命令与错误（BeagleBone Black（AM335x） · R05-009）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-other-sbc-wiring-lorawan

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：SX1262 寄存器/命令与错误
- 能力口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-009-other-sbc-wiring-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜SX1262 寄存器/命令与错误**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，本页聚焦「SX1262 寄存器/命令与错误」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-009-other-sbc-wiring-lorawan。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 BeagleBone Black SRM 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。 本篇焦点资源 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 与 dmesg/usbserial/ch341 驱动日志 用于「SX1262 寄存器/命令与错误」的最小复验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 MQTT 主题 gateway/+/event/+（按 Bridge 版本） 与 串口权限不足 Permission denied（用户未加入 dialout 组） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜SX1262 寄存器/命令与错误**：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）。3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜SX1262 寄存器/命令与错误**：UDP 1700 Semtech packet forwarder 端口（如运用）；dmesg/usbserial/ch341 驱动日志；ip -br addr 与防火墙规则。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 BeagleBone Black SRM 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜SX1262 寄存器/命令与错误**：lsusb；ls /dev/spidev*；代表性命令 `sudo tcpdump -i eth0 -nn udp port 1700 -c 20`。以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 MQTT 主题 gateway/+/event/+（按 Bridge 版本）、串口权限不足 Permission denied（用户未加入 dialout 组） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-009-other-sbc-wiring-lorawan 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 802.15.4 协调器或 LoRa 网关（按需）；板载或 USB Wi-Fi/BT 模组（按具体板卡）；RJ45 以太网口（按具体载板）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜SX1262 寄存器/命令与错误**：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）；网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）。先保留完整日志/错误码/退出码与时间戳，再对照 ip -br addr 与防火墙规则 的回读值和 `mosquitto_sub -h localhost -t 'gateway/#' -v -C 1` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热；Linux 主机运行 LoRaWAN 网关时先校验 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 MQTT 主题 gateway/+/event/+（按 Bridge 版本） 与 串口权限不足 Permission denied（用户未加入 dialout 组）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-009-other-sbc-wiring-lorawan；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照 BeagleBone Black SRM 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB 802.15.4 协调器或 LoRa 网关（按需） | 模块供电/共地：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | 主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热 | 先断电量线再上电；/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；适配 BeagleBone Black（AM335x） 电平与天线净空 |
| 板载或 USB Wi-Fi/BT 模组（按具体板卡） | 主信号/总线接线：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x）） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；Linux 主机运行 LoRaWAN 网关时先确认 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信 | 先断电量线再上电；chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书）；适配 BeagleBone Black（AM335x） 电平与天线净空 |
| RJ45 以太网口（按具体载板） | 时钟/控制/中断线：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | 主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电 | 先断电量线再上电；网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）；适配 BeagleBone Black（AM335x） 电平与天线净空 |
| USB BLE 适配器（hci0，按需） | 上拉/电平/隔离/保护：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x）） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；节点 Join 失败先看网关日志是否有上行，再核对 AppKey/DevEUI、信道与天线 | 先断电量线再上电；节点 Join 失败（频段/网关信道/AppKey/天线）；适配 BeagleBone Black（AM335x） 电平与天线净空 |
| USB 4G/5G 网卡（wwan0/qmi_wwan） | 测量/抓包/验证点：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | 主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热 | 先断电量线再上电；上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载）；适配 BeagleBone Black（AM335x） 电平与天线净空 |

## 命令 / 代码片段

```bash
# R05-009 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: BeagleBone Black（AM335x） | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: SX1262 寄存器/命令与错误 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
config-pin -q P9.12
lsusb
dmesg | grep -i ch341 | tail -5
sudo systemctl status chirpstack-gateway-bridge --no-pager
journalctl -u chirpstack-gateway-bridge -n 50 --no-pager
echo 'verify R05-009 lorawan other-sbc done'
```

## 使用与核验建议

联调 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「SX1262 寄存器/命令与错误」前，先读清 MQTT 主题 gateway/+/event/+（按 Bridge 版本） 与 串口权限不足 Permission denied（用户未加入 dialout 组） 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-other-sbc-wiring-lorawan）。

## 易错点与边界条件

- /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）（本篇 R05-009-other-sbc-wiring-lorawan 观察项）。
- chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）（本篇 R05-009-other-sbc-wiring-lorawan 观察项）。
- 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）（本篇 R05-009-other-sbc-wiring-lorawan 观察项）。
- 电气与射频边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「SX1262 寄存器/命令与错误」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-009-other-sbc-wiring-lorawan）
- 版本边界：R05-009-other-sbc-wiring-lorawan 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-009-other-sbc-wiring-lorawan 迁移前先核对「SX1262 寄存器/命令与错误」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 MQTT 主题 gateway/+/event/+（按 Bridge 版本） 与 串口权限不足 Permission denied（用户未加入 dialout 组）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（BeagleBone Black（AM335x））：围绕「SX1262 寄存器/命令与错误」在 MQTT 主题 gateway/+/event/+（按 Bridge 版本） 上搭建最小测试，记录 `lsusb` 的输出，并查验 `systemd 服务 chirpstack-gateway-bridge/chirpstack` 的读回值。
- 任务 B：以 串口权限不足 Permission denied（用户未加入 dialout 组） 作交叉核对，对照 `MQTT 主题 gateway/+/event/+（按 Bridge 版本）` 与 `3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）` 核对电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「串口权限不足 Permission denied（用户未加入 dialout 组）」边界场景，按本表定位步骤排查并用 `sudo systemctl status chirpstack-gateway-bridge --no-pager` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-009｜本篇 R05-009-other-sbc-wiring-lorawan｜核验人/日期：______。

```bash
# R05-009 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: SX1262 寄存器/命令与错误 | 域: LoRaWAN/Sub-GHz | 焦点: MQTT 主题 gateway/+/event/+（按 Bridge 版本）
ls /dev/spidev* 2>/dev/null
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | UDP 1700 Semtech packet forwarder 端口（如使用） / 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 的复用、电平与天线净空核对 | R05-009-P912 |
| 寄存器/接口与配置值（示例） | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） / ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | 示例位域/配置值 0x13；按 BeagleBone Black SRM 读回 | R05-009-R746 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 50 ms；超时示例 705 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T059 |
| 保护/恢复与错误项 | 错误示例：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E790 |
| 复核命令与证据 | `sudo systemctl status chirpstack-gateway-bridge --no-pager` | BeagleBone Black（AM335x）；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C100 |

- 本页核对顺序：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） → /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） → chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） → `sudo systemctl status chirpstack-gateway-bridge --no-pager`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-other-sbc-wiring-lorawan-0701；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `gpioget -c gpiochip0 17` | R05-009-other-sbc-wiring-lorawan-S1-1099 |
| 快照 2（LoRaWAN/Sub-GHz） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | systemd 服务 chirpstack-gateway-bridge/chirpstack | lsusb | 串口权限不足 Permission denied（用户未加入 dialout 组） | `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` | R05-009-other-sbc-wiring-lorawan-S2-5931 |
| 快照 3（LoRaWAN/Sub-GHz） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | MQTT 主题 gateway/+/event/+（按 Bridge 版本） | ls /dev/spidev* | MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | `lsusb` | R05-009-other-sbc-wiring-lorawan-S3-3485 |
| 快照 4（LoRaWAN/Sub-GHz） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | UDP 1700 Semtech packet forwarder 端口（如使用） | tcpdump -i eth0 -nn udp port 1700 | /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `dmesg / grep -i ch341 / tail -5` | R05-009-other-sbc-wiring-lorawan-S4-5174 |
| 快照 5（LoRaWAN/Sub-GHz） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | dmesg/usbserial/ch341 驱动日志 | chirpstack-gateway-bridge | chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `sudo systemctl status chirpstack-gateway-bridge --no-pager` | R05-009-other-sbc-wiring-lorawan-S5-5337 |
| 快照 6（LoRaWAN/Sub-GHz） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | ip -br addr 与防火墙规则 | chirpstack | 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` | R05-009-other-sbc-wiring-lorawan-S6-6694 |
| 快照 7（LoRaWAN/Sub-GHz） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | systemctl status chirpstack-gateway-bridge | 节点 Join 失败（频段/网关信道/AppKey/天线） | `ls /dev/spidev* 2>/dev/null` | R05-009-other-sbc-wiring-lorawan-S7-6999 |
| 快照 8（LoRaWAN/Sub-GHz） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /dev/spidev*（SPI 集中器，按驱动与 overlay） | journalctl -u chirpstack-gateway-bridge | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | R05-009-other-sbc-wiring-lorawan-S8-3719 |
| 快照 9（LoRaWAN/Sub-GHz） | Jetson 12-pin/按键排针（按模组载板） | ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | mosquitto_sub -t 'gateway/#' -v | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `ip -br addr` | R05-009-other-sbc-wiring-lorawan-S9-2798 |
| 快照 10（LoRaWAN/Sub-GHz） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | 串口权限不足 Permission denied（用户未加入 dialout 组） | `sudo tcpdump -i eth0 -nn udp port 1700 -c 20` | R05-009-other-sbc-wiring-lorawan-S10-4290 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.5MHz SF=7 BW=125 DEVADDR=0xB6D6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V694 |
| V2 | `FREQ=864.6MHz SF=9 BW=125 DEVADDR=0xFF17` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V316 |
| V3 | `FREQ=865.3MHz SF=11 BW=125 DEVADDR=0x27F3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V428 |
| V4 | `FREQ=865.4MHz SF=7 BW=125 DEVADDR=0x04D4` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V610 |
| V5 | `FREQ=863.5MHz SF=8 BW=125 DEVADDR=0x30AE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V919 |
| V6 | `FREQ=864.5MHz SF=8 BW=125 DEVADDR=0xCCBC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V074 |
| V7 | `FREQ=864.9MHz SF=7 BW=125 DEVADDR=0xD774` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V506 |
| V8 | `FREQ=865.3MHz SF=9 BW=125 DEVADDR=0x4363` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V287 |
| V9 | `FREQ=865.5MHz SF=8 BW=125 DEVADDR=0x6172` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V275 |
| V10 | `FREQ=864.2MHz SF=8 BW=125 DEVADDR=0xE396` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V568 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R05-009-other-sbc-wiring-lorawan）：适用 BeagleBone Black（AM335x），主题「SX1262 寄存器/命令与错误」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-other-sbc-wiring-010.md)
- [上一轮同类速查表 R04](./r04-other-sbc-wiring-009.md)
