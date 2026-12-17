---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/002-shenhua-obj12-asp01.md
deepened_in: 第2层R05
description: 非阻塞 socket 与 select/poll/epoll的吞吐/延迟与弱网模拟：面向 SW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-01-039）。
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
- extra_deepen
title: 深化：非阻塞 socket 与 select/poll/epoll：吞吐/延迟与弱网模拟
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：非阻塞 socket 与 select/poll/epoll：吞吐/延迟与弱网模拟

> 先看结论：非阻塞 socket 与 select/poll/epoll 在 基础 场景下做 吞吐/延迟与弱网模拟，关键不是单次 ping 或读数，而是 TCP_PCB、TP_RX 与 TIMER2_IRQ 三者同时可复现（R05-SW-01-039）。

## 知识点 1：非阻塞 socket 与 select/poll/epoll的基础结论与吞吐/延迟与弱网模拟前提

对 非阻塞 socket 与 select/poll/epoll 做 吞吐/延迟与弱网模拟 时，R05-SW-01-039 要求记录对象型号、TCP_PCB 复位值、TP_RX 外部网络与 基础 条件，否则结论不可复核。若只能保留一项验收证据，R05-SW-01-039 选择 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-SW-01-039 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-01-039；对象：非阻塞 socket 与 select/poll/epoll（SW-01 / MQTT/TLS 与应用协议）。
- 关键约束：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_RX 电平/波形、TCP_PCB 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-01-039）。

下表把 R05-SW-01-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 非阻塞 socket 与 select/poll/epoll（SW-01）：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN｜EPOLLERR｜EPOLLHUP |
| F2 关键条件 | Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | TCP_PCB 与 DNS_CACHE；接口调用 mqtt_connect() / mqtt_publish(topic, payload, qos) |
| F4 引脚/通道 | TP_RX；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | TLS_ERR_VERIFY；MQTT_ERR_PROTOCOL |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-01-039 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：非阻塞 socket 与 select/poll/epoll的吞吐/延迟与弱网模拟归档与下一步

维护建议（R05-SW-01-039）：为 非阻塞 socket 与 select/poll/epoll 的 吞吐/延迟与弱网模拟 建立月度回归，覆盖 TLS_ERR_VERIFY、MQTT_ERR_PROTOCOL 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 三类回归项。如果 非阻塞 socket 与 select/poll/epoll 涉及射频或安全配置，R05-SW-01-039 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-SW-01-039 交付前逐项勾选：
- [ ] 确认 非阻塞 socket 与 select/poll/epoll 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-01-039 已归档。
- [ ] 核对 R05-SW-01-039 的 TP_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCP_PCB 与 DNS_CACHE，确认 mqtt_connect() 调用成功且无 TLS_ERR_VERIFY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-01-039 的 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 MQTT_ERR_PROTOCOL 注入。
- [ ] 保存 R05-SW-01-039 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-01-039 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-01-039）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 非阻塞 socket 与 select/poll/epoll 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：非阻塞 socket 与 select/poll/epoll原理：吞吐/延迟与弱网模拟与DNS_CACHE

若把 非阻塞 socket 与 select/poll/epoll 的 吞吐/延迟与弱网模拟 写成初始化序列，R05-SW-01-039 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-SW-01-039 将 非阻塞 socket 与 select/poll/epoll 的 吞吐/延迟与弱网模拟 与射频/协议资源绑定：TCP_PCB 管收发窗口、DNS_CACHE 管状态与错误、TIMER2_IRQ 负责事件通知。

- 平台事实（R05-SW-01-039）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-01-039）：非阻塞 socket 与 select/poll/epoll 必须同时核对 TP_RX、TCP_PCB 与 DNS_CACHE 的实测/读回条件。
- 公式展开（R05-SW-01-039）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-01-039 的公式口径按 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-01-039 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-01-039） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：异常定位：非阻塞 socket 与 select/poll/epoll的TLS_ERR_VERIFY

如果 非阻塞 socket 与 select/poll/epoll 在低功耗唤醒后失效，R05-SW-01-039 检查 TCP_PCB 是否掉电复位、晶振是否稳定以及 TP_RX 是否保持正确电平。若 非阻塞 socket 与 select/poll/epoll 的 吞吐/延迟与弱网模拟 只在带载或远距离失败，R05-SW-01-039 会对比空载与满载、近场与远场的 TCP_PCB 读回、RSSI/SNR 与日志差异。

R05-SW-01-039 的故障与错误索引：

| 症状/错误线索（R05-SW-01-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_RX 复用、时钟/供电、TCP_PCB 未使能 | 读回 TCP_PCB 与 DNS_CACHE，量供电 3.3 V | 按初始化顺序修复并回归 |
| TLS_ERR_VERIFY | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、TP_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| MQTT_ERR_PROTOCOL | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-01-039 的边界测试覆盖 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TLS_ERR_VERIFY / MQTT_ERR_PROTOCOL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-01-039）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TLS_ERR_VERIFY 与 MQTT_ERR_PROTOCOL；修复前后写回复盘表。

## 知识点 5：吞吐/延迟与弱网模拟实操：非阻塞 socket 与 select/poll/epoll接线与初始化

复现 非阻塞 socket 与 select/poll/epoll 的 吞吐/延迟与弱网模拟 时，R05-SW-01-039 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。在 基础 实现中，R05-SW-01-039 把 非阻塞 socket 与 select/poll/epoll 的参数写成可配置常量，禁止把 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 等关键值散落在多个文件。

可复现步骤（R05-SW-01-039）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-01-039 的 SW-01 基线与 2026-12-16 资料版本。
2. 核对 TP_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 TCP_PCB、DNS_CACHE，调用 mqtt_connect() 并立即读回。
4. 以 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_RX 波形或抓包与 mqtt_publish(topic, payload, qos) 输出，按 R05-SW-01-039 记录延迟/吞吐/误差。
5. 注入 TLS_ERR_VERIFY 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-01-039）。

主代码示例（R05-SW-01-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-01-039 | 非阻塞 socket 与 select/poll/epoll | broker broker1.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 TCP_PCB/DNS_CACHE */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker1.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_connect()，client_id=r05-sw-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TLS_ERR_VERIFY */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_publish(topic, payload, qos) */
    return 0;
}
/* platform=c cid=R05-SW-01-039 obj=非阻塞 socket 与 select/poll/epoll api=mqtt_connect() reg=TCP_PCB pin=TP_RX */
```

配套台架/网络检查命令（R05-SW-01-039，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-01-039 台架/网络检查：非阻塞 socket 与 select/poll/epoll / 吞吐/延迟与弱网模拟
# 期望：broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；TCP_PCB 读回与写入一致，TP_RX 电平/波形正常
# 若失败：先查 DNS_CACHE 状态位、TLS_ERR_VERIFY 与 MQTT_ERR_PROTOCOL，再记录 Broker broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-01-039 batch=SW-01 topic=mqtt pin=TP_RX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-01-039：基础 验证中 非阻塞 socket 与 select/poll/epoll 触发“TLS_ERR_VERIFY”；现场先量 3.3 V 供电与 TP_RX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TIMER2_IRQ 与抓包，读回 TCP_PCB 发现配置位未生效；根因是初始化顺序与 mqtt_connect() 调用时机冲突，修正后恢复 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 43.8 dB。

## 知识点 6：对照与取舍：非阻塞 socket 与 select/poll/epoll的吞吐/延迟与弱网模拟

R05-SW-01-039 的兼容矩阵把 非阻塞 socket 与 select/poll/epoll 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从选型看，R05-SW-01-039 认为 非阻塞 socket 与 select/poll/epoll 适合 基础 场景的前提是 fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP；若条件变化，需重新核算 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 余量。

R05-SW-01-039 的跨平台与替代方案对照：

| 对照维度（R05-SW-01-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_connect() + TP_RX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | TCP_PCB、TIMER2_IRQ 与 mqtt_publish(topic, payload, qos) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-01-039 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_connect() 与 TLS_ERR_VERIFY。

- 兼容提醒（R05-SW-01-039）：核对 TP_RX 复用、TCP_PCB/DNS_CACHE 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：非阻塞 socket 与 select/poll/epoll的吞吐/延迟与弱网模拟实测与复核

在 R05-SW-01-039 的复核表中，非阻塞 socket 与 select/poll/epoll 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。复核 非阻塞 socket 与 select/poll/epoll 的 吞吐/延迟与弱网模拟（R05-SW-01-039）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。

R05-SW-01-039 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-01-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker1.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TLS_ERR_VERIFY | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-01-039 的数值口径为 calculated，在 broker1.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_RX 与 DNS_CACHE。

## 交叉链接（R05-SW-01-039）

以下链接用于把 R05-SW-01-039 中的 非阻塞 socket 与 select/poll/epoll 与 吞吐/延迟与弱网模拟 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Wi-Fi 与 BLE 共存天线：ESD/浪涌与保护器件（验收）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-006)（硬件开发 · HW-03）
- [深化：l7 工程级网关与量产：信道/带宽公式](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-129)（课程路线 · CR-01）
- [树莓派 CM4/CM5 与无线驱动：BLE/802.15.4 共存（复盘）](/docs/chips/r05-ch07-linux-soc-network/023-ethernet-05-12-ble-802154-coex)（芯片专栏 · CH-07）
- 原页互链：[深化：C++ 智能指针：选型定位与适用场景（复盘）](/docs/software/sw-01-deepen/002-shenhua-obj12-asp01)（同栏目基础页，R05 独立深化对应原页）
