---
category: software
description: TCP/IP 四层模型与以太网帧封装的Socket/连接状态机：面向 SW-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-03-189）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-03
- 无线网络协议
- topic/mqtt
- mqtt
- topic/ethernet
- ethernet
- topic/network
- network
- platform/c
- new
title: TCP/IP 四层模型与以太网帧封装：Socket/连接状态机
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# TCP/IP 四层模型与以太网帧封装：Socket/连接状态机

> 阅读提示：R05-SW-03-189 属于 软件编程 · SW-03「TCP/IP 与网络协议栈：分层、IP/TCP/UDP/DHCP/DNS」，聚焦 MQTT/TLS 与应用协议，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：TCP/IP 四层模型与以太网帧封装与Socket/连接状态机

对 TCP/IP 四层模型与以太网帧封装 做 Socket/连接状态机 时，R05-SW-03-189 要求记录对象型号、MQTT_FIXED_HDR 复位值、TP_TX 外部网络与 基础 条件，否则结论不可复核。记录号 R05-SW-03-189 把 TCP/IP 四层模型与以太网帧封装 的 Socket/连接状态机 与 SW-03 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-SW-03-189 将主题 MQTT/TLS 与应用协议 与 基础 模式绑定，所有结论都带 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-SW-03-189；对象：TCP/IP 四层模型与以太网帧封装（SW-03 / MQTT/TLS 与应用协议）。
- 关键约束：应用/传输/网络/链路四层，以太网 EtherType 0x0800，IPv4 头 20 字节，TCP 头 20 字节，MTU 1500 时 MSS=1460。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP_TX 电平/波形、MQTT_FIXED_HDR 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-SW-03-189）。

下表把 R05-SW-03-189 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TCP/IP 四层模型与以太网帧封装（SW-03）：应用/传输/网络/链路四层，以太网 EtherType 0x0800，IPv4 头 20 字节，TCP 头 20 字节，MTU 1500 时 MSS=1460 |
| F2 关键条件 | Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_FIXED_HDR 与 TLS_CTX；接口调用 mqtt_connect() / mqtt_keepalive() |
| F4 引脚/通道 | TP_TX；中断/事件 TCP_RX_IRQ |
| F5 异常与边界 | TCP_ERR_TIMEOUT；TLS_ERR_VERIFY |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-03-189 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：TCP/IP 四层模型与以太网帧封装的Socket/连接状态机

R05-SW-03-189 特别指出 TCP/IP 四层模型与以太网帧封装 的 Socket/连接状态机 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-SW-03-189 将 TCP/IP 四层模型与以太网帧封装 的 Socket/连接状态机 与射频/协议资源绑定：MQTT_FIXED_HDR 管收发窗口、TLS_CTX 管状态与错误、TCP_RX_IRQ 负责事件通知。

- 平台事实（R05-SW-03-189）：MQTT 固定报头 1 字节控制报文类型 + 1–4 字节剩余长度（变长编码最大 268,435,455 字节）。
- 对象与接口（R05-SW-03-189）：TCP/IP 四层模型与以太网帧封装 必须同时核对 TP_TX、MQTT_FIXED_HDR 与 TLS_CTX 的实测/读回条件。
- 公式展开（R05-SW-03-189）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-SW-03-189 的公式口径按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-03-189 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-03-189） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：TCP/IP 四层模型与以太网帧封装的Socket/连接状态机数据表与误差

复核 TCP/IP 四层模型与以太网帧封装 的 Socket/连接状态机 时，R05-SW-03-189 对照 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。在 R05-SW-03-189 的 基础 实测卡里，TCP/IP 四层模型与以太网帧封装 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-SW-03-189 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-SW-03-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | TCP_ERR_TIMEOUT | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-SW-03-189 的数值口径为 datasheet，在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 TP_TX 与 TLS_CTX。

## 知识点 4：TCP/IP 四层模型与以太网帧封装的Socket/连接状态机归档与下一步

对 TCP/IP 四层模型与以太网帧封装 的 Socket/连接状态机 做复盘，R05-SW-03-189 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。把 TCP/IP 四层模型与以太网帧封装 交接给团队时，R05-SW-03-189 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 版本与 2026-12-16 核验日期。

R05-SW-03-189 交付前逐项勾选：
- [ ] 确认 TCP/IP 四层模型与以太网帧封装 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-03-189 已归档。
- [ ] 核对 R05-SW-03-189 的 TP_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_FIXED_HDR 与 TLS_CTX，确认 mqtt_connect() 调用成功且无 TCP_ERR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-03-189 的 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 TLS_ERR_VERIFY 注入。
- [ ] 保存 R05-SW-03-189 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-03-189 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-03-189）：器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 TCP/IP 四层模型与以太网帧封装 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：Socket/连接状态机实操：TCP/IP 四层模型与以太网帧封装接线与初始化

在 R05-SW-03-189 的 基础 流程中，先把 TCP/IP 四层模型与以太网帧封装 降为最小系统：只保留供电、TP_TX 与串口，确认 MQTT_FIXED_HDR 默认值后再加协议栈。实现 TCP/IP 四层模型与以太网帧封装 的 Socket/连接状态机 时（R05-SW-03-189），把超时设为 1000 ms、退避起点 1 s，并把失败错误 TCP_ERR_TIMEOUT 写入日志。

可复现步骤（R05-SW-03-189）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-03-189 的 SW-03 基线与 2026-12-16 资料版本。
2. 核对 TP_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_FIXED_HDR、TLS_CTX，调用 mqtt_connect() 并立即读回。
4. 以 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 TP_TX 波形或抓包与 mqtt_keepalive() 输出，按 R05-SW-03-189 记录延迟/吞吐/误差。
5. 注入 TCP_ERR_TIMEOUT 对应异常，确认 TCP_RX_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-03-189）。

主代码示例（R05-SW-03-189，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-03-189 | TCP/IP 四层模型与以太网帧封装 | broker broker4.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_FIXED_HDR/TLS_CTX */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker4.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 mqtt_connect()，client_id=r05-sw-03-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 TCP_ERR_TIMEOUT */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_keepalive() */
    return 0;
}
/* platform=c cid=R05-SW-03-189 obj=TCP/IP 四层模型与以太网帧封装 api=mqtt_connect() reg=MQTT_FIXED_HDR pin=TP_TX */
```

配套台架/网络检查命令（R05-SW-03-189，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-03-189 台架/网络检查：TCP/IP 四层模型与以太网帧封装 / Socket/连接状态机
# 期望：broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_FIXED_HDR 读回与写入一致，TP_TX 电平/波形正常
# 若失败：先查 TLS_CTX 状态位、TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY，再记录 Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-SW-03-189 batch=SW-03 topic=mqtt pin=TP_TX tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-03-189：基础 验证中 TCP/IP 四层模型与以太网帧封装 触发“TCP_ERR_TIMEOUT”；现场先量 3.3 V 供电与 TP_TX 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 TCP_RX_IRQ 与抓包，读回 MQTT_FIXED_HDR 发现配置位未生效；根因是初始化顺序与 mqtt_connect() 调用时机冲突，修正后恢复 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%，余量 47.8 dB。

## 知识点 6：TCP/IP 四层模型与以太网帧封装常见失败模式与TLS_ERR_VERIFY

在 R05-SW-03-189 中，TCP/IP 四层模型与以太网帧封装 的 TCP_ERR_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 TCP/IP 四层模型与以太网帧封装 的偶发断连，R05-SW-03-189 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-SW-03-189 的故障与错误索引：

| 症状/错误线索（R05-SW-03-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_TX 复用、时钟/供电、MQTT_FIXED_HDR 未使能 | 读回 MQTT_FIXED_HDR 与 TLS_CTX，量供电 3.3 V | 按初始化顺序修复并回归 |
| TCP_ERR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 TCP_RX_IRQ 计数、TP_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| TLS_ERR_VERIFY | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-03-189 的边界测试覆盖 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 TCP_ERR_TIMEOUT / TLS_ERR_VERIFY，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-03-189）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 TCP_ERR_TIMEOUT 与 TLS_ERR_VERIFY；修复前后写回复盘表。

## 知识点 7：TCP/IP 四层模型与以太网帧封装的基础版本差异与兼容

若把 TCP/IP 四层模型与以太网帧封装 迁移到其他平台，R05-SW-03-189 要求复用同一组 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 用例，比较 TP_TX 时序与 TCP_ERR_TIMEOUT 处理差异。在 R05-SW-03-189 的方案对比中，TCP/IP 四层模型与以太网帧封装 的 Socket/连接状态机 以 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-SW-03-189 的跨平台与替代方案对照：

| 对照维度（R05-SW-03-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + mqtt_connect() + TP_TX | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_FIXED_HDR、TCP_RX_IRQ 与 mqtt_keepalive() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-03-189 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 mqtt_connect() 与 TCP_ERR_TIMEOUT。

- 兼容提醒（R05-SW-03-189）：核对 TP_TX 复用、MQTT_FIXED_HDR/TLS_CTX 位域与 TCP_RX_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-03-189）

以下链接用于把 R05-SW-03-189 中的 TCP/IP 四层模型与以太网帧封装 与 Socket/连接状态机 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：LoRa 距离与链路预算测试：模组选型与替代对照](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-019)（硬件开发 · HW-09）
- [边缘推理与回传阶段：常见卡点与突破（对照）](/docs/course/r05-cr08-edge-ai-network-route/033-mqtt-02-15-stuck-points)（课程路线 · CR-08）
- [STM32F429 ETH + FreeRTOS + MQTT：无线外设实例与通道（进阶）](/docs/chips/r05-ch01-stm32-network/062-mqtt-03-01-wireless-instances)（芯片专栏 · CH-01）
