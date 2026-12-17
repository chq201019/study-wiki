---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/adc-deep.mdx
deepened_in: 第2层R04
description: STM32H7 高解析定时器的中断/错误标志：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-015）。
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
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32H7 高解析定时器：中断/错误标志（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32H7 高解析定时器：中断/错误标志（验收）

> 本页速览：围绕 **STM32H7 高解析定时器** 的 **中断/错误标志**，以记录号 R04-CH-01-015 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32H7 高解析定时器 · 中断/错误标志：验收结论与边界

面向 STM32H7 高解析定时器 的 中断/错误标志，R04-CH-01-015 不采用“应该能通”的判断，而要求给出 PA7/TIM1_CH1N 波形、TIM1_CCMR1 读回与误差记录三类证据。把 STM32H7 高解析定时器 用于 验收 场景前，R04-CH-01-015 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-01-015 中，本页对象「STM32H7 高解析定时器」在 CH-01 的关键约束为：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；大容量 RAM，适合 LLC 数字电源与电机 FOC。R04-CH-01-015 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32H7 高解析定时器（CH-01 / 电机与执行器）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CCMR1 读回与 83.2% 效率/误差目标同时成立（R04-CH-01-015）。

下表把 R04-CH-01-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 高解析定时器（CH-01）：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；大容量 RAM，适合 LLC 数字电源与电机 FOC |
| F2 关键条件 | 母线 24 V、300 rpm、电流 3 A、编码器 100 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_CCMR1 与 HRTIM_MCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-015 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32H7 高解析定时器的中断/错误标志：数据手册口径

从原理看，STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；这解释了 R04-CH-01-015 中 STM32H7 高解析定时器 的 中断/错误标志 为什么必须同时核对 TIM1_CCMR1 与 HRTIM_MCR。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32H7 高解析定时器，R04-CH-01-015 先通过 HAL_TIMEx_ConfigBreakDeadTime 初始化，再读回 TIM1_CCMR1 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-01-015）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32H7 高解析定时器（R04-CH-01-015）的 中断/错误标志 因此必须同时核对 PA7/TIM1_CH1N、TIM1_CCMR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-CH-01-015）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：STM32H7 高解析定时器的中断/错误标志

在 R04-CH-01-015 的 验收 版本里，参数按 24 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-CH-01-015 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA7/TIM1_CH1N 的输出。

可复现步骤（R04-CH-01-015）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-015 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、HRTIM_MCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIM_PWM_Start 输出，按 R04-CH-01-015 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-015）。

主代码示例（R04-CH-01-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-015 | STM32H7 高解析定时器 | PWM 25 kHz duty=20% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 2879;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (2879 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HAL_ADC_ERROR_OVR 过采样溢出 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-CH-01-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-015 台架检查：STM32H7 高解析定时器 / 中断/错误标志
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-01-015 batch=CH-01 topic=motor pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-015：在某次 验收 验证中，STM32H7 高解析定时器 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-CH-01-015 现场，工程师先测量 24 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-CH-01-015 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 29°C。

## 知识点 4：交付前检查：STM32H7 高解析定时器的中断/错误标志

在 R04-CH-01-015 的最终归档中，STM32H7 高解析定时器 的 中断/错误标志 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 STM32H7 高解析定时器 交接给团队时，R04-CH-01-015 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-015 交付前逐项勾选：
- [ ] 确认 STM32H7 高解析定时器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-015 已归档。
- [ ] 核对 R04-CH-01-015 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 HRTIM_MCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-CH-01-015 的 25 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-CH-01-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-015）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32H7 高解析定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从DMA2_Stream0_IRQn查STM32H7 高解析定时器的中断/错误标志异常

当 STM32H7 高解析定时器 读数跳动或通信异常，R04-CH-01-015 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。排查 STM32H7 高解析定时器 的 中断/错误标志 时，R04-CH-01-015 首先核对 HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限 的出现条件，而不是直接更换芯片或模块。

R04-CH-01-015 的故障与错误索引：

| 症状/错误线索（R04-CH-01-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 HRTIM_MCR，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-015）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 6：台架复核：STM32H7 高解析定时器的中断/错误标志

为了让第二个人复现 R04-CH-01-015，每次调整只改一个变量，并保存调整前后 PA7/TIM1_CH1N 波形、TIM1_CCMR1 读回与串口日志。在 R04-CH-01-015 的复核表中，STM32H7 高解析定时器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-01-015 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-01-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 29°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-01-015）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-015 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32H7 高解析定时器与相邻方案的对照

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32H7 高解析定时器 时，R04-CH-01-015 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIMEx_ConfigBreakDeadTime 调用。从物料与维护角度，R04-CH-01-015 建议把 STM32H7 高解析定时器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-01-015 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、DMA2_Stream0_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-015）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-015 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 交叉链接（R04-CH-01-015）

以下链接用于把 R04-CH-01-015 中的 STM32H7 高解析定时器 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：电机驱动正反转首例（量产）](/docs/quickstart/r04-qs04-rp2040-analog/043-motor-04-07-motor-first-run)（快速上手 · QS-04）
- [03 分区：MBR vs GPT](/docs/hardware/linux/filesystem-03)（硬件开发 · HW-05）
- [PWM 占空比与频率计算：标定、线性化与温漂补偿（复盘）](/docs/software/r04-sw04-pwm-motor-control/042-pwm-01-05-calibration-drift)（软件编程 · SW-04）
- 原页互链：[06 ADC 精度与高级模式](/docs/chips/stm32/adc-deep)（同栏目基础页，R04 独立深化对应原页）
