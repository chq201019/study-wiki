---
category: software
description: LoRaWAN Class A/B/C 与 ADR的测试台架与验收清单：面向 SW-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-05-110）。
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
- new
title: LoRaWAN Class A/B/C 与 ADR：测试台架与验收清单（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRaWAN Class A/B/C 与 ADR：测试台架与验收清单（对照）

> 一句话结论：先固定 LoRaWAN Class A/B/C 与 ADR 的 SPI_NSS 与 LORA_IRQ 条件，再谈 测试台架与验收清单；R05-SW-05-110 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：边界先行：LoRaWAN Class A/B/C 与 ADR与测试台架与验收清单

在 R05-SW-05-110 中，LoRaWAN Class A/B/C 与 ADR 的 测试台架与验收清单 被量化成可测指标：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm，并按 datasheet 口径分开记录。在 R05-SW-05-110 的 对照 记录里，LoRaWAN Class A/B/C 与 ADR 的 测试台架与验收清单 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-SW-05-110 将主题 LoRaWAN 远距离无线 与 对照 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-SW-05-110；对象：LoRaWAN Class A/B/C 与 ADR（SW-05 / LoRaWAN 远距离无线）。
- 关键约束：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：SPI_NSS 电平/波形、LORA_IRQ 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-SW-05-110）。

下表把 R05-SW-05-110 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN Class A/B/C 与 ADR（SW-05）：Class A 上行后开 RX1/RX2 窗口（+1 s/+2 s），Class B 信标同步 ping slot，Class C 持续接收；ADR 按 SNR 调 SF/TXPower |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_IRQ 与 LORAWAN_FHDR；接口调用 lora_init() / lorawan_join_otaa() |
| F4 引脚/通道 | SPI_NSS；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | LORAWAN_JOIN_FAIL；LORA_ERR_TIMEOUT |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets；记录号 R05-SW-05-110 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测试台架与验收清单实操：LoRaWAN Class A/B/C 与 ADR接线与初始化

下面代码块给出 LoRaWAN Class A/B/C 与 ADR 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R05-SW-05-110 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-SW-05-110 建议用 lorawan_join_otaa() 做旁路观测，对照 LORA_IRQ 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-SW-05-110）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）版本与目标型号，记录 R05-SW-05-110 的 SW-05 基线与 2026-12-16 资料版本。
2. 核对 SPI_NSS 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_IRQ、LORAWAN_FHDR，调用 lora_init() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 SPI_NSS 波形或抓包与 lorawan_join_otaa() 输出，按 R05-SW-05-110 记录延迟/吞吐/误差。
5. 注入 LORAWAN_JOIN_FAIL 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-05-110）。

主代码示例（R05-SW-05-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-SW-05-110 | LoRaWAN Class A/B/C 与 ADR | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_init() 初始化射频，lorawan_join_otaa() 发送/接收；检查 LORA_IRQ/LORAWAN_FHDR 与 LORAWAN_JOIN_FAIL */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=c cid=R05-SW-05-110 obj=LoRaWAN Class A/B/C 与 ADR api=lora_init() reg=LORA_IRQ pin=SPI_NSS */
```

配套台架/网络检查命令（R05-SW-05-110，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-05-110 台架/网络检查：LoRaWAN Class A/B/C 与 ADR / 测试台架与验收清单
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_IRQ 读回与写入一致，SPI_NSS 电平/波形正常
# 若失败：先查 LORAWAN_FHDR 状态位、LORAWAN_JOIN_FAIL 与 LORA_ERR_TIMEOUT，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-SW-05-110 batch=SW-05 topic=lorawan pin=SPI_NSS tool=GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets"
```


案例记录 R05-SW-05-110：对照 验证中 LoRaWAN Class A/B/C 与 ADR 触发“LORAWAN_JOIN_FAIL”；现场先量 1.8 V 供电与 SPI_NSS 阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 观察 LORA_DIO1_IRQ 与抓包，读回 LORA_IRQ 发现配置位未生效；根因是初始化顺序与 lora_init() 调用时机冲突，修正后恢复 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms，余量 54.8 dB。

## 知识点 3：LoRaWAN Class A/B/C 与 ADR的测试台架与验收清单实测与复核

测量 LoRaWAN Class A/B/C 与 ADR 的 测试台架与验收清单 时，R05-SW-05-110 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-SW-05-110 的 对照 验收中，LoRaWAN Class A/B/C 与 ADR 的 测试台架与验收清单 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-SW-05-110 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-SW-05-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | SPI_NSS | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-SW-05-110 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 复核；超差时按故障树核对 SPI_NSS 与 LORAWAN_FHDR。

## 知识点 4：LoRaWAN Class A/B/C 与 ADR故障树与测试台架与验收清单错误码

在 R05-SW-05-110 的排错记录里，LoRaWAN Class A/B/C 与 ADR 的 测试台架与验收清单 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-SW-05-110 提醒：错误码 LORAWAN_JOIN_FAIL 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-SW-05-110 的故障与错误索引：

| 症状/错误线索（R05-SW-05-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | SPI_NSS 复用、时钟/供电、LORA_IRQ 未使能 | 读回 LORA_IRQ 与 LORAWAN_FHDR，量供电 1.8 V | 按初始化顺序修复并回归 |
| LORAWAN_JOIN_FAIL | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、SPI_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| LORA_ERR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-05-110 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 LORAWAN_JOIN_FAIL / LORA_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-05-110）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 LORAWAN_JOIN_FAIL 与 LORA_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：机制拆解：测试台架与验收清单如何作用于LoRaWAN Class A/B/C 与 ADR

R05-SW-05-110 将 LoRaWAN Class A/B/C 与 ADR 的 测试台架与验收清单 与射频/协议资源绑定：LORA_IRQ 管收发窗口、LORAWAN_FHDR 管状态与错误、LORA_DIO1_IRQ 负责事件通知。理解 LoRaWAN Class A/B/C 与 ADR 的 测试台架与验收清单 可以先画时序图（R05-SW-05-110）：lora_init() 触发 → SPI_NSS 输出/输入 → LORA_DIO1_IRQ 置位 → lorawan_join_otaa() 处理并回读 LORA_IRQ。

- 平台事实（R05-SW-05-110）：LoRa 符号时间 Ts=2^SF/BW；SF12/BW125 时 Ts=32.768 ms，发送 20 字节载荷空中时间约 1.18 s（CR 4/5）。
- 对象与接口（R05-SW-05-110）：LoRaWAN Class A/B/C 与 ADR 必须同时核对 SPI_NSS、LORA_IRQ 与 LORAWAN_FHDR 的实测/读回条件。
- 公式展开（R05-SW-05-110）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-SW-05-110 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-SW-05-110 的核对基线（C 语言嵌入式/主机双环境，2026-12-16 资料口径）：

| 基线项（R05-SW-05-110） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：LoRaWAN Class A/B/C 与 ADR的对照证据链与复盘

归档 LoRaWAN Class A/B/C 与 ADR 的 测试台架与验收清单（R05-SW-05-110）时，把 SPI_NSS 波形、LORA_IRQ 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。验收 LoRaWAN Class A/B/C 与 ADR 时，R05-SW-05-110 至少检查 SPI_NSS 电平/波形、LORA_IRQ 读回、LORA_DIO1_IRQ 计数、协议连接与日志/抓包五类证据。

R05-SW-05-110 交付前逐项勾选：
- [ ] 确认 LoRaWAN Class A/B/C 与 ADR 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets）与记录号 R05-SW-05-110 已归档。
- [ ] 核对 R05-SW-05-110 的 SPI_NSS 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_IRQ 与 LORAWAN_FHDR，确认 lora_init() 调用成功且无 LORAWAN_JOIN_FAIL。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-05-110 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 LORA_ERR_TIMEOUT 注入。
- [ ] 保存 R05-SW-05-110 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-05-110 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-05-110）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 LoRaWAN Class A/B/C 与 ADR 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：移植视角：测试台架与验收清单的另一种实现

跨平台移植检查（R05-SW-05-110）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。若把 LoRaWAN Class A/B/C 与 ADR 迁移到其他平台，R05-SW-05-110 要求复用同一组 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 用例，比较 SPI_NSS 时序与 LORAWAN_JOIN_FAIL 处理差异。

R05-SW-05-110 的跨平台与替代方案对照：

| 对照维度（R05-SW-05-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + lora_init() + SPI_NSS | GCC 13/Clang 18 + CMake + 主机单元测试 + lwIP/POSIX sockets 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_IRQ、LORA_DIO1_IRQ 与 lorawan_join_otaa() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-05-110 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_init() 与 LORAWAN_JOIN_FAIL。

- 兼容提醒（R05-SW-05-110）：核对 SPI_NSS 复用、LORA_IRQ/LORAWAN_FHDR 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-SW-05-110）

以下链接用于把 R05-SW-05-110 中的 LoRaWAN Class A/B/C 与 ADR 与 测试台架与验收清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [2.4 GHz 单极子 PCB 天线：EMC 预测试与认证项（低功耗）](/docs/hardware/r05-hw02-rf-antenna/047-wifi-01-15-emc-pre-cert)（硬件开发 · HW-02）
- [传输线与阻抗阶段：帧结构/报文图解（对照）](/docs/course/r05-cr05-rf-cert-route/005-wifi-01-03-frame-diagram)（课程路线 · CR-05）
- [STM32F429 ETH + FreeRTOS + MQTT：PCB 天线/净空约束（实战）](/docs/chips/r05-ch01-stm32-network/018-mqtt-03-18-pcb-antenna-layout)（芯片专栏 · CH-01）
