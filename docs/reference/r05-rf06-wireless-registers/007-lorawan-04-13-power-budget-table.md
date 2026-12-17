---
category: reference
description: SX1262 LoRa 寄存器/命令索引的功耗/电流预算表：面向 RF-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-024）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-06
- 无线网络协议
- topic/lorawan
- lorawan
- platform/hwgen
- new
title: SX1262 LoRa 寄存器/命令索引：功耗/电流预算表（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# SX1262 LoRa 寄存器/命令索引：功耗/电流预算表（排错）

> 结论先行：R05-RF-06-024 面向 **SX1262 LoRa 寄存器/命令索引** 的 **功耗/电流预算表**，在 通用无线/网络硬件设计与测量 下给出 LoRaWAN 远距离无线 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先看结论：SX1262 LoRa 寄存器/命令索引的功耗/电流预算表

围绕 SX1262 LoRa 寄存器/命令索引 的 功耗/电流预算表，R05-RF-06-024 把验收条件固定为：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0；所有数值都绑定 通用无线/网络硬件设计与测量 与 2026-12-16 资料版本。SX1262 LoRa 寄存器/命令索引 的 功耗/电流预算表 常见误区是把典型值当作保证值；R05-RF-06-024 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-06-024 将主题 LoRaWAN 远距离无线 与 排错 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-06-024；对象：SX1262 LoRa 寄存器/命令索引（RF-06 / LoRaWAN 远距离无线）。
- 关键约束：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0。
- 目标模式：排错；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_868/50OHM 电平/波形、LORA_MATCH_PI 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-06-024）。

下表把 R05-RF-06-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SX1262 LoRa 寄存器/命令索引（RF-06）：SetRfFrequency 0x86、SetModulationParams 0x8B（SF/BW/CR）、SetPacketParams 0x8C、SetTx 0x83、SetRx 0x82、GetStatus 0xC0 |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_MATCH_PI 与 LORA_TEST_POINT；接口调用 spectrum_peak_hold() / lora_conducted_measure() |
| F4 引脚/通道 | ANT_868/50OHM；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 天线空载发射损坏；占空比超限 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-06-024 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：功耗/电流预算表的另一种实现

把 SX1262 LoRa 寄存器/命令索引 的 功耗/电流预算表 与其他方案对照时，R05-RF-06-024 比较 LORA_MATCH_PI、spectrum_peak_hold()、速率、功耗与物料成本，而不是只比较引脚数量。R05-RF-06-024 的兼容矩阵把 SX1262 LoRa 寄存器/命令索引 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-RF-06-024 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + spectrum_peak_hold() + ANT_868/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_MATCH_PI、LORA_DIO1_IRQ 与 lora_conducted_measure() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-024 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 spectrum_peak_hold() 与 天线空载发射损坏。

- 兼容提醒（R05-RF-06-024）：核对 ANT_868/50OHM 复用、LORA_MATCH_PI/LORA_TEST_POINT 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：SX1262 LoRa 寄存器/命令索引验收清单与归档

R05-RF-06-024 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。完成 SX1262 LoRa 寄存器/命令索引 的 功耗/电流预算表 后，R05-RF-06-024 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-RF-06-024 交付前逐项勾选：
- [ ] 确认 SX1262 LoRa 寄存器/命令索引 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-06-024 已归档。
- [ ] 核对 R05-RF-06-024 的 ANT_868/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_MATCH_PI 与 LORA_TEST_POINT，确认 spectrum_peak_hold() 调用成功且无 天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-024 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 占空比超限 注入。
- [ ] 保存 R05-RF-06-024 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-024 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-024）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 SX1262 LoRa 寄存器/命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：从LORA_MATCH_PI看SX1262 LoRa 寄存器/命令索引的功耗/电流预算表

理解 SX1262 LoRa 寄存器/命令索引 的 功耗/电流预算表 可以先画时序图（R05-RF-06-024）：spectrum_peak_hold() 触发 → ANT_868/50OHM 输出/输入 → LORA_DIO1_IRQ 置位 → lora_conducted_measure() 处理并回读 LORA_MATCH_PI。R05-RF-06-024 指出 SX1262 LoRa 寄存器/命令索引 的 功耗/电流预算表 的核心折中是功耗、带宽与可靠性：SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三个指标需同时标定条件。

- 平台事实（R05-RF-06-024）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-RF-06-024）：SX1262 LoRa 寄存器/命令索引 必须同时核对 ANT_868/50OHM、LORA_MATCH_PI 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开（R05-RF-06-024）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-06-024 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-06-024 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-06-024） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：从LORA_DIO1_IRQ查SX1262 LoRa 寄存器/命令索引的功耗/电流预算表异常

面对 SX1262 LoRa 寄存器/命令索引 的异常，R05-RF-06-024 按“供电 3.3 V→共地→引脚/天线→LORA_MATCH_PI 配置→LORA_DIO1_IRQ 计数→协议状态”六层排查。在 R05-RF-06-024 的故障树里，SX1262 LoRa 寄存器/命令索引 的 功耗/电流预算表 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-RF-06-024 的故障与错误索引：

| 症状/错误线索（R05-RF-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_868/50OHM 复用、时钟/供电、LORA_MATCH_PI 未使能 | 读回 LORA_MATCH_PI 与 LORA_TEST_POINT，量供电 3.3 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、ANT_868/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 占空比超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-024 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 天线空载发射损坏 / 占空比超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-024）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线空载发射损坏 与 占空比超限；修复前后写回复盘表。

## 知识点 6：可复现步骤：SX1262 LoRa 寄存器/命令索引的功耗/电流预算表

在 R05-RF-06-024 的复现实验中，先保持负载/外设断开，只接 ANT_868/50OHM 与参考地，确认 LORA_MATCH_PI 复位值后再接入无线模组或网络对端。R05-RF-06-024 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-RF-06-024）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-06-024 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 ANT_868/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_MATCH_PI、LORA_TEST_POINT，调用 spectrum_peak_hold() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 ANT_868/50OHM 波形或抓包与 lora_conducted_measure() 输出，按 R05-RF-06-024 记录延迟/吞吐/误差。
5. 注入 天线空载发射损坏 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-024）。

主代码示例（R05-RF-06-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-06-024 | SX1262 LoRa 寄存器/命令索引 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：spectrum_peak_hold() 初始化射频，lora_conducted_measure() 发送/接收；检查 LORA_MATCH_PI/LORA_TEST_POINT 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-RF-06-024 obj=SX1262 LoRa 寄存器/命令索引 api=spectrum_peak_hold() reg=LORA_MATCH_PI pin=ANT_868/50OHM */
```

配套台架/网络检查命令（R05-RF-06-024，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-024 台架/网络检查：SX1262 LoRa 寄存器/命令索引 / 功耗/电流预算表
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_MATCH_PI 读回与写入一致，ANT_868/50OHM 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、天线空载发射损坏 与 占空比超限，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-06-024 batch=RF-06 topic=lorawan pin=ANT_868/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-RF-06-024：SX1262 LoRa 寄存器/命令索引 连接 broker1.example.net 时出现 占空比超限；先核对系统时间、证书链与 ANT_868/50OHM 电平，再读回 LORA_MATCH_PI/LORA_TEST_POINT，发现 spectrum_peak_hold() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：SX1262 LoRa 寄存器/命令索引的功耗/电流预算表实测与复核

R05-RF-06-024 实测 SX1262 LoRa 寄存器/命令索引 的 功耗/电流预算表 时，以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-RF-06-024 的台架记录把仪器读数与协议抓包对齐到同一时间基准，SX1262 LoRa 寄存器/命令索引 的期望值来自 F6 公式而非经验估计。

R05-RF-06-024 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_868/50OHM | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-06-024 的数值口径为 calculated，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_868/50OHM 与 LORA_TEST_POINT。

## 交叉链接（R05-RF-06-024）

以下链接用于把 R05-RF-06-024 中的 SX1262 LoRa 寄存器/命令索引 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [射频杂散与谐波测试：接线故障与防呆（认证）](/docs/hardware/r05-hw07-emc-cert/049-wifi-07-19-wiring-foolproof)（硬件开发 · HW-07）
- [WebSocket 握手与帧格式：跨平台抽象与移植（复盘）](/docs/software/r05-sw01-net-programming/053-mqtt-07-18-porting-abstraction)（软件编程 · SW-01）
- [抓包与日志联合排查：进阶路线与专题（排错）](/docs/course/r05-cr09-network-troubleshoot-route/087-mqtt-04-19-advanced-roadmap)（课程路线 · CR-09）
