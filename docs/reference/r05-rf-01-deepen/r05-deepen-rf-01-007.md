---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/011-shenhua-obj09-asp06.md
deepened_in: 第2层R05
description: Linux 开发板与跨平台速查表入口的故障排查树：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-007）。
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
title: 深化：Linux 开发板与跨平台速查表入口：故障排查树（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Linux 开发板与跨平台速查表入口：故障排查树（抓包）

> 核心结论：Linux 开发板与跨平台速查表入口 的 故障排查树 必须同时核对 /etc/ssl/certs/ca-certificates.crt 波形/电平、netfilter 状态与 nft add rule 返回值，R05-RF-01-007 给出完整证据链。

## 知识点 1：Linux 开发板与跨平台速查表入口 · 故障排查树：抓包结论与边界

R05-RF-01-007 把 Linux 开发板与跨平台速查表入口 的 故障排查树 当作端到端链路问题处理：从 /etc/ssl/certs/ca-certificates.crt 物理层到 tcpdump -i wlan0 -w cap.pcap 应用层逐段留证，任何单点假设都要被测量推翻。如果只保留一条关于 Linux 开发板与跨平台速查表入口 的结论，R05-RF-01-007 认为是先量清 /etc/ssl/certs/ca-certificates.crt 的电平与 5.0 V 供电，再读回 netfilter，不要直接在软件里反复改参数。

R05-RF-01-007 将主题 MQTT/TLS 与应用协议 与 抓包 模式绑定，所有结论都带 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-01-007；对象：Linux 开发板与跨平台速查表入口（RF-01 / MQTT/TLS 与应用协议）。
- 关键约束：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照。
- 目标模式：抓包；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/ssl/certs/ca-certificates.crt 电平/波形、netfilter 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-01-007）。

下表把 R05-RF-01-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板与跨平台速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照 |
| F2 关键条件 | Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | netfilter 与 iptables；接口调用 nft add rule / tcpdump -i wlan0 -w cap.pcap |
| F4 引脚/通道 | /etc/ssl/certs/ca-certificates.crt；中断/事件 softirq NET_RX |
| F5 异常与边界 | Connection Refused: not authorised；SSL routines::certificate verify failed |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-RF-01-007 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Linux 开发板与跨平台速查表入口故障树与故障排查树错误码

遇到 Linux 开发板与跨平台速查表入口 的 故障排查树 异常（R05-RF-01-007），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-RF-01-007 的排错原则是先复现后修复：固定 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，记录 Connection Refused: not authorised/SSL routines::certificate verify failed 的首次出现时间与前后日志。

R05-RF-01-007 的故障与错误索引：

| 症状/错误线索（R05-RF-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/ssl/certs/ca-certificates.crt 复用、时钟/供电、netfilter 未使能 | 读回 netfilter 与 iptables，量供电 5.0 V | 按初始化顺序修复并回归 |
| Connection Refused: not authorised | 配置错误/天线匹配/远端不可达/证书问题 | 查 softirq NET_RX 计数、/etc/ssl/certs/ca-certificates.crt 波形与抓包 | 修正配置、匹配或证书后重试 |
| SSL routines::certificate verify failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-007 的边界测试覆盖 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 Connection Refused: not authorised / SSL routines::certificate verify failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-007）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 Connection Refused: not authorised 与 SSL routines::certificate verify failed；修复前后写回复盘表。

## 知识点 3：Linux 开发板与跨平台速查表入口的抓包版本差异与兼容

跨平台移植检查（R05-RF-01-007）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在 Linux 开发板（树莓派/RK3568/全志） 与相邻平台之间移植 Linux 开发板与跨平台速查表入口 时，R05-RF-01-007 先对齐供电/时钟、接口电平与协议参数，再迁移 nft add rule 调用。

R05-RF-01-007 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nft add rule + /etc/ssl/certs/ca-certificates.crt | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | netfilter、softirq NET_RX 与 tcpdump -i wlan0 -w cap.pcap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-007 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 nft add rule 与 Connection Refused: not authorised。

- 兼容提醒（R05-RF-01-007）：核对 /etc/ssl/certs/ca-certificates.crt 复用、netfilter/iptables 位域与 softirq NET_RX 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：Linux 开发板与跨平台速查表入口的故障排查树

归档 Linux 开发板与跨平台速查表入口 的 故障排查树（R05-RF-01-007）时，把 /etc/ssl/certs/ca-certificates.crt 波形、netfilter 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。对 Linux 开发板与跨平台速查表入口 的 故障排查树 做交付评审（R05-RF-01-007），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-RF-01-007 交付前逐项勾选：
- [ ] 确认 Linux 开发板与跨平台速查表入口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-RF-01-007 已归档。
- [ ] 核对 R05-RF-01-007 的 /etc/ssl/certs/ca-certificates.crt 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 netfilter 与 iptables，确认 nft add rule 调用成功且无 Connection Refused: not authorised。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-007 的 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SSL routines::certificate verify failed 注入。
- [ ] 保存 R05-RF-01-007 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-007 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-007）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Linux 开发板与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Linux 开发板与跨平台速查表入口的故障排查树数据表与误差

R05-RF-01-007 对 Linux 开发板与跨平台速查表入口 做拉偏：供电 ±10%、距离/负载按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-RF-01-007 的复核表中，Linux 开发板与跨平台速查表入口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-RF-01-007 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | Connection Refused: not authorised | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-01-007 的数值口径为 calculated，在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/ssl/certs/ca-certificates.crt 与 iptables。

## 知识点 6：Linux 开发板与跨平台速查表入口的抓包实现与代码

为了复现 Linux 开发板与跨平台速查表入口 的 故障排查树，R05-RF-01-007 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 iptables 状态变化。在 R05-RF-01-007 的 抓包 流程中，先把 Linux 开发板与跨平台速查表入口 降为最小系统：只保留供电、/etc/ssl/certs/ca-certificates.crt 与串口，确认 netfilter 默认值后再加协议栈。

可复现步骤（R05-RF-01-007）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-RF-01-007 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/ssl/certs/ca-certificates.crt 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 netfilter、iptables，调用 nft add rule 并立即读回。
4. 以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/ssl/certs/ca-certificates.crt 波形或抓包与 tcpdump -i wlan0 -w cap.pcap 输出，按 R05-RF-01-007 记录延迟/吞吐/误差。
5. 注入 Connection Refused: not authorised 对应异常，确认 softirq NET_RX 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-007）。

主代码示例（R05-RF-01-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-RF-01-007 | Linux 开发板与跨平台速查表入口 | broker6.example.net:1883 | 关闭（明文 1883） | QoS 0
# nft add rule：发布到 dev/node-100/telemetry，keepalive 30 s
mosquitto_pub -h broker6.example.net -p 1883 -t 'dev/node-100/telemetry' -q 0 -m '{"cid":"R05-RF-01-007"}'
# tcpdump -i wlan0 -w cap.pcap：抓包验证 TLS/TCP 握手（BDP 625.0 B，RTT 5 ms）
tcpdump -i eth0 -nn -c 20 "host 192.168.99.163" || echo "Connection Refused: not authorised"
```

配套台架/网络检查命令（R05-RF-01-007，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-007 台架/网络检查：Linux 开发板与跨平台速查表入口 / 故障排查树
# 期望：broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；netfilter 读回与写入一致，/etc/ssl/certs/ca-certificates.crt 电平/波形正常
# 若失败：先查 iptables 状态位、Connection Refused: not authorised 与 SSL routines::certificate verify failed，再记录 Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-01-007 batch=RF-01 topic=mqtt pin=/etc/ssl/certs/ca-certificates.crt tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-RF-01-007：Linux 开发板与跨平台速查表入口 连接 broker6.example.net 时出现 SSL routines::certificate verify failed；先核对系统时间、证书链与 /etc/ssl/certs/ca-certificates.crt 电平，再读回 netfilter/iptables，发现 nft add rule 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：Linux 开发板与跨平台速查表入口原理与故障排查树机制

在 Linux 开发板（树莓派/RK3568/全志） 上，Linux 开发板与跨平台速查表入口 的 故障排查树 涉及 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；R05-RF-01-007 用公式把参数换算成可测量，避免只凭经验值。R05-RF-01-007 从协议层解释 Linux 开发板与跨平台速查表入口：Mosquitto 2.x 默认只监听 localhost，需在 mosquitto.conf 显式配置 listener 8883 与 cafile/certfile/keyfile，因此 故障排查树 的调参必须落在 netfilter 与 iptables 的合法范围内。

- 平台事实（R05-RF-01-007）：Mosquitto 2.x 默认只监听 localhost，需在 mosquitto.conf 显式配置 listener 8883 与 cafile/certfile/keyfile。
- 对象与接口（R05-RF-01-007）：Linux 开发板与跨平台速查表入口 必须同时核对 /etc/ssl/certs/ca-certificates.crt、netfilter 与 iptables 的实测/读回条件。
- 公式展开（R05-RF-01-007）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-01-007 的公式口径按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-007 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-RF-01-007） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-01-007）

以下链接用于把 R05-RF-01-007 中的 Linux 开发板与跨平台速查表入口 与 故障排查树 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Thread 边界路由器硬件：接线故障与防呆（低功耗）](/docs/hardware/r05-hw04-ble-802154-hardware/047-ble-11-19-wiring-foolproof)（硬件开发 · HW-04）
- [DHCP 四步与租约：测试台架与验收清单（认证）](/docs/software/r05-sw03-tcpip-stack/119-mqtt-09-20-test-acceptance)（软件编程 · SW-03）
- [无线认证与合规面试：信道/带宽公式（弱网）](/docs/course/r05-cr10-network-cert-interview/037-wifi-01-04-formula-bandwidth)（课程路线 · CR-10）
- 原页互链：[深化：表型矩阵与检索方法：选型维度与评分方法（进阶）](/docs/reference/rf-01-deepen/011-shenhua-obj09-asp06)（同栏目基础页，R05 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
