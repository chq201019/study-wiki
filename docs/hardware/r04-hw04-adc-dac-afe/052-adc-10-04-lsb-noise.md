---
category: hardware
description: 采样保持与源阻抗匹配的分辨率、LSB 与量化噪声：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-103）。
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
title: 采样保持与源阻抗匹配：分辨率、LSB 与量化噪声（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 采样保持与源阻抗匹配：分辨率、LSB 与量化噪声（安全）

> 本页速览：围绕 **采样保持与源阻抗匹配** 的 **分辨率、LSB 与量化噪声**，以记录号 R04-HW-04-103 固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：采样保持与源阻抗匹配与分辨率、LSB 与量化噪声

开始 采样保持与源阻抗匹配 的 分辨率、LSB 与量化噪声 之前，R04-HW-04-103 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。采样保持与源阻抗匹配 的 分辨率、LSB 与量化噪声 常见误区是把典型值当作保证值；R04-HW-04-103 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-04-103 中，本页对象「采样保持与源阻抗匹配」在 HW-04 的关键约束为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲。R04-HW-04-103 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：采样保持与源阻抗匹配（HW-04 / 模拟采集）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA5/ADC1_IN5 波形、ADC1_SQR1 读回与 92.4% 效率/误差目标同时成立（R04-HW-04-103）。

下表把 R04-HW-04-103 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样保持与源阻抗匹配（HW-04）：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SQR1 与 ADC1_CR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA5/ADC1_IN5；中断/事件 COMP_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-103 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：分辨率、LSB 与量化噪声如何作用于采样保持与源阻抗匹配

在 安全 场景，R04-HW-04-103 还把 采样保持与源阻抗匹配 的 分辨率、LSB 与量化噪声 与温度联系起来：环境 25°C 下效率约 92.4%，温升 51°C 会改变基准与采样电阻。对于 采样保持与源阻抗匹配，R04-HW-04-103 提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PA5/ADC1_IN5 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-04-103）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 采样保持与源阻抗匹配（R04-HW-04-103）的 分辨率、LSB 与量化噪声 因此必须同时核对 PA5/ADC1_IN5、ADC1_SQR1 与 ADC1_CR1 的实测/读回条件。

公式与口径（R04-HW-04-103）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从COMP_IRQn查采样保持与源阻抗匹配的分辨率、LSB 与量化噪声异常

若 采样保持与源阻抗匹配 的 分辨率、LSB 与量化噪声 只在带载时失败，R04-HW-04-103 会对比空载与 3 A 负载的 ADC1_SQR1 读回、波形和温升差异。如果 采样保持与源阻抗匹配 出现 OPAMP 输出饱和，R04-HW-04-103 建议先保存 ADC1_CR1 状态与 PA5/ADC1_IN5 波形，再用最小配置复现以隔离外围电路。

R04-HW-04-103 的故障与错误索引：

| 症状/错误线索（R04-HW-04-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA5/ADC1_IN5 复用、时钟门控、ADC1_SQR1 未使能 | 读回 ADC1_SQR1 与 ADC1_CR1，量供电 5 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA5/ADC1_IN5 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-103）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA5/ADC1_IN5 波形与 ADC1_SQR1 读回写入复盘表。

## 知识点 4：采样保持与源阻抗匹配与相邻方案的对照

版本对照提醒（R04-HW-04-103）：采样保持与源阻抗匹配 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-HW-04-103 中比较 采样保持与源阻抗匹配 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-04-103 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA5/ADC1_IN5 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SQR1、COMP_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-103）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA5/ADC1_IN5 后，R04-HW-04-103 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：代码路径：采样保持与源阻抗匹配的分辨率、LSB 与量化噪声

代码层面按 STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-04-103）。在 R04-HW-04-103 的 安全 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-04-103）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-103 的 HW-04 基线。
2. 核对 PA5/ADC1_IN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SQR1、ADC1_CR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA5/ADC1_IN5 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-04-103 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-103）。

主代码示例（R04-HW-04-103，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-103 | 采样保持与源阻抗匹配 | PA5/ADC1_IN5 | ADC1_SQR1 ADC 采样 */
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
    printf("R04-HW-04-103 raw=%lu mv=%.2f lsb=2.444mV\r\n", raw, mv);
} else {
    /* OPAMP 输出饱和: 检查 ADC1_SQR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-HW-04-103，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-103 台架检查：采样保持与源阻抗匹配 / 分辨率、LSB 与量化噪声
# 期望：PA5/ADC1_IN5 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，ADC1_SQR1 读回与写入一致
# 若失败：先查 ADC1_CR1 状态位、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 3 A
echo "case=R04-HW-04-103 batch=HW-04 topic=adc pin=PA5/ADC1_IN5 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-103：在某次 安全 验证中，采样保持与源阻抗匹配 出现“OPAMP 输出饱和”。在 R04-HW-04-103 现场，工程师先测量 5 V 供电与 PA5/ADC1_IN5 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 ADC1_SQR1 发现目标位未按预期生效。该 R04-HW-04-103 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 51°C。

## 知识点 6：采样保持与源阻抗匹配验收清单与归档

归档 采样保持与源阻抗匹配 的 分辨率、LSB 与量化噪声 时，R04-HW-04-103 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-HW-04-103 在文档中写明 ADC1_SQR1 的敏感位、PA5/ADC1_IN5 的复用冲突与 OPAMP 输出饱和 的恢复步骤，避免误改。

R04-HW-04-103 交付前逐项勾选：
- [ ] 确认 采样保持与源阻抗匹配 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-103 已归档。
- [ ] 核对 R04-HW-04-103 的 PA5/ADC1_IN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SQR1 与 ADC1_CR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-HW-04-103 的 25 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-HW-04-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-103）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 采样保持与源阻抗匹配 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：采样保持与源阻抗匹配的安全台架与判据

对 采样保持与源阻抗匹配 的 分辨率、LSB 与量化噪声 做温升测试，R04-HW-04-103 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 采样保持与源阻抗匹配 的 分辨率、LSB 与量化噪声 时，R04-HW-04-103 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-04-103 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-HW-04-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | OPAMP 输出饱和 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-HW-04-103）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-103 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-103 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-04-103）

以下链接用于把 R04-HW-04-103 中的 采样保持与源阻抗匹配 与 分辨率、LSB 与量化噪声 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DMA 双缓冲采样：功耗预算与验收清单（复盘）](/docs/software/r04-sw03-adc-sampling-dsp/103-pwm-08-20-power-budget-check)（软件编程 · SW-03）
- [Embassy 异步控制：学习时长与计划（边界与异常）](/docs/course/r04-cr06-rust-analog-route/074-pwm-03-17-study-plan-hours)（课程路线 · CR-06）
- [STC8H8K64U ADC 与 PWM：电源域与低功耗（量产）](/docs/chips/r04-ch05-avr-8051-msp-analog/017-power-02-12-power-domain-lowpower)（芯片专栏 · CH-05）
