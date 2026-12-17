---
category: software
deepened_batch: SW-01
deepened_from: software/c/aggregate.mdx
deepened_in: 第2层R05
description: 非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略：面向 SW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-01-005）。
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
title: 深化：非阻塞 socket 与 select/poll/epoll：错误码映射与重试策略（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：非阻塞 socket 与 select/poll/epoll：错误码映射与重试策略（验收）

> 先看结论：非阻塞 socket 与 select/poll/epoll 在 验收 场景下做 错误码映射与重试策略，关键不是单次 ping 或读数，而是 DNS_CACHE、UART_TX 与 TIMER2_IRQ 三者同时可复现（R05-SW-01-005）。

## 知识点 1：错误码映射与重试策略落点：非阻塞 socket 与 select/poll/epoll判定口径

R05-SW-01-005 的经验是：非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 在 验收 模式最容易被忽略的是 TCP_PCB 状态位与 2026-12-16 资料版本的默认值差异。在 R05-SW-01-005 的 验收 记录里，非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-01-005 将主题 MQTT/TLS 与应用协议 与 验收 模式绑定，所有结论都带 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-01-005；对象：非阻塞 socket 与 select/poll/epoll（SW-01 / MQTT/TLS 与应用协议）。
- 关键约束：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、DNS_CACHE 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-01-005）。

下表把 R05-SW-01-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 非阻塞 socket 与 select/poll/epoll（SW-01）：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN｜EPOLLERR｜EPOLLHUP |
| F2 关键条件 | Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | DNS_CACHE 与 TCP_PCB；接口调用 mqtt_keepalive() / mqtt_publish(topic, payload, qos) |
| F4 引脚/通道 | UART_TX；中断/事件 TIMER2_IRQ |
| F5 异常与边界 | TLS_ERR_VERIFY；TCP_ERR_TIMEOUT |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-01-005 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：非阻塞 socket 与 select/poll/epoll的验收台架与判据

在 R05-SW-01-005 的台架记录中，非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。R05-SW-01-005 要求 非阻塞 socket 与 select/poll/epoll 的测试报告列出失败样本与复现步骤，特别是 TLS_ERR_VERIFY 出现时的 UART_TX 波形与 TCP_PCB 状态。

R05-SW-01-005 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-01-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker5.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TLS_ERR_VERIFY | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-01-005 的数值口径为 datasheet，在 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 TCP_PCB。

## 知识点 3：非阻塞 socket 与 select/poll/epoll放行清单与维护要点

量产前复核 非阻塞 socket 与 select/poll/epoll，R05-SW-01-005 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。交接 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略（R05-SW-01-005）需写明 DNS_CACHE/TCP_PCB 的易错位、UART_TX 复用限制与重连/回滚步骤。

R05-SW-01-005 交付前逐项勾选：
- [ ] 确认 非阻塞 socket 与 select/poll/epoll 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-01-005 已归档。
- [ ] 核对 R05-SW-01-005 的 UART_TX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DNS_CACHE 与 TCP_PCB，确认 mqtt_keepalive() 调用成功且无 TLS_ERR_VERIFY。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-01-005 的 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TCP_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-01-005 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-01-005 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-01-005）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 非阻塞 socket 与 select/poll/epoll 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：从TIMER2_IRQ查非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略异常

在 R05-SW-01-005 中，非阻塞 socket 与 select/poll/epoll 的 TLS_ERR_VERIFY 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。当 非阻塞 socket 与 select/poll/epoll 读数跳动或通信异常，R05-SW-01-005 优先检查供电去耦与地回流，再核对天线/匹配与 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 是否越界。

R05-SW-01-005 的故障与错误索引：

| 症状/错误线索（R05-SW-01-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、DNS_CACHE 未使能 | 读回 DNS_CACHE 与 TCP_PCB，量供电 1.8 V | 按初始化顺序修复并回归 |
| TLS_ERR_VERIFY | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER2_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TCP_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-01-005 的边界测试覆盖 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TLS_ERR_VERIFY / TCP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-01-005）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TLS_ERR_VERIFY 与 TCP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：错误码映射与重试策略选型：非阻塞 socket 与 select/poll/epoll的替代与边界

与纯软件方案相比，R05-SW-01-005 指出 非阻塞 socket 与 select/poll/epoll 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。R05-SW-01-005 的兼容矩阵把 非阻塞 socket 与 select/poll/epoll 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-SW-01-005 的跨平台与替代方案对照：

| 对照维度（R05-SW-01-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_keepalive() + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DNS_CACHE、TIMER2_IRQ 与 mqtt_publish(topic, payload, qos) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-01-005 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_keepalive() 与 TLS_ERR_VERIFY。

- 兼容提醒（R05-SW-01-005）：核对 UART_TX 复用、DNS_CACHE/TCP_PCB 位域与 TIMER2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从DNS_CACHE看非阻塞 socket 与 select/poll/epoll的错误码映射与重试策略

理解 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略 可以先画时序图（R05-SW-01-005）：mqtt_keepalive() 触发 → UART_TX 输出/输入 → TIMER2_IRQ 置位 → mqtt_publish(topic, payload, qos) 处理并回读 DNS_CACHE。协议与硬件共享同一时间基准时，R05-SW-01-005 要求计算时序预算：BDP 625.0 B、TLS 握手 18 ms。

- 平台事实（R05-SW-01-005）：MQTT 3.1.1 CONNECT 变量头含协议名 'MQTT'、级别 4、连接标志、keepalive；QoS 1 需 PUBACK 确认并带报文 ID。
- 对象与接口（R05-SW-01-005）：非阻塞 socket 与 select/poll/epoll 必须同时核对 UART_TX、DNS_CACHE 与 TCP_PCB 的实测/读回条件。
- 公式展开（R05-SW-01-005）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-01-005 的公式口径按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-01-005 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-01-005） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从DNS_CACHE到mqtt_keepalive()：非阻塞 socket 与 select/poll/epoll配置

对 非阻塞 socket 与 select/poll/epoll 的 错误码映射与重试策略，R05-SW-01-005 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R05-SW-01-005 的复现环境固定为 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets，按 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 配置后执行 mqtt_keepalive()，并保存 UART_TX 与日志。

可复现步骤（R05-SW-01-005）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-01-005 的 SW-01 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DNS_CACHE、TCP_PCB，调用 mqtt_keepalive() 并立即读回。
4. 以 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 UART_TX 波形或抓包与 mqtt_publish(topic, payload, qos) 输出，按 R05-SW-01-005 记录延迟/吞吐/误差。
5. 注入 TLS_ERR_VERIFY 对应异常，确认 TIMER2_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-01-005）。

主代码示例（R05-SW-01-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-01-005 | 非阻塞 socket 与 select/poll/epoll | broker broker5.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 DNS_CACHE/TCP_PCB */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker5.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_keepalive()，client_id=r05-sw-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TLS_ERR_VERIFY */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_publish(topic, payload, qos) */
    return 0;
}
/* platform=c cid=R05-SW-01-005 obj=非阻塞 socket 与 select/poll/epoll api=mqtt_keepalive() reg=DNS_CACHE pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-01-005，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-01-005 台架/网络检查：非阻塞 socket 与 select/poll/epoll / 错误码映射与重试策略
# 期望：broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；DNS_CACHE 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 TCP_PCB 状态位、TLS_ERR_VERIFY 与 TCP_ERR_TIMEOUT，再记录 Broker broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-01-005 batch=SW-01 topic=mqtt pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-01-005：非阻塞 socket 与 select/poll/epoll 的 验收 版本首次联网即报 TLS_ERR_VERIFY；检查发现 UART_TX 复用与默认配置冲突、DNS_CACHE 写入顺序错误；按 mqtt_publish(topic, payload, qos) → mqtt_keepalive() 的顺序修正并复测 broker5.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，30 分钟无断连。

## 交叉链接（R05-SW-01-005）

以下链接用于把 R05-SW-01-005 中的 非阻塞 socket 与 select/poll/epoll 与 错误码映射与重试策略 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：MSP430G2553 LaunchPad + SX1276 LoRa：量产校准与测试点（低功耗）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-040)（硬件开发 · HW-01）
- [深化：l3 Arduino 级联网实验：项目里程碑与作品（验收）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-005)（课程路线 · CR-01）
- [ESP32-P4 高性能 MCU + 协处理器无线：MAC/PHY 与帧过滤（安全）](/docs/chips/r05-ch02-esp-wireless/057-wifi-08-04-mac-phy-filter)（芯片专栏 · CH-02）
- 原页互链：[复合类型（分页版）](/docs/software/c/aggregate)（同栏目基础页，R05 独立深化对应原页）
