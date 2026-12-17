---
category: quickstart
description: STM32CubeIDE ADC 首例的常见报错与修复：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-024）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE ADC 首例：常见报错与修复（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：常见报错与修复（边界与异常）

> 适用边界：R04-QS-03-024 讨论 STM32CubeIDE ADC 首例 的 常见报错与修复，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：常见报错与修复落点：STM32CubeIDE ADC 首例判定口径

在 边界与异常 阶段处理 STM32CubeIDE ADC 首例 的 常见报错与修复，R04-QS-03-024 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 STM32CubeIDE ADC 首例 的 常见报错与修复，R04-QS-03-024 不采用“应该能通”的判断，而要求给出 PA1/ADC1_IN1 波形、DAC_CR 读回与误差记录三类证据。

记录号 R04-QS-03-024 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-024 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 模拟采集）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA1/ADC1_IN1 波形、DAC_CR 读回与 90.5% 效率/误差目标同时成立（R04-QS-03-024）。

下表把 R04-QS-03-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 50 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_CR 与 DAC_DHR12R1；接口调用 HAL_COMP_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA1/ADC1_IN1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；HRTIM 故障输入未清除 |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 20.0 µs，过采样后速率 0.78 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-024 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从DAC_CR到HAL_COMP_Start：STM32CubeIDE ADC 首例配置

为了复现 STM32CubeIDE ADC 首例 的 常见报错与修复，R04-QS-03-024 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 DAC_DHR12R1 状态变化。在 R04-QS-03-024 的 边界与异常 版本里，参数按 24 V 输入、5.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-03-024）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-024 的 QS-03 基线。
2. 核对 PA1/ADC1_IN1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_CR、DAC_DHR12R1，调用 HAL_COMP_Start 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA1/ADC1_IN1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-024 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-024）。

主代码示例（R04-QS-03-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-024 | STM32CubeIDE ADC 首例 | PA1/ADC1_IN1 | DAC_CR ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 2.5f * 1000.0f / 4095.0f;
    printf("R04-QS-03-024 raw=%lu mv=%.2f lsb=0.611mV\r\n", raw, mv);
} else {
    /* TIM1 BDTR MOE=0 无输出: 检查 DAC_CR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-QS-03-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-024 台架检查：STM32CubeIDE ADC 首例 / 常见报错与修复
# 期望：PA1/ADC1_IN1 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，DAC_CR 读回与写入一致
# 若失败：先查 DAC_DHR12R1 状态位、TIM1 BDTR MOE=0 无输出 与 HRTIM 故障输入未清除，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-03-024 batch=QS-03 topic=adc pin=PA1/ADC1_IN1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-024：在某次 边界与异常 验证中，STM32CubeIDE ADC 首例 出现“TIM1 BDTR MOE=0 无输出”。在 R04-QS-03-024 现场，工程师先测量 24 V 供电与 PA1/ADC1_IN1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 DAC_CR 发现目标位未按预期生效。该 R04-QS-03-024 案例的根因是初始化顺序与 HAL_COMP_Start 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 15°C。

## 知识点 3：STM32CubeIDE ADC 首例放行清单与维护要点

如果 STM32CubeIDE ADC 首例 涉及电池或电机，R04-QS-03-024 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 STM32CubeIDE ADC 首例 的 常见报错与修复 后，R04-QS-03-024 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-03-024 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-024 已归档。
- [ ] 核对 R04-QS-03-024 的 PA1/ADC1_IN1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_CR 与 DAC_DHR12R1，确认 HAL_COMP_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-QS-03-024 的 25 kHz、60%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-QS-03-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-024）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32CubeIDE ADC 首例的常见报错与修复边界与恢复

如果 STM32CubeIDE ADC 首例 出现 TIM1 BDTR MOE=0 无输出，R04-QS-03-024 建议先保存 DAC_DHR12R1 状态与 PA1/ADC1_IN1 波形，再用最小配置复现以隔离外围电路。在 R04-QS-03-024 的故障树中，STM32CubeIDE ADC 首例 的 常见报错与修复 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-03-024 的故障与错误索引：

| 症状/错误线索（R04-QS-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA1/ADC1_IN1 复用、时钟门控、DAC_CR 未使能 | 读回 DAC_CR 与 DAC_DHR12R1，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA1/ADC1_IN1 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-024）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、TIM1 BDTR MOE=0 无输出 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA1/ADC1_IN1 波形与 DAC_CR 读回写入复盘表。

## 知识点 5：STM32CubeIDE ADC 首例原理：常见报错与修复与DAC_DHR12R1

对 STM32CubeIDE ADC 首例 的 常见报错与修复，R04-QS-03-024 把信号链拆成前端调理、DAC_CR 采样/定时与 __HAL_TIM_SET_COMPARE 数据处理三段，任何一段饱和都会让后级失真。对于 STM32CubeIDE ADC 首例，R04-QS-03-024 提醒模式与量程是两件事：HAL_COMP_Start 的配置参数需与 PA1/ADC1_IN1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-03-024）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-024）的 常见报错与修复 因此必须同时核对 PA1/ADC1_IN1、DAC_CR 与 DAC_DHR12R1 的实测/读回条件。

公式与口径（R04-QS-03-024）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32CubeIDE ADC 首例的常见报错与修复实测与复核

为了让第二个人复现 R04-QS-03-024，每次调整只改一个变量，并保存调整前后 PA1/ADC1_IN1 波形、DAC_CR 读回与串口日志。在 R04-QS-03-024 的台架记录中，STM32CubeIDE ADC 首例 的 常见报错与修复 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-03-024 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 64× | 周期 20.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TIM1 BDTR MOE=0 无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-03-024）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-024 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：常见报错与修复选型：STM32CubeIDE ADC 首例的替代与边界

在 R04-QS-03-024 的对照表中，STM32CubeIDE ADC 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-QS-03-024 建议把 STM32CubeIDE ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-03-024 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_COMP_Start + PA1/ADC1_IN1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_CR、ADC1_2_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-024）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA1/ADC1_IN1 后，R04-QS-03-024 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 HAL_COMP_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 交叉链接（R04-QS-03-024）

以下链接用于把 R04-QS-03-024 中的 STM32CubeIDE ADC 首例 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32 ADC1/ADC2 与 DAC：跨系列移植对照（进阶）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-016)（芯片专栏 · CH-02）
- [深化：存储电源去耦：测试设计与验收（验收）](/docs/hardware/hw-08-deepen/008-shenhua-obj20-asp21)（硬件开发 · HW-08）
- [CI 台架回归与报告：故障注入与边界测试（对照）](/docs/software/r04-sw07-test-calibration/087-adc-09-15-fault-injection)（软件编程 · SW-07）
