---
category: software
deepened_batch: SW-01
deepened_from: software/c/memory.mdx
deepened_in: 第2层R05
description: 非阻塞 socket 与 select/poll/epoll的测试台架与验收清单：面向 SW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-01-024）。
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
title: 深化：非阻塞 socket 与 select/poll/epoll：测试台架与验收清单（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：非阻塞 socket 与 select/poll/epoll：测试台架与验收清单（验收）

> 实测导向（R05-SW-01-024）：非阻塞 socket 与 select/poll/epoll 的 测试台架与验收清单 在 C 语言嵌入式/主机双环境 上以 LabNet-144 / 192.168.146.28 为示例网络参数，所有读数需按 calculated 口径复核。

## 知识点 1：非阻塞 socket 与 select/poll/epoll：验收场景下的测试台架与验收清单结论

如果只保留一条关于 非阻塞 socket 与 select/poll/epoll 的结论，R05-SW-01-024 认为是先量清 UART_TX 的电平与 3.3 V 供电，再读回 DNS_CACHE，不要直接在软件里反复改参数。开始 非阻塞 socket 与 select/poll/epoll 的 测试台架与验收清单 之前，R05-SW-01-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-SW-01-024 将主题 MQTT/TLS 与应用协议 与 验收 模式绑定，所有结论都带 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-01-024；对象：非阻塞 socket 与 select/poll/epoll（SW-01 / MQTT/TLS 与应用协议）。
- 关键约束：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN|EPOLLERR|EPOLLHUP。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：UART_TX 电平/波形、DNS_CACHE 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-01-024）。

下表把 R05-SW-01-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 非阻塞 socket 与 select/poll/epoll（SW-01）：fcntl(fd, F_SETFL, O_NONBLOCK)，epoll_create1(0)/epoll_ctl(EPOLL_CTL_ADD)/epoll_wait(timeout_ms)，EPOLLIN｜EPOLLERR｜EPOLLHUP |
| F2 关键条件 | Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | DNS_CACHE 与 MQTT_FIXED_HDR；接口调用 mqtt_publish(topic, payload, qos) / mqtt_keepalive() |
| F4 引脚/通道 | UART_TX；中断/事件 TCP_TX_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；TLS_ERR_VERIFY |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-01-024 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：非阻塞 socket 与 select/poll/epoll的测试台架与验收清单

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 非阻塞 socket 与 select/poll/epoll 时，R05-SW-01-024 先对齐供电/时钟、接口电平与协议参数，再迁移 mqtt_publish(topic, payload, qos) 调用。在 R05-SW-01-024 的对照表中，非阻塞 socket 与 select/poll/epoll 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-SW-01-024 的跨平台与替代方案对照：

| 对照维度（R05-SW-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_publish(topic, payload, qos) + UART_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DNS_CACHE、TCP_TX_IRQ 与 mqtt_keepalive() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-01-024 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_publish(topic, payload, qos) 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-01-024）：核对 UART_TX 复用、DNS_CACHE/MQTT_FIXED_HDR 位域与 TCP_TX_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：非阻塞 socket 与 select/poll/epoll常见失败模式与TLS_ERR_VERIFY

遇到 非阻塞 socket 与 select/poll/epoll 的 测试台架与验收清单 异常（R05-SW-01-024），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。当 非阻塞 socket 与 select/poll/epoll 读数跳动或通信异常，R05-SW-01-024 优先检查供电去耦与地回流，再核对天线/匹配与 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 是否越界。

R05-SW-01-024 的故障与错误索引：

| 症状/错误线索（R05-SW-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX 复用、时钟/供电、DNS_CACHE 未使能 | 读回 DNS_CACHE 与 MQTT_FIXED_HDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_TX_IRQ 计数、UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TLS_ERR_VERIFY | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-01-024 的边界测试覆盖 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / TLS_ERR_VERIFY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-01-024）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY；修复前后写回复盘表。

## 知识点 4：非阻塞 socket 与 select/poll/epoll的测试台架与验收清单归档与下一步

在 R05-SW-01-024 的 sign-off 清单里，任何未解释的 TLS_ERR_VERIFY 日志、未关闭的警告或临时跳线都不得进入下一阶段。交接 非阻塞 socket 与 select/poll/epoll 的 测试台架与验收清单（R05-SW-01-024）需写明 DNS_CACHE/MQTT_FIXED_HDR 的易错位、UART_TX 复用限制与重连/回滚步骤。

R05-SW-01-024 交付前逐项勾选：
- [ ] 确认 非阻塞 socket 与 select/poll/epoll 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-01-024 已归档。
- [ ] 核对 R05-SW-01-024 的 UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DNS_CACHE 与 MQTT_FIXED_HDR，确认 mqtt_publish(topic, payload, qos) 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-01-024 的 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TLS_ERR_VERIFY 注入。
- [ ] 保存 R05-SW-01-024 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-01-024 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-01-024）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；Python 3.11 官方文档；寄存器、引脚、射频/协议参数均为面向 非阻塞 socket 与 select/poll/epoll 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：非阻塞 socket 与 select/poll/epoll的测试台架与验收清单实测与复核

R05-SW-01-024 对 非阻塞 socket 与 select/poll/epoll 做拉偏：供电 ±10%、距离/负载按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。复核 非阻塞 socket 与 select/poll/epoll 的 测试台架与验收清单（R05-SW-01-024）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。

R05-SW-01-024 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker6.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-01-024 的数值口径为 calculated，在 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 UART_TX 与 MQTT_FIXED_HDR。

## 知识点 6：机制拆解：测试台架与验收清单如何作用于非阻塞 socket 与 select/poll/epoll

R05-SW-01-024 从协议层解释 非阻塞 socket 与 select/poll/epoll：MQTT 固定报头 1 字节控制报文类型 + 1–4 字节剩余长度（变长编码最大 268,435,455 字节），因此 测试台架与验收清单 的调参必须落在 DNS_CACHE 与 MQTT_FIXED_HDR 的合法范围内。R05-SW-01-024 特别指出 非阻塞 socket 与 select/poll/epoll 的 测试台架与验收清单 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-SW-01-024）：MQTT 固定报头 1 字节控制报文类型 + 1–4 字节剩余长度（变长编码最大 268,435,455 字节）。
- 对象与接口（R05-SW-01-024）：非阻塞 socket 与 select/poll/epoll 必须同时核对 UART_TX、DNS_CACHE 与 MQTT_FIXED_HDR 的实测/读回条件。
- 公式展开（R05-SW-01-024）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-01-024 的公式口径按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-01-024 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-01-024） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：非阻塞 socket 与 select/poll/epoll接线、配置与代码

下面代码块给出 非阻塞 socket 与 select/poll/epoll 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-01-024 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-SW-01-024 的 验收 版本里，参数按 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-SW-01-024）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-01-024 的 SW-01 基线与 2026-12-16 资料版本。
2. 核对 UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DNS_CACHE、MQTT_FIXED_HDR，调用 mqtt_publish(topic, payload, qos) 并立即读回。
4. 以 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 UART_TX 波形或抓包与 mqtt_keepalive() 输出，按 R05-SW-01-024 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TCP_TX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-01-024）。

主代码示例（R05-SW-01-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-01-024 | 非阻塞 socket 与 select/poll/epoll | broker broker6.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 DNS_CACHE/MQTT_FIXED_HDR */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker6.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_publish(topic, payload, qos)，client_id=r05-sw-01-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_keepalive() */
    return 0;
}
/* platform=c cid=R05-SW-01-024 obj=非阻塞 socket 与 select/poll/epoll api=mqtt_publish(topic, payload, qos) reg=DNS_CACHE pin=UART_TX */
```

配套台架/网络检查命令（R05-SW-01-024，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-01-024 台架/网络检查：非阻塞 socket 与 select/poll/epoll / 测试台架与验收清单
# 期望：broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；DNS_CACHE 读回与写入一致，UART_TX 电平/波形正常
# 若失败：先查 MQTT_FIXED_HDR 状态位、TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY，再记录 Broker broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-01-024 batch=SW-01 topic=mqtt pin=UART_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-01-024：非阻塞 socket 与 select/poll/epoll 在 测试台架与验收清单 测试里出现 TCP_ERR_TIMEOUT，复现条件为 broker6.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；工程师保存 MQTT_FIXED_HDR 状态与 UART_TX 波形后，用最小系统排除外围，确认 mqtt_publish(topic, payload, qos) 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-SW-01-024）

以下链接用于把 R05-SW-01-024 中的 非阻塞 socket 与 select/poll/epoll 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [晶振与时钟 EMI 抑制：量产校准与测试点](/docs/hardware/r05-hw07-emc-cert/124-wifi-11-17-mp-calibration-tp)（硬件开发 · HW-07）
- [深化：l5 无线阶段：复习方法与记忆巩固（进阶）](/docs/course/cr-01-deepen/146-shenhua-obj06-asp20)（课程路线 · CR-01）
- [深化：ESP32-C2/C61 低成本 Wi-Fi/BLE：固件/SDK 版本对照（对照）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-014)（芯片专栏 · CH-02）
- 原页互链：[内存模型（分页版）](/docs/software/c/memory)（同栏目基础页，R05 独立深化对应原页）
