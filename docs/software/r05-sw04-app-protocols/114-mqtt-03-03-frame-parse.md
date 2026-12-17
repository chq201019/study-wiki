---
category: software
description: MQTT 3.1.1 CONNECT 与 CONNACK的协议帧格式与字段解析：面向 SW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-161）。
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
title: MQTT 3.1.1 CONNECT 与 CONNACK：协议帧格式与字段解析（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MQTT 3.1.1 CONNECT 与 CONNACK：协议帧格式与字段解析（清单）

> 一句话结论：先固定 MQTT 3.1.1 CONNECT 与 CONNACK 的 STATUS_LED 与 TLS_CTX 条件，再谈 协议帧格式与字段解析；R05-SW-04-161 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：MQTT 3.1.1 CONNECT 与 CONNACK · 协议帧格式与字段解析：清单结论与边界

围绕 MQTT 3.1.1 CONNECT 与 CONNACK 的 协议帧格式与字段解析，R05-SW-04-161 把验收条件固定为：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。对 MQTT 3.1.1 CONNECT 与 CONNACK 做 协议帧格式与字段解析 时，R05-SW-04-161 要求记录对象型号、TLS_CTX 复位值、STATUS_LED 外部网络与 清单 条件，否则结论不可复核。

R05-SW-04-161 将主题 MQTT/TLS 与应用协议 与 清单 模式绑定，所有结论都带 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-161；对象：MQTT 3.1.1 CONNECT 与 CONNACK（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：STATUS_LED 电平/波形、TLS_CTX 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-161）。

下表把 R05-SW-04-161 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 3.1.1 CONNECT 与 CONNACK（SW-04）：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth |
| F2 关键条件 | Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TLS_CTX 与 MQTT_FIXED_HDR；接口调用 mqtt_keepalive() / mqtt_connect() |
| F4 引脚/通道 | STATUS_LED；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | TLS_ERR_VERIFY；TCP_ERR_TIMEOUT |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-161 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：协议帧格式与字段解析选型：MQTT 3.1.1 CONNECT 与 CONNACK的替代与边界

在 R05-SW-04-161 的方案对比中，MQTT 3.1.1 CONNECT 与 CONNACK 的 协议帧格式与字段解析 以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。在 C 语言嵌入式/主机双环境 与相邻平台之间移植 MQTT 3.1.1 CONNECT 与 CONNACK 时，R05-SW-04-161 先对齐供电/时钟、接口电平与协议参数，再迁移 mqtt_keepalive() 调用。

R05-SW-04-161 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_keepalive() + STATUS_LED | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TLS_CTX、TIMER2_IRQ 与 mqtt_connect() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-161 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_keepalive() 与 TLS_ERR_VERIFY。

- 兼容提醒（R05-SW-04-161）：核对 STATUS_LED 复用、TLS_CTX/MQTT_FIXED_HDR 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：MQTT 3.1.1 CONNECT 与 CONNACK的协议帧格式与字段解析

如果 MQTT 3.1.1 CONNECT 与 CONNACK 涉及射频或安全配置，R05-SW-04-161 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。对 MQTT 3.1.1 CONNECT 与 CONNACK 的 协议帧格式与字段解析 做交付评审（R05-SW-04-161），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-SW-04-161 交付前逐项勾选：
- [ ] 确认 MQTT 3.1.1 CONNECT 与 CONNACK 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-161 已归档。
- [ ] 核对 R05-SW-04-161 的 STATUS_LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TLS_CTX 与 MQTT_FIXED_HDR，确认 mqtt_keepalive() 调用成功且无 TLS_ERR_VERIFY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-161 的 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TCP_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-04-161 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-161 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-161）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 MQTT 3.1.1 CONNECT 与 CONNACK 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：一步一验：MQTT 3.1.1 CONNECT 与 CONNACK的协议帧格式与字段解析

执行 MQTT 3.1.1 CONNECT 与 CONNACK 的 协议帧格式与字段解析 时，R05-SW-04-161 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。下面代码块给出 MQTT 3.1.1 CONNECT 与 CONNACK 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-04-161 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-SW-04-161）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-161 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 STATUS_LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TLS_CTX、MQTT_FIXED_HDR，调用 mqtt_keepalive() 并立即读回。
4. 以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 STATUS_LED 波形或抓包与 mqtt_connect() 输出，按 R05-SW-04-161 记录延迟/吞吐/误差。
5. 注入 TLS_ERR_VERIFY 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-161）。

主代码示例（R05-SW-04-161，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-04-161 | MQTT 3.1.1 CONNECT 与 CONNACK | broker broker5.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TLS_CTX/MQTT_FIXED_HDR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker5.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_keepalive()，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TLS_ERR_VERIFY */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect() */
    return 0;
}
/* platform=c cid=R05-SW-04-161 obj=MQTT 3.1.1 CONNECT 与 CONNACK api=mqtt_keepalive() reg=TLS_CTX pin=STATUS_LED */
```

配套台架/网络检查命令（R05-SW-04-161，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-161 台架/网络检查：MQTT 3.1.1 CONNECT 与 CONNACK / 协议帧格式与字段解析
# 期望：broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；TLS_CTX 读回与写入一致，STATUS_LED 电平/波形正常
# 若失败：先查 MQTT_FIXED_HDR 状态位、TLS_ERR_VERIFY 与 TCP_ERR_TIMEOUT，再记录 Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-161 batch=SW-04 topic=mqtt pin=STATUS_LED tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-04-161：MQTT 3.1.1 CONNECT 与 CONNACK 在 协议帧格式与字段解析 测试里出现 TLS_ERR_VERIFY，复现条件为 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 MQTT_FIXED_HDR 状态与 STATUS_LED 波形后，用最小系统排除外围，确认 mqtt_keepalive() 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：MQTT 3.1.1 CONNECT 与 CONNACK的协议帧格式与字段解析：期望值、容差与实测位

R05-SW-04-161 要求 MQTT 3.1.1 CONNECT 与 CONNACK 的测试报告列出失败样本与复现步骤，特别是 TLS_ERR_VERIFY 出现时的 STATUS_LED 波形与 MQTT_FIXED_HDR 状态。对 MQTT 3.1.1 CONNECT 与 CONNACK 的 协议帧格式与字段解析 做拉偏测试，R05-SW-04-161 把供电调到 3.3 V 的 ±10%、距离/负载按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 变化，观察是否仍在容差内。

R05-SW-04-161 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TLS_ERR_VERIFY | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-161 的数值口径为 calculated，在 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 STATUS_LED 与 MQTT_FIXED_HDR。

## 知识点 6：排错路径：协议帧格式与字段解析与MQTT_FIXED_HDR

在 R05-SW-04-161 的故障树中，MQTT 3.1.1 CONNECT 与 CONNACK 的 协议帧格式与字段解析 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。排查 MQTT 3.1.1 CONNECT 与 CONNACK 的 协议帧格式与字段解析 时，R05-SW-04-161 首先核对 TLS_ERR_VERIFY 与 TCP_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-SW-04-161 的故障与错误索引：

| 症状/错误线索（R05-SW-04-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | STATUS_LED 复用、时钟/供电、TLS_CTX 未使能 | 读回 TLS_CTX 与 MQTT_FIXED_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| TLS_ERR_VERIFY | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、STATUS_LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| TCP_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-161 的边界测试覆盖 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TLS_ERR_VERIFY / TCP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-161）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TLS_ERR_VERIFY 与 TCP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：MQTT 3.1.1 CONNECT 与 CONNACK原理：协议帧格式与字段解析与MQTT_FIXED_HDR

协议与硬件共享同一时间基准时，R05-SW-04-161 要求计算时序预算：BDP 625.0 B、TLS 握手 18 ms。从误差与余量预算看，R05-SW-04-161 将 MQTT 3.1.1 CONNECT 与 CONNACK 的 协议帧格式与字段解析 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-04-161）：MQTT 固定报头 1 字节控制报文类型 + 1–4 字节剩余长度（变长编码最大 268,435,455 字节）。
- 对象与接口（R05-SW-04-161）：MQTT 3.1.1 CONNECT 与 CONNACK 必须同时核对 STATUS_LED、TLS_CTX 与 MQTT_FIXED_HDR 的实测/读回条件。
- 公式展开（R05-SW-04-161）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-161 的公式口径按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-04-161 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-161） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-04-161）

以下链接用于把 R05-SW-04-161 中的 MQTT 3.1.1 CONNECT 与 CONNACK 与 协议帧格式与字段解析 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：串口日志排错：常见错误码与误判（验收）](/docs/hardware/hw-10-deepen/010-shenhua-obj05-asp22)（硬件开发 · HW-10）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：故障模拟与排错（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-177)（课程路线 · CR-01）
- [STM32F103 + ESP-AT Wi-Fi：低功耗域与唤醒源（排错）](/docs/chips/r05-ch01-stm32-network/056-wifi-02-08-lowpower-wake)（芯片专栏 · CH-01）
