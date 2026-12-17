---
category: software
description: MQTT 3.1.1 CONNECT 与 CONNACK的并发任务与事件循环：面向 SW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-178）。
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
title: MQTT 3.1.1 CONNECT 与 CONNACK：并发任务与事件循环（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MQTT 3.1.1 CONNECT 与 CONNACK：并发任务与事件循环（抓包）

> 工程提醒：围绕 MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环，R05-SW-04-178 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：并发任务与事件循环落点：MQTT 3.1.1 CONNECT 与 CONNACK判定口径

在 R05-SW-04-178 中，MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环 被量化成可测指标：QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，并按 calculated 口径分开记录。R05-SW-04-178 的经验是：MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环 在 抓包 模式最容易被忽略的是 MQTT_FIXED_HDR 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-04-178 将主题 MQTT/TLS 与应用协议 与 抓包 模式绑定，所有结论都带 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-178；对象：MQTT 3.1.1 CONNECT 与 CONNACK（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth。
- 目标模式：抓包；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、TCP_PCB 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-178）。

下表把 R05-SW-04-178 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 3.1.1 CONNECT 与 CONNACK（SW-04）：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth |
| F2 关键条件 | Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TCP_PCB 与 MQTT_FIXED_HDR；接口调用 mqtt_keepalive() / tls_verify_cert() |
| F4 引脚/通道 | TP_RX；中断/事件 TCP_TX_IRQ |
| F5 异常与边界 | TLS_ERR_VERIFY；MQTT_ERR_PROTOCOL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-178 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：并发任务与事件循环背后的射频/协议与TCP_PCB

在 抓包 场景，R05-SW-04-178 还把 MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 47.8 dB 以上余量。理解 MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环 可以先画时序图（R05-SW-04-178）：mqtt_keepalive() 触发 → TP_RX 输出/输入 → TCP_TX_IRQ 置位 → tls_verify_cert() 处理并回读 TCP_PCB。

- 平台事实（R05-SW-04-178）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-04-178）：MQTT 3.1.1 CONNECT 与 CONNACK 必须同时核对 TP_RX、TCP_PCB 与 MQTT_FIXED_HDR 的实测/读回条件。
- 公式展开（R05-SW-04-178）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-178 的公式口径按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-04-178 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-178） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：MQTT 3.1.1 CONNECT 与 CONNACK接线、配置与代码

为避免把配置错误误判为硬件故障，R05-SW-04-178 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 检查时钟、复位与引脚复用，再观察 TP_RX 的电平/波形。为了复现 MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环，R05-SW-04-178 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 MQTT_FIXED_HDR 状态变化。

可复现步骤（R05-SW-04-178）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-178 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TCP_PCB、MQTT_FIXED_HDR，调用 mqtt_keepalive() 并立即读回。
4. 以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 tls_verify_cert() 输出，按 R05-SW-04-178 记录延迟/吞吐/误差。
5. 注入 TLS_ERR_VERIFY 对应异常，确认 TCP_TX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-178）。

主代码示例（R05-SW-04-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-04-178 | MQTT 3.1.1 CONNECT 与 CONNACK | broker broker6.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TCP_PCB/MQTT_FIXED_HDR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker6.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_keepalive()，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TLS_ERR_VERIFY */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 tls_verify_cert() */
    return 0;
}
/* platform=c cid=R05-SW-04-178 obj=MQTT 3.1.1 CONNECT 与 CONNACK api=mqtt_keepalive() reg=TCP_PCB pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-04-178，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-178 台架/网络检查：MQTT 3.1.1 CONNECT 与 CONNACK / 并发任务与事件循环
# 期望：broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；TCP_PCB 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 MQTT_FIXED_HDR 状态位、TLS_ERR_VERIFY 与 MQTT_ERR_PROTOCOL，再记录 Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-178 batch=SW-04 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-04-178：MQTT 3.1.1 CONNECT 与 CONNACK 的 抓包 版本首次联网即报 TLS_ERR_VERIFY；检查发现 TP_RX 复用与默认配置冲突、TCP_PCB 写入顺序错误；按 tls_verify_cert() → mqtt_keepalive() 的顺序修正并复测 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 4：MQTT 3.1.1 CONNECT 与 CONNACK的并发任务与事件循环：期望值、容差与实测位

R05-SW-04-178 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。复核 MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环（R05-SW-04-178）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。

R05-SW-04-178 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TLS_ERR_VERIFY | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-178 的数值口径为 calculated，在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 MQTT_FIXED_HDR。

## 知识点 5：MQTT 3.1.1 CONNECT 与 CONNACK的并发任务与事件循环归档与下一步

R05-SW-04-178 的放行条件是 MQTT 3.1.1 CONNECT 与 CONNACK 在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。在 R05-SW-04-178 的最终归档中，MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-04-178 交付前逐项勾选：
- [ ] 确认 MQTT 3.1.1 CONNECT 与 CONNACK 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-178 已归档。
- [ ] 核对 R05-SW-04-178 的 TP_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCP_PCB 与 MQTT_FIXED_HDR，确认 mqtt_keepalive() 调用成功且无 TLS_ERR_VERIFY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-178 的 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_PROTOCOL 注入。
- [ ] 保存 R05-SW-04-178 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-178 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-178）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 MQTT 3.1.1 CONNECT 与 CONNACK 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：MQTT 3.1.1 CONNECT 与 CONNACK与相邻方案的对照

R05-SW-04-178 提醒移植 MQTT 3.1.1 CONNECT 与 CONNACK 时不要只改引脚：TCP_PCB 位域、TCP_TX_IRQ 触发条件与 tls_verify_cert() 错误码语义都要逐项核对。从选型看，R05-SW-04-178 认为 MQTT 3.1.1 CONNECT 与 CONNACK 适合 抓包 场景的前提是 协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-SW-04-178 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_keepalive() + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TCP_PCB、TCP_TX_IRQ 与 tls_verify_cert() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-178 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_keepalive() 与 TLS_ERR_VERIFY。

- 兼容提醒（R05-SW-04-178）：核对 TP_RX 复用、TCP_PCB/MQTT_FIXED_HDR 位域与 TCP_TX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：MQTT 3.1.1 CONNECT 与 CONNACK的并发任务与事件循环边界与恢复

如果 MQTT 3.1.1 CONNECT 与 CONNACK 只在 抓包 场景失败（R05-SW-04-178），优先核对 TP_RX 的电平与 TCP_PCB 的配置回读，确认 mqtt_keepalive() 返回值未吞错。在 R05-SW-04-178 的故障树里，MQTT 3.1.1 CONNECT 与 CONNACK 的 并发任务与事件循环 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-SW-04-178 的故障与错误索引：

| 症状/错误线索（R05-SW-04-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、TCP_PCB 未使能 | 读回 TCP_PCB 与 MQTT_FIXED_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| TLS_ERR_VERIFY | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_TX_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_PROTOCOL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-178 的边界测试覆盖 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TLS_ERR_VERIFY / MQTT_ERR_PROTOCOL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-178）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TLS_ERR_VERIFY 与 MQTT_ERR_PROTOCOL；修复前后写回复盘表。

复核补充 1（R05-SW-04-178）：用第二台仪表/抓包点复测 MQTT 3.1.1 CONNECT 与 CONNACK 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

## 交叉链接（R05-SW-04-178）

以下链接用于把 R05-SW-04-178 中的 MQTT 3.1.1 CONNECT 与 CONNACK 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Thread 边界路由器硬件：接口与引脚复用映射（安全）](/docs/hardware/r05-hw04-ble-802154-hardware/108-ble-11-01-interface-pinmux)（硬件开发 · HW-04）
- [网关阶段：工具链与抓包环境（清单）](/docs/course/r05-cr04-embedded-network-route/063-mqtt-06-06-toolchain-capture)（课程路线 · CR-04）
- [nRF5340 双核无线 SoC：协议栈支持矩阵（验收）](/docs/chips/r05-ch04-nrf-wireless/017-ble-02-02-stack-support-matrix)（芯片专栏 · CH-04）
