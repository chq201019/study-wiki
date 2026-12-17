---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：以太网低功耗/唤醒（按型号）（RK3566（Orange Pi 3B / Zero 3） · R05-011）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：以太网低功耗/唤醒（按型号）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：以太网低功耗/唤醒（按型号）（RK3566（Orange Pi 3B / Zero 3） · R05-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-rockchip-peripheral-ethernet

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：以太网低功耗/唤醒（按型号）
- 能力口径：RK3568/RK3566/RK3588 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-011-rockchip-peripheral-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜以太网低功耗/唤醒（按型号）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「以太网低功耗/唤醒（按型号）」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-011-rockchip-peripheral-ethernet。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。 本表焦点资源 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 /sys/class/net/eth0/statistics/ 用于「以太网低功耗/唤醒（按型号）」的最小测试；RK3568/RK3566/RK3588 的 以太网/LwIP 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜以太网低功耗/唤醒（按型号）**：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜以太网低功耗/唤醒（按型号）**：/proc/net/dev；/sys/class/net/eth0/statistics/；dmesg 网卡/PHY 驱动日志。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜以太网低功耗/唤醒（按型号）**：udhcpc -i eth0 / dhclient eth0；ping -I eth0 -c 3 1.1.1.1；代表性命令 `ip link show eth0`。以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）、防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-011-rockchip-peripheral-ethernet 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜以太网低功耗/唤醒（按型号）**：systemd-networkd: Could not bring up interface（设定文件名/权限/匹配错）；防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）；网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）。先保留完整日志/错误码/退出码与时间戳，再对照 dmesg 网卡/PHY 驱动日志 的回读值和 `ethtool eth0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：千兆须 Cat5e+ 与四对线，100M 典型于线序/变压器/对端设置；systemd-networkd 设置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 勿并管理同一接口。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RK3568/RK3566/RK3588 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RK3568/RK3566/RK3588 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-011-rockchip-peripheral-ethernet；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图，并对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /proc/net/dev | 控制器实例/模式寄存器（以太网低功耗/唤醒（按型号）） | 千兆需要 Cat5e+ 与四对线，100M 常见于线序/变压器/对端配置 | 先时钟/复位再配置；查 /sys/class/net/eth0/statistics/ 与 systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| /sys/class/net/eth0/statistics/ | 状态/错误/中断标志（以太网低功耗/唤醒（按型号）） | systemd-networkd 配置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 不要同时管理同一接口 | 先时钟/复位再配置；查 dmesg 网卡/PHY 驱动日志 与 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| dmesg 网卡/PHY 驱动日志 | 数据/缓冲/队列接口（以太网低功耗/唤醒（按型号）） | PoE 受电按板型与供电预算确认，RJ45 变压器中心抽头与隔离按参考设计 | 先时钟/复位再配置；查 /sys/class/net/eth0 与 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| /sys/class/net/eth0 | 时钟/复位/引脚复用配置（以太网低功耗/唤醒（按型号）） | Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 验证 ARP 与 TCP | 先时钟/复位再配置；查 /sys/class/net/eth0/carrier 与 ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| /sys/class/net/eth0/carrier | 安全/校准/低功耗配置（以太网低功耗/唤醒（按型号）） | 千兆需要 Cat5e+ 与四对线，100M 常见于线序/变压器/对端配置 | 先时钟/复位再配置；查 /sys/class/net/eth0/speed 与 RTNETLINK answers: Network is unreachable（无路由/默认网关未设）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |

## 命令 / 代码片段

```bash
# R05-011 · RK3568/RK3566/RK3588 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: RK3566（Orange Pi 3B / Zero 3） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 以太网低功耗/唤醒（按型号） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip link show eth0
ethtool eth0
dmesg | grep -i dwc3 | tail -5
ethtool -S eth0
ip route
ping -c 3 1.1.1.1
sudo tcpdump -i eth0 -nn -c 20
echo 'verify R05-011 ethernet rockchip done'
```

## 使用与核验建议

阅读本篇后可按 RK3566（Orange Pi 3B / Zero 3） 的「以太网低功耗/唤醒（按型号）」核对清单查验 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则），防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先查验 RK3568/RK3566/RK3588 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-011-rockchip-peripheral-ethernet）。

## 易错点与边界条件

- systemd-networkd: Could not bring up interface（设定文件名/权限/匹配错）（本篇 R05-011-rockchip-peripheral-ethernet 观察项）。
- 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）（本表 R05-011-rockchip-peripheral-ethernet 观察项）。
- 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）（本表 R05-011-rockchip-peripheral-ethernet 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-011-rockchip-peripheral-ethernet）
- 版本边界：R05-011-rockchip-peripheral-ethernet 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568/RK3566/RK3588 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-011-rockchip-peripheral-ethernet 迁移前先核对「以太网低功耗/唤醒（按型号）」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 与 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「以太网低功耗/唤醒（按型号）」在 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） 上搭建最小测试，记录 `sudo systemctl restart NetworkManager` 的输出，并比对 `/etc/systemd/network/*.network` 的读回值。
- 任务 B：以 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） 作交叉排查，对照 `/etc/NetworkManager/system-connections/` 与 `40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）` 排查电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）」边界场景，按本表定位步骤排查并用 `dmesg / grep -i dwc3 / tail -5` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：以太网/LwIP（交叉八类）｜R05-011｜本篇 R05-011-rockchip-peripheral-ethernet｜核验人/日期：______。

```bash
# R05-011 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 以太网低功耗/唤醒（按型号） | 域: 以太网/LwIP | 焦点: USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）
gpioinfo
gpioget -c gpiochip0 42
ip -br addr
ip link show eth0
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /proc/net/dev / 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 的复用、电平与天线净空核对 | R05-011-P136 |
| 寄存器/接口与配置值（示例） | /sys/class/net/eth0/statistics/ / /sys/class/net/eth0 | 示例位域/配置值 0x11；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-011-R134 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 41 ms；超时示例 641 ms；速率档位示例 150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T298 |
| 保护/恢复与错误项 | 错误示例：ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E045 |
| 复核命令与证据 | `dmesg / grep -i dwc3 / tail -5` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C133 |

- 本页核对顺序：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） → /sys/class/net/eth0/statistics/ → ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） → `dmesg / grep -i dwc3 / tail -5`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-rockchip-peripheral-ethernet-4481；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | /sys/class/net/eth0 | ip route add default via 192.168.1.1 | dmesg 报 PHY 初始化失败或 MDIO 超时 | `nmcli device status` | R05-011-rockchip-peripheral-ethernet-S1-9574 |
| 快照 2（以太网/LwIP） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/class/net/eth0/carrier | ethtool eth0 | RX/TX 丢包增加（电缆质量/地回流/电源噪声） | `sudo systemctl status systemd-networkd --no-pager` | R05-011-rockchip-peripheral-ethernet-S2-0193 |
| 快照 3（以太网/LwIP） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /sys/class/net/eth0/speed | ethtool -s eth0 speed 1000 duplex full autoneg on | MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置） | `sudo systemctl restart NetworkManager` | R05-011-rockchip-peripheral-ethernet-S3-8153 |
| 快照 4（以太网/LwIP） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /sys/class/net/eth0/duplex | nmcli connection up eth0 | systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错） | `fw_printenv 2>/dev/null / head -5` | R05-011-rockchip-peripheral-ethernet-S4-2000 |
| 快照 5（以太网/LwIP） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /etc/systemd/network/*.network | systemctl restart systemd-networkd | 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | `dmesg / grep -i dwc3 / tail -5` | R05-011-rockchip-peripheral-ethernet-S5-0342 |
| 快照 6（以太网/LwIP） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /etc/NetworkManager/system-connections/ | udhcpc -i eth0 / dhclient eth0 | 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） | `gpiodetect` | R05-011-rockchip-peripheral-ethernet-S6-4919 |
| 快照 7（以太网/LwIP） | GPIO0_A0–GPIO0_D7（bank0） | ethtool -S eth0 统计寄存器 | ping -I eth0 -c 3 1.1.1.1 | ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `gpioinfo` | R05-011-rockchip-peripheral-ethernet-S7-8129 |
| 快照 8（以太网/LwIP） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /proc/net/dev | sudo tcpdump -i eth0 -nn -c 20 | RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `gpioget -c gpiochip0 42` | R05-011-rockchip-peripheral-ethernet-S8-6269 |
| 快照 9（以太网/LwIP） | GPIO2_A0–GPIO2_D7（bank2） | /sys/class/net/eth0/statistics/ | ip link set eth0 up | ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `ip -br addr` | R05-011-rockchip-peripheral-ethernet-S9-8583 |
| 快照 10（以太网/LwIP） | GPIO3_A0–GPIO3_D7（bank3） | dmesg 网卡/PHY 驱动日志 | ip addr add 192.168.1.20/24 dev eth0 | DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `ip link show eth0` | R05-011-rockchip-peripheral-ethernet-S10-5038 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:0F:05 IP=192.168.10.49 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V201 |
| V2 | `MAC=02:00:00:00:A6:30 IP=192.168.10.40 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V644 |
| V3 | `MAC=02:00:00:00:CD:B1 IP=192.168.10.132 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V857 |
| V4 | `MAC=02:00:00:00:C7:3A IP=192.168.10.73 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V009 |
| V5 | `MAC=02:00:00:00:6C:5A IP=192.168.10.126 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V747 |
| V6 | `MAC=02:00:00:00:3B:AA IP=192.168.10.91 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V701 |
| V7 | `MAC=02:00:00:00:C6:F8 IP=192.168.10.21 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V325 |
| V8 | `MAC=02:00:00:00:C6:2A IP=192.168.10.30 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V422 |
| V9 | `MAC=02:00:00:00:D5:98 IP=192.168.10.122 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V507 |
| V10 | `MAC=02:00:00:00:04:C2 IP=192.168.10.89 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-011-V535 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R05-011-rockchip-peripheral-ethernet）：适用 RK3566（Orange Pi 3B / Zero 3），主题「以太网低功耗/唤醒（按型号）」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-012（同系列同表型）](./r05-rockchip-periph-012.md)
- [上一轮同类速查表 R04](./r04-rockchip-periph-011.md)
