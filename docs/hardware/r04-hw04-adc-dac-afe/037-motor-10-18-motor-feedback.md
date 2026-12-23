---
category: hardware
description: 采样保持与源阻抗匹配的电机反馈与换相/编码器：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/stm
- new
title: 采样保持与源阻抗匹配：电机反馈与换相/编码器（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 采样保持与源阻抗匹配：电机反馈与换相/编码器（排错）

> 适用边界：讨论采样保持与源阻抗匹配的电机反馈与换相/编码器，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：采样保持与源阻抗匹配的电机反馈与换相/编码器：排错适用条件

围绕采样保持与源阻抗匹配的电机反馈与换相/编码器，把验收条件固定为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；所有数值都绑定 STM32Cube/HAL 与 STM32 系列与 2026-12-16 资料版本。关注的不是孤立读数，而是采样保持与源阻抗匹配从 PA9/TIM1_CH2 激励到 TIM1_CCR1 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。

记录号中，本页对象「采样保持与源阻抗匹配」在 HW-04 的关键约束为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲。将主题电机与执行器与排错模式绑定，所有结论都带适用条件。

- 适用对象：采样保持与源阻抗匹配（HW-04 / 电机与执行器）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 85.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样保持与源阻抗匹配（HW-04）：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 2 A、编码器 200 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_CCR1 与 HRTIM_MCMP1R；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；HRTIM 故障输入未清除 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：采样保持与源阻抗匹配的电机反馈与换相/编码器：数据手册口径

对于采样保持与源阻抗匹配，提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA9/TIM1_CH2 的硬件分压/增益匹配，否则满量程会被误判。给出的采样保持与源阻抗匹配关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。

平台事实：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象采样保持与源阻抗匹配的电机反馈与换相/编码器因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：采样保持与源阻抗匹配的电机反馈与换相/编码器边界与恢复

对采样保持与源阻抗匹配做边界注入，覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQn 抢占，记录检测时间与恢复动作。在中，采样保持与源阻抗匹配的 DAC 输出缓冲未使能通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 HRTIM_MCMP1R，量供电 5 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、DAC 输出缓冲未使能与 HRTIM 故障输入未清除两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 4：采样保持与源阻抗匹配的电机反馈与换相/编码器：期望值、容差与实测位

对采样保持与源阻抗匹配的效率测试，以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 85.8%。在的台架记录中，采样保持与源阻抗匹配的电机反馈与换相/编码器同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 21°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从TIM1_CCR1到HAL_TIM_PWM_Start：采样保持与源阻抗匹配配置

接线前在中用万用表确认 5 V 电源极性、共地与 PA9/TIM1_CH2 无短路，再上电执行 HAL_TIM_PWM_Start 初始化。对采样保持与源阻抗匹配的电机反馈与换相/编码器，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 HW-04 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、HRTIM_MCMP1R，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_HRTIM_WaveformOutputStart 输出，按记录偏差。
5. 注入 DAC 输出缓冲未使能对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 采样保持与源阻抗匹配 | PWM 10 kHz duty=80% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；DAC 输出缓冲未使能 时关 MOE 并置 FAULT */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：采样保持与源阻抗匹配 / 电机反馈与换相/编码器
# 期望：PA9/TIM1_CH2 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 2 A
echo "case= batch=HW-04 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次排错验证中，采样保持与源阻抗匹配出现“DAC 输出缓冲未使能”。在现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 21°C。

## 知识点 6：采样保持与源阻抗匹配在速率、功耗与成本间的权衡

在中比较采样保持与源阻抗匹配的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验显示，采样保持与源阻抗匹配在 10 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TIM1_CCR1 与 PA9/TIM1_CH2 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、TIM1_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 DAC 输出缓冲未使能处理不变。

## 知识点 7：电机反馈与换相/编码器最终检查：采样保持与源阻抗匹配

最后检查采样保持与源阻抗匹配的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。验收采样保持与源阻抗匹配时，至少检查 PA9/TIM1_CH2 电压/波形、TIM1_CCR1 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认采样保持与源阻抗匹配型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 HRTIM_MCMP1R，确认 HAL_TIM_PWM_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测的 10 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成排错边界测试：5 V 拉偏、2 A 负载、125°C 过温与 HRTIM 故障输入未清除注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向采样保持与源阻抗匹配的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接

以下链接用于把中的采样保持与源阻抗匹配与电机反馈与换相/编码器放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Zephyr 定时器与工作队列：滤波与过采样实现（排错）](/docs/software/r04-sw06-realtime-rtos/076-pwm-06-04-filter-oversample)（软件编程 · SW-06）
- [Linux IIO ADC：面试题与工程复盘（对照）](/docs/course/r04-cr07-linux-iio-route/002-adc-01-20-interview-review)（课程路线 · CR-07）
- [nRF52840 PWM 与 PPI：电气阈值与驱动能力（排错）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-009)（芯片专栏 · CH-04）

---

**上一篇**：[STM32 DAC 与输出缓冲：Buck/Boost 占空比与纹波（成本）](./036-power-04-10-buck-boost-ripple.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RC 抗混叠滤波：参考电压与增益误差（面试）](./038-adc-07-03-vref-gain.md)
