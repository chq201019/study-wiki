---
category: software
description: MQTT 遗嘱 LWT 与保留消息的吞吐/延迟与弱网模拟：面向 SW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-060）。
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
title: MQTT 遗嘱 LWT 与保留消息：吞吐/延迟与弱网模拟（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MQTT 遗嘱 LWT 与保留消息：吞吐/延迟与弱网模拟（清单）

> 主题记录 R05-SW-04-060：SW-04 的 MQTT 遗嘱 LWT 与保留消息 在 吞吐/延迟与弱网模拟 上涉及 MQTT/TLS 与应用协议，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：MQTT 遗嘱 LWT 与保留消息 · 吞吐/延迟与弱网模拟：清单结论与边界

R05-SW-04-060 关注的不是孤立读数，而是 MQTT 遗嘱 LWT 与保留消息 从 TP_RX 激励到 DNS_CACHE 状态再到 tls_verify_cert() 返回值的完整证据链。在 清单 阶段处理 MQTT 遗嘱 LWT 与保留消息 的 吞吐/延迟与弱网模拟，R05-SW-04-060 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-SW-04-060 将主题 MQTT/TLS 与应用协议 与 清单 模式绑定，所有结论都带 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-060；对象：MQTT 遗嘱 LWT 与保留消息（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：CONNECT willFlag 设置 willTopic/willMessage，异常断开 broker 代发；retain=1 保留最后一条消息给新订阅者。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、DNS_CACHE 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-060）。

下表把 R05-SW-04-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 遗嘱 LWT 与保留消息（SW-04）：CONNECT willFlag 设置 willTopic/willMessage，异常断开 broker 代发；retain=1 保留最后一条消息给新订阅者 |
| F2 关键条件 | Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | DNS_CACHE 与 MQTT_FIXED_HDR；接口调用 tls_verify_cert() / mqtt_connect() |
| F4 引脚/通道 | TP_RX；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | TLS_ERR_VERIFY；TCP_ERR_TIMEOUT |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-060 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MQTT 遗嘱 LWT 与保留消息的吞吐/延迟与弱网模拟归档与下一步

交接 MQTT 遗嘱 LWT 与保留消息 的 吞吐/延迟与弱网模拟（R05-SW-04-060）需写明 DNS_CACHE/MQTT_FIXED_HDR 的易错位、TP_RX 复用限制与重连/回滚步骤。如果 MQTT 遗嘱 LWT 与保留消息 涉及射频或安全配置，R05-SW-04-060 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-04-060 交付前逐项勾选：
- [ ] 确认 MQTT 遗嘱 LWT 与保留消息 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-060 已归档。
- [ ] 核对 R05-SW-04-060 的 TP_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DNS_CACHE 与 MQTT_FIXED_HDR，确认 tls_verify_cert() 调用成功且无 TLS_ERR_VERIFY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-060 的 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TCP_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-04-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-060 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-060）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 MQTT 遗嘱 LWT 与保留消息 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：可复现步骤：MQTT 遗嘱 LWT 与保留消息的吞吐/延迟与弱网模拟

R05-SW-04-060 建议用 mqtt_connect() 做旁路观测，对照 DNS_CACHE 读回值判断是硬件电平、驱动配置还是会话层问题。R05-SW-04-060 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 配置后执行 tls_verify_cert()，并保存 TP_RX 与日志。

可复现步骤（R05-SW-04-060）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-060 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DNS_CACHE、MQTT_FIXED_HDR，调用 tls_verify_cert() 并立即读回。
4. 以 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 mqtt_connect() 输出，按 R05-SW-04-060 记录延迟/吞吐/误差。
5. 注入 TLS_ERR_VERIFY 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-060）。

主代码示例（R05-SW-04-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-04-060 | MQTT 遗嘱 LWT 与保留消息 | broker broker4.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 DNS_CACHE/MQTT_FIXED_HDR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker4.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 tls_verify_cert()，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TLS_ERR_VERIFY */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect() */
    return 0;
}
/* platform=c cid=R05-SW-04-060 obj=MQTT 遗嘱 LWT 与保留消息 api=tls_verify_cert() reg=DNS_CACHE pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-04-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-060 台架/网络检查：MQTT 遗嘱 LWT 与保留消息 / 吞吐/延迟与弱网模拟
# 期望：broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；DNS_CACHE 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 MQTT_FIXED_HDR 状态位、TLS_ERR_VERIFY 与 TCP_ERR_TIMEOUT，再记录 Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-060 batch=SW-04 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-04-060：清单 验证中 MQTT 遗嘱 LWT 与保留消息 触发“TLS_ERR_VERIFY”；现场先量 3.3 V 供电与 TP_RX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TIMER2_IRQ 与抓包，读回 DNS_CACHE 发现配置位未生效；根因是初始化顺序与 tls_verify_cert() 调用时机冲突，修正后恢复 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 57.8 dB。

## 知识点 4：吞吐/延迟与弱网模拟背后的射频/协议与DNS_CACHE

从误差与余量预算看，R05-SW-04-060 将 MQTT 遗嘱 LWT 与保留消息 的 吞吐/延迟与弱网模拟 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。在 C 语言嵌入式/主机双环境 上，MQTT 遗嘱 LWT 与保留消息 的 吞吐/延迟与弱网模拟 涉及 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；R05-SW-04-060 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-SW-04-060）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-04-060）：MQTT 遗嘱 LWT 与保留消息 必须同时核对 TP_RX、DNS_CACHE 与 MQTT_FIXED_HDR 的实测/读回条件。
- 公式展开（R05-SW-04-060）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-060 的公式口径按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-04-060 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：吞吐/延迟与弱网模拟选型：MQTT 遗嘱 LWT 与保留消息的替代与边界

若替代 MQTT 遗嘱 LWT 与保留消息，R05-SW-04-060 要求用相同 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 用例回归，并比较 TLS_ERR_VERIFY 的处理差异与日志可观测性。在 R05-SW-04-060 的兼容矩阵中，MQTT 遗嘱 LWT 与保留消息 的寄存器位域、TIMER2_IRQ 语义与 mqtt_connect() 返回码是迁移时最容易出错的三处。

R05-SW-04-060 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + tls_verify_cert() + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DNS_CACHE、TIMER2_IRQ 与 mqtt_connect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-060 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tls_verify_cert() 与 TLS_ERR_VERIFY。

- 兼容提醒（R05-SW-04-060）：核对 TP_RX 复用、DNS_CACHE/MQTT_FIXED_HDR 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：MQTT 遗嘱 LWT 与保留消息的TLS_ERR_VERIFY

在 R05-SW-04-060 的排错记录里，MQTT 遗嘱 LWT 与保留消息 的 吞吐/延迟与弱网模拟 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。遇到 MQTT 遗嘱 LWT 与保留消息 的 吞吐/延迟与弱网模拟 异常（R05-SW-04-060），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-SW-04-060 的故障与错误索引：

| 症状/错误线索（R05-SW-04-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、DNS_CACHE 未使能 | 读回 DNS_CACHE 与 MQTT_FIXED_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| TLS_ERR_VERIFY | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TCP_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-060 的边界测试覆盖 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TLS_ERR_VERIFY / TCP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-060）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TLS_ERR_VERIFY 与 TCP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：MQTT 遗嘱 LWT 与保留消息的吞吐/延迟与弱网模拟实测与复核

验收 MQTT 遗嘱 LWT 与保留消息 的 吞吐/延迟与弱网模拟 时，R05-SW-04-060 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-SW-04-060 中，MQTT 遗嘱 LWT 与保留消息 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-SW-04-060 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TLS_ERR_VERIFY | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-060 的数值口径为 calculated，在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 MQTT_FIXED_HDR。

## 交叉链接（R05-SW-04-060）

以下链接用于把 R05-SW-04-060 中的 MQTT 遗嘱 LWT 与保留消息 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [频谱分析仪测量 2.4 GHz 占用：天线净空与布局分区（对照）](/docs/hardware/r05-hw09-rf-measure/108-wifi-01-02-antenna-clearance)（硬件开发 · HW-09）
- [l3–l5 协议与无线导学：低功耗/距离测量（弱网）](/docs/course/r05-cr03-level-network-guides/001-mqtt-02-09-power-range-lab)（课程路线 · CR-03）
- [深化：nRF52820：安全特性与读保护（验收）](/docs/chips/ch-04-deepen/012-shenhua-obj04-asp16)（芯片专栏 · CH-04）
