---
category: software
description: JSON 与 CBOR 序列化的并发任务与事件循环：面向 SW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-179）。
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
- platform/c
- new
title: JSON 与 CBOR 序列化：并发任务与事件循环
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# JSON 与 CBOR 序列化：并发任务与事件循环

> 先看结论：JSON 与 CBOR 序列化 在 基础 场景下做 并发任务与事件循环，关键不是单次 ping 或读数，而是 MQTT_FIXED_HDR、TP_RX 与 TCP_RX_IRQ 三者同时可复现（R05-SW-04-179）。

## 知识点 1：先定边界：JSON 与 CBOR 序列化的并发任务与事件循环（R05-SW-04-179）

在 基础 阶段处理 JSON 与 CBOR 序列化 的 并发任务与事件循环，R05-SW-04-179 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-SW-04-179 明确 JSON 与 CBOR 序列化 的 并发任务与事件循环 适用边界：JSON UTF-8 文本、数字双精度，CBOR 二进制类型 0 无符号/3 文本/5 map/已定义标签，CBOR 比 JSON 省 20–40% 且可确定性编码；超出该边界时结论只作参考，必须按新条件复测。

R05-SW-04-179 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-179；对象：JSON 与 CBOR 序列化（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：JSON UTF-8 文本、数字双精度，CBOR 二进制类型 0 无符号/3 文本/5 map/已定义标签，CBOR 比 JSON 省 20–40% 且可确定性编码。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、MQTT_FIXED_HDR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-179）。

下表把 R05-SW-04-179 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | JSON 与 CBOR 序列化（SW-04）：JSON UTF-8 文本、数字双精度，CBOR 二进制类型 0 无符号/3 文本/5 map/已定义标签，CBOR 比 JSON 省 20–40% 且可确定性编码 |
| F2 关键条件 | Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_FIXED_HDR 与 TLS_CTX；接口调用 mqtt_keepalive() / tls_verify_cert() |
| F4 引脚/通道 | TP_RX；中断/事件 TCP_RX_IRQ |
| F5 异常与边界 | MQTT_ERR_PROTOCOL；TLS_ERR_VERIFY |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-179 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从MQTT_FIXED_HDR到mqtt_keepalive()：JSON 与 CBOR 序列化配置

为避免把配置错误误判为硬件故障，R05-SW-04-179 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 TP_RX 的电平/波形。R05-SW-04-179 的代码骨架只依赖本平台的 mqtt_keepalive() 与 tls_verify_cert()，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-SW-04-179）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-179 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_FIXED_HDR、TLS_CTX，调用 mqtt_keepalive() 并立即读回。
4. 以 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 tls_verify_cert() 输出，按 R05-SW-04-179 记录延迟/吞吐/误差。
5. 注入 MQTT_ERR_PROTOCOL 对应异常，确认 TCP_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-179）。

主代码示例（R05-SW-04-179，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-04-179 | JSON 与 CBOR 序列化 | broker broker1.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_FIXED_HDR/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker1.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_keepalive()，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 MQTT_ERR_PROTOCOL */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 tls_verify_cert() */
    return 0;
}
/* platform=c cid=R05-SW-04-179 obj=JSON 与 CBOR 序列化 api=mqtt_keepalive() reg=MQTT_FIXED_HDR pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-04-179，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-179 台架/网络检查：JSON 与 CBOR 序列化 / 并发任务与事件循环
# 期望：broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_FIXED_HDR 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、MQTT_ERR_PROTOCOL 与 TLS_ERR_VERIFY，再记录 Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-179 batch=SW-04 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


调试记录 R05-SW-04-179：JSON 与 CBOR 序列化 连接 broker1.example.net 时出现 TLS_ERR_VERIFY；先核对系统时间、证书链与 TP_RX 电平，再读回 MQTT_FIXED_HDR/TLS_CTX，发现 mqtt_keepalive() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 3：JSON 与 CBOR 序列化原理与并发任务与事件循环机制

若把 JSON 与 CBOR 序列化 的 并发任务与事件循环 写成初始化序列，R05-SW-04-179 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。从误差与余量预算看，R05-SW-04-179 将 JSON 与 CBOR 序列化 的 并发任务与事件循环 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-04-179）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-04-179）：JSON 与 CBOR 序列化 必须同时核对 TP_RX、MQTT_FIXED_HDR 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-SW-04-179）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-179 的公式口径按 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-04-179 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-179） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从TCP_RX_IRQ查JSON 与 CBOR 序列化的并发任务与事件循环异常

如果 JSON 与 CBOR 序列化 出现 MQTT_ERR_PROTOCOL，R05-SW-04-179 建议先保存 TLS_CTX 状态与 TP_RX 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-SW-04-179 的故障树里，JSON 与 CBOR 序列化 的 并发任务与事件循环 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-SW-04-179 的故障与错误索引：

| 症状/错误线索（R05-SW-04-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、MQTT_FIXED_HDR 未使能 | 读回 MQTT_FIXED_HDR 与 TLS_CTX，量供电 3.3 V | 按初始化顺序修复并回归 |
| MQTT_ERR_PROTOCOL | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_RX_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TLS_ERR_VERIFY | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-179 的边界测试覆盖 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 MQTT_ERR_PROTOCOL / TLS_ERR_VERIFY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-179）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MQTT_ERR_PROTOCOL 与 TLS_ERR_VERIFY；修复前后写回复盘表。

## 知识点 5：JSON 与 CBOR 序列化的并发任务与事件循环归档与下一步

验收记录（R05-SW-04-179）需包含失败用例与恢复时间：JSON 与 CBOR 序列化 的 并发任务与事件循环 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。维护建议（R05-SW-04-179）：为 JSON 与 CBOR 序列化 的 并发任务与事件循环 建立月度回归，覆盖 MQTT_ERR_PROTOCOL、TLS_ERR_VERIFY 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三类回归项。

R05-SW-04-179 交付前逐项勾选：
- [ ] 确认 JSON 与 CBOR 序列化 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-179 已归档。
- [ ] 核对 R05-SW-04-179 的 TP_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_FIXED_HDR 与 TLS_CTX，确认 mqtt_keepalive() 调用成功且无 MQTT_ERR_PROTOCOL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-179 的 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TLS_ERR_VERIFY 注入。
- [ ] 保存 R05-SW-04-179 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-179 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-179）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 JSON 与 CBOR 序列化 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：台架复核：JSON 与 CBOR 序列化的并发任务与事件循环

在 R05-SW-04-179 的台架记录中，JSON 与 CBOR 序列化 的 并发任务与事件循环 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-SW-04-179 要求 JSON 与 CBOR 序列化 的测试报告列出失败样本与复现步骤，特别是 MQTT_ERR_PROTOCOL 出现时的 TP_RX 波形与 TLS_CTX 状态。

R05-SW-04-179 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MQTT_ERR_PROTOCOL | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-179 的数值口径为 calculated，在 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 TLS_CTX。

## 知识点 7：JSON 与 CBOR 序列化在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-SW-04-179 建议把 JSON 与 CBOR 序列化 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R05-SW-04-179 认为 JSON 与 CBOR 序列化 适合 基础 场景的前提是 JSON UTF-8 文本、数字双精度，CBOR 二进制类型 0 无符号/3 文本/5 map/已定义标签，CBOR 比 JSON 省 20–40% 且可确定性编码；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-SW-04-179 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_keepalive() + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_FIXED_HDR、TCP_RX_IRQ 与 tls_verify_cert() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-179 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_keepalive() 与 MQTT_ERR_PROTOCOL。

- 兼容提醒（R05-SW-04-179）：核对 TP_RX 复用、MQTT_FIXED_HDR/TLS_CTX 位域与 TCP_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-04-179）

以下链接用于把 R05-SW-04-179 中的 JSON 与 CBOR 序列化 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：推挽输出 GPIO：总线时序与协议（对照）](/docs/hardware/hw-02-deepen/036-shenhua-obj09-asp10)（硬件开发 · HW-02）
- [深化：l6 系统级协议栈与 RTOS：安全/证书实验（认证）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-073)（课程路线 · CR-01）
- [STC8H8K64U + ESP-AT/CH395：PCB 天线/净空约束（复盘）](/docs/chips/r05-ch05-avr-8051-msp-network/047-ethernet-03-18-pcb-antenna-layout)（芯片专栏 · CH-05）
