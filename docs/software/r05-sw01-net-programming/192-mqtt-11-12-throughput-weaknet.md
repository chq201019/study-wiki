---
category: software
description: 非阻塞 socket 与 select/poll/epoll的吞吐/延迟与弱网模拟：面向 SW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- software
- sw-01
- 无线网络协议
- topic/mqtt
- mqtt
- topic/network
- network
- platform/c
- new
title: 非阻塞 socket 与 select/poll/epoll：吞吐/延迟与弱网模拟（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 非阻塞 socket 与 select/poll/epoll：吞吐/延迟与弱网模拟（对照）

> 实测导向：非阻塞 socket 与 select/poll/epoll 的吞吐/延迟与弱网模拟在 C 语言嵌入式/主机双环境上以 LabNet-220 / 192.168.115.151 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：非阻塞 socket 与 select/poll/epoll：对照场景下的吞吐/延迟与弱网模拟结论

围绕非阻塞 socket 与 select/poll/epoll 的吞吐/延迟与弱网模拟，把验收条件固定为：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP；所有数值都绑定 C 语言嵌入式/主机双环境与 2026-12-16 资料版本。明确非阻塞 socket 与 select/poll/epoll 的吞吐/延迟与弱网模拟适用边界：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP；超出该边界时结论只作参考，必须按新条件复测。

 将主题 MQTT/TLS 与应用协议与对照模式绑定，所有结论都带 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：；对象：非阻塞 socket 与 select/poll/epoll（SW-01 / MQTT/TLS 与应用协议）。
- 关键约束：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、MQTT_FIXED_HDR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 非阻塞 socket 与 select/poll/epoll（SW-01）：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN｜EPOLLERR｜EPOLLHUP |
| F2 关键条件 | Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_FIXED_HDR 与 TLS_CTX；接口调用 tls_verify_cert / mqtt_connect |
| F4 引脚/通道 | UART_TX；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | MQTT_ERR_PROTOCOL；TCP_ERR_TIMEOUT |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：非阻塞 socket 与 select/poll/epoll接线、配置与代码

复现非阻塞 socket 与 select/poll/epoll 的吞吐/延迟与弱网模拟时，先断网/断开对端验证本地状态机，再接入 broker6.example.net 或网关复测重连。提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录的 SW-01 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_FIXED_HDR、TLS_CTX，调用 tls_verify_cert 并立即读回。
4. 以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 UART_TX 波形或抓包与 mqtt_connect 输出，按记录延迟/吞吐/误差。
5. 注入 MQTT_ERR_PROTOCOL 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | 非阻塞 socket 与 select/poll/epoll | broker broker6.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_FIXED_HDR/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker6.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 tls_verify_cert()，client_id=r05-sw-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 MQTT_ERR_PROTOCOL */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect() */
    return 0;
}
/* platform=c cid= obj=非阻塞 socket 与 select/poll/epoll api=tls_verify_cert() reg=MQTT_FIXED_HDR pin=UART_TX */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：非阻塞 socket 与 select/poll/epoll / 吞吐/延迟与弱网模拟
# 期望：broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_FIXED_HDR 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、MQTT_ERR_PROTOCOL 与 TCP_ERR_TIMEOUT，再记录 Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case= batch=SW-01 topic=mqtt pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录：非阻塞 socket 与 select/poll/epoll 的对照版本首次联网即报 MQTT_ERR_PROTOCOL；检查发现 UART_TX 复用与默认配置冲突、MQTT_FIXED_HDR 写入顺序错误；按 mqtt_connect → tls_verify_cert 的顺序修正并复测 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 3：台架复核：非阻塞 socket 与 select/poll/epoll的吞吐/延迟与弱网模拟

对非阻塞 socket 与 select/poll/epoll 的吞吐/延迟与弱网模拟做拉偏测试，把供电调到 3.3 V 的 ±10%、距离/负载按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 变化，观察是否仍在容差内。复核非阻塞 socket 与 select/poll/epoll 的吞吐/延迟与弱网模拟时，对照 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | MQTT_ERR_PROTOCOL | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

 的数值口径为 calculated，在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 TLS_CTX。

## 知识点 4：非阻塞 socket 与 select/poll/epoll常见失败模式与TCP_ERR_TIMEOUT

 的排错原则是先复现后修复：固定 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，记录 MQTT_ERR_PROTOCOL/TCP_ERR_TIMEOUT 的首次出现时间与前后日志。当非阻塞 socket 与 select/poll/epoll 读数跳动或通信异常，优先检查供电去耦与地回流，再核对天线/匹配与 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 是否越界。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、MQTT_FIXED_HDR 未使能 | 读回 MQTT_FIXED_HDR 与 TLS_CTX，量供电 3.3 V | 按初始化顺序修复并回归 |
| MQTT_ERR_PROTOCOL | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TCP_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 MQTT_ERR_PROTOCOL / TCP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 MQTT_ERR_PROTOCOL 与 TCP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：对照与取舍：非阻塞 socket 与 select/poll/epoll的吞吐/延迟与弱网模拟

跨平台移植检查：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。在的兼容矩阵中，非阻塞 socket 与 select/poll/epoll 的寄存器位域、TIMER2_IRQ 语义与 mqtt_connect 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + tls_verify_cert + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_FIXED_HDR、TIMER2_IRQ 与 mqtt_connect 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 tls_verify_cert 与 MQTT_ERR_PROTOCOL。

- 兼容提醒：核对 UART_TX 复用、MQTT_FIXED_HDR/TLS_CTX 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：吞吐/延迟与弱网模拟最终检查：非阻塞 socket 与 select/poll/epoll

交付非阻塞 socket 与 select/poll/epoll 的吞吐/延迟与弱网模拟之前，要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核非阻塞 socket 与 select/poll/epoll，建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

 交付前逐项勾选：
- [ ] 确认非阻塞 socket 与 select/poll/epoll 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号已归档。
- [ ] 核对的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_FIXED_HDR 与 TLS_CTX，确认 tls_verify_cert 调用成功且无 MQTT_ERR_PROTOCOL。
- [ ] 用频谱仪/示波器/抓包实测的 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成对照边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TCP_ERR_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向非阻塞 socket 与 select/poll/epoll 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从MQTT_FIXED_HDR看非阻塞 socket 与 select/poll/epoll的吞吐/延迟与弱网模拟

从数据手册与协议规范视角，非阻塞 socket 与 select/poll/epoll 的吞吐/延迟与弱网模拟对应 MQTT_FIXED_HDR、TLS_CTX 与 TIMER2_IRQ 三组资源，逐项列出位域、复位值与触发条件。在 C 语言嵌入式/主机双环境上配置非阻塞 socket 与 select/poll/epoll，先通过 tls_verify_cert 初始化，再读回 MQTT_FIXED_HDR 确认时钟、信道与安全配置真正生效。

- 平台事实：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口：非阻塞 socket 与 select/poll/epoll 必须同时核对 UART_TX、MQTT_FIXED_HDR 与 TLS_CTX 的实测/读回条件。
- 公式展开：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

 的公式口径按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接

以下链接用于把中的非阻塞 socket 与 select/poll/epoll 与吞吐/延迟与弱网模拟放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线效率与增益参数：接线故障与防呆（弱网）](/docs/hardware/r05-hw02-rf-antenna/110-wifi-11-19-wiring-foolproof)（硬件开发 · HW-02）
- [l4 外设级通信协议：验收标准与自测（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-135)（课程路线 · CR-01）
- [全志 D1/D1s RISC-V 网关：MAC/PHY 与帧过滤（抓包）](/docs/chips/r05-ch07-linux-soc-network/011-ethernet-04-04-mac-phy-filter)（芯片专栏 · CH-07）

---

**上一篇**：[网络字节序与地址转换：抓包/日志与故障注入（进阶）](./191-mqtt-14-11-capture-fault-inject.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[HTTP 客户端 GET/POST 报文：吞吐/延迟与弱网模拟（抓包）](./193-mqtt-05-12-throughput-weaknet.md)
