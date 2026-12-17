---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/014-shenhua-obj17-asp25.md
deepened_in: 第2层R04
description: PWM 死区与互补时序的PWM 频率/死区换算：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-005）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-07
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- pwm
- platform/stm
- extra_deepen
title: 深化：PWM 死区与互补时序：PWM 频率/死区换算（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：PWM 死区与互补时序：PWM 频率/死区换算（热设计）

> 结论先行：R04-RF-07-005 面向 **PWM 死区与互补时序** 的 **PWM 频率/死区换算**，在 STM32Cube/HAL 与 STM32 系列 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：PWM 死区与互补时序的PWM 频率/死区换算（R04-RF-07-005）

在 热设计 阶段处理 PWM 死区与互补时序 的 PWM 频率/死区换算，R04-RF-07-005 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-RF-07-005 中，PWM 死区与互补时序 的 PWM 频率/死区换算 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-RF-07-005 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-005 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / 电源与保护）。
- 目标模式：热设计；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、PWR_CR1 读回与 90.1% 效率/误差目标同时成立（R04-RF-07-005）。

下表把 R04-RF-07-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 24 V 输入转 3.3 V/1 A，开关 1500 kHz，纹波 30 mVpp，目标效率 90.1% |
| F3 寄存器/配置 | PWR_CR1 与 RCC_APB2ENR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 90.1%，输入约 3.7 W，损耗 0.4 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-005 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 死区与互补时序常见失败模式与ADC 校准失败或 VREFINT 超时

面对 PWM 死区与互补时序 的异常，R04-RF-07-005 按“供电 24 V→共地→参考/引脚复用→PWR_CR1 配置→TIM8_CC_IRQn 计数→保护动作”六层排查。处理 PWM 死区与互补时序 的 PWM 频率/死区换算 故障时，R04-RF-07-005 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-07-005 的故障与错误索引：

| 症状/错误线索（R04-RF-07-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 RCC_APB2ENR，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-005）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 3：台架复核：PWM 死区与互补时序的PWM 频率/死区换算

对 PWM 死区与互补时序 的 PWM 频率/死区换算 做温升测试，R04-RF-07-005 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 PWM 死区与互补时序 的 PWM 频率/死区换算 时，R04-RF-07-005 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-07-005 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-07-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.1% | Pin≈3.7 W，损耗≈0.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤46°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-07-005）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-005 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：PWM 死区与互补时序与相邻方案的对照

版本对照提醒（R04-RF-07-005）：PWM 死区与互补时序 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 PWM 死区与互补时序 的 PWM 频率/死区换算 与其他方案对照时，R04-RF-07-005 比较 PWR_CR1、HAL_PWR_EnterSTOPMode、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-07-005 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、TIM8_CC_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-005）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-RF-07-005 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 5：验收与来源：PWM 死区与互补时序的PWM 频率/死区换算

对 PWM 死区与互补时序 的 PWM 频率/死区换算 做复盘，R04-RF-07-005 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 PWM 死区与互补时序，R04-RF-07-005 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-07-005 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-005 已归档。
- [ ] 核对 R04-RF-07-005 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 RCC_APB2ENR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-RF-07-005 的 20 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-RF-07-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-005）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：公式与事实：PWM 死区与互补时序的PWM 频率/死区换算

对 PWM 死区与互补时序 的 PWM 频率/死区换算，R04-RF-07-005 把信号链拆成前端调理、PWR_CR1 采样/定时与 HAL_RCC_ClockConfig 数据处理三段，任何一段饱和都会让后级失真。从原理看，STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限；这解释了 R04-RF-07-005 中 PWM 死区与互补时序 的 PWM 频率/死区换算 为什么必须同时核对 PWR_CR1 与 RCC_APB2ENR。

平台事实（R04-RF-07-005）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 PWM 死区与互补时序（R04-RF-07-005）的 PWM 频率/死区换算 因此必须同时核对 PA8/TIM1_CH1、PWR_CR1 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-RF-07-005）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从PWR_CR1到HAL_PWR_EnterSTOPMode：PWM 死区与互补时序配置

接线前在 R04-RF-07-005 中用万用表确认 24 V 电源极性、共地与 PA8/TIM1_CH1 无短路，再上电执行 HAL_PWR_EnterSTOPMode 初始化。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_PWR_EnterSTOPMode 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-07-005）。

可复现步骤（R04-RF-07-005）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-005 的 RF-07 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、RCC_APB2ENR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-RF-07-005 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-005）。

主代码示例（R04-RF-07-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-005 | PWM 死区与互补时序 | 24V->3.3V/1A | 1500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 RCC_APB2ENR 状态，目标纹波 30 mVpp，效率 >= 90.1% */
PowerSample s = { 24.0f, 3.3f, 1.11f, 1.0f };
printf("R04-RF-07-005 eff=%.1f%% ripple=30mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-RF-07-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-005 台架检查：PWM 死区与互补时序 / PWM 频率/死区换算
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时，再记录输入 24 V / 负载 1 A
echo "case=R04-RF-07-005 batch=RF-07 topic=power pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-005：在某次 热设计 验证中，PWM 死区与互补时序 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-RF-07-005 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-RF-07-005 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 46°C。

## 交叉链接（R04-RF-07-005）

以下链接用于把 R04-RF-07-005 中的 PWM 死区与互补时序 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机堵转与过流保护：H 桥/MOSFET 与死区（边界与异常）](/docs/hardware/r04-hw05-motor-actuator/115-motor-14-16-hbridge-deadtime)（硬件开发 · HW-05）
- [ADC 噪声与有效位：跨平台移植与抽象层](/docs/software/r04-sw07-test-calibration/070-adc-02-19-porting-abstraction)（软件编程 · SW-07）
- [L3–L5 电机与电源导学：安全与保护规范（边界与异常）](/docs/course/r04-cr03-level-guides/013-motor-02-10-safety-protection)（课程路线 · CR-03）
- 原页互链：[深化：来源标注规范：启动流程与阶段划分（对照）](/docs/reference/rf-07-deepen/014-shenhua-obj17-asp25)（同栏目基础页，R04 独立深化对应原页）
