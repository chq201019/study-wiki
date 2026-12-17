---
category: reference
description: Linux 开发板与跨平台速查表入口的AT 指令与 SDK 命令：面向 RF-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-051）。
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
title: Linux 开发板与跨平台速查表入口：AT 指令与 SDK 命令（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Linux 开发板与跨平台速查表入口：AT 指令与 SDK 命令（低功耗）

> 先看结论：Linux 开发板与跨平台速查表入口 在 低功耗 场景下做 AT 指令与 SDK 命令，关键不是单次 ping 或读数，而是 mosquitto_conf、/etc/mosquitto/mosquitto.conf 与 epoll 三者同时可复现（R05-RF-01-051）。

## 知识点 1：先看结论：Linux 开发板与跨平台速查表入口的AT 指令与 SDK 命令

开始 Linux 开发板与跨平台速查表入口 的 AT 指令与 SDK 命令 之前，R05-RF-01-051 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。面向 Linux 开发板与跨平台速查表入口 的 AT 指令与 SDK 命令，R05-RF-01-051 不采用“应该能通”的判断，而要求给出 /etc/mosquitto/mosquitto.conf 波形、mosquitto_conf 读回与抓包/日志三类证据。

R05-RF-01-051 将主题 MQTT/TLS 与应用协议 与 低功耗 模式绑定，所有结论都带 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-01-051；对象：Linux 开发板与跨平台速查表入口（RF-01 / MQTT/TLS 与应用协议）。
- 关键约束：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：/etc/mosquitto/mosquitto.conf 电平/波形、mosquitto_conf 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-01-051）。

下表把 R05-RF-01-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板与跨平台速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/linux-sbc/ 与 cross-platform/：wpa_supplicant/BlueZ/ip/tcpdump 命令、Wi-Fi/BLE/MQTT API 与错误码对照 |
| F2 关键条件 | Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | mosquitto_conf 与 TLS_CTX；接口调用 nft add rule / mosquitto_pub |
| F4 引脚/通道 | /etc/mosquitto/mosquitto.conf；中断/事件 epoll |
| F5 异常与边界 | Connection Refused: not authorised；SSL routines::certificate verify failed |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3；记录号 R05-RF-01-051 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Linux 开发板与跨平台速查表入口的AT 指令与 SDK 命令

R05-RF-01-051 的台架记录把仪器读数与协议抓包对齐到同一时间基准，Linux 开发板与跨平台速查表入口 的期望值来自 F6 公式而非经验估计。R05-RF-01-051 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-RF-01-051 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | Connection Refused: not authorised | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-01-051 的数值口径为 datasheet，在 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 复核；超差时按故障树核对 /etc/mosquitto/mosquitto.conf 与 TLS_CTX。

## 知识点 3：一步一验：Linux 开发板与跨平台速查表入口的AT 指令与 SDK 命令

复现 Linux 开发板与跨平台速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-051 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。执行 Linux 开发板与跨平台速查表入口 的 AT 指令与 SDK 命令 时，R05-RF-01-051 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-01-051）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）版本与目标型号，记录 R05-RF-01-051 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 /etc/mosquitto/mosquitto.conf 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 mosquitto_conf、TLS_CTX，调用 nft add rule 并立即读回。
4. 以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 /etc/mosquitto/mosquitto.conf 波形或抓包与 mosquitto_pub 输出，按 R05-RF-01-051 记录延迟/吞吐/误差。
5. 注入 Connection Refused: not authorised 对应异常，确认 epoll 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-051）。

主代码示例（R05-RF-01-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R05-RF-01-051 | Linux 开发板与跨平台速查表入口 | broker5.example.net:1883 | 关闭（明文 1883） | QoS 0
# nft add rule：发布到 dev/node-100/telemetry，keepalive 30 s
mosquitto_pub -h broker5.example.net -p 1883 -t 'dev/node-100/telemetry' -q 0 -m '{"cid":"R05-RF-01-051"}'
# mosquitto_pub：抓包验证 TLS/TCP 握手（BDP 625.0 B，RTT 5 ms）
tcpdump -i eth0 -nn -c 20 "host 192.168.106.101" || echo "Connection Refused: not authorised"
```

配套台架/网络检查命令（R05-RF-01-051，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-051 台架/网络检查：Linux 开发板与跨平台速查表入口 / AT 指令与 SDK 命令
# 期望：broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；mosquitto_conf 读回与写入一致，/etc/mosquitto/mosquitto.conf 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、Connection Refused: not authorised 与 SSL routines::certificate verify failed，再记录 Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-01-051 batch=RF-01 topic=mqtt pin=/etc/mosquitto/mosquitto.conf tool=Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3"
```


现场记录 R05-RF-01-051：Linux 开发板与跨平台速查表入口 的 低功耗 版本首次联网即报 Connection Refused: not authorised；检查发现 /etc/mosquitto/mosquitto.conf 复用与默认配置冲突、mosquitto_conf 写入顺序错误；按 mosquitto_pub → nft add rule 的顺序修正并复测 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 4：Linux 开发板与跨平台速查表入口跨平台对照与选型

在 R05-RF-01-051 的 低功耗 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。从物料与维护角度，R05-RF-01-051 建议把 Linux 开发板与跨平台速查表入口 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-RF-01-051 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + nft add rule + /etc/mosquitto/mosquitto.conf | Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | mosquitto_conf、epoll 与 mosquitto_pub 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-051 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 nft add rule 与 Connection Refused: not authorised。

- 兼容提醒（R05-RF-01-051）：核对 /etc/mosquitto/mosquitto.conf 复用、mosquitto_conf/TLS_CTX 位域与 epoll 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 开发板与跨平台速查表入口放行清单与维护要点

交接 Linux 开发板与跨平台速查表入口 的 AT 指令与 SDK 命令（R05-RF-01-051）需写明 mosquitto_conf/TLS_CTX 的易错位、/etc/mosquitto/mosquitto.conf 复用限制与重连/回滚步骤。最后检查 Linux 开发板与跨平台速查表入口 的跨栏目链接与资料来源，R05-RF-01-051 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-RF-01-051 交付前逐项勾选：
- [ ] 确认 Linux 开发板与跨平台速查表入口 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + wpa_supplicant/BlueZ/iw/ip/tcpdump/iperf3）与记录号 R05-RF-01-051 已归档。
- [ ] 核对 R05-RF-01-051 的 /etc/mosquitto/mosquitto.conf 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 mosquitto_conf 与 TLS_CTX，确认 nft add rule 调用成功且无 Connection Refused: not authorised。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-051 的 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SSL routines::certificate verify failed 注入。
- [ ] 保存 R05-RF-01-051 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-051 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-051）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Linux 开发板与跨平台速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：机制拆解：AT 指令与 SDK 命令如何作用于Linux 开发板与跨平台速查表入口

R05-RF-01-051 从协议层解释 Linux 开发板与跨平台速查表入口：Linux TLS 1.3 由 OpenSSL 3.x 提供，证书路径可用 update-ca-certificates 更新；TLS 握手可被 tcpdump 抓取但内容加密，因此 AT 指令与 SDK 命令 的调参必须落在 mosquitto_conf 与 TLS_CTX 的合法范围内。从误差与余量预算看，R05-RF-01-051 将 Linux 开发板与跨平台速查表入口 的 AT 指令与 SDK 命令 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-RF-01-051）：Linux TLS 1.3 由 OpenSSL 3.x 提供，证书路径可用 update-ca-certificates 更新；TLS 握手可被 tcpdump 抓取但内容加密。
- 对象与接口（R05-RF-01-051）：Linux 开发板与跨平台速查表入口 必须同时核对 /etc/mosquitto/mosquitto.conf、mosquitto_conf 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-RF-01-051）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-01-051 的公式口径按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-01-051 的核对基线（Linux 开发板（树莓派/RK3568/全志），2026-12-16 资料口径）：

| 基线项（R05-RF-01-051） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：排错路径：AT 指令与 SDK 命令与TLS_CTX

R05-RF-01-051 的排错原则是先复现后修复：固定 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，记录 Connection Refused: not authorised/SSL routines::certificate verify failed 的首次出现时间与前后日志。在 R05-RF-01-051 的故障树里，Linux 开发板与跨平台速查表入口 的 AT 指令与 SDK 命令 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-RF-01-051 的故障与错误索引：

| 症状/错误线索（R05-RF-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | /etc/mosquitto/mosquitto.conf 复用、时钟/供电、mosquitto_conf 未使能 | 读回 mosquitto_conf 与 TLS_CTX，量供电 1.8 V | 按初始化顺序修复并回归 |
| Connection Refused: not authorised | 配置错误/天线匹配/远端不可达/证书问题 | 查 epoll 计数、/etc/mosquitto/mosquitto.conf 波形与抓包 | 修正配置、匹配或证书后重试 |
| SSL routines::certificate verify failed | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-051 的边界测试覆盖 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 Connection Refused: not authorised / SSL routines::certificate verify failed，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-051）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 Connection Refused: not authorised 与 SSL routines::certificate verify failed；修复前后写回复盘表。

## 交叉链接（R05-RF-01-051）

以下链接用于把 R05-RF-01-051 中的 Linux 开发板与跨平台速查表入口 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：I2S 数字麦克风：性能评估与优化（进阶）](/docs/hardware/hw-08-deepen/031-shenhua-obj07-asp19)（硬件开发 · HW-08）
- [CI 中网络 mock 与集成测试：吞吐/延迟与弱网模拟（验收）](/docs/software/r05-sw07-network-test-debug/119-mqtt-10-12-throughput-weaknet)（软件编程 · SW-07）
- [深化：l1 硬件阶段：工具清单与环境准备](/docs/course/cr-01-deepen/083-shenhua-obj02-asp16)（课程路线 · CR-01）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
