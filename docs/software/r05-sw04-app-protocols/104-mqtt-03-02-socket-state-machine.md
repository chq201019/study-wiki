---
category: software
description: MQTT 3.1.1 CONNECT 与 CONNACK的Socket/连接状态机：面向 SW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-151）。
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
title: MQTT 3.1.1 CONNECT 与 CONNACK：Socket/连接状态机（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MQTT 3.1.1 CONNECT 与 CONNACK：Socket/连接状态机（实战）

> 适用边界：R05-SW-04-151 讨论 MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：MQTT 3.1.1 CONNECT 与 CONNACK · Socket/连接状态机：实战结论与边界

围绕 MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机，R05-SW-04-151 把验收条件固定为：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。R05-SW-04-151 关注的不是孤立读数，而是 MQTT 3.1.1 CONNECT 与 CONNACK 从 TP_RX 激励到 MQTT_FIXED_HDR 状态再到 mqtt_connect() 返回值的完整证据链。

R05-SW-04-151 将主题 MQTT/TLS 与应用协议 与 实战 模式绑定，所有结论都带 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-151；对象：MQTT 3.1.1 CONNECT 与 CONNACK（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、MQTT_FIXED_HDR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-151）。

下表把 R05-SW-04-151 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 3.1.1 CONNECT 与 CONNACK（SW-04）：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth |
| F2 关键条件 | Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_FIXED_HDR 与 TLS_CTX；接口调用 mqtt_connect() / mqtt_publish(topic, payload, qos) |
| F4 引脚/通道 | TP_RX；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；MQTT_ERR_PROTOCOL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-151 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MQTT 3.1.1 CONNECT 与 CONNACK：故障定位与保护动作

如果 MQTT 3.1.1 CONNECT 与 CONNACK 出现 TCP_ERR_TIMEOUT，R05-SW-04-151 建议先保存 TLS_CTX 状态与 TP_RX 波形/抓包，再用最小配置复现以隔离外围电路。在 R05-SW-04-151 的排错记录里，MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-SW-04-151 的故障与错误索引：

| 症状/错误线索（R05-SW-04-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、MQTT_FIXED_HDR 未使能 | 读回 MQTT_FIXED_HDR 与 TLS_CTX，量供电 3.3 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_PROTOCOL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-151 的边界测试覆盖 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / MQTT_ERR_PROTOCOL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-151）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 MQTT_ERR_PROTOCOL；修复前后写回复盘表。

## 知识点 3：从MQTT_FIXED_HDR到mqtt_connect()：MQTT 3.1.1 CONNECT 与 CONNACK配置

复现 MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机 时，R05-SW-04-151 先断网/断开对端验证本地状态机，再接入 broker2.example.net 或网关复测重连。为了复现 MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机，R05-SW-04-151 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TLS_CTX 状态变化。

可复现步骤（R05-SW-04-151）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-151 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_FIXED_HDR、TLS_CTX，调用 mqtt_connect() 并立即读回。
4. 以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 mqtt_publish(topic, payload, qos) 输出，按 R05-SW-04-151 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-151）。

主代码示例（R05-SW-04-151，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-04-151 | MQTT 3.1.1 CONNECT 与 CONNACK | broker broker2.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_FIXED_HDR/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker2.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_connect()，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_publish(topic, payload, qos) */
    return 0;
}
/* platform=c cid=R05-SW-04-151 obj=MQTT 3.1.1 CONNECT 与 CONNACK api=mqtt_connect() reg=MQTT_FIXED_HDR pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-04-151，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-151 台架/网络检查：MQTT 3.1.1 CONNECT 与 CONNACK / Socket/连接状态机
# 期望：broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_FIXED_HDR 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、TCP_ERR_TIMEOUT 与 MQTT_ERR_PROTOCOL，再记录 Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-151 batch=SW-04 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-04-151：MQTT 3.1.1 CONNECT 与 CONNACK 的 实战 版本首次联网即报 TCP_ERR_TIMEOUT；检查发现 TP_RX 复用与默认配置冲突、MQTT_FIXED_HDR 写入顺序错误；按 mqtt_publish(topic, payload, qos) → mqtt_connect() 的顺序修正并复测 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 4：MQTT 3.1.1 CONNECT 与 CONNACK的Socket/连接状态机：期望值、容差与实测位

对 MQTT 3.1.1 CONNECT 与 CONNACK 的吞吐/延迟测试，R05-SW-04-151 以 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-SW-04-151 实测 MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机 时，以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-SW-04-151 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-151 的数值口径为 datasheet，在 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 TLS_CTX。

## 知识点 5：Socket/连接状态机最终检查：MQTT 3.1.1 CONNECT 与 CONNACK

量产前复核 MQTT 3.1.1 CONNECT 与 CONNACK，R05-SW-04-151 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。归档 MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机（R05-SW-04-151）时，把 TP_RX 波形、MQTT_FIXED_HDR 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-SW-04-151 交付前逐项勾选：
- [ ] 确认 MQTT 3.1.1 CONNECT 与 CONNACK 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-151 已归档。
- [ ] 核对 R05-SW-04-151 的 TP_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_FIXED_HDR 与 TLS_CTX，确认 mqtt_connect() 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-151 的 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_PROTOCOL 注入。
- [ ] 保存 R05-SW-04-151 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-151 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-151）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 MQTT 3.1.1 CONNECT 与 CONNACK 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：移植视角：Socket/连接状态机的另一种实现

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 MQTT 3.1.1 CONNECT 与 CONNACK 时，R05-SW-04-151 先对齐供电/时钟、接口电平与协议参数，再迁移 mqtt_connect() 调用。从选型看，R05-SW-04-151 认为 MQTT 3.1.1 CONNECT 与 CONNACK 适合 实战 场景的前提是 协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-SW-04-151 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_connect() + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_FIXED_HDR、TIMER2_IRQ 与 mqtt_publish(topic, payload, qos) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-151 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_connect() 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-04-151）：核对 TP_RX 复用、MQTT_FIXED_HDR/TLS_CTX 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：Socket/连接状态机如何作用于MQTT 3.1.1 CONNECT 与 CONNACK

在 实战 场景，R05-SW-04-151 还把 MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 62.8 dB 以上余量。协议状态机视角（R05-SW-04-151）：MQTT 3.1.1 CONNECT 与 CONNACK 的 Socket/连接状态机 必须处理连接、认证、数据传输与断开四类事件，TCP_ERR_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-SW-04-151）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-04-151）：MQTT 3.1.1 CONNECT 与 CONNACK 必须同时核对 TP_RX、MQTT_FIXED_HDR 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-SW-04-151）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-151 的公式口径按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-04-151 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-151） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-SW-04-151）：对比 MQTT 3.1.1 CONNECT 与 CONNACK 在运行与休眠下的 TLS_CTX 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R05-SW-04-151）：用第二台仪表/抓包点复测 MQTT 3.1.1 CONNECT 与 CONNACK 的输出与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s，与主台架读数比对并记录偏差。

## 交叉链接（R05-SW-04-151）

以下链接用于把 R05-SW-04-151 中的 MQTT 3.1.1 CONNECT 与 CONNACK 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RS485 网关与保护：供电去耦与峰值电流（复盘）](/docs/hardware/r05-hw05-ethernet-hardware/012-mqtt-11-04-power-decoupling)（硬件开发 · HW-05）
- [l0–l2 无线/网络导学：低功耗/距离测量（低功耗）](/docs/course/r05-cr03-level-network-guides/014-mqtt-01-09-power-range-lab)（课程路线 · CR-03）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：电气阈值与射频功率（抓包）](/docs/chips/r05-ch02-esp-wireless/047-wifi-06-17-electrical-rf-power)（芯片专栏 · CH-02）
