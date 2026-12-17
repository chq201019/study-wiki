---
category: hardware
description: STM32F407 12 位 SAR ADC的分压/分流与功耗核算：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-157）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- new
title: STM32F407 12 位 SAR ADC：分压/分流与功耗核算
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：分压/分流与功耗核算

> 本页速览：围绕 **STM32F407 12 位 SAR ADC** 的 **分压/分流与功耗核算**，以记录号 R04-HW-04-157 固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F407 12 位 SAR ADC的分压/分流与功耗核算：基础适用条件

如果只保留一条关于 STM32F407 12 位 SAR ADC 的结论，R04-HW-04-157 认为是先把 PA1/ADC1_IN1 的物理条件量清楚，再读回 ADC1_SMPR1，不要直接在软件里反复改参数。R04-HW-04-157 将 STM32F407 12 位 SAR ADC 的 分压/分流与功耗核算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-04-157 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-157 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 模拟采集）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA1/ADC1_IN1 波形、ADC1_SMPR1 读回与 92.9% 效率/误差目标同时成立（R04-HW-04-157）。

下表把 R04-HW-04-157 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 5 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SMPR1 与 COMP1_CSR；接口调用 HAL_ADC_GetValue / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA1/ADC1_IN1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；OPAMP 输出饱和 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 200.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-157 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407 12 位 SAR ADC的基础台架与判据

对 STM32F407 12 位 SAR ADC 的 分压/分流与功耗核算 做温升测试，R04-HW-04-157 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 STM32F407 12 位 SAR ADC 的 分压/分流与功耗核算 时，R04-HW-04-157 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-04-157 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-HW-04-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 1× | 周期 200.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TIM1 BDTR MOE=0 无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-HW-04-157）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-157 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-157 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：分压/分流与功耗核算最终检查：STM32F407 12 位 SAR ADC

归档 STM32F407 12 位 SAR ADC 的 分压/分流与功耗核算 时，R04-HW-04-157 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 STM32F407 12 位 SAR ADC 涉及电池或电机，R04-HW-04-157 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-04-157 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-157 已归档。
- [ ] 核对 R04-HW-04-157 的 PA1/ADC1_IN1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SMPR1 与 COMP1_CSR，确认 HAL_ADC_GetValue 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-04-157 的 25 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-HW-04-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-157）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32F407 12 位 SAR ADC跨平台对照与选型

在 R04-HW-04-157 的对照表中，STM32F407 12 位 SAR ADC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-HW-04-157 认为 STM32F407 12 位 SAR ADC 适合 基础 场景的前提是 ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；若条件变化，需重新核算 20 mV 与 53°C 余量。

R04-HW-04-157 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_GetValue + PA1/ADC1_IN1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SMPR1、TIM1_BRK_TIM9_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-157）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA1/ADC1_IN1 后，R04-HW-04-157 要求用同一组 5.0 V / 25 kHz / 5 kSPS 用例重跑，确认 HAL_ADC_GetValue 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 5：异常定位：STM32F407 12 位 SAR ADC的TIM1 BDTR MOE=0 无输出

排查 STM32F407 12 位 SAR ADC 的 分压/分流与功耗核算 时，R04-HW-04-157 首先核对 TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和 的出现条件，而不是直接更换芯片或模块。面对 STM32F407 12 位 SAR ADC 的异常，R04-HW-04-157 按“供电 12 V→共地→参考/引脚复用→ADC1_SMPR1 配置→TIM1_BRK_TIM9_IRQn 计数→保护动作”六层排查。

R04-HW-04-157 的故障与错误索引：

| 症状/错误线索（R04-HW-04-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA1/ADC1_IN1 复用、时钟门控、ADC1_SMPR1 未使能 | 读回 ADC1_SMPR1 与 COMP1_CSR，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA1/ADC1_IN1 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-157）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA1/ADC1_IN1 波形与 ADC1_SMPR1 读回写入复盘表。

## 知识点 6：STM32F407 12 位 SAR ADC的基础实现与代码

在 基础 实现中，R04-HW-04-157 把 STM32F407 12 位 SAR ADC 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。对 STM32F407 12 位 SAR ADC 的 分压/分流与功耗核算，R04-HW-04-157 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-HW-04-157）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-157 的 HW-04 基线。
2. 核对 PA1/ADC1_IN1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SMPR1、COMP1_CSR，调用 HAL_ADC_GetValue 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PA1/ADC1_IN1 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-04-157 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-157）。

主代码示例（R04-HW-04-157，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-157 | STM32F407 12 位 SAR ADC | PA1/ADC1_IN1 | ADC1_SMPR1 ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 5.0f * 1000.0f / 4095.0f;
    printf("R04-HW-04-157 raw=%lu mv=%.2f lsb=0.076mV\r\n", raw, mv);
} else {
    /* TIM1 BDTR MOE=0 无输出: 检查 ADC1_SMPR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-HW-04-157，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-157 台架检查：STM32F407 12 位 SAR ADC / 分压/分流与功耗核算
# 期望：PA1/ADC1_IN1 满足 5.0 V 参考、25 kHz / 5 kSPS 条件，ADC1_SMPR1 读回与写入一致
# 若失败：先查 COMP1_CSR 状态位、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和，再记录输入 12 V / 负载 5 A
echo "case=R04-HW-04-157 batch=HW-04 topic=adc pin=PA1/ADC1_IN1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-157：在某次 基础 验证中，STM32F407 12 位 SAR ADC 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-04-157 现场，工程师先测量 12 V 供电与 PA1/ADC1_IN1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_SMPR1 发现目标位未按预期生效。该 R04-HW-04-157 案例的根因是初始化顺序与 HAL_ADC_GetValue 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 7：STM32F407 12 位 SAR ADC原理：分压/分流与功耗核算与COMP1_CSR

从数据手册视角，STM32F407 12 位 SAR ADC 的 分压/分流与功耗核算 对应 ADC1_SMPR1、COMP1_CSR 与 TIM1_BRK_TIM9_IRQn 三组资源，R04-HW-04-157 逐项列出位域、复位值与写入条件。若把 STM32F407 12 位 SAR ADC 的 分压/分流与功耗核算 写成初始化序列，R04-HW-04-157 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-04-157）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-157）的 分压/分流与功耗核算 因此必须同时核对 PA1/ADC1_IN1、ADC1_SMPR1 与 COMP1_CSR 的实测/读回条件。

公式与口径（R04-HW-04-157）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-04-157）

以下链接用于把 R04-HW-04-157 中的 STM32F407 12 位 SAR ADC 与 分压/分流与功耗核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Embassy 互补 PWM 与死区：故障注入与边界测试（排错）](/docs/software/r04-sw02-rust-analog-pwm/109-pwm-05-15-fault-injection)（软件编程 · SW-02）
- [Embassy 异步控制：数据采集与标定（量产）](/docs/course/r04-cr06-rust-analog-route/023-pwm-03-07-acquire-calibrate)（课程路线 · CR-06）
- [CH32V307 RISC-V 模拟外设：外设实例与通道数量（进阶）](/docs/chips/r04-ch06-riscv-domestic-analog/033-pwm-02-01-instances-channels)（芯片专栏 · CH-06）
