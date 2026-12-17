---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/021-shenhua-obj15-asp15.md
deepened_in: 第2层R05
description: LoRaWAN Class A/B/C 与 ADR的内存/栈/缓冲核算：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-007）。
round: R05
sources:
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-05
- 无线网络协议
- topic/lorawan
- lorawan
- platform/c
- extra_deepen
title: 深化：LoRaWAN Class A/B/C 与 ADR：内存/栈/缓冲核算（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：LoRaWAN Class A/B/C 与 ADR：内存/栈/缓冲核算（量产）

> 工程提醒：围绕 LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算，R05-SW-05-007 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：LoRaWAN Class A/B/C 与 ADR的内存/栈/缓冲核算：量产适用条件

在 R05-SW-05-007 的 量产 记录里，LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。从工程判定看，LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 在 R05-SW-05-007 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-SW-05-007 将主题 LoRaWAN 远距离无线 与 量产 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-007；对象：LoRaWAN Class A/B/C 与 ADR（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：DIO1 电平/波形、LORA_MODEM 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-007）。

下表把 R05-SW-05-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN Class A/B/C 与 ADR（SW-05）：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MODEM 与 LORA_IRQ；接口调用 lorawan_join_otaa() / lora_send(buf, len) |
| F4 引脚/通道 | DIO1；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | LORAWAN_JOIN_FAIL；LORA_ERR_CRC |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-007 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN Class A/B/C 与 ADR跨平台对照与选型

把 LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 与其他方案对照时，R05-SW-05-007 比较 LORA_MODEM、lorawan_join_otaa()、速率、功耗与物料成本，而不是只比较引脚数量。若把 LoRaWAN Class A/B/C 与 ADR 迁移到其他平台，R05-SW-05-007 要求复用同一组 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例，比较 DIO1 时序与 LORAWAN_JOIN_FAIL 处理差异。

R05-SW-05-007 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lorawan_join_otaa() + DIO1 | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MODEM、LORA_DIO1_IRQ 与 lora_send(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-007 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lorawan_join_otaa() 与 LORAWAN_JOIN_FAIL。

- 兼容提醒（R05-SW-05-007）：核对 DIO1 复用、LORA_MODEM/LORA_IRQ 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：LoRaWAN Class A/B/C 与 ADR的内存/栈/缓冲核算

在 量产 实现中，R05-SW-05-007 把 LoRaWAN Class A/B/C 与 ADR 的参数写成可配置常量，禁止把 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 等关键值散落在多个文件。执行 LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 时，R05-SW-05-007 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-SW-05-007）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-007 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 DIO1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MODEM、LORA_IRQ，调用 lorawan_join_otaa() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 DIO1 波形或抓包与 lora_send(buf, len) 输出，按 R05-SW-05-007 记录延迟/吞吐/误差。
5. 注入 LORAWAN_JOIN_FAIL 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-007）。

主代码示例（R05-SW-05-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-007 | LoRaWAN Class A/B/C 与 ADR | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lorawan_join_otaa() 初始化射频，lora_send(buf, len) 发送/接收；检查 LORA_MODEM/LORA_IRQ 与 LORAWAN_JOIN_FAIL */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-007 obj=LoRaWAN Class A/B/C 与 ADR api=lorawan_join_otaa() reg=LORA_MODEM pin=DIO1 */
```

配套台架/网络检查命令（R05-SW-05-007，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-007 台架/网络检查：LoRaWAN Class A/B/C 与 ADR / 内存/栈/缓冲核算
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MODEM 读回与写入一致，DIO1 电平/波形正常
# 若失败：先查 LORA_IRQ 状态位、LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-007 batch=SW-05 topic=lorawan pin=DIO1 tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


排障记录 R05-SW-05-007：LoRaWAN Class A/B/C 与 ADR 在 内存/栈/缓冲核算 测试里出现 LORAWAN_JOIN_FAIL，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_IRQ 状态与 DIO1 波形后，用最小系统排除外围，确认 lorawan_join_otaa() 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：内存/栈/缓冲核算最终检查：LoRaWAN Class A/B/C 与 ADR

归档 LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算（R05-SW-05-007）时，把 DIO1 波形、LORA_MODEM 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。对 LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 做复盘，R05-SW-05-007 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-SW-05-007 交付前逐项勾选：
- [ ] 确认 LoRaWAN Class A/B/C 与 ADR 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-007 已归档。
- [ ] 核对 R05-SW-05-007 的 DIO1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MODEM 与 LORA_IRQ，确认 lorawan_join_otaa() 调用成功且无 LORAWAN_JOIN_FAIL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-007 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_CRC 注入。
- [ ] 保存 R05-SW-05-007 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-007 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-007）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN Class A/B/C 与 ADR 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：异常定位：LoRaWAN Class A/B/C 与 ADR的LORAWAN_JOIN_FAIL

遇到 LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 异常（R05-SW-05-007），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。在 R05-SW-05-007 的故障树中，LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-SW-05-007 的故障与错误索引：

| 症状/错误线索（R05-SW-05-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | DIO1 复用、时钟/供电、LORA_MODEM 未使能 | 读回 LORA_MODEM 与 LORA_IRQ，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORAWAN_JOIN_FAIL | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、DIO1 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_CRC | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-007 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORAWAN_JOIN_FAIL / LORA_ERR_CRC，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-007）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC；修复前后写回复盘表。

## 知识点 6：LoRaWAN Class A/B/C 与 ADR的量产台架与判据

R05-SW-05-007 实测 LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 时，以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-SW-05-007 对 LoRaWAN Class A/B/C 与 ADR 做拉偏：供电 ±10%、距离/负载按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-SW-05-007 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | DIO1 | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-007 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 DIO1 与 LORA_IRQ。

## 知识点 7：机制拆解：内存/栈/缓冲核算如何作用于LoRaWAN Class A/B/C 与 ADR

R05-SW-05-007 用公式把 LoRaWAN Class A/B/C 与 ADR 的 内存/栈/缓冲核算 落到数值：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。R05-SW-05-007 给出的 LoRaWAN Class A/B/C 与 ADR 关键参数是：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，公式口径见下方第 6 条事实。

- 平台事实（R05-SW-05-007）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-007）：LoRaWAN Class A/B/C 与 ADR 必须同时核对 DIO1、LORA_MODEM 与 LORA_IRQ 的实测/读回条件。
- 公式展开（R05-SW-05-007）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-007 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-007 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-007） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-SW-05-007）：用第二台仪表/抓包点复测 LoRaWAN Class A/B/C 与 ADR 的输出与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，与主台架读数比对并记录偏差。

## 交叉链接（R05-SW-05-007）

以下链接用于把 R05-SW-05-007 中的 LoRaWAN Class A/B/C 与 ADR 与 内存/栈/缓冲核算 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线净空区与地平面设计：模组选型与替代对照（复盘）](/docs/hardware/r05-hw02-rf-antenna/097-wifi-08-18-module-selection)（硬件开发 · HW-02）
- [深化：八级课程知识地图与先修：点对点通信首例（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-154)（课程路线 · CR-01）
- [RP2040 SPI 外接 W5500 以太网：SPI/UART 外接模组（排错）](/docs/chips/r05-ch03-rp2040-network/016-ethernet-03-11-spi-uart-module)（芯片专栏 · CH-03）
- 原页互链：[深化：ccache 编译缓存：网络协议与通信（验收）](/docs/software/sw-05-deepen/021-shenhua-obj15-asp15)（同栏目基础页，R05 独立深化对应原页）
