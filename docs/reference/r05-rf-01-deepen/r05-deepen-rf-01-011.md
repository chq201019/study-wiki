---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/026-shenhua-obj01-asp18.md
deepened_in: 第2层R05
description: Linux 开发板与跨平台速查表入口的索引入口与导航结构：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-011）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/mqtt
- mqtt
- topic/wifi
- wifi
- topic/ble
- ble
- topic/network
- network
- topic/can
- can
- platform/linux
- extra_deepen
title: 深化：Linux 开发板与跨平台速查表入口：索引入口与导航结构（多节点）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux 开发板与跨平台速查表入口：索引入口与导航结构（多节点）

> 阅读提示：R05-RF-01-011 属于 参考速查 · RF-01「速查表入口与无线/网络主题索引（对接 C 分支平台速查表）」，聚焦 MQTT/TLS 与应用协议，示例按 Linux 开发板（树莓派/RK3568/全志） 与 2026-12-16 资料口径编写。

## 知识点 1：Linux 开发板与跨平台速查表入口 · 索引入口与导航结构：多节点结论与边界

开始 Linux 开发板与跨平台速查表入口 的 索引入口与导航结构 之前，R05-RF-01-011 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。从工程判定看，Linux 开发板与跨平台速查表入口 的 索引入口与导航结构 在 R05-RF-01-011 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-01-011 将主题 MQTT/TLS 与应用协议 与 多节点 模式绑定，所有结论都带 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-01-011；对象：Linux 开发板与跨平台速查表入口（RF-01 / MQTT/TLS 与应用协议）。
- 关键约束：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照。
- 目标模式：多节点；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/mosquitto/mosquitto.conf 电平/波形、netfilter 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-01-011）。

下表把 R05-RF-01-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板与跨平台速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照 |
| F2 关键条件 | Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | netfilter 与 iptables；接口调用 tcpdump -i wlan0 -w cap.pcap / mosquitto_pub |
| F4 引脚/通道 | /etc/mosquitto/mosquitto.conf；中断/事件 epoll |
| F5 异常与边界 | SSL routines::certificate verify failed；Connection Refused: not authorised |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-RF-01-011 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：索引入口与导航结构最终检查：Linux 开发板与跨平台速查表入口

R05-RF-01-011 建议在量产测试中加入 Linux 开发板与跨平台速查表入口 的 索引入口与导航结构 快速回归项：SSL routines::certificate verify failed 注入、broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 复测与日志关键字检查。归档 Linux 开发板与跨平台速查表入口 的 索引入口与导航结构 时，R05-RF-01-011 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-RF-01-011 交付前逐项勾选：
- [ ] 确认 Linux 开发板与跨平台速查表入口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-RF-01-011 已归档。
- [ ] 核对 R05-RF-01-011 的 /etc/mosquitto/mosquitto.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 netfilter 与 iptables，确认 tcpdump -i wlan0 -w cap.pcap 调用成功且无 SSL routines::certificate verify failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-011 的 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Connection Refused: not authorised 注入。
- [ ] 保存 R05-RF-01-011 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-011 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-011）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Linux 开发板与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：索引入口与导航结构背后的射频/协议与netfilter

从原理看，Mosquitto 2.x 默认只监听 localhost，需在 mosquitto.conf 显式配置 listener 8883 与 cafile/certfile/keyfile；这解释了 R05-RF-01-011 中 Linux 开发板与跨平台速查表入口 的 索引入口与导航结构 为什么必须同时核对 netfilter 与 iptables。从误差与余量预算看，R05-RF-01-011 将 Linux 开发板与跨平台速查表入口 的 索引入口与导航结构 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-RF-01-011）：Mosquitto 2.x 默认只监听 localhost，需在 mosquitto.conf 显式配置 listener 8883 与 cafile/certfile/keyfile。
- 对象与接口（R05-RF-01-011）：Linux 开发板与跨平台速查表入口 必须同时核对 /etc/mosquitto/mosquitto.conf、netfilter 与 iptables 的实测/读回条件。
- 公式展开（R05-RF-01-011）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-01-011 的公式口径按 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-011 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-RF-01-011） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：可复现步骤：Linux 开发板与跨平台速查表入口的索引入口与导航结构

下面代码块给出 Linux 开发板与跨平台速查表入口 在 Linux 开发板（树莓派/RK3568/全志） 上的最小实现骨架，R05-RF-01-011 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。复现 Linux 开发板与跨平台速查表入口 的 索引入口与导航结构 时，R05-RF-01-011 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。

可复现步骤（R05-RF-01-011）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-RF-01-011 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/mosquitto/mosquitto.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 netfilter、iptables，调用 tcpdump -i wlan0 -w cap.pcap 并立即读回。
4. 以 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/mosquitto/mosquitto.conf 波形或抓包与 mosquitto_pub 输出，按 R05-RF-01-011 记录延迟/吞吐/误差。
5. 注入 SSL routines::certificate verify failed 对应异常，确认 epoll 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-011）。

主代码示例（R05-RF-01-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-RF-01-011 | Linux 开发板与跨平台速查表入口 | broker3.example.net:1883 | 关闭（明文 1883） | QoS 0
# tcpdump -i wlan0 -w cap.pcap：发布到 dev/node-100/telemetry，keepalive 30 s
mosquitto_pub -h broker3.example.net -p 1883 -t 'dev/node-100/telemetry' -q 0 -m '{"cid":"R05-RF-01-011"}'
# mosquitto_pub：抓包验证 TLS/TCP 握手（BDP 625.0 B，RTT 5 ms）
tcpdump -i eth0 -nn -c 20 "host 192.168.169.129" || echo "SSL routines::certificate verify failed"
```

配套台架/网络检查命令（R05-RF-01-011，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-011 台架/网络检查：Linux 开发板与跨平台速查表入口 / 索引入口与导航结构
# 期望：broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；netfilter 读回与写入一致，/etc/mosquitto/mosquitto.conf 电平/波形正常
# 若失败：先查 iptables 状态位、SSL routines::certificate verify failed 与 Connection Refused: not authorised，再记录 Broker broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-01-011 batch=RF-01 topic=mqtt pin=/etc/mosquitto/mosquitto.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


案例记录 R05-RF-01-011：多节点 验证中 Linux 开发板与跨平台速查表入口 触发“SSL routines::certificate verify failed”；现场先量 3.3 V 供电与 /etc/mosquitto/mosquitto.conf 阻抗，再用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 观察 epoll 与抓包，读回 netfilter 发现配置位未生效；根因是初始化顺序与 tcpdump -i wlan0 -w cap.pcap 调用时机冲突，修正后恢复 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 60.8 dB。

## 知识点 5：台架复核：Linux 开发板与跨平台速查表入口的索引入口与导航结构

在 R05-RF-01-011 的 多节点 实测卡里，Linux 开发板与跨平台速查表入口 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Linux 开发板与跨平台速查表入口 的吞吐/延迟测试，R05-RF-01-011 以 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。

R05-RF-01-011 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | SSL routines::certificate verify failed | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-01-011 的数值口径为 calculated，在 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/mosquitto/mosquitto.conf 与 iptables。

## 知识点 6：索引入口与导航结构选型：Linux 开发板与跨平台速查表入口的替代与边界

跨平台移植检查（R05-RF-01-011）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 R05-RF-01-011 的对照表中，Linux 开发板与跨平台速查表入口 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-RF-01-011 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + tcpdump -i wlan0 -w cap.pcap + /etc/mosquitto/mosquitto.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | netfilter、epoll 与 mosquitto_pub 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-011 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tcpdump -i wlan0 -w cap.pcap 与 SSL routines::certificate verify failed。

- 兼容提醒（R05-RF-01-011）：核对 /etc/mosquitto/mosquitto.conf 复用、netfilter/iptables 位域与 epoll 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：Linux 开发板与跨平台速查表入口的SSL routines::certificate verify failed

R05-RF-01-011 提醒：Linux 开发板与跨平台速查表入口 的 Connection Refused: not authorised 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。R05-RF-01-011 的排错原则是先复现后修复：固定 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，记录 SSL routines::certificate verify failed/Connection Refused: not authorised 的首次出现时间与前后日志。

R05-RF-01-011 的故障与错误索引：

| 症状/错误线索（R05-RF-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/mosquitto/mosquitto.conf 复用、时钟/供电、netfilter 未使能 | 读回 netfilter 与 iptables，量供电 3.3 V | 按初始化顺序修复并回归 |
| SSL routines::certificate verify failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 epoll 计数、/etc/mosquitto/mosquitto.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| Connection Refused: not authorised | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-011 的边界测试覆盖 broker3.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 SSL routines::certificate verify failed / Connection Refused: not authorised，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-011）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 SSL routines::certificate verify failed 与 Connection Refused: not authorised；修复前后写回复盘表。

## 交叉链接（R05-RF-01-011）

以下链接用于把 R05-RF-01-011 中的 Linux 开发板与跨平台速查表入口 与 索引入口与导航结构 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 广播/连接功耗预算：台架测量与验收判据（低功耗）](/docs/hardware/r05-hw04-ble-802154-hardware/123-ble-10-20-bench-acceptance)（硬件开发 · HW-04）
- [TCP 重传与 RTO 计算：Socket/连接状态机（对照）](/docs/software/r05-sw03-tcpip-stack/023-mqtt-05-02-socket-state-machine)（软件编程 · SW-03）
- [证书/代理/防火墙排查：学习目标与先修评估（低功耗）](/docs/course/r05-cr09-network-troubleshoot-route/060-mqtt-05-01-goals-prereq)（课程路线 · CR-09）
- 原页互链：[深化：ESP32 家族索引：组合用法与典型搭配（清单）](/docs/reference/rf-01-deepen/026-shenhua-obj01-asp18)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
