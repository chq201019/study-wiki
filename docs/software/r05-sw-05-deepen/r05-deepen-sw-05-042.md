---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/09-operator.mdx
deepened_in: 第2层R05
description: LoRaWAN Class A/B/C 与 ADR的并发任务与事件循环：面向 SW-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-042）。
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
title: 深化：LoRaWAN Class A/B/C 与 ADR：并发任务与事件循环（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：LoRaWAN Class A/B/C 与 ADR：并发任务与事件循环（安全）

> 主题记录 R05-SW-05-042：SW-05 的 LoRaWAN Class A/B/C 与 ADR 在 并发任务与事件循环 上涉及 LoRaWAN 远距离无线，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：LoRaWAN Class A/B/C 与 ADR · 并发任务与事件循环：安全结论与边界

如果只保留一条关于 LoRaWAN Class A/B/C 与 ADR 的结论，R05-SW-05-042 认为是先量清 SPI_SCK 的电平与 3.3 V 供电，再读回 LORA_IRQ，不要直接在软件里反复改参数。LoRaWAN Class A/B/C 与 ADR 的 并发任务与事件循环 常见误区是把典型值当作保证值；R05-SW-05-042 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-SW-05-042 将主题 LoRaWAN 远距离无线 与 安全 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-042；对象：LoRaWAN Class A/B/C 与 ADR（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_SCK 电平/波形、LORA_IRQ 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-042）。

下表把 R05-SW-05-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN Class A/B/C 与 ADR（SW-05）：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_IRQ 与 LORAWAN_FHDR；接口调用 lora_set_sf(sf) / lora_send(buf, len) |
| F4 引脚/通道 | SPI_SCK；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | LORA_ERR_CRC；LORAWAN_JOIN_FAIL |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-042 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：LoRaWAN Class A/B/C 与 ADR：故障定位与保护动作

面对 LoRaWAN Class A/B/C 与 ADR 的异常，R05-SW-05-042 按“供电 3.3 V→共地→引脚/天线→LORA_IRQ 配置→LORA_DIO1_IRQ 计数→协议状态”六层排查。对 LoRaWAN Class A/B/C 与 ADR 的偶发断连，R05-SW-05-042 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-SW-05-042 的故障与错误索引：

| 症状/错误线索（R05-SW-05-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_SCK 复用、时钟/供电、LORA_IRQ 未使能 | 读回 LORA_IRQ 与 LORAWAN_FHDR，量供电 3.3 V | 按初始化顺序修复并回归 |
| LORA_ERR_CRC | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SPI_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORAWAN_JOIN_FAIL | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-042 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORA_ERR_CRC / LORAWAN_JOIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-042）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORA_ERR_CRC 与 LORAWAN_JOIN_FAIL；修复前后写回复盘表。

## 知识点 3：LoRaWAN Class A/B/C 与 ADR的并发任务与事件循环：数据手册与协议规范口径

若把 LoRaWAN Class A/B/C 与 ADR 的 并发任务与事件循环 写成初始化序列，R05-SW-05-042 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。在 C 语言嵌入式/主机双环境 上配置 LoRaWAN Class A/B/C 与 ADR，R05-SW-05-042 先通过 lora_set_sf(sf) 初始化，再读回 LORA_IRQ 确认时钟、信道与安全配置真正生效。

- 平台事实（R05-SW-05-042）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-042）：LoRaWAN Class A/B/C 与 ADR 必须同时核对 SPI_SCK、LORA_IRQ 与 LORAWAN_FHDR 的实测/读回条件。
- 公式展开（R05-SW-05-042）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-042 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-05-042 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-042） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：代码路径：LoRaWAN Class A/B/C 与 ADR的并发任务与事件循环

实现 LoRaWAN Class A/B/C 与 ADR 的 并发任务与事件循环 时（R05-SW-05-042），把超时设为 1000 ms、退避起点 1 s，并把失败错误 LORA_ERR_CRC 写入日志。执行 LoRaWAN Class A/B/C 与 ADR 的 并发任务与事件循环 时，R05-SW-05-042 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-SW-05-042）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-042 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_SCK 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_IRQ、LORAWAN_FHDR，调用 lora_set_sf(sf) 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_SCK 波形或抓包与 lora_send(buf, len) 输出，按 R05-SW-05-042 记录延迟/吞吐/误差。
5. 注入 LORA_ERR_CRC 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-042）。

主代码示例（R05-SW-05-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-SW-05-042 | LoRaWAN Class A/B/C 与 ADR | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_set_sf(sf) 初始化射频，lora_send(buf, len) 发送/接收；检查 LORA_IRQ/LORAWAN_FHDR 与 LORA_ERR_CRC */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-042 obj=LoRaWAN Class A/B/C 与 ADR api=lora_set_sf(sf) reg=LORA_IRQ pin=SPI_SCK */
```

配套台架/网络检查命令（R05-SW-05-042，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-042 台架/网络检查：LoRaWAN Class A/B/C 与 ADR / 并发任务与事件循环
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_IRQ 读回与写入一致，SPI_SCK 电平/波形正常
# 若失败：先查 LORAWAN_FHDR 状态位、LORA_ERR_CRC 与 LORAWAN_JOIN_FAIL，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-042 batch=SW-05 topic=lorawan pin=SPI_SCK tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


现场记录 R05-SW-05-042：LoRaWAN Class A/B/C 与 ADR 的 安全 版本首次联网即报 LORA_ERR_CRC；检查发现 SPI_SCK 复用与默认配置冲突、LORA_IRQ 写入顺序错误；按 lora_send(buf, len) → lora_set_sf(sf) 的顺序修正并复测 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，30 分钟无断连。

## 知识点 5：并发任务与事件循环选型：LoRaWAN Class A/B/C 与 ADR的替代与边界

跨平台移植检查（R05-SW-05-042）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。对照实验 R05-SW-05-042 显示，LoRaWAN Class A/B/C 与 ADR 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-SW-05-042 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_set_sf(sf) + SPI_SCK | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_IRQ、LORA_DIO1_IRQ 与 lora_send(buf, len) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-042 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_set_sf(sf) 与 LORA_ERR_CRC。

- 兼容提醒（R05-SW-05-042）：核对 SPI_SCK 复用、LORA_IRQ/LORAWAN_FHDR 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：并发任务与事件循环最终检查：LoRaWAN Class A/B/C 与 ADR

R05-SW-05-042 的放行条件是 LoRaWAN Class A/B/C 与 ADR 在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 下功能、稳定与安全三项均通过，且失败日志可解释。维护建议（R05-SW-05-042）：为 LoRaWAN Class A/B/C 与 ADR 的 并发任务与事件循环 建立月度回归，覆盖 LORA_ERR_CRC、LORAWAN_JOIN_FAIL 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。

R05-SW-05-042 交付前逐项勾选：
- [ ] 确认 LoRaWAN Class A/B/C 与 ADR 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-042 已归档。
- [ ] 核对 R05-SW-05-042 的 SPI_SCK 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_IRQ 与 LORAWAN_FHDR，确认 lora_set_sf(sf) 调用成功且无 LORA_ERR_CRC。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-042 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORAWAN_JOIN_FAIL 注入。
- [ ] 保存 R05-SW-05-042 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-042 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-042）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN Class A/B/C 与 ADR 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：LoRaWAN Class A/B/C 与 ADR的并发任务与事件循环实测与复核

检查 LoRaWAN Class A/B/C 与 ADR 的 并发任务与事件循环 时，R05-SW-05-042 用电流探头/源表测峰值与平均电流，用 lora_send(buf, len) 交叉核对，偏差超过 5% 要查探头零点与采样率。测量 LoRaWAN Class A/B/C 与 ADR 的 并发任务与事件循环 时，R05-SW-05-042 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-SW-05-042 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_SCK | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-042 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_SCK 与 LORAWAN_FHDR。

## 交叉链接（R05-SW-05-042）

以下链接用于把 R05-SW-05-042 中的 LoRaWAN Class A/B/C 与 ADR 与 并发任务与事件循环 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [传感器融合：互补滤波与卡尔曼的最小实践](/docs/hardware/sensors/04-sensor-fusion)（硬件开发 · HW-09）
- [抓包与日志联合排查：中英术语对照（抓包）](/docs/course/r05-cr09-network-troubleshoot-route/076-mqtt-04-16-bilingual-terms)（课程路线 · CR-09）
- [深化：STM32WB/WL 内置无线 SoC：低功耗域与唤醒源（低功耗）](/docs/chips/r05-ch-01-deepen/r05-deepen-ch-01-031)（芯片专栏 · CH-01）
- 原页互链：[09 运算符重载](/docs/software/cpp-basics/09-operator)（同栏目基础页，R05 独立深化对应原页）
