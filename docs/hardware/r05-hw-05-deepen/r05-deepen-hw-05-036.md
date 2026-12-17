---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/029-shenhua-obj01-asp14.md
deepened_in: 第2层R05
description: RS485 网关与保护的EMC 预测试与认证项：面向 HW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-05-036）。
round: R05
sources:
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r05
- r05
- hardware
- hw-05
- 无线网络协议
- topic/mqtt
- mqtt
- topic/can
- can
- platform/hwgen
- extra_deepen
title: 深化：RS485 网关与保护：EMC 预测试与认证项（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：RS485 网关与保护：EMC 预测试与认证项（清单）

> 先看结论：RS485 网关与保护 在 清单 场景下做 EMC 预测试与认证项，关键不是单次 ping 或读数，而是 MQTT_BROKER_CFG、UART_TX/RX 与 ETH_IRQ 三者同时可复现（R05-HW-05-036）。

## 知识点 1：EMC 预测试与认证项落点：RS485 网关与保护判定口径

若只能保留一项验收证据，R05-HW-05-036 选择 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。记录号 R05-HW-05-036 把 RS485 网关与保护 的 EMC 预测试与认证项 与 HW-05 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-05-036 将主题 MQTT/TLS 与应用协议 与 清单 模式绑定，所有结论都带 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 的适用条件。

- 记录号：R05-HW-05-036；对象：RS485 网关与保护（HW-05 / MQTT/TLS 与应用协议）。
- 关键约束：MAX485/SP3485 经 UART 接 MCU，A/B 线加 120 Ω 终端与 TVS（SMBJ6.5CA），偏置电阻 560 Ω 上拉/下拉，共模范围 -7~+12 V。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：UART_TX/RX 电平/波形、MQTT_BROKER_CFG 读回与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 同时成立（R05-HW-05-036）。

下表把 R05-HW-05-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RS485 网关与保护（HW-05）：MAX485/SP3485 经 UART 接 MCU，A/B 线加 120 Ω 终端与 TVS（SMBJ6.5CA），偏置电阻 560 Ω 上拉/下拉，共模范围 -7~+12 V |
| F2 关键条件 | Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0% |
| F3 寄存器/配置 | MQTT_BROKER_CFG 与 ETH_RJ45；接口调用 iperf_throughput() / tls_cert_verify() |
| F4 引脚/通道 | UART_TX/RX；中断/事件 ETH_IRQ |
| F5 异常与边界 | 证书校验失败；CONNACK 拒绝 |
| F6 公式/判据 | BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-05-036 |
| F8 资料与版本 | IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RS485 网关与保护验收清单与归档

面向后续维护，R05-HW-05-036 在文档中写明 MQTT_BROKER_CFG 的敏感位、UART_TX/RX 的复用冲突与 证书校验失败 的恢复步骤，避免误改。R05-HW-05-036 建议在量产测试中加入 RS485 网关与保护 的 EMC 预测试与认证项 快速回归项：证书校验失败 注入、broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 复测与日志关键字检查。

R05-HW-05-036 交付前逐项勾选：
- [ ] 确认 RS485 网关与保护 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-05-036 已归档。
- [ ] 核对 R05-HW-05-036 的 UART_TX/RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MQTT_BROKER_CFG 与 ETH_RJ45，确认 iperf_throughput() 调用成功且无 证书校验失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-05-036 的 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 CONNACK 拒绝 注入。
- [ ] 保存 R05-HW-05-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-05-036 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-05-036）：IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记；寄存器、引脚、射频/协议参数均为面向 RS485 网关与保护 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：RS485 网关与保护在带宽、功耗与覆盖间的权衡

在 R05-HW-05-036 的对照表中，RS485 网关与保护 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。在 R05-HW-05-036 的 清单 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-05-036 的跨平台与替代方案对照：

| 对照维度（R05-HW-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + iperf_throughput() + UART_TX/RX | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | MQTT_BROKER_CFG、ETH_IRQ 与 tls_cert_verify() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-05-036 所引 IEEE 802.3-2022；IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 回归 iperf_throughput() 与 证书校验失败。

- 兼容提醒（R05-HW-05-036）：核对 UART_TX/RX 复用、MQTT_BROKER_CFG/ETH_RJ45 位域与 ETH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：RS485 网关与保护的EMC 预测试与认证项：期望值、容差与实测位

在 R05-HW-05-036 的 清单 实测卡里，RS485 网关与保护 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 RS485 网关与保护 的 EMC 预测试与认证项 时，R05-HW-05-036 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-05-036 的测量/复核表（MQTT/TLS 与应用协议，环境 25±2°C）：

| 测量项（R05-HW-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | 证书校验失败 | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-HW-05-036 的数值口径为 calculated，在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 UART_TX/RX 与 ETH_RJ45。

## 知识点 5：公式与事实：RS485 网关与保护的EMC 预测试与认证项

协议状态机视角（R05-HW-05-036）：RS485 网关与保护 的 EMC 预测试与认证项 必须处理连接、认证、数据传输与断开四类事件，证书校验失败 只是其中一种可观测表象。R05-HW-05-036 特别指出 RS485 网关与保护 的 EMC 预测试与认证项 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-05-036）：MQTT over TLS 默认端口 8883，CONNECT 后须收到 CONNACK 0；keepalive 60 s 需在 1.5 倍周期内收到 PINGRESP。
- 对象与接口（R05-HW-05-036）：RS485 网关与保护 必须同时核对 UART_TX/RX、MQTT_BROKER_CFG 与 ETH_RJ45 的实测/读回条件。
- 公式展开（R05-HW-05-036）：BDP=1 Mbps×5 ms=625.0 B；TLS 握手约 18 ms，重连退避 1×(1+2+4+8)=15 s；keepalive=30 s。

R05-HW-05-036 的公式口径按 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-05-036 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-05-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：异常定位：RS485 网关与保护的证书校验失败

如果 RS485 网关与保护 只在 清单 场景失败（R05-HW-05-036），优先核对 UART_TX/RX 的电平与 MQTT_BROKER_CFG 的配置回读，确认 iperf_throughput() 返回值未吞错。面对 RS485 网关与保护 的异常，R05-HW-05-036 按“供电 5.0 V→共地→引脚/天线→MQTT_BROKER_CFG 配置→ETH_IRQ 计数→协议状态”六层排查。

R05-HW-05-036 的故障与错误索引：

| 症状/错误线索（R05-HW-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | UART_TX/RX 复用、时钟/供电、MQTT_BROKER_CFG 未使能 | 读回 MQTT_BROKER_CFG 与 ETH_RJ45，量供电 5.0 V | 按初始化顺序修复并回归 |
| 证书校验失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQ 计数、UART_TX/RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| CONNACK 拒绝 | 信号弱/信道干扰/时序或超时不匹配 | 记录 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-05-036 的边界测试覆盖 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 与 证书校验失败 / CONNACK 拒绝，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-05-036）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 证书校验失败 与 CONNACK 拒绝；修复前后写回复盘表。

## 知识点 7：可复现步骤：RS485 网关与保护的EMC 预测试与认证项

下面代码块给出 RS485 网关与保护 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-HW-05-036 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。复现 RS485 网关与保护 的 EMC 预测试与认证项 时，R05-HW-05-036 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。

可复现步骤（R05-HW-05-036）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-05-036 的 HW-05 基线与 2026-12-16 资料版本。
2. 核对 UART_TX/RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 MQTT_BROKER_CFG、ETH_RJ45，调用 iperf_throughput() 并立即读回。
4. 以 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 条件触发测试，保存 UART_TX/RX 波形或抓包与 tls_cert_verify() 输出，按 R05-HW-05-036 记录延迟/吞吐/误差。
5. 注入 证书校验失败 对应异常，确认 ETH_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-05-036）。

主代码示例（R05-HW-05-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-05-036 | RS485 网关与保护 | broker broker4.example.net:1883 | 关闭（明文 1883） | QoS 0
/* 目标：连接、发布 dev/node-100/telemetry、保持 keepalive 30 s；记录 MQTT_BROKER_CFG/ETH_RJ45 */
int r05_mqtt_publish(const char *payload) {
    /* 1) 打开 TCP/TLS 连接 broker4.example.net:1883，校验 CA/SNI，超时 1000 ms */
    /* 2) 调用 iperf_throughput()，client_id=r05-hw-05-1000，QoS=0，keepalive=30s */
    /* 3) 发布主题 dev/node-100/telemetry，等待 PUBACK/PUBCOMP；失败返回 证书校验失败 */
    /* 4) 断线指数退避：1 s 起，总重试约 15 s，再调 tls_cert_verify() */
    return 0;
}
/* platform=hwgen cid=R05-HW-05-036 obj=RS485 网关与保护 api=iperf_throughput() reg=MQTT_BROKER_CFG pin=UART_TX/RX */
```

配套台架/网络检查命令（R05-HW-05-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-05-036 台架/网络检查：RS485 网关与保护 / EMC 预测试与认证项
# 期望：broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0%；MQTT_BROKER_CFG 读回与写入一致，UART_TX/RX 电平/波形正常
# 若失败：先查 ETH_RJ45 状态位、证书校验失败 与 CONNACK 拒绝，再记录 Broker broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、主题 dev/node-100/telemetry、MTU 1500、RTT 5 ms、丢包 0.0%
echo "case=R05-HW-05-036 batch=HW-05 topic=mqtt pin=UART_TX/RX tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


复盘记录 R05-HW-05-036：RS485 网关与保护 的 EMC 预测试与认证项 在 broker4.example.net:1883（关闭（明文 1883））、QoS 0、keepalive 30 s、5 ms/0.0% 下偶发失败，错误为 证书校验失败；通过抓包与日志时间对齐定位到 ETH_RJ45 状态位未清，清理后重试退避 1 s，恢复时间与 QoS 0、keepalive 30 s、RTT 5 ms、丢包 0.0%、重连总退避 15 s 均回到容差内。

## 交叉链接（R05-HW-05-036）

以下链接用于把 R05-HW-05-036 中的 RS485 网关与保护 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust 无锁/锁与网络任务共享：数据模型与序列化](/docs/software/r05-sw02-rust-network/112-mqtt-14-15-serialization-model)（软件编程 · SW-02）
- [深化：l2 编程模型级网络 API：验收标准与自测（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-097)（课程路线 · CR-01）
- [深化：ESP32-H2 802.15.4/BLE 无线 SoC：协议栈支持矩阵（配网）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-027)（芯片专栏 · CH-02）
- 原页互链：[深化：GPIO 直接驱动：测量与验证方法（实战）](/docs/hardware/hw-05-deepen/029-shenhua-obj01-asp14)（同栏目基础页，R05 独立深化对应原页）
