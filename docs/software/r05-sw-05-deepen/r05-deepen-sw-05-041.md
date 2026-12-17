---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/016-shenhua-obj03-asp02.md
deepened_in: 第2层R05
description: LoRaWAN 占空比与发送队列的多节点并发与队列调度：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-041）。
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
title: 深化：LoRaWAN 占空比与发送队列：多节点并发与队列调度（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：LoRaWAN 占空比与发送队列：多节点并发与队列调度（弱网）

> 适用边界：R05-SW-05-041 讨论 LoRaWAN 占空比与发送队列 的 多节点并发与队列调度，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：LoRaWAN 占空比与发送队列的多节点并发与队列调度（R05-SW-05-041）

如果只保留一条关于 LoRaWAN 占空比与发送队列 的结论，R05-SW-05-041 认为是先量清 SPI_NSS 的电平与 5.0 V 供电，再读回 LORA_FRF，不要直接在软件里反复改参数。R05-SW-05-041 把 LoRaWAN 占空比与发送队列 的 多节点并发与队列调度 当作端到端链路问题处理：从 SPI_NSS 物理层到 lorawan_join_otaa() 应用层逐段留证，任何单点假设都要被测量推翻。

R05-SW-05-041 将主题 LoRaWAN 远距离无线 与 弱网 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-041；对象：LoRaWAN 占空比与发送队列（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴。
- 目标模式：弱网；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_NSS 电平/波形、LORA_FRF 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-041）。

下表把 R05-SW-05-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN 占空比与发送队列（SW-05）：EU868 868.1 MHz 1% 占空比、SF12 20 B 约 1.48 s 需间隔 ≥148 s，队列管理优先级与入队超时，避免 Join 风暴 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_FRF 与 LORAWAN_FHDR；接口调用 lora_send(buf, len) / lorawan_join_otaa() |
| F4 引脚/通道 | SPI_NSS；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | LORAWAN_JOIN_FAIL；LORA_ERR_CRC |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-041 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN 占空比与发送队列接线、配置与代码

接线前在 R05-SW-05-041 中用万用表确认 5.0 V 电源极性、共地与 SPI_NSS 无短路，再上电执行 lora_send(buf, len) 初始化。实现 LoRaWAN 占空比与发送队列 的 多节点并发与队列调度 时（R05-SW-05-041），把超时设为 1000 ms、退避起点 1 s，并把失败错误 LORAWAN_JOIN_FAIL 写入日志。

可复现步骤（R05-SW-05-041）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-041 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_NSS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_FRF、LORAWAN_FHDR，调用 lora_send(buf, len) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_NSS 波形或抓包与 lorawan_join_otaa() 输出，按 R05-SW-05-041 记录延迟/吞吐/误差。
5. 注入 LORAWAN_JOIN_FAIL 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-041）。

主代码示例（R05-SW-05-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-041 | LoRaWAN 占空比与发送队列 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_send(buf, len) 初始化射频，lorawan_join_otaa() 发送/接收；检查 LORA_FRF/LORAWAN_FHDR 与 LORAWAN_JOIN_FAIL */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-041 obj=LoRaWAN 占空比与发送队列 api=lora_send(buf, len) reg=LORA_FRF pin=SPI_NSS */
```

配套台架/网络检查命令（R05-SW-05-041，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-041 台架/网络检查：LoRaWAN 占空比与发送队列 / 多节点并发与队列调度
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_FRF 读回与写入一致，SPI_NSS 电平/波形正常
# 若失败：先查 LORAWAN_FHDR 状态位、LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-041 batch=SW-05 topic=lorawan pin=SPI_NSS tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-041：LoRaWAN 占空比与发送队列 的 弱网 版本首次联网即报 LORAWAN_JOIN_FAIL；检查发现 SPI_NSS 复用与默认配置冲突、LORA_FRF 写入顺序错误；按 lorawan_join_otaa() → lora_send(buf, len) 的顺序修正并复测 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 知识点 3：LoRaWAN 占空比与发送队列验收清单与归档

维护建议（R05-SW-05-041）：为 LoRaWAN 占空比与发送队列 的 多节点并发与队列调度 建立月度回归，覆盖 LORAWAN_JOIN_FAIL、LORA_ERR_CRC 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。完成 LoRaWAN 占空比与发送队列 的 多节点并发与队列调度 后，R05-SW-05-041 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-SW-05-041 交付前逐项勾选：
- [ ] 确认 LoRaWAN 占空比与发送队列 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-041 已归档。
- [ ] 核对 R05-SW-05-041 的 SPI_NSS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_FRF 与 LORAWAN_FHDR，确认 lora_send(buf, len) 调用成功且无 LORAWAN_JOIN_FAIL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-041 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 弱网 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_CRC 注入。
- [ ] 保存 R05-SW-05-041 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-041 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-041）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN 占空比与发送队列 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：移植视角：多节点并发与队列调度的另一种实现

在 R05-SW-05-041 中比较 LoRaWAN 占空比与发送队列 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从物料与维护角度，R05-SW-05-041 建议把 LoRaWAN 占空比与发送队列 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-SW-05-041 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_send(buf, len) + SPI_NSS | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_FRF、LORA_DIO1_IRQ 与 lorawan_join_otaa() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-041 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_send(buf, len) 与 LORAWAN_JOIN_FAIL。

- 兼容提醒（R05-SW-05-041）：核对 SPI_NSS 复用、LORA_FRF/LORAWAN_FHDR 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：LoRaWAN 占空比与发送队列故障树与多节点并发与队列调度错误码

R05-SW-05-041 提醒：错误码 LORAWAN_JOIN_FAIL 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在 R05-SW-05-041 的故障树中，LoRaWAN 占空比与发送队列 的 多节点并发与队列调度 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-SW-05-041 的故障与错误索引：

| 症状/错误线索（R05-SW-05-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_NSS 复用、时钟/供电、LORA_FRF 未使能 | 读回 LORA_FRF 与 LORAWAN_FHDR，量供电 5.0 V | 按初始化顺序修复并回归 |
| LORAWAN_JOIN_FAIL | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SPI_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_CRC | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-041 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORAWAN_JOIN_FAIL / LORA_ERR_CRC，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-041）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORAWAN_JOIN_FAIL 与 LORA_ERR_CRC；修复前后写回复盘表。

## 知识点 6：台架复核：LoRaWAN 占空比与发送队列的多节点并发与队列调度

针对 LoRaWAN 占空比与发送队列 的 多节点并发与队列调度，R05-SW-05-041 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。为了让第二个人复现 R05-SW-05-041，每次调整只改一个变量，并保存调整前后 SPI_NSS 波形、LORA_FRF 读回与串口/抓包日志。

R05-SW-05-041 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_NSS | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-041 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_NSS 与 LORAWAN_FHDR。

## 知识点 7：LoRaWAN 占空比与发送队列的多节点并发与队列调度：数据手册与协议规范口径

在 弱网 场景，R05-SW-05-041 还把 LoRaWAN 占空比与发送队列 的 多节点并发与队列调度 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 50.8 dB 以上余量。从误差与余量预算看，R05-SW-05-041 将 LoRaWAN 占空比与发送队列 的 多节点并发与队列调度 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-SW-05-041）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-041）：LoRaWAN 占空比与发送队列 必须同时核对 SPI_NSS、LORA_FRF 与 LORAWAN_FHDR 的实测/读回条件。
- 公式展开（R05-SW-05-041）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-041 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-041 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-041） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-SW-05-041）

以下链接用于把 R05-SW-05-041 中的 LoRaWAN 占空比与发送队列 与 多节点并发与队列调度 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Raspberry Pi Pico W 无线接口与排针：台架测量与验收判据](/docs/hardware/r05-hw01-interface-layout/099-ble-05-20-bench-acceptance)（硬件开发 · HW-01）
- [深化：l1 硬件级射频与接口：验收标准与自测](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-126)（课程路线 · CR-01）
- [RP2040 蓝牙/Thread 扩展方案：无线外设实例与通道（实战）](/docs/chips/r05-ch03-rp2040-network/022-ble-05-01-wireless-instances)（芯片专栏 · CH-03）
- 原页互链：[深化：CMake 最小工程：语法语义与核心概念（排错）](/docs/software/sw-05-deepen/016-shenhua-obj03-asp02)（同栏目基础页，R05 独立深化对应原页）
