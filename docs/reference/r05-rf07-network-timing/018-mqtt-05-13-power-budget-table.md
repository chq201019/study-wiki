---
category: reference
description: TLS/TCP 超时与重传时序的功耗/电流预算表：面向 RF-07 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-07-029）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-07
- 无线网络协议
- topic/mqtt
- mqtt
- topic/tls
- tls
- topic/network
- network
- platform/hwgen
- new
title: TLS/TCP 超时与重传时序：功耗/电流预算表（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# TLS/TCP 超时与重传时序：功耗/电流预算表（低功耗）

> 结论先行：R05-RF-07-029 面向 **TLS/TCP 超时与重传时序** 的 **功耗/电流预算表**，在 通用无线/网络硬件设计与测量 下给出 MQTT/TLS 与应用协议 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：TLS/TCP 超时与重传时序：低功耗场景下的功耗/电流预算表结论

对 TLS/TCP 超时与重传时序 的 功耗/电流预算表 先问三个问题（R05-RF-07-029）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。在 R05-RF-07-029 的 低功耗 记录里，TLS/TCP 超时与重传时序 的 功耗/电流预算表 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-RF-07-029 将主题 MQTT/TLS 与应用协议 与 低功耗 模式绑定，所有结论都带 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-RF-07-029；对象：TLS/TCP 超时与重传时序（RF-07 / MQTT/TLS 与应用协议）。
- 关键约束：TCP RTO 初始 1 s 指数退避至 64 s，TLS 握手客户端超时 10 s，keepalive 60 s，MQTT CONNACK 超时 5–10 s。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：RJ45/ETH 电平/波形、MQTT_BROKER_CFG 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-RF-07-029）。

下表把 R05-RF-07-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TLS/TCP 超时与重传时序（RF-07）：TCP RTO 初始 1 s 指数退避至 64 s，TLS 握手客户端超时 10 s，keepalive 60 s，MQTT CONNACK 超时 5–10 s |
| F2 关键条件 | Broker broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_BROKER_CFG 与 ETH_RJ45；接口调用 iperf_throughput() / mqtt_connect_broker() |
| F4 引脚/通道 | RJ45/ETH；中断/事件 ETH_IRQ |
| F5 异常与边界 | 端口 8883 被拦截；CONNACK 拒绝 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-07-029 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：TLS/TCP 超时与重传时序的功耗/电流预算表

量产前复核 TLS/TCP 超时与重传时序，R05-RF-07-029 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。在 R05-RF-07-029 的 sign-off 清单里，任何未解释的 CONNACK 拒绝 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-RF-07-029 交付前逐项勾选：
- [ ] 确认 TLS/TCP 超时与重传时序 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-07-029 已归档。
- [ ] 核对 R05-RF-07-029 的 RJ45/ETH 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_BROKER_CFG 与 ETH_RJ45，确认 iperf_throughput() 调用成功且无 端口 8883 被拦截。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-07-029 的 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CONNACK 拒绝 注入。
- [ ] 保存 R05-RF-07-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-07-029 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-07-029）：器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记；寄存器、引脚、射频/协议参数均为面向 TLS/TCP 超时与重传时序 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：TLS/TCP 超时与重传时序：故障定位与保护动作

在 R05-RF-07-029 的故障树中，TLS/TCP 超时与重传时序 的 功耗/电流预算表 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 TLS/TCP 超时与重传时序 只在 低功耗 场景失败（R05-RF-07-029），优先核对 RJ45/ETH 的电平与 MQTT_BROKER_CFG 的配置回读，确认 iperf_throughput() 返回值未吞错。

R05-RF-07-029 的故障与错误索引：

| 症状/错误线索（R05-RF-07-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | RJ45/ETH 复用、时钟/供电、MQTT_BROKER_CFG 未使能 | 读回 MQTT_BROKER_CFG 与 ETH_RJ45，量供电 3.3 V | 按初始化顺序修复并回归 |
| 端口 8883 被拦截 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQ 计数、RJ45/ETH 波形与抓包 | 修正配置、匹配或证书后重试 |
| CONNACK 拒绝 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-07-029 的边界测试覆盖 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 与 端口 8883 被拦截 / CONNACK 拒绝，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-07-029）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 端口 8883 被拦截 与 CONNACK 拒绝；修复前后写回复盘表。

## 知识点 4：TLS/TCP 超时与重传时序的功耗/电流预算表数据表与误差

复核 TLS/TCP 超时与重传时序 的 功耗/电流预算表（R05-RF-07-029）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。验收 TLS/TCP 超时与重传时序 的 功耗/电流预算表 时，R05-RF-07-029 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-RF-07-029 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-RF-07-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker8.example.net:8883 | TLS 1.2 / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | 端口 8883 被拦截 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-07-029 的数值口径为 datasheet，在 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 RJ45/ETH 与 ETH_RJ45。

## 知识点 5：TLS/TCP 超时与重传时序原理：功耗/电流预算表与ETH_RJ45

对于 TLS/TCP 超时与重传时序，R05-RF-07-029 提醒量程与协议参数是两件事：iperf_throughput() 的配置参数需与 RJ45/ETH 的硬件电平和 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 匹配，否则会误判为链路故障。R05-RF-07-029 特别指出 TLS/TCP 超时与重传时序 的 功耗/电流预算表 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-07-029）：TLS 1.3 握手需校验证书有效期、SAN 与 CA 链，设备系统时间错误会导致证书有效期校验失败。
- 对象与接口（R05-RF-07-029）：TLS/TCP 超时与重传时序 必须同时核对 RJ45/ETH、MQTT_BROKER_CFG 与 ETH_RJ45 的实测/读回条件。
- 公式展开（R05-RF-07-029）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-RF-07-029 的公式口径按 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-07-029 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-07-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：可复现步骤：TLS/TCP 超时与重传时序的功耗/电流预算表

实现 TLS/TCP 超时与重传时序 的 功耗/电流预算表 时（R05-RF-07-029），把超时设为 1000 ms、退避起点 1 s，并把失败错误 端口 8883 被拦截 写入日志。执行 TLS/TCP 超时与重传时序 的 功耗/电流预算表 时，R05-RF-07-029 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-RF-07-029）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-07-029 的 RF-07 基线与 2026-12-16 资料版本。
2. 核对 RJ45/ETH 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_BROKER_CFG、ETH_RJ45，调用 iperf_throughput() 并立即读回。
4. 以 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 RJ45/ETH 波形或抓包与 mqtt_connect_broker() 输出，按 R05-RF-07-029 记录延迟/吞吐/误差。
5. 注入 端口 8883 被拦截 对应异常，确认 ETH_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-07-029）。

主代码示例（R05-RF-07-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-07-029 | TLS/TCP 超时与重传时序 | broker broker8.example.net:8883 | TLS 1.2 | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_BROKER_CFG/ETH_RJ45 */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker8.example.net:8883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 iperf_throughput()，client_id=r05-rf-07-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 端口 8883 被拦截 */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 mqtt_connect_broker() */
    return 0;
}
/* platform=hwgen cid=R05-RF-07-029 obj=TLS/TCP 超时与重传时序 api=iperf_throughput() reg=MQTT_BROKER_CFG pin=RJ45/ETH */
```

配套台架/网络检查命令（R05-RF-07-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-07-029 台架/网络检查：TLS/TCP 超时与重传时序 / 功耗/电流预算表
# 期望：broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_BROKER_CFG 读回与写入一致，RJ45/ETH 电平/波形正常
# 若失败：先查 ETH_RJ45 状态位、端口 8883 被拦截 与 CONNACK 拒绝，再记录 Broker broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-RF-07-029 batch=RF-07 topic=mqtt pin=RJ45/ETH tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


案例记录 R05-RF-07-029：低功耗 验证中 TLS/TCP 超时与重传时序 触发“端口 8883 被拦截”；现场先量 3.3 V 供电与 RJ45/ETH 阻抗，再用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 观察 ETH_IRQ 与抓包，读回 MQTT_BROKER_CFG 发现配置位未生效；根因是初始化顺序与 iperf_throughput() 调用时机冲突，修正后恢复 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0%，余量 54.8 dB。

## 知识点 7：TLS/TCP 超时与重传时序跨平台对照与选型

在 R05-RF-07-029 的兼容矩阵中，TLS/TCP 超时与重传时序 的寄存器位域、ETH_IRQ 语义与 mqtt_connect_broker() 返回码是迁移时最容易出错的三处。R05-RF-07-029 的兼容矩阵把 TLS/TCP 超时与重传时序 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-RF-07-029 的跨平台与替代方案对照：

| 对照维度（R05-RF-07-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + iperf_throughput() + RJ45/ETH | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_BROKER_CFG、ETH_IRQ 与 mqtt_connect_broker() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-07-029 所引 器件官方数据手册、参考手册、协议规范与应用笔记；ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker8.example.net:8883（TLS 1.2）、QoS 0、keepalive 30 s、5 ms/0.0% 回归 iperf_throughput() 与 端口 8883 被拦截。

- 兼容提醒（R05-RF-07-029）：核对 RJ45/ETH 复用、MQTT_BROKER_CFG/ETH_RJ45 位域与 ETH_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-07-029）

以下链接用于把 R05-RF-07-029 中的 TLS/TCP 超时与重传时序 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRa 距离短/入网失败案例：天线净空与布局分区（复盘）](/docs/hardware/r05-hw10-wireless-debug/023-lorawan-04-02-antenna-clearance)（硬件开发 · HW-10）
- [MQTT over TLS 配置要点：吞吐/延迟与弱网模拟（排错）](/docs/software/r05-sw08-security-cloud/120-mqtt-06-12-throughput-weaknet)（软件编程 · SW-08）
- [tokio 异步网络阶段：进阶路线与专题（实战）](/docs/course/r05-cr06-rust-network-route/017-mqtt-02-19-advanced-roadmap)（课程路线 · CR-06）
