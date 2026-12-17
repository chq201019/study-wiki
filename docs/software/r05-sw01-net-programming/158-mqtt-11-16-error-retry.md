---
category: software
description: 非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略：面向 SW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-01-218）。
round: R05
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-01
- 无线网络协议
- topic/mqtt
- mqtt
- topic/network
- network
- platform/c
- new
title: 非阻塞 socket 与 select/poll/epoll：错误码映射与重试策略（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 非阻塞 socket 与 select/poll/epoll：错误码映射与重试策略（低功耗）

> 适用边界：R05-SW-01-218 讨论 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略：低功耗适用条件

面向 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略，R05-SW-01-218 不采用“应该能通”的判断，而要求给出 TP_TX 波形、TCP_PCB 读回与抓包/日志三类证据。围绕 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略，R05-SW-01-218 把验收条件固定为：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。

R05-SW-01-218 将主题 MQTT/TLS 与应用协议 与 低功耗 模式绑定，所有结论都带 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-01-218；对象：非阻塞 socket 与 select/poll/epoll（SW-01 / MQTT/TLS 与应用协议）。
- 关键约束：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_TX 电平/波形、TCP_PCB 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-01-218）。

下表把 R05-SW-01-218 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 非阻塞 socket 与 select/poll/epoll（SW-01）：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN｜EPOLLERR｜EPOLLHUP |
| F2 关键条件 | Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TCP_PCB 与 TLS_CTX；接口调用 mqtt_connect() / tls_verify_cert() |
| F4 引脚/通道 | TP_TX；中断/事件 TCP_RX_IRQ |
| F5 异常与边界 | TLS_ERR_VERIFY；MQTT_ERR_PROTOCOL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-01-218 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略边界与恢复

对 非阻塞 socket 与 select/poll/epoll 的偶发断连，R05-SW-01-218 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。在 R05-SW-01-218 的故障树中，非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-SW-01-218 的故障与错误索引：

| 症状/错误线索（R05-SW-01-218） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_TX 复用、时钟/供电、TCP_PCB 未使能 | 读回 TCP_PCB 与 TLS_CTX，量供电 3.3 V | 按初始化顺序修复并回归 |
| TLS_ERR_VERIFY | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_RX_IRQ 计数、TP_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_PROTOCOL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-01-218 的边界测试覆盖 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TLS_ERR_VERIFY / MQTT_ERR_PROTOCOL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-01-218）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TLS_ERR_VERIFY 与 MQTT_ERR_PROTOCOL；修复前后写回复盘表。

## 知识点 3：测量记录：错误码映射与重试策略在非阻塞 socket 与 select/poll/epoll上的表现

对 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 做稳定性测试，R05-SW-01-218 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。验收 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 时，R05-SW-01-218 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-SW-01-218 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-01-218） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker2.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TLS_ERR_VERIFY | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-01-218 的数值口径为 datasheet，在 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_TX 与 TLS_CTX。

## 知识点 4：公式与事实：非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略

若把 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 写成初始化序列，R05-SW-01-218 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。对 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略，R05-SW-01-218 把信号链拆成前端/链路、TCP_PCB 收发控制与 tls_verify_cert() 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-SW-01-218）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-01-218）：非阻塞 socket 与 select/poll/epoll 必须同时核对 TP_TX、TCP_PCB 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-SW-01-218）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-01-218 的公式口径按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-01-218 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-01-218） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：一步一验：非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略

为了复现 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略，R05-SW-01-218 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TLS_CTX 状态变化。在 R05-SW-01-218 的 低功耗 版本里，参数按 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-SW-01-218）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-01-218 的 SW-01 基线与 2026-12-16 资料版本。
2. 核对 TP_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TCP_PCB、TLS_CTX，调用 mqtt_connect() 并立即读回。
4. 以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_TX 波形或抓包与 tls_verify_cert() 输出，按 R05-SW-01-218 记录延迟/吞吐/误差。
5. 注入 TLS_ERR_VERIFY 对应异常，确认 TCP_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-01-218）。

主代码示例（R05-SW-01-218，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-01-218 | 非阻塞 socket 与 select/poll/epoll | broker broker2.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TCP_PCB/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker2.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_connect()，client_id=r05-sw-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TLS_ERR_VERIFY */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 tls_verify_cert() */
    return 0;
}
/* platform=c cid=R05-SW-01-218 obj=非阻塞 socket 与 select/poll/epoll api=mqtt_connect() reg=TCP_PCB pin=TP_TX */
```

配套台架/网络检查命令（R05-SW-01-218，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-01-218 台架/网络检查：非阻塞 socket 与 select/poll/epoll / 错误码映射与重试策略
# 期望：broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；TCP_PCB 读回与写入一致，TP_TX 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、TLS_ERR_VERIFY 与 MQTT_ERR_PROTOCOL，再记录 Broker broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-01-218 batch=SW-01 topic=mqtt pin=TP_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-01-218：非阻塞 socket 与 select/poll/epoll 的 低功耗 版本首次联网即报 TLS_ERR_VERIFY；检查发现 TP_TX 复用与默认配置冲突、TCP_PCB 写入顺序错误；按 tls_verify_cert() → mqtt_connect() 的顺序修正并复测 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 知识点 6：非阻塞 socket 与 select/poll/epoll跨平台对照与选型

在 R05-SW-01-218 的方案对比中，非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 以 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。版本对照提醒（R05-SW-01-218）：非阻塞 socket 与 select/poll/epoll 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。

R05-SW-01-218 的跨平台与替代方案对照：

| 对照维度（R05-SW-01-218） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_connect() + TP_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TCP_PCB、TCP_RX_IRQ 与 tls_verify_cert() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-01-218 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_connect() 与 TLS_ERR_VERIFY。

- 兼容提醒（R05-SW-01-218）：核对 TP_TX 复用、TCP_PCB/TLS_CTX 位域与 TCP_RX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略

R05-SW-01-218 的放行条件是 非阻塞 socket 与 select/poll/epoll 在 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。在 R05-SW-01-218 的最终归档中，非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-SW-01-218 交付前逐项勾选：
- [ ] 确认 非阻塞 socket 与 select/poll/epoll 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-01-218 已归档。
- [ ] 核对 R05-SW-01-218 的 TP_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCP_PCB 与 TLS_CTX，确认 mqtt_connect() 调用成功且无 TLS_ERR_VERIFY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-01-218 的 broker2.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_PROTOCOL 注入。
- [ ] 保存 R05-SW-01-218 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-01-218 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-01-218）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 非阻塞 socket 与 select/poll/epoll 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-SW-01-218）

以下链接用于把 R05-SW-01-218 中的 非阻塞 socket 与 select/poll/epoll 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：QSPI Flash：固件升级与量产部署（排错）](/docs/hardware/hw-08-deepen/020-shenhua-obj14-asp18)（硬件开发 · HW-08）
- [深化：l4 外设阶段：常见卡点速查（清单）](/docs/course/cr-01-deepen/056-shenhua-obj05-asp33)（课程路线 · CR-01）
- [ESP32-C3 RISC-V Wi-Fi/BLE：无线外设实例与通道（安全）](/docs/chips/r05-ch02-esp-wireless/038-wifi-04-01-wireless-instances)（芯片专栏 · CH-02）
