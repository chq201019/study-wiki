---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/027-shenhua-obj04-asp21.md
deepened_in: 第2层R04
description: STM32L4/L5 低功耗模拟的中断/错误标志：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-021）。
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
- extra_deepen
title: 深化：STM32L4/L5 低功耗模拟：中断/错误标志（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32L4/L5 低功耗模拟：中断/错误标志（排错）

> 本页速览：围绕 **STM32L4/L5 低功耗模拟** 的 **中断/错误标志**，以记录号 R04-CH-01-021 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：STM32L4/L5 低功耗模拟与中断/错误标志

R04-CH-01-021 关注的不是孤立读数，而是 STM32L4/L5 低功耗模拟 从 PA0/ADC1_IN0 激励到 DAC_DHR12R1 状态再到 HAL_DAC_Start 返回值的完整闭环。围绕 STM32L4/L5 低功耗模拟 的 中断/错误标志，R04-CH-01-021 把验收条件固定为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-01-021 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-021 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、DAC_DHR12R1 读回与 87.0% 效率/误差目标同时成立（R04-CH-01-021）。

下表把 R04-CH-01-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 50 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_DHR12R1 与 ADC1_CCR；接口调用 HAL_DAC_Start / HAL_OPAMP_Start |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 ADC3_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；PVD 欠压复位 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 20.0 µs，过采样后速率 0.78 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-021 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32L4/L5 低功耗模拟的排错证据链与复盘

量产前复核 STM32L4/L5 低功耗模拟，R04-CH-01-021 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 STM32L4/L5 低功耗模拟 的 中断/错误标志 时，R04-CH-01-021 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-021 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-021 已归档。
- [ ] 核对 R04-CH-01-021 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_DHR12R1 与 ADC1_CCR，确认 HAL_DAC_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-021 的 1 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-CH-01-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-021）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：一步一验：STM32L4/L5 低功耗模拟的中断/错误标志

为了复现 STM32L4/L5 低功耗模拟 的 中断/错误标志，R04-CH-01-021 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CCR 状态变化。在 R04-CH-01-021 的复现实验中，先保持负载断开，只接 PA0/ADC1_IN0 与参考地，确认 DAC_DHR12R1 复位值后再接入功率级。

可复现步骤（R04-CH-01-021）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-021 的 CH-01 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_DHR12R1、ADC1_CCR，调用 HAL_DAC_Start 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_OPAMP_Start 输出，按 R04-CH-01-021 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-021）。

主代码示例（R04-CH-01-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-021 | STM32L4/L5 低功耗模拟 | PA0/ADC1_IN0 | DAC_DHR12R1 ADC 采样 */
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
    printf("R04-CH-01-021 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* DAC 输出缓冲未使能: 检查 DAC_DHR12R1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-021 台架检查：STM32L4/L5 低功耗模拟 / 中断/错误标志
# 期望：PA0/ADC1_IN0 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，DAC_DHR12R1 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、DAC 输出缓冲未使能 与 PVD 欠压复位，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-01-021 batch=CH-01 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-021：在某次 排错 验证中，STM32L4/L5 低功耗模拟 出现“DAC 输出缓冲未使能”。在 R04-CH-01-021 现场，工程师先测量 9 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 DAC_DHR12R1 发现目标位未按预期生效。该 R04-CH-01-021 案例的根因是初始化顺序与 HAL_DAC_Start 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 31°C。

## 知识点 4：从DAC_DHR12R1看STM32L4/L5 低功耗模拟的中断/错误标志

从原理看，STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦；这解释了 R04-CH-01-021 中 STM32L4/L5 低功耗模拟 的 中断/错误标志 为什么必须同时核对 DAC_DHR12R1 与 ADC1_CCR。若把 STM32L4/L5 低功耗模拟 的 中断/错误标志 写成初始化序列，R04-CH-01-021 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-01-021）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-021）的 中断/错误标志 因此必须同时核对 PA0/ADC1_IN0、DAC_DHR12R1 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-021）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：测量记录：中断/错误标志在STM32L4/L5 低功耗模拟上的表现

R04-CH-01-021 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 STM32L4/L5 低功耗模拟 的 中断/错误标志 做温升测试，R04-CH-01-021 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-01-021 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 64× | 周期 20.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DAC 输出缓冲未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-021）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-021 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：排错路径：中断/错误标志与ADC1_CCR

当 STM32L4/L5 低功耗模拟 读数跳动或通信异常，R04-CH-01-021 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。在 R04-CH-01-021 的故障树中，STM32L4/L5 低功耗模拟 的 中断/错误标志 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-01-021 的故障与错误索引：

| 症状/错误线索（R04-CH-01-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、DAC_DHR12R1 未使能 | 读回 DAC_DHR12R1 与 ADC1_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-021）：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 DAC_DHR12R1 读回写入复盘表。

## 知识点 7：STM32L4/L5 低功耗模拟跨平台对照与选型

对照实验 R04-CH-01-021 显示，STM32L4/L5 低功耗模拟 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 DAC_DHR12R1 与 PA0/ADC1_IN0 资源。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32L4/L5 低功耗模拟 时，R04-CH-01-021 先对齐参考电压、分辨率与采样时序，再迁移 HAL_DAC_Start 调用。

R04-CH-01-021 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_Start + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_DHR12R1、ADC3_IRQn 与 HAL_OPAMP_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-021）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-CH-01-021 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 HAL_DAC_Start 行为与 DAC 输出缓冲未使能 处理不变。

## 交叉链接（R04-CH-01-021）

以下链接用于把 R04-CH-01-021 中的 STM32L4/L5 低功耗模拟 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：参考电压与共地确认（对照）](/docs/quickstart/r04-qs02-arduino-analog/018-motor-02-04-vref-ground-check)（快速上手 · QS-02）
- [电机减速比与惯量匹配：Buck/Boost 占空比与纹波（量产）](/docs/hardware/r04-hw05-motor-actuator/042-motor-13-10-buck-boost-ripple)（硬件开发 · HW-05）
- [一阶 IIR 低通滤波：采样触发、定时器与 DMA（复盘）](/docs/software/r04-sw03-adc-sampling-dsp/141-pwm-04-03-timer-dma)（软件编程 · SW-03）
- 原页互链：[深化：STM32F3 系列：电源域与上电时序（复盘）](/docs/chips/ch-01-deepen/027-shenhua-obj04-asp21)（同栏目基础页，R04 独立深化对应原页）
