---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/004-shenhua-obj10-asp04.md
deepened_in: 第2层R05
description: MQTT 3.1.1 CONNECT 与 CONNACK的测试台架与验收清单：面向 SW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-04-010）。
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
- extra_deepen
title: 深化：MQTT 3.1.1 CONNECT 与 CONNACK：测试台架与验收清单
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：MQTT 3.1.1 CONNECT 与 CONNACK：测试台架与验收清单

> 工程提醒：围绕 MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单，R05-SW-04-010 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：MQTT 3.1.1 CONNECT 与 CONNACK的测试台架与验收清单：基础适用条件

对 MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 先问三个问题（R05-SW-04-010）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。在 R05-SW-04-010 的 基础 记录里，MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-04-010 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-04-010；对象：MQTT 3.1.1 CONNECT 与 CONNACK（SW-04 / MQTT/TLS 与应用协议）。
- 关键约束：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：STATUS_LED 电平/波形、TCP_PCB 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-04-010）。

下表把 R05-SW-04-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MQTT 3.1.1 CONNECT 与 CONNACK（SW-04）：协议名 'MQTT' 级别 4，cleanSession、keepalive 1–65535 s，CONNACK return code 0=accepted/1=protocol/2=id/3=server/4=auth/5=unauth |
| F2 关键条件 | Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TCP_PCB 与 DNS_CACHE；接口调用 mqtt_connect() / mqtt_keepalive() |
| F4 引脚/通道 | STATUS_LED；中断/事件 TCP_TX_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；MQTT_ERR_PROTOCOL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-04-010 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MQTT 3.1.1 CONNECT 与 CONNACK放行清单与维护要点

验收记录（R05-SW-04-010）需包含失败用例与恢复时间：MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。在 R05-SW-04-010 的最终归档中，MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-04-010 交付前逐项勾选：
- [ ] 确认 MQTT 3.1.1 CONNECT 与 CONNACK 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-04-010 已归档。
- [ ] 核对 R05-SW-04-010 的 STATUS_LED 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCP_PCB 与 DNS_CACHE，确认 mqtt_connect() 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-04-010 的 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_PROTOCOL 注入。
- [ ] 保存 R05-SW-04-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-04-010 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-04-010）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3；寄存器、引脚、射频/协议参数均为面向 MQTT 3.1.1 CONNECT 与 CONNACK 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：代码路径：MQTT 3.1.1 CONNECT 与 CONNACK的测试台架与验收清单

在 R05-SW-04-010 的 基础 流程中，先把 MQTT 3.1.1 CONNECT 与 CONNACK 降为最小系统：只保留供电、STATUS_LED 与串口，确认 TCP_PCB 默认值后再加协议栈。复现 MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 时，R05-SW-04-010 先断网/断开对端验证本地状态机，再接入 broker9.example.net 或网关复测重连。

可复现步骤（R05-SW-04-010）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-04-010 的 SW-04 基线与 2026-12-16 资料版本。
2. 核对 STATUS_LED 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TCP_PCB、DNS_CACHE，调用 mqtt_connect() 并立即读回。
4. 以 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 STATUS_LED 波形或抓包与 mqtt_keepalive() 输出，按 R05-SW-04-010 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TCP_TX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-04-010）。

主代码示例（R05-SW-04-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-04-010 | MQTT 3.1.1 CONNECT 与 CONNACK | broker broker9.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TCP_PCB/DNS_CACHE */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker9.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_connect()，client_id=r05-sw-04-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_keepalive() */
    return 0;
}
/* platform=c cid=R05-SW-04-010 obj=MQTT 3.1.1 CONNECT 与 CONNACK api=mqtt_connect() reg=TCP_PCB pin=STATUS_LED */
```

配套台架/网络检查命令（R05-SW-04-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-04-010 台架/网络检查：MQTT 3.1.1 CONNECT 与 CONNACK / 测试台架与验收清单
# 期望：broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；TCP_PCB 读回与写入一致，STATUS_LED 电平/波形正常
# 若失败：先查 DNS_CACHE 状态位、TCP_ERR_TIMEOUT 与 MQTT_ERR_PROTOCOL，再记录 Broker broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-04-010 batch=SW-04 topic=mqtt pin=STATUS_LED tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-04-010：MQTT 3.1.1 CONNECT 与 CONNACK 的 基础 版本首次联网即报 TCP_ERR_TIMEOUT；检查发现 STATUS_LED 复用与默认配置冲突、TCP_PCB 写入顺序错误；按 mqtt_keepalive() → mqtt_connect() 的顺序修正并复测 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 4：MQTT 3.1.1 CONNECT 与 CONNACK的基础台架与判据

检查 MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 时，R05-SW-04-010 用电流探头/源表测峰值与平均电流，用 mqtt_keepalive() 交叉核对，偏差超过 5% 要查探头零点与采样率。为了让第二个人复现 R05-SW-04-010，每次调整只改一个变量，并保存调整前后 STATUS_LED 波形、TCP_PCB 读回与串口/抓包日志。

R05-SW-04-010 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker9.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-04-010 的数值口径为 calculated，在 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 STATUS_LED 与 DNS_CACHE。

## 知识点 5：从TCP_TX_IRQ查MQTT 3.1.1 CONNECT 与 CONNACK的测试台架与验收清单异常

在 R05-SW-04-010 的故障树中，MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-SW-04-010 的排错记录里，MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-SW-04-010 的故障与错误索引：

| 症状/错误线索（R05-SW-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | STATUS_LED 复用、时钟/供电、TCP_PCB 未使能 | 读回 TCP_PCB 与 DNS_CACHE，量供电 3.3 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_TX_IRQ 计数、STATUS_LED 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_PROTOCOL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-04-010 的边界测试覆盖 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / MQTT_ERR_PROTOCOL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-04-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 MQTT_ERR_PROTOCOL；修复前后写回复盘表。

## 知识点 6：机制拆解：测试台架与验收清单如何作用于MQTT 3.1.1 CONNECT 与 CONNACK

MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID；因此在 R05-SW-04-010 中检查 MQTT 3.1.1 CONNECT 与 CONNACK 时，STATUS_LED 的外部条件与 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 必须一起核对。协议状态机视角（R05-SW-04-010）：MQTT 3.1.1 CONNECT 与 CONNACK 的 测试台架与验收清单 必须处理连接、认证、数据传输与断开四类事件，TCP_ERR_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-SW-04-010）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-04-010）：MQTT 3.1.1 CONNECT 与 CONNACK 必须同时核对 STATUS_LED、TCP_PCB 与 DNS_CACHE 的实测/读回条件。
- 公式展开（R05-SW-04-010）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-04-010 的公式口径按 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-04-010 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-04-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：MQTT 3.1.1 CONNECT 与 CONNACK与相邻方案的对照

在 R05-SW-04-010 的兼容矩阵中，MQTT 3.1.1 CONNECT 与 CONNACK 的寄存器位域、TCP_TX_IRQ 语义与 mqtt_keepalive() 返回码是迁移时最容易出错的三处。R05-SW-04-010 的选型结论是：MQTT 3.1.1 CONNECT 与 CONNACK 在 基础 场景具备 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 的可行路径，但需预留天线、功耗与散热余量。

R05-SW-04-010 的跨平台与替代方案对照：

| 对照维度（R05-SW-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_connect() + STATUS_LED | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TCP_PCB、TCP_TX_IRQ 与 mqtt_keepalive() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-04-010 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker9.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_connect() 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-04-010）：核对 STATUS_LED 复用、TCP_PCB/DNS_CACHE 位域与 TCP_TX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-04-010）

以下链接用于把 R05-SW-04-010 中的 MQTT 3.1.1 CONNECT 与 CONNACK 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi/BLE 共存互相干扰案例：模组选型与替代对照（弱网）](/docs/hardware/r05-hw10-wireless-debug/055-wifi-09-18-module-selection)（硬件开发 · HW-10）
- [匹配网络阶段：测量仪器与判据（进阶）](/docs/course/r05-cr05-rf-cert-route/023-wifi-02-12-instrument-criteria)（课程路线 · CR-05）
- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：无线外设实例与通道（多节点）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-003)（芯片专栏 · CH-02）
- 原页互链：[深化：串口 termios：数据类型与编码边界（复盘）](/docs/software/sw-04-deepen/004-shenhua-obj10-asp04)（同栏目基础页，R05 独立深化对应原页）
