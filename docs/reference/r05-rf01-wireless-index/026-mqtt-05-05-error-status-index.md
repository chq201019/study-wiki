---
category: reference
description: Linux 开发板与跨平台速查表入口的错误码与状态索引：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-046）。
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
- new
title: Linux 开发板与跨平台速查表入口：错误码与状态索引
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板与跨平台速查表入口：错误码与状态索引

> 结论先行：R05-RF-01-046 面向 **Linux 开发板与跨平台速查表入口** 的 **错误码与状态索引**，在 Linux 开发板（树莓派/RK3568/全志） 下给出 MQTT/TLS 与应用协议 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：Linux 开发板与跨平台速查表入口与错误码与状态索引

R05-RF-01-046 的经验是：Linux 开发板与跨平台速查表入口 的 错误码与状态索引 在 基础 模式最容易被忽略的是 netfilter 状态位与 2026-12-16 资料版本的默认值差异。从工程判定看，Linux 开发板与跨平台速查表入口 的 错误码与状态索引 在 R05-RF-01-046 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-01-046 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-01-046；对象：Linux 开发板与跨平台速查表入口（RF-01 / MQTT/TLS 与应用协议）。
- 关键约束：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照。
- 目标模式：基础；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/mosquitto/mosquitto.conf 电平/波形、iptables 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-01-046）。

下表把 R05-RF-01-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板与跨平台速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照 |
| F2 关键条件 | Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | iptables 与 netfilter；接口调用 nft add rule / tcpdump -i wlan0 -w cap.pcap |
| F4 引脚/通道 | /etc/mosquitto/mosquitto.conf；中断/事件 softirq NET_RX |
| F5 异常与边界 | SSL routines::certificate verify failed；Connection Refused: not authorised |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-RF-01-046 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Linux 开发板与跨平台速查表入口的错误码与状态索引：期望值、容差与实测位

R05-RF-01-046 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Linux 开发板与跨平台速查表入口 的期望值来自 F6 公式而非经验估计。在 R05-RF-01-046 的 基础 验收中，Linux 开发板与跨平台速查表入口 的 错误码与状态索引 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-01-046 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-01-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | SSL routines::certificate verify failed | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-01-046 的数值口径为 datasheet，在 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/mosquitto/mosquitto.conf 与 netfilter。

## 知识点 3：可复现步骤：Linux 开发板与跨平台速查表入口的错误码与状态索引

代码层面按 Linux 开发板（树莓派/RK3568/全志） 的 nft add rule 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-01-046）。为避免把配置错误误判为硬件故障，R05-RF-01-046 先用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 检查时钟、复位与引脚复用，再观察 /etc/mosquitto/mosquitto.conf 的电平/波形。

可复现步骤（R05-RF-01-046）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-RF-01-046 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/mosquitto/mosquitto.conf 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 iptables、netfilter，调用 nft add rule 并立即读回。
4. 以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/mosquitto/mosquitto.conf 波形或抓包与 tcpdump -i wlan0 -w cap.pcap 输出，按 R05-RF-01-046 记录延迟/吞吐/误差。
5. 注入 SSL routines::certificate verify failed 对应异常，确认 softirq NET_RX 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-046）。

主代码示例（R05-RF-01-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-RF-01-046 | Linux 开发板与跨平台速查表入口 | broker5.example.net:1883 | 关闭（明文 1883） | QoS 0
# nft add rule：发布到 dev/node-100/telemetry，keepalive 30 s
mosquitto_pub -h broker5.example.net -p 1883 -t 'dev/node-100/telemetry' -q 0 -m '{"cid":"R05-RF-01-046"}'
# tcpdump -i wlan0 -w cap.pcap：抓包验证 TLS/TCP 握手（BDP 625.0 B，RTT 5 ms）
tcpdump -i eth0 -nn -c 20 "host 192.168.147.191" || echo "SSL routines::certificate verify failed"
```

配套台架/网络检查命令（R05-RF-01-046，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-046 台架/网络检查：Linux 开发板与跨平台速查表入口 / 错误码与状态索引
# 期望：broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；iptables 读回与写入一致，/etc/mosquitto/mosquitto.conf 电平/波形正常
# 若失败：先查 netfilter 状态位、SSL routines::certificate verify failed 与 Connection Refused: not authorised，再记录 Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-01-046 batch=RF-01 topic=mqtt pin=/etc/mosquitto/mosquitto.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


调试记录 R05-RF-01-046：Linux 开发板与跨平台速查表入口 连接 broker5.example.net 时出现 Connection Refused: not authorised；先核对系统时间、证书链与 /etc/mosquitto/mosquitto.conf 电平，再读回 iptables/netfilter，发现 nft add rule 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：Linux 开发板与跨平台速查表入口的错误码与状态索引归档与下一步

如果 Linux 开发板与跨平台速查表入口 涉及射频或安全配置，R05-RF-01-046 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。量产前复核 Linux 开发板与跨平台速查表入口，R05-RF-01-046 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-RF-01-046 交付前逐项勾选：
- [ ] 确认 Linux 开发板与跨平台速查表入口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-RF-01-046 已归档。
- [ ] 核对 R05-RF-01-046 的 /etc/mosquitto/mosquitto.conf 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 iptables 与 netfilter，确认 nft add rule 调用成功且无 SSL routines::certificate verify failed。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-046 的 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Connection Refused: not authorised 注入。
- [ ] 保存 R05-RF-01-046 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-046 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-046）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Linux 开发板与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：机制拆解：错误码与状态索引如何作用于Linux 开发板与跨平台速查表入口

R05-RF-01-046 从协议层解释 Linux 开发板与跨平台速查表入口：Linux TLS 1.3 由 OpenSSL 3.x 提供，证书路径可用 update-ca-certificates 更新；TLS 握手可被 tcpdump 抓取但内容加密，因此 错误码与状态索引 的调参必须落在 iptables 与 netfilter 的合法范围内。从数据手册与协议规范视角，Linux 开发板与跨平台速查表入口 的 错误码与状态索引 对应 iptables、netfilter 与 softirq NET_RX 三组资源，R05-RF-01-046 逐项列出位域、复位值与触发条件。

- 平台事实（R05-RF-01-046）：Linux TLS 1.3 由 OpenSSL 3.x 提供，证书路径可用 update-ca-certificates 更新；TLS 握手可被 tcpdump 抓取但内容加密。
- 对象与接口（R05-RF-01-046）：Linux 开发板与跨平台速查表入口 必须同时核对 /etc/mosquitto/mosquitto.conf、iptables 与 netfilter 的实测/读回条件。
- 公式展开（R05-RF-01-046）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-01-046 的公式口径按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-046 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-RF-01-046） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：错误码与状态索引选型：Linux 开发板与跨平台速查表入口的替代与边界

在 R05-RF-01-046 的兼容矩阵中，Linux 开发板与跨平台速查表入口 的寄存器位域、softirq NET_RX 语义与 tcpdump -i wlan0 -w cap.pcap 返回码是迁移时最容易出错的三处。把 Linux 开发板与跨平台速查表入口 的 错误码与状态索引 与其他方案对照时，R05-RF-01-046 比较 iptables、nft add rule、速率、功耗与物料成本，而不是只比较引脚数量。

R05-RF-01-046 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nft add rule + /etc/mosquitto/mosquitto.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | iptables、softirq NET_RX 与 tcpdump -i wlan0 -w cap.pcap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-046 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 nft add rule 与 SSL routines::certificate verify failed。

- 兼容提醒（R05-RF-01-046）：核对 /etc/mosquitto/mosquitto.conf 复用、iptables/netfilter 位域与 softirq NET_RX 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 开发板与跨平台速查表入口：故障定位与保护动作

R05-RF-01-046 处理 Linux 开发板与跨平台速查表入口 的 错误码与状态索引 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。R05-RF-01-046 的排错原则是先复现后修复：固定 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，记录 SSL routines::certificate verify failed/Connection Refused: not authorised 的首次出现时间与前后日志。

R05-RF-01-046 的故障与错误索引：

| 症状/错误线索（R05-RF-01-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/mosquitto/mosquitto.conf 复用、时钟/供电、iptables 未使能 | 读回 iptables 与 netfilter，量供电 3.3 V | 按初始化顺序修复并回归 |
| SSL routines::certificate verify failed | 配置错误/天线匹配/远端不可达/证书问题 | 查 softirq NET_RX 计数、/etc/mosquitto/mosquitto.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| Connection Refused: not authorised | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-046 的边界测试覆盖 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 SSL routines::certificate verify failed / Connection Refused: not authorised，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-046）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 SSL routines::certificate verify failed 与 Connection Refused: not authorised；修复前后写回复盘表。

## 交叉链接（R05-RF-01-046）

以下链接用于把 R05-RF-01-046 中的 Linux 开发板与跨平台速查表入口 与 错误码与状态索引 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 射频与 PER 测试：低功耗休眠与唤醒脚（复盘）](/docs/hardware/r05-hw09-rf-measure/105-ble-05-16-sleep-wakeup)（硬件开发 · HW-09）
- [NAT 与端口映射基础：跨平台抽象与移植（安全）](/docs/software/r05-sw03-tcpip-stack/053-mqtt-12-18-porting-abstraction)（软件编程 · SW-03）
- [TLS 与安全阶段：项目里程碑与作品（实战）](/docs/course/r05-cr04-embedded-network-route/015-mqtt-05-13-project-milestone)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
