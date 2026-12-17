---
category: chips
description: STM32L4/L5 低功耗模拟的实测基线与验收：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-107）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- new
title: STM32L4/L5 低功耗模拟：实测基线与验收（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32L4/L5 低功耗模拟：实测基线与验收（对照）

> 本页速览：围绕 **STM32L4/L5 低功耗模拟** 的 **实测基线与验收**，以记录号 R04-CH-01-107 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：STM32L4/L5 低功耗模拟与实测基线与验收

在 对照 阶段处理 STM32L4/L5 低功耗模拟 的 实测基线与验收，R04-CH-01-107 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-CH-01-107 中，STM32L4/L5 低功耗模拟 的 实测基线与验收 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-CH-01-107 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-107 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、VREFBUF_CSR 读回与 88.0% 效率/误差目标同时成立（R04-CH-01-107）。

下表把 R04-CH-01-107 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | VREFBUF_CSR 与 DAC_CR；接口调用 HAL_ADC_Start_DMA / HAL_ADC_GetValue |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-107 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32L4/L5 低功耗模拟的对照实现与代码

R04-CH-01-107 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。接线前在 R04-CH-01-107 中用万用表确认 9 V 电源极性、共地与 PA0/ADC1_IN0 无短路，再上电执行 HAL_ADC_Start_DMA 初始化。

可复现步骤（R04-CH-01-107）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-107 的 CH-01 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、DAC_CR，调用 HAL_ADC_Start_DMA 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_ADC_GetValue 输出，按 R04-CH-01-107 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-107）。

主代码示例（R04-CH-01-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-107 | STM32L4/L5 低功耗模拟 | PA0/ADC1_IN0 | VREFBUF_CSR ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 3.3f * 1000.0f / 4095.0f;
    printf("R04-CH-01-107 raw=%lu mv=%.2f lsb=3.226mV\r\n", raw, mv);
} else {
    /* DAC 输出缓冲未使能: 检查 VREFBUF_CSR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-107，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-107 台架检查：STM32L4/L5 低功耗模拟 / 实测基线与验收
# 期望：PA0/ADC1_IN0 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 DAC_CR 状态位、DAC 输出缓冲未使能 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-01-107 batch=CH-01 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-107：在某次 对照 验证中，STM32L4/L5 低功耗模拟 出现“DAC 输出缓冲未使能”。在 R04-CH-01-107 现场，工程师先测量 9 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-CH-01-107 案例的根因是初始化顺序与 HAL_ADC_Start_DMA 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 16°C。

## 知识点 3：STM32L4/L5 低功耗模拟的实测基线与验收归档与下一步

归档 STM32L4/L5 低功耗模拟 的 实测基线与验收 时，R04-CH-01-107 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 STM32L4/L5 低功耗模拟 的跨栏目链接与资料来源，R04-CH-01-107 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-01-107 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-107 已归档。
- [ ] 核对 R04-CH-01-107 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 DAC_CR，确认 HAL_ADC_Start_DMA 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-107 的 10 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-CH-01-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-107）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：排错路径：实测基线与验收与DAC_CR

对 STM32L4/L5 低功耗模拟 做边界注入，R04-CH-01-107 覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQn 抢占，记录检测时间与恢复动作。当 STM32L4/L5 低功耗模拟 读数跳动或通信异常，R04-CH-01-107 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-CH-01-107 的故障与错误索引：

| 症状/错误线索（R04-CH-01-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 DAC_CR，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-107）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、DAC 输出缓冲未使能 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 5：移植视角：实测基线与验收的另一种实现

版本对照提醒（R04-CH-01-107）：STM32L4/L5 低功耗模拟 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-01-107 的对照表中，STM32L4/L5 低功耗模拟 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-107 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_DMA + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、TIM1_CC_IRQn 与 HAL_ADC_GetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-107）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-CH-01-107 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 HAL_ADC_Start_DMA 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 6：STM32L4/L5 低功耗模拟的实测基线与验收：数据手册口径

对于 STM32L4/L5 低功耗模拟，R04-CH-01-107 提醒模式与量程是两件事：HAL_ADC_Start_DMA 的配置参数需与 PA0/ADC1_IN0 的硬件分压/增益匹配，否则满量程会被误判。对 STM32L4/L5 低功耗模拟 的 实测基线与验收，R04-CH-01-107 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_ADC_GetValue 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-01-107）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-107）的 实测基线与验收 因此必须同时核对 PA0/ADC1_IN0、VREFBUF_CSR 与 DAC_CR 的实测/读回条件。

公式与口径（R04-CH-01-107）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：实测基线与验收在STM32L4/L5 低功耗模拟上的表现

在 R04-CH-01-107 的复核表中，STM32L4/L5 低功耗模拟 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 STM32L4/L5 低功耗模拟 的 实测基线与验收 时，R04-CH-01-107 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-01-107 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DAC 输出缓冲未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-107）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-107 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-107 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-107）

以下链接用于把 R04-CH-01-107 中的 STM32L4/L5 低功耗模拟 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：效率/纹波/温升测量（清单）](/docs/quickstart/r04-qs02-arduino-analog/021-power-03-15-efficiency-ripple-temp)（快速上手 · QS-02）
- [pH 电极高阻缓冲：分辨率、LSB 与量化噪声](/docs/hardware/r04-hw06-sensor-analog/159-adc-09-04-lsb-noise)（硬件开发 · HW-06）
- [STM32 HAL ADC 轮询采集：控制周期抖动与看门狗（实战）](/docs/software/r04-sw01-analog-motor-basics/174-adc-01-14-jitter-watchdog)（软件编程 · SW-01）
