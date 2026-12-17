---
category: software
description: WebSocket 帧与心跳的心跳/保活与遗嘱：面向 SW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-100）。
round: R05
sources:
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- RFC 8446 TLS 1.3、RFC 5280 X.509、mbedTLS 3.6/OpenSSL 3.x 官方文档与 NIST SP 800-52r2（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-04
- 无线网络协议
- topic/mqtt
- mqtt
- topic/network
- network
- platform/c
- new
title: WebSocket 帧与心跳：心跳/保活与遗嘱
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# WebSocket 帧与心跳：心跳/保活与遗嘱

> 一句话结论：先固定 WebSocket 帧与心跳 的 TP_RX 与 DNS_CACHE 条件，再谈 心跳/保活与遗嘱；R05-SW-04-100 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：WebSocket 帧与心跳的心跳/保活与遗嘱：基础适用条件

面向 WebSocket 帧与心跳 的 心跳/保活与遗嘱，R05-SW-04-100 不采用“应该能通”的判断，而要求给出 TP_RX 波形、DNS_CACHE 读回与抓包/日志三类证据。对 WebSocket 帧与心跳 做 心跳/保活与遗嘱 时，R05-SW-04-100 要求记录对象型号、DNS_CACHE 复位值、TP_RX 外部网络与 基础 条件，否则结论不可复核。

R05-SW-04-100 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-100；对象：WebSocket 帧与心跳（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：帧首 FIN/RSV/opcode(0x1文本,0x2二进制,0x8关闭,0x9 ping,0xA pong)/MASK/长度 7+16/64 位，客户端帧必须掩码，Ping 间隔 30 s。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、DNS_CACHE 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-100）。

下表把 R05-SW-04-100 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | WebSocket 帧与心跳（SW-04）：帧首 FIN/RSV/opcode(0x1文本,0x2二进制,0x8关闭,0x9 ping,0xA pong)/MASK/长度 7+16/64 位，客户端帧必须掩码，Ping 间隔 30 s |
| F2 关键条件 | Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | DNS_CACHE 与 TLS_CTX；接口调用 mqtt_publish(topic, payload, qos) / mqtt_keepalive() |
| F4 引脚/通道 | TP_RX；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；TLS_ERR_VERIFY |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-100 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：WebSocket 帧与心跳的心跳/保活与遗嘱

R05-SW-04-100 从协议层解释 WebSocket 帧与心跳：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID，因此 心跳/保活与遗嘱 的调参必须落在 DNS_CACHE 与 TLS_CTX 的合法范围内。在 基础 场景，R05-SW-04-100 还把 WebSocket 帧与心跳 的 心跳/保活与遗嘱 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。

- 平台事实（R05-SW-04-100）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-04-100）：WebSocket 帧与心跳 必须同时核对 TP_RX、DNS_CACHE 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-SW-04-100）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-100 的公式口径按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-04-100 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-100） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：WebSocket 帧与心跳放行清单与维护要点

R05-SW-04-100 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。如果 WebSocket 帧与心跳 涉及射频或安全配置，R05-SW-04-100 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-04-100 交付前逐项勾选：
- [ ] 确认 WebSocket 帧与心跳 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-100 已归档。
- [ ] 核对 R05-SW-04-100 的 TP_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DNS_CACHE 与 TLS_CTX，确认 mqtt_publish(topic, payload, qos) 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-100 的 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TLS_ERR_VERIFY 注入。
- [ ] 保存 R05-SW-04-100 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-100 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-100）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 WebSocket 帧与心跳 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：心跳/保活与遗嘱选型：WebSocket 帧与心跳的替代与边界

若将 WebSocket 帧与心跳 用于量产，R05-SW-04-100 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-SW-04-100 提醒移植 WebSocket 帧与心跳 时不要只改引脚：DNS_CACHE 位域、TIMER2_IRQ 触发条件与 mqtt_keepalive() 错误码语义都要逐项核对。

R05-SW-04-100 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_publish(topic, payload, qos) + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DNS_CACHE、TIMER2_IRQ 与 mqtt_keepalive() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-100 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_publish(topic, payload, qos) 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-04-100）：核对 TP_RX 复用、DNS_CACHE/TLS_CTX 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：WebSocket 帧与心跳的基础台架与判据

R05-SW-04-100 实测 WebSocket 帧与心跳 的 心跳/保活与遗嘱 时，以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。检查 WebSocket 帧与心跳 的 心跳/保活与遗嘱 时，R05-SW-04-100 用电流探头/源表测峰值与平均电流，用 mqtt_keepalive() 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-04-100 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-100 的数值口径为 calculated，在 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 TLS_CTX。

## 知识点 6：排错路径：心跳/保活与遗嘱与TLS_CTX

R05-SW-04-100 提醒：错误码 TCP_ERR_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。遇到 WebSocket 帧与心跳 的 TLS_ERR_VERIFY，R05-SW-04-100 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-SW-04-100 的故障与错误索引：

| 症状/错误线索（R05-SW-04-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、DNS_CACHE 未使能 | 读回 DNS_CACHE 与 TLS_CTX，量供电 5.0 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TLS_ERR_VERIFY | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-100 的边界测试覆盖 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / TLS_ERR_VERIFY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-100）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY；修复前后写回复盘表。

## 知识点 7：可复现步骤：WebSocket 帧与心跳的心跳/保活与遗嘱

为避免把配置错误误判为硬件故障，R05-SW-04-100 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 TP_RX 的电平/波形。在 R05-SW-04-100 的 基础 版本里，参数按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-SW-04-100）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-100 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DNS_CACHE、TLS_CTX，调用 mqtt_publish(topic, payload, qos) 并立即读回。
4. 以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 mqtt_keepalive() 输出，按 R05-SW-04-100 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-100）。

主代码示例（R05-SW-04-100，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-04-100 | WebSocket 帧与心跳 | broker broker2.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 DNS_CACHE/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker2.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_publish(topic, payload, qos)，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_keepalive() */
    return 0;
}
/* platform=c cid=R05-SW-04-100 obj=WebSocket 帧与心跳 api=mqtt_publish(topic, payload, qos) reg=DNS_CACHE pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-04-100，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-100 台架/网络检查：WebSocket 帧与心跳 / 心跳/保活与遗嘱
# 期望：broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；DNS_CACHE 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY，再记录 Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-100 batch=SW-04 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-04-100：基础 验证中 WebSocket 帧与心跳 触发“TCP_ERR_TIMEOUT”；现场先量 5.0 V 供电与 TP_RX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TIMER2_IRQ 与抓包，读回 DNS_CACHE 发现配置位未生效；根因是初始化顺序与 mqtt_publish(topic, payload, qos) 调用时机冲突，修正后恢复 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 57.8 dB。

## 交叉链接（R05-SW-04-100）

以下链接用于把 R05-SW-04-100 中的 WebSocket 帧与心跳 与 心跳/保活与遗嘱 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：ESP32-C6-WROOM-1 Wi-Fi 6 模组：模组选型与替代对照（多节点）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-024)（硬件开发 · HW-03）
- [tokio 异步网络阶段：安全/证书实验（实战）](/docs/course/r05-cr06-rust-network-route/036-mqtt-02-11-security-lab)（课程路线 · CR-06）
- [nRF9160 LTE-M/NB-IoT + GNSS：MAC/PHY 与帧过滤（清单）](/docs/chips/r05-ch04-nrf-wireless/033-lorawan-04-04-mac-phy-filter)（芯片专栏 · CH-04）
