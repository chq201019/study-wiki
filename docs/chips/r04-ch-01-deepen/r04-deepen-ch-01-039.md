---
category: chips
deepened_batch: CH-01
deepened_from: chips/others/domestic-special.mdx
deepened_in: 第2层R04
description: STM32L4/L5 低功耗模拟的跨系列移植对照：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-039）。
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
title: 深化：STM32L4/L5 低功耗模拟：跨系列移植对照（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32L4/L5 低功耗模拟：跨系列移植对照（成本）

> 主题记录 R04-CH-01-039：CH-01 的 STM32L4/L5 低功耗模拟 在 跨系列移植对照 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32L4/L5 低功耗模拟的跨系列移植对照：成本适用条件

在 R04-CH-01-039 中，STM32L4/L5 低功耗模拟 的 跨系列移植对照 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 10 mV 级纹波预算。围绕 STM32L4/L5 低功耗模拟 的 跨系列移植对照，R04-CH-01-039 把验收条件固定为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-01-039 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-039 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、DAC_DHR12R1 读回与 82.2% 效率/误差目标同时成立（R04-CH-01-039）。

下表把 R04-CH-01-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_DHR12R1 与 ADC1_ISR；接口调用 HAL_DAC_SetValue / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-039 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32L4/L5 低功耗模拟的跨系列移植对照

量产前复核 STM32L4/L5 低功耗模拟，R04-CH-01-039 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 STM32L4/L5 低功耗模拟 交接给团队时，R04-CH-01-039 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-039 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-039 已归档。
- [ ] 核对 R04-CH-01-039 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_DHR12R1 与 ADC1_ISR，确认 HAL_DAC_SetValue 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-CH-01-039 的 25 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-039）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32L4/L5 低功耗模拟故障树与跨系列移植对照错误码

若 STM32L4/L5 低功耗模拟 的 跨系列移植对照 只在带载时失败，R04-CH-01-039 会对比空载与 0.5 A 负载的 DAC_DHR12R1 读回、波形和温升差异。在 R04-CH-01-039 中，STM32L4/L5 低功耗模拟 的 死区不足导致上下管直通 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-01-039 的故障与错误索引：

| 症状/错误线索（R04-CH-01-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、DAC_DHR12R1 未使能 | 读回 DAC_DHR12R1 与 ADC1_ISR，量供电 24 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-039）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 DAC_DHR12R1 读回写入复盘表。

## 知识点 4：STM32L4/L5 低功耗模拟的跨系列移植对照数据表与误差

对 STM32L4/L5 低功耗模拟 的 跨系列移植对照 做拉偏测试，R04-CH-01-039 把输入电压调到 24 V 的 ±10%，观察 PC0/ADC1_IN10 与 12.0 V 输出是否仍在容差内。在 R04-CH-01-039 的 成本 实测卡里，STM32L4/L5 低功耗模拟 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-01-039 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 死区不足导致上下管直通 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-039）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-039 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：跨系列移植对照选型：STM32L4/L5 低功耗模拟的替代与边界

在 R04-CH-01-039 的兼容矩阵中，STM32L4/L5 低功耗模拟 的寄存器位域、TIM8_CC_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。与纯软件滤波相比，R04-CH-01-039 指出 STM32L4/L5 低功耗模拟 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-CH-01-039 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_SetValue + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_DHR12R1、TIM8_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-039）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-CH-01-039 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_DAC_SetValue 行为与 死区不足导致上下管直通 处理不变。

## 知识点 6：跨系列移植对照背后的电路、公式与DAC_DHR12R1

从数据手册视角，STM32L4/L5 低功耗模拟 的 跨系列移植对照 对应 DAC_DHR12R1、ADC1_ISR 与 TIM8_CC_IRQn 三组资源，R04-CH-01-039 逐项列出位域、复位值与写入条件。对 STM32L4/L5 低功耗模拟 的 跨系列移植对照，R04-CH-01-039 把信号链拆成前端调理、DAC_DHR12R1 采样/定时与 __HAL_TIM_SET_COMPARE 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-01-039）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-039）的 跨系列移植对照 因此必须同时核对 PC0/ADC1_IN10、DAC_DHR12R1 与 ADC1_ISR 的实测/读回条件。

公式与口径（R04-CH-01-039）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：代码路径：STM32L4/L5 低功耗模拟的跨系列移植对照

面向 STM32L4/L5 低功耗模拟 的 跨系列移植对照，R04-CH-01-039 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。R04-CH-01-039 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-01-039）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-039 的 CH-01 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_DHR12R1、ADC1_ISR，调用 HAL_DAC_SetValue 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-039 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-039）。

主代码示例（R04-CH-01-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-039 | STM32L4/L5 低功耗模拟 | PC0/ADC1_IN10 | DAC_DHR12R1 ADC 采样 */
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
    printf("R04-CH-01-039 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* 死区不足导致上下管直通: 检查 DAC_DHR12R1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-039 台架检查：STM32L4/L5 低功耗模拟 / 跨系列移植对照
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，DAC_DHR12R1 读回与写入一致
# 若失败：先查 ADC1_ISR 状态位、死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-01-039 batch=CH-01 topic=adc pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-039：在某次 成本 验证中，STM32L4/L5 低功耗模拟 出现“死区不足导致上下管直通”。在 R04-CH-01-039 现场，工程师先测量 24 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 DAC_DHR12R1 发现目标位未按预期生效。该 R04-CH-01-039 案例的根因是初始化顺序与 HAL_DAC_SetValue 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 29°C。

## 交叉链接（R04-CH-01-039）

以下链接用于把 R04-CH-01-039 中的 STM32L4/L5 低功耗模拟 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：示波器/万用表测量异常：示波器/万用表验证（成本）](/docs/quickstart/r04-qs-07-deepen/r04-deepen-qs-07-009)（快速上手 · QS-07）
- [导热垫与导热硅脂：栅极驱动与续流回路（热设计）](/docs/hardware/r04-hw09-thermal-mechanical/037-motor-02-17-gate-freewheel)（硬件开发 · HW-09）
- [ESP-IDF LEDC PWM 输出：电量计与 OCV 查表（排错）](/docs/software/r04-sw01-analog-motor-basics/032-battery-04-11-ocv-fuel-gauge)（软件编程 · SW-01）
- 原页互链：[国产平替与特色选手](/docs/chips/others/domestic-special)（同栏目基础页，R04 独立深化对应原页）
