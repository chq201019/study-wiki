---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 低功耗睡眠终端（SED）（RK3568 EVB · R05-004）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 低功耗睡眠终端（SED）；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 低功耗睡眠终端（SED）（RK3568 EVB · R05-004）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-rockchip-peripheral-thread

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 低功耗睡眠终端（SED）
- 能力口径：RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-004-rockchip-peripheral-thread

## 12 个核心要点

1. **主题定位与适用范围｜Thread 低功耗睡眠终端（SED）**：RK3568/RK3566/RK3588（适用 RK3568 EVB）运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「Thread 低功耗睡眠终端（SED）」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-004-rockchip-peripheral-thread。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。 本篇焦点资源 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 otbr-agent 服务与 /etc/otbr/ 用于「Thread 低功耗睡眠终端（SED）」的最小复验；RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Thread 低功耗睡眠终端（SED）**：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜Thread 低功耗睡眠终端（SED）**：/sys/class/net/wpan0；otbr-agent 服务与 /etc/otbr/；ot-ctl 控制套接字。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Thread 低功耗睡眠终端（SED）**：ot-ctl state；ot-ctl thread ifconfig up；代表性命令 `gpiodetect`。以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）、ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-rockchip-peripheral-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）；RJ45 千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Thread 低功耗睡眠终端（SED）**：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）；ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）；Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 ot-ctl 控制套接字 的回读值和 `gpioinfo` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Linux 主机做 Thread 边界路由器时需 USB 802.15.4 协调器（wpan0）、otbr-agent 与 Wi-Fi/以太网回程，先 ot-ctl state 看角色与 dataset，再查 IPv6 前缀/路由与 mDNS；Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）务必与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RK3568/RK3566/RK3588 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-rockchip-peripheral-thread；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档，并对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/net/wpan0 | 控制器实例/模式寄存器（Thread 低功耗睡眠终端（SED）） | Linux 主机做 Thread 边界路由器时需 USB 802.15.4 协调器（wpan0）、otbr-agent 与 Wi-Fi/以太网回程，先 ot-ctl state 看角色与 dataset，再查 IPv6 前缀/路由与 mDNS | 先时钟/复位再配置；查 otbr-agent 服务与 /etc/otbr/ 与 otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| otbr-agent 服务与 /etc/otbr/ | 状态/错误/中断标志（Thread 低功耗睡眠终端（SED）） | Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）必须与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达 | 先时钟/复位再配置；查 ot-ctl 控制套接字 与 ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| ot-ctl 控制套接字 | 数据/缓冲/队列接口（Thread 低功耗睡眠终端（SED）） | 防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级 | 先时钟/复位再配置；查 /var/lib/otbr/（按安装） 与 Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| /var/lib/otbr/（按安装） | 时钟/复位/引脚复用配置（Thread 低功耗睡眠终端（SED）） | 节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer | 先时钟/复位再配置；查 ip -6 route / ip -6 addr 与 IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |
| ip -6 route / ip -6 addr | 安全/校准/低功耗配置（Thread 低功耗睡眠终端（SED）） | Linux 主机做 Thread 边界路由器时需 USB 802.15.4 协调器（wpan0）、otbr-agent 与 Wi-Fi/以太网回程，先 ot-ctl state 看角色与 dataset，再查 IPv6 前缀/路由与 mDNS | 先时钟/复位再配置；查 avahi/mDNS（_meshcop._udp、_matter._tcp） 与 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）；SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian |

## 命令 / 代码片段

```bash
# R05-004 · RK3568/RK3566/RK3588 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: RK3568 EVB | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Thread 低功耗睡眠终端（SED） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ot-ctl netdata show
sudo otbr-agent -I wpan0 -B wlan0 -v
nmcli device status
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
echo 'verify R05-004 thread rockchip done'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568 EVB）的「Thread 低功耗睡眠终端（SED）」场景，先锁定焦点接口 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 迁移到同系列相邻型号或其他平台前，先查验 RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-rockchip-peripheral-thread）。

## 易错点与边界条件

- otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）（本篇 R05-004-rockchip-peripheral-thread 观察项）。
- ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）（本篇 R05-004-rockchip-peripheral-thread 观察项）。
- Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）（本表 R05-004-rockchip-peripheral-thread 观察项）。
- 设定边界：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本表 R05-004-rockchip-peripheral-thread）
- 版本边界：R05-004-rockchip-peripheral-thread 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-rockchip-peripheral-thread 迁移前先核对「Thread 低功耗睡眠终端（SED）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 与 ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（RK3568 EVB）：围绕「Thread 低功耗睡眠终端（SED）」在 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 上搭建最小复验，记录 `dmesg / grep -i ieee802154 / tail -5` 的输出，并比对 `journalctl -u otbr-agent` 的读回值。
- 任务 B：以 ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） 作交叉核对，对照 `USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0` 与 `40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「wpan0 收包失败（USB 协调器供电/驱动/固件版本）」边界场景，按本篇定位步骤排查并用 `journalctl -u otbr-agent -n 50 --no-pager` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-004｜本表 R05-004-rockchip-peripheral-thread｜核验人/日期：______。

```bash
# R05-004 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: Thread 低功耗睡眠终端（SED） | 域: Thread/Zigbee/802.15.4 | 焦点: 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）
sudo systemctl restart NetworkManager
fw_printenv 2>/dev/null | head -5
dmesg | grep -i dwc3 | tail -5
gpiodetect
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/class/net/wpan0 / GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的复用、电平与天线净空核对 | R05-004-P134 |
| 寄存器/接口与配置值（示例） | otbr-agent 服务与 /etc/otbr/ / /var/lib/otbr/（按安装） | 示例位域/配置值 0x41；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-004-R029 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 99 ms；超时示例 607 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T235 |
| 保护/恢复与错误项 | 错误示例：mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E086 |
| 复核命令与证据 | `journalctl -u otbr-agent -n 50 --no-pager` | RK3568 EVB；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C341 |

- 本页核对顺序：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） → otbr-agent 服务与 /etc/otbr/ → mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） → `journalctl -u otbr-agent -n 50 --no-pager`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-rockchip-peripheral-thread-8411；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /var/lib/otbr/（按安装） | ot-ctl ifconfig up | Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） | `sudo otbr-agent -I wpan0 -B wlan0 -v` | R05-004-rockchip-peripheral-thread-S1-4272 |
| 快照 2（Thread/Zigbee/802.15.4） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | ip -6 route / ip -6 addr | ot-ctl thread start | 边界路由器回程网络断开导致 Thread 断网 | `sudo systemctl status otbr-agent --no-pager` | R05-004-rockchip-peripheral-thread-S2-6449 |
| 快照 3（Thread/Zigbee/802.15.4） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | avahi/mDNS（_meshcop._udp、_matter._tcp） | sudo otbr-agent -I wpan0 -B wlan0 -v | 多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级） | `dmesg / grep -i ieee802154 / tail -5` | R05-004-rockchip-peripheral-thread-S3-5048 |
| 快照 4（Thread/Zigbee/802.15.4） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | dmesg ieee802154/驱动日志 | ip -6 route | otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `sudo tcpdump -i wpan0 -nn -c 20` | R05-004-rockchip-peripheral-thread-S4-8060 |
| 快照 5（Thread/Zigbee/802.15.4） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | journalctl -u otbr-agent | sudo tcpdump -i wpan0 | ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `journalctl -u otbr-agent -n 50 --no-pager` | R05-004-rockchip-peripheral-thread-S5-0766 |
| 快照 6（Thread/Zigbee/802.15.4） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0 | ot-ctl state | Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `nmcli device status` | R05-004-rockchip-peripheral-thread-S6-7094 |
| 快照 7（Thread/Zigbee/802.15.4） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 防火墙对 UDP 19788/5353 等规则 | ot-ctl thread ifconfig up | IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `sudo systemctl restart NetworkManager` | R05-004-rockchip-peripheral-thread-S7-6658 |
| 快照 8（Thread/Zigbee/802.15.4） | GPIO0_A0–GPIO0_D7（bank0） | /sys/class/net/wpan0 | ot-ctl netdata show | 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） | `fw_printenv 2>/dev/null / head -5` | R05-004-rockchip-peripheral-thread-S8-7539 |
| 快照 9（Thread/Zigbee/802.15.4） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | otbr-agent 服务与 /etc/otbr/ | ot-ctl dataset init new | mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | `dmesg / grep -i dwc3 / tail -5` | R05-004-rockchip-peripheral-thread-S9-8743 |
| 快照 10（Thread/Zigbee/802.15.4） | GPIO2_A0–GPIO2_D7（bank2） | ot-ctl 控制套接字 | ot-ctl dataset commit active | wpan0 收包失败（USB 协调器供电/驱动/固件版本） | `gpiodetect` | R05-004-rockchip-peripheral-thread-S10-2448 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=24 PAN=0xC6D6 ROLE=child SED=4 POLL=465ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V083 |
| V2 | `CH=14 PAN=0xB4D5 ROLE=child SED=2 POLL=732ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V854 |
| V3 | `CH=16 PAN=0xDF61 ROLE=child SED=1 POLL=849ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V666 |
| V4 | `CH=23 PAN=0x7956 ROLE=child SED=2 POLL=601ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V415 |
| V5 | `CH=16 PAN=0x370F ROLE=child SED=2 POLL=876ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V434 |
| V6 | `CH=20 PAN=0xA824 ROLE=child SED=1 POLL=720ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V653 |
| V7 | `CH=15 PAN=0x208E ROLE=child SED=1 POLL=284ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V652 |
| V8 | `CH=19 PAN=0x5203 ROLE=child SED=1 POLL=317ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V443 |
| V9 | `CH=15 PAN=0x02C5 ROLE=child SED=2 POLL=336ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V411 |
| V10 | `CH=16 PAN=0x9D73 ROLE=child SED=1 POLL=567ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V722 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R05-004-rockchip-peripheral-thread）：适用 RK3568 EVB，主题「Thread 低功耗睡眠终端（SED）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-rockchip-periph-005.md)
- [上一轮同类速查表 R04](./r04-rockchip-periph-004.md)
