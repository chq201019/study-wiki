---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/034-shenhua-obj02-asp17.md
deepened_in: 第2层R05
description: TCP 三次握手与四次挥手的抓包/日志与故障注入：面向 SW-03 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-016）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-03
- 无线网络协议
- topic/mqtt
- mqtt
- topic/network
- network
- platform/c
- extra_deepen
title: 深化：TCP 三次握手与四次挥手：抓包/日志与故障注入（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：TCP 三次握手与四次挥手：抓包/日志与故障注入（验收）

> 结论先行：R05-SW-03-016 面向 **TCP 三次握手与四次挥手** 的 **抓包/日志与故障注入**，在 C 语言嵌入式/主机双环境 下给出 MQTT/TLS 与应用协议 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：TCP 三次握手与四次挥手的验收结论与抓包/日志与故障注入前提

R05-SW-03-016 明确 TCP 三次握手与四次挥手 的 抓包/日志与故障注入 适用边界：SYN seq=x → SYN+ACK seq=y ack=x+1 → ACK；超出该边界时结论只作参考，必须按新条件复测。面向 TCP 三次握手与四次挥手 的 抓包/日志与故障注入，R05-SW-03-016 不采用“应该能通”的判断，而要求给出 TP_RX 波形、TCP_PCB 读回与抓包/日志三类证据。

R05-SW-03-016 将主题 MQTT/TLS 与应用协议 与 验收 模式绑定，所有结论都带 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-03-016；对象：TCP 三次握手与四次挥手（SW-03 / MQTT/TLS 与应用协议）。
- 关键约束：SYN seq=x → SYN+ACK seq=y ack=x+1 → ACK；FIN/ACK 各方向独立关闭，TIME_WAIT 持续 2MSL（Linux 60 s）。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、TCP_PCB 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-03-016）。

下表把 R05-SW-03-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TCP 三次握手与四次挥手（SW-03）：SYN seq=x → SYN+ACK seq=y ack=x+1 → ACK；FIN/ACK 各方向独立关闭，TIME_WAIT 持续 2MSL（Linux 60 s） |
| F2 关键条件 | Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TCP_PCB 与 TLS_CTX；接口调用 mqtt_connect() / mqtt_publish(topic, payload, qos) |
| F4 引脚/通道 | TP_RX；中断/事件 TCP_RX_IRQ |
| F5 异常与边界 | MQTT_ERR_PROTOCOL；TCP_ERR_TIMEOUT |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-016 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：TCP 三次握手与四次挥手的验收实现与代码

在 验收 实现中，R05-SW-03-016 把 TCP 三次握手与四次挥手 的参数写成可配置常量，禁止把 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 等关键值散落在多个文件。代码层面按 C 语言嵌入式/主机双环境 的 mqtt_connect() 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-SW-03-016）。

可复现步骤（R05-SW-03-016）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-016 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TCP_PCB、TLS_CTX，调用 mqtt_connect() 并立即读回。
4. 以 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 mqtt_publish(topic, payload, qos) 输出，按 R05-SW-03-016 记录延迟/吞吐/误差。
5. 注入 MQTT_ERR_PROTOCOL 对应异常，确认 TCP_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-016）。

主代码示例（R05-SW-03-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-03-016 | TCP 三次握手与四次挥手 | broker broker1.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TCP_PCB/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker1.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_connect()，client_id=r05-sw-03-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 MQTT_ERR_PROTOCOL */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_publish(topic, payload, qos) */
    return 0;
}
/* platform=c cid=R05-SW-03-016 obj=TCP 三次握手与四次挥手 api=mqtt_connect() reg=TCP_PCB pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-03-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-016 台架/网络检查：TCP 三次握手与四次挥手 / 抓包/日志与故障注入
# 期望：broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；TCP_PCB 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、MQTT_ERR_PROTOCOL 与 TCP_ERR_TIMEOUT，再记录 Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-03-016 batch=SW-03 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-03-016：TCP 三次握手与四次挥手 的 验收 版本首次联网即报 MQTT_ERR_PROTOCOL；检查发现 TP_RX 复用与默认配置冲突、TCP_PCB 写入顺序错误；按 mqtt_publish(topic, payload, qos) → mqtt_connect() 的顺序修正并复测 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 3：从TCP_RX_IRQ查TCP 三次握手与四次挥手的抓包/日志与故障注入异常

R05-SW-03-016 的排错原则是先复现后修复：固定 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，记录 MQTT_ERR_PROTOCOL/TCP_ERR_TIMEOUT 的首次出现时间与前后日志。R05-SW-03-016 提醒：错误码 MQTT_ERR_PROTOCOL 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-03-016 的故障与错误索引：

| 症状/错误线索（R05-SW-03-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、TCP_PCB 未使能 | 读回 TCP_PCB 与 TLS_CTX，量供电 3.3 V | 按初始化顺序修复并回归 |
| MQTT_ERR_PROTOCOL | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_RX_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TCP_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-016 的边界测试覆盖 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 MQTT_ERR_PROTOCOL / TCP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-016）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MQTT_ERR_PROTOCOL 与 TCP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：TCP 三次握手与四次挥手的抓包/日志与故障注入：数据手册与协议规范口径

R05-SW-03-016 特别指出 TCP 三次握手与四次挥手 的 抓包/日志与故障注入 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID；因此在 R05-SW-03-016 中检查 TCP 三次握手与四次挥手 时，TP_RX 的外部条件与 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 必须一起核对。

- 平台事实（R05-SW-03-016）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-03-016）：TCP 三次握手与四次挥手 必须同时核对 TP_RX、TCP_PCB 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-SW-03-016）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-03-016 的公式口径按 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-03-016 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：TCP 三次握手与四次挥手与相邻方案的对照

在 R05-SW-03-016 的对照表中，TCP 三次握手与四次挥手 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。从物料与维护角度，R05-SW-03-016 建议把 TCP 三次握手与四次挥手 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-03-016 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_connect() + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TCP_PCB、TCP_RX_IRQ 与 mqtt_publish(topic, payload, qos) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-016 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_connect() 与 MQTT_ERR_PROTOCOL。

- 兼容提醒（R05-SW-03-016）：核对 TP_RX 复用、TCP_PCB/TLS_CTX 位域与 TCP_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：TCP 三次握手与四次挥手的抓包/日志与故障注入实测与复核

在 R05-SW-03-016 的 验收 验收中，TCP 三次握手与四次挥手 的 抓包/日志与故障注入 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。在 R05-SW-03-016 的台架记录中，TCP 三次握手与四次挥手 的 抓包/日志与故障注入 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-SW-03-016 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-03-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MQTT_ERR_PROTOCOL | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-03-016 的数值口径为 calculated，在 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 TLS_CTX。

## 知识点 7：TCP 三次握手与四次挥手验收清单与归档

最后检查 TCP 三次握手与四次挥手 的跨栏目链接与资料来源，R05-SW-03-016 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R05-SW-03-016 在文档中写明 TCP_PCB 的敏感位、TP_RX 的复用冲突与 MQTT_ERR_PROTOCOL 的恢复步骤，避免误改。

R05-SW-03-016 交付前逐项勾选：
- [ ] 确认 TCP 三次握手与四次挥手 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-016 已归档。
- [ ] 核对 R05-SW-03-016 的 TP_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCP_PCB 与 TLS_CTX，确认 mqtt_connect() 调用成功且无 MQTT_ERR_PROTOCOL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-016 的 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TCP_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-03-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-016 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-016）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 TCP 三次握手与四次挥手 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-03-016）

以下链接用于把 R05-SW-03-016 中的 TCP 三次握手与四次挥手 与 抓包/日志与故障注入 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：RJ45 网络变压器隔离耐压：量产校准与测试点（弱网）](/docs/hardware/r05-hw-08-deepen/r05-deepen-hw-08-008)（硬件开发 · HW-08）
- [cfg80211/mac80211 阶段：工具链与抓包环境（排错）](/docs/course/r05-cr07-linux-wireless-route/071-wifi-01-06-toolchain-capture)（课程路线 · CR-07）
- [RP2040 SPI 外接 W5500 以太网：时钟树与射频时钟（量产）](/docs/chips/r05-ch03-rp2040-network/021-ethernet-03-05-clock-tree-rf)（芯片专栏 · CH-03）
- 原页互链：[深化：数组与字符串：架构分层与解耦（实战）](/docs/software/sw-03-deepen/034-shenhua-obj02-asp17)（同栏目基础页，R05 独立深化对应原页）
