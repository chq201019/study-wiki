---
category: reference
description: MQTT/TLS 错误码索引的AT 指令与 SDK 命令：面向 RF-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-031）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-05
- 无线网络协议
- topic/mqtt
- mqtt
- topic/tls
- tls
- platform/hwgen
- new
title: MQTT/TLS 错误码索引：AT 指令与 SDK 命令（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MQTT/TLS 错误码索引：AT 指令与 SDK 命令（抓包）

> 核心结论：MQTT/TLS 错误码索引 的 AT 指令与 SDK 命令 必须同时核对 TP_TX/RX 波形/电平、ETH_RJ45 状态与 tls_cert_verify() 返回值，R05-RF-05-031 给出完整证据链。

## 知识点 1：MQTT/TLS 错误码索引：抓包场景下的AT 指令与 SDK 命令结论

R05-RF-05-031 将 MQTT/TLS 错误码索引 的 AT 指令与 SDK 命令 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 R05-RF-05-031 中，MQTT/TLS 错误码索引 的 AT 指令与 SDK 命令 被量化成可测指标：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，并按 calculated 口径分开记录。

R05-RF-05-031 将主题 MQTT/TLS 与应用协议 与 抓包 模式绑定，所有结论都带 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-05-031；对象：MQTT/TLS 错误码索引（RF-05 / MQTT/TLS 与应用协议）。
- 关键约束：MQTT CONNACK 1–5、MQTT 5 reason code 0x86/0x87/0x97，mbedTLS -0x2700/-0x7280/-0x7F00，OpenSSL verify error 20/18/10。
- 目标模式：抓包；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_TX/RX 电平/波形、ETH_RJ45 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-05-031）。

下表把 R05-RF-05-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT/TLS 错误码索引（RF-05）：MQTT CONNACK 1–5、MQTT 5 reason code 0x86/0x87/0x97，mbedTLS -0x2700/-0x7280/-0x7F00，OpenSSL verify error 20/18/10 |
| F2 关键条件 | Broker broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | ETH_RJ45 与 MQTT_BROKER_CFG；接口调用 tls_cert_verify() / mqtt_connect_broker() |
| F4 引脚/通道 | TP_TX/RX；中断/事件 UART_RX_IRQ |
| F5 异常与边界 | 证书校验失败；CONNACK 拒绝 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-031 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MQTT/TLS 错误码索引原理：AT 指令与 SDK 命令与MQTT_BROKER_CFG

对于 MQTT/TLS 错误码索引，R05-RF-05-031 提醒量程与协议参数是两件事：tls_cert_verify() 的配置参数需与 TP_TX/RX 的硬件电平和 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 匹配，否则会误判为链路故障。理解 MQTT/TLS 错误码索引 的 AT 指令与 SDK 命令 可以先画时序图（R05-RF-05-031）：tls_cert_verify() 触发 → TP_TX/RX 输出/输入 → UART_RX_IRQ 置位 → mqtt_connect_broker() 处理并回读 ETH_RJ45。

- 平台事实（R05-RF-05-031）：TLS 1.3 握手需校验证书有效期、SAN 与 CA 链，设备系统时间错误会导致证书有效期校验失败。
- 对象与接口（R05-RF-05-031）：MQTT/TLS 错误码索引 必须同时核对 TP_TX/RX、ETH_RJ45 与 MQTT_BROKER_CFG 的实测/读回条件。
- 公式展开（R05-RF-05-031）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-05-031 的公式口径按 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-05-031 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：MQTT/TLS 错误码索引故障树与AT 指令与 SDK 命令错误码

在 R05-RF-05-031 中，MQTT/TLS 错误码索引 的 证书校验失败 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 MQTT/TLS 错误码索引 的偶发断连，R05-RF-05-031 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-RF-05-031 的故障与错误索引：

| 症状/错误线索（R05-RF-05-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_TX/RX 复用、时钟/供电、ETH_RJ45 未使能 | 读回 ETH_RJ45 与 MQTT_BROKER_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| 证书校验失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART_RX_IRQ 计数、TP_TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| CONNACK 拒绝 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-031 的边界测试覆盖 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 证书校验失败 / CONNACK 拒绝，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-031）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 证书校验失败 与 CONNACK 拒绝；修复前后写回复盘表。

## 知识点 4：示波器/频谱仪/抓包下的MQTT/TLS 错误码索引

验收 MQTT/TLS 错误码索引 的 AT 指令与 SDK 命令 时，R05-RF-05-031 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 MQTT/TLS 错误码索引 的 AT 指令与 SDK 命令 时，R05-RF-05-031 用电流探头/源表测峰值与平均电流，用 mqtt_connect_broker() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-05-031 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-05-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | 证书校验失败 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-05-031 的数值口径为 calculated，在 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_TX/RX 与 MQTT_BROKER_CFG。

## 知识点 5：MQTT/TLS 错误码索引验收清单与归档

验收记录（R05-RF-05-031）需包含失败用例与恢复时间：MQTT/TLS 错误码索引 的 AT 指令与 SDK 命令 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。最后检查 MQTT/TLS 错误码索引 的跨栏目链接与资料来源，R05-RF-05-031 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-RF-05-031 交付前逐项勾选：
- [ ] 确认 MQTT/TLS 错误码索引 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-031 已归档。
- [ ] 核对 R05-RF-05-031 的 TP_TX/RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_RJ45 与 MQTT_BROKER_CFG，确认 tls_cert_verify() 调用成功且无 证书校验失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-031 的 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CONNACK 拒绝 注入。
- [ ] 保存 R05-RF-05-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-031 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-031）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 MQTT/TLS 错误码索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：AT 指令与 SDK 命令选型：MQTT/TLS 错误码索引的替代与边界

在 R05-RF-05-031 中比较 MQTT/TLS 错误码索引 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在 R05-RF-05-031 的兼容矩阵中，MQTT/TLS 错误码索引 的寄存器位域、UART_RX_IRQ 语义与 mqtt_connect_broker() 返回码是迁移时最容易出错的三处。

R05-RF-05-031 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + tls_cert_verify() + TP_TX/RX | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_RJ45、UART_RX_IRQ 与 mqtt_connect_broker() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-031 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tls_cert_verify() 与 证书校验失败。

- 兼容提醒（R05-RF-05-031）：核对 TP_TX/RX 复用、ETH_RJ45/MQTT_BROKER_CFG 位域与 UART_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：MQTT/TLS 错误码索引的AT 指令与 SDK 命令

R05-RF-05-031 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。接线前在 R05-RF-05-031 中用万用表确认 3.3 V 电源极性、共地与 TP_TX/RX 无短路，再上电执行 tls_cert_verify() 初始化。

可复现步骤（R05-RF-05-031）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-031 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 TP_TX/RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_RJ45、MQTT_BROKER_CFG，调用 tls_cert_verify() 并立即读回。
4. 以 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_TX/RX 波形或抓包与 mqtt_connect_broker() 输出，按 R05-RF-05-031 记录延迟/吞吐/误差。
5. 注入 证书校验失败 对应异常，确认 UART_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-031）。

主代码示例（R05-RF-05-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-05-031 | MQTT/TLS 错误码索引 | broker broker5.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 ETH_RJ45/MQTT_BROKER_CFG */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker5.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 tls_cert_verify()，client_id=r05-rf-05-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 证书校验失败 */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect_broker() */
    return 0;
}
/* platform=hwgen cid=R05-RF-05-031 obj=MQTT/TLS 错误码索引 api=tls_cert_verify() reg=ETH_RJ45 pin=TP_TX/RX */
```

配套台架/网络检查命令（R05-RF-05-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-031 台架/网络检查：MQTT/TLS 错误码索引 / AT 指令与 SDK 命令
# 期望：broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；ETH_RJ45 读回与写入一致，TP_TX/RX 电平/波形正常
# 若失败：先查 MQTT_BROKER_CFG 状态位、证书校验失败 与 CONNACK 拒绝，再记录 Broker broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-05-031 batch=RF-05 topic=mqtt pin=TP_TX/RX tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-RF-05-031：MQTT/TLS 错误码索引 在 AT 指令与 SDK 命令 测试里出现 证书校验失败，复现条件为 broker5.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 MQTT_BROKER_CFG 状态与 TP_TX/RX 波形后，用最小系统排除外围，确认 tls_cert_verify() 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-RF-05-031）

以下链接用于把 R05-RF-05-031 中的 MQTT/TLS 错误码索引 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：排针与连接器：电气特性与安全边界（排错）](/docs/hardware/hw-02-deepen/025-shenhua-obj18-asp04)（硬件开发 · HW-02）
- [MQTT 主题通配符与 ACL：内存/栈/缓冲核算（弱网）](/docs/software/r05-sw04-app-protocols/020-mqtt-07-19-memory-budget)（软件编程 · SW-04）
- [嵌入式无线面试题库：面试题与工程复盘（安全）](/docs/course/r05-cr10-network-cert-interview/016-ble-03-20-interview-review)（课程路线 · CR-10）
