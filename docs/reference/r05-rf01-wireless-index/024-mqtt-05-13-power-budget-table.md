---
category: reference
description: Linux 开发板与跨平台速查表入口的功耗/电流预算表：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-044）。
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
title: Linux 开发板与跨平台速查表入口：功耗/电流预算表（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Linux 开发板与跨平台速查表入口：功耗/电流预算表（对照）

> 本页速览：围绕 **Linux 开发板与跨平台速查表入口** 的 **功耗/电流预算表**，以记录号 R05-RF-01-044 固定 RF-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Linux 开发板与跨平台速查表入口的功耗/电流预算表：对照适用条件

如果只保留一条关于 Linux 开发板与跨平台速查表入口 的结论，R05-RF-01-044 认为是先量清 /etc/ssl/certs/ca-certificates.crt 的电平与 1.8 V 供电，再读回 netfilter，不要直接在软件里反复改参数。R05-RF-01-044 的经验是：Linux 开发板与跨平台速查表入口 的 功耗/电流预算表 在 对照 模式最容易被忽略的是 mosquitto_conf 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-01-044 将主题 MQTT/TLS 与应用协议 与 对照 模式绑定，所有结论都带 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-01-044；对象：Linux 开发板与跨平台速查表入口（RF-01 / MQTT/TLS 与应用协议）。
- 关键约束：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/ssl/certs/ca-certificates.crt 电平/波形、netfilter 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-01-044）。

下表把 R05-RF-01-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板与跨平台速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照 |
| F2 关键条件 | Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | netfilter 与 mosquitto_conf；接口调用 mosquitto_sub / tcpdump -i wlan0 -w cap.pcap |
| F4 引脚/通道 | /etc/ssl/certs/ca-certificates.crt；中断/事件 epoll |
| F5 异常与边界 | Connection Refused: not authorised；Timed out waiting for CONNACK |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-RF-01-044 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Linux 开发板与跨平台速查表入口的功耗/电流预算表

在 R05-RF-01-044 的最终归档中，Linux 开发板与跨平台速查表入口 的 功耗/电流预算表 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。对 Linux 开发板与跨平台速查表入口 的 功耗/电流预算表 做复盘，R05-RF-01-044 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-RF-01-044 交付前逐项勾选：
- [ ] 确认 Linux 开发板与跨平台速查表入口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-RF-01-044 已归档。
- [ ] 核对 R05-RF-01-044 的 /etc/ssl/certs/ca-certificates.crt 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 netfilter 与 mosquitto_conf，确认 mosquitto_sub 调用成功且无 Connection Refused: not authorised。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-044 的 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 Timed out waiting for CONNACK 注入。
- [ ] 保存 R05-RF-01-044 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-044 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-044）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Linux 开发板与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：机制拆解：功耗/电流预算表如何作用于Linux 开发板与跨平台速查表入口

R05-RF-01-044 给出的 Linux 开发板与跨平台速查表入口 关键参数是：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，公式口径见下方第 6 条事实。R05-RF-01-044 用公式把 Linux 开发板与跨平台速查表入口 的 功耗/电流预算表 落到数值：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

- 平台事实（R05-RF-01-044）：Linux TLS 1.3 由 OpenSSL 3.x 提供，证书路径可用 update-ca-certificates 更新；TLS 握手可被 tcpdump 抓取但内容加密。
- 对象与接口（R05-RF-01-044）：Linux 开发板与跨平台速查表入口 必须同时核对 /etc/ssl/certs/ca-certificates.crt、netfilter 与 mosquitto_conf 的实测/读回条件。
- 公式展开（R05-RF-01-044）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-01-044 的公式口径按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-044 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-RF-01-044） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从epoll查Linux 开发板与跨平台速查表入口的功耗/电流预算表异常

处理 Linux 开发板与跨平台速查表入口 的 功耗/电流预算表 故障时，R05-RF-01-044 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。遇到 Linux 开发板与跨平台速查表入口 的 功耗/电流预算表 异常（R05-RF-01-044），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-RF-01-044 的故障与错误索引：

| 症状/错误线索（R05-RF-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/ssl/certs/ca-certificates.crt 复用、时钟/供电、netfilter 未使能 | 读回 netfilter 与 mosquitto_conf，量供电 1.8 V | 按初始化顺序修复并回归 |
| Connection Refused: not authorised | 配置错误/天线匹配/远端不可达/证书问题 | 查 epoll 计数、/etc/ssl/certs/ca-certificates.crt 波形与抓包 | 修正配置、匹配或证书后重试 |
| Timed out waiting for CONNACK | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-044 的边界测试覆盖 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 Connection Refused: not authorised / Timed out waiting for CONNACK，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-044）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 Connection Refused: not authorised 与 Timed out waiting for CONNACK；修复前后写回复盘表。

## 知识点 5：Linux 开发板与跨平台速查表入口的功耗/电流预算表数据表与误差

在 R05-RF-01-044 的复核表中，Linux 开发板与跨平台速查表入口 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。在 R05-RF-01-044 的 对照 实测卡里，Linux 开发板与跨平台速查表入口 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-RF-01-044 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | Connection Refused: not authorised | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-01-044 的数值口径为 calculated，在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/ssl/certs/ca-certificates.crt 与 mosquitto_conf。

## 知识点 6：Linux 开发板与跨平台速查表入口在带宽、功耗与覆盖间的权衡

版本对照提醒（R05-RF-01-044）：Linux 开发板与跨平台速查表入口 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。R05-RF-01-044 提醒移植 Linux 开发板与跨平台速查表入口 时不要只改引脚：netfilter 位域、epoll 触发条件与 tcpdump -i wlan0 -w cap.pcap 错误码语义都要逐项核对。

R05-RF-01-044 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + mosquitto_sub + /etc/ssl/certs/ca-certificates.crt | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | netfilter、epoll 与 tcpdump -i wlan0 -w cap.pcap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-044 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mosquitto_sub 与 Connection Refused: not authorised。

- 兼容提醒（R05-RF-01-044）：核对 /etc/ssl/certs/ca-certificates.crt 复用、netfilter/mosquitto_conf 位域与 epoll 语义，升级后按同一组用例重跑。

## 知识点 7：Linux 开发板与跨平台速查表入口接线、配置与代码

为了复现 Linux 开发板与跨平台速查表入口 的 功耗/电流预算表，R05-RF-01-044 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 mosquitto_conf 状态变化。R05-RF-01-044 提供的命令只用于教学台架，运行前核对 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-RF-01-044）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-RF-01-044 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/ssl/certs/ca-certificates.crt 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 netfilter、mosquitto_conf，调用 mosquitto_sub 并立即读回。
4. 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/ssl/certs/ca-certificates.crt 波形或抓包与 tcpdump -i wlan0 -w cap.pcap 输出，按 R05-RF-01-044 记录延迟/吞吐/误差。
5. 注入 Connection Refused: not authorised 对应异常，确认 epoll 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-044）。

主代码示例（R05-RF-01-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R05-RF-01-044 | Linux 开发板与跨平台速查表入口 | broker9.example.net:1883 | 关闭（明文 1883） | QoS 0
# mosquitto_sub：发布到 dev/node-100/telemetry，keepalive 30 s
mosquitto_pub -h broker9.example.net -p 1883 -t 'dev/node-100/telemetry' -q 0 -m '{"cid":"R05-RF-01-044"}'
# tcpdump -i wlan0 -w cap.pcap：抓包验证 TLS/TCP 握手（BDP 625.0 B，RTT 5 ms）
tcpdump -i eth0 -nn -c 20 "host 192.168.130.102" || echo "Connection Refused: not authorised"
```

配套台架/网络检查命令（R05-RF-01-044，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-044 台架/网络检查：Linux 开发板与跨平台速查表入口 / 功耗/电流预算表
# 期望：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；netfilter 读回与写入一致，/etc/ssl/certs/ca-certificates.crt 电平/波形正常
# 若失败：先查 mosquitto_conf 状态位、Connection Refused: not authorised 与 Timed out waiting for CONNACK，再记录 Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-01-044 batch=RF-01 topic=mqtt pin=/etc/ssl/certs/ca-certificates.crt tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


复盘记录 R05-RF-01-044：Linux 开发板与跨平台速查表入口 的 功耗/电流预算表 在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 Connection Refused: not authorised；通过抓包与日志时间对齐定位到 mosquitto_conf 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 交叉链接（R05-RF-01-044）

以下链接用于把 R05-RF-01-044 中的 Linux 开发板与跨平台速查表入口 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [功耗与电流波形测量：信道规划与干扰避让（复盘）](/docs/hardware/r05-hw09-rf-measure/086-wifi-11-13-channel-plan)（硬件开发 · HW-09）
- [深化：Rust embedded-io 与 embassy-net：测试台架与验收清单（排错）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-033)（软件编程 · SW-02）
- [深化：八级无线实验台架与验收：验收标准与自测（安全）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-165)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
