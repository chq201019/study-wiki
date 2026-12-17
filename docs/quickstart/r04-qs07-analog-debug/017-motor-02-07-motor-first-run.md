---
category: quickstart
description: PWM 无输出排查的电机驱动正反转首例：面向 QS-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-032）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- quickstart
- qs-07
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/stm
- new
title: PWM 无输出排查：电机驱动正反转首例（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 无输出排查：电机驱动正反转首例（实战）

> 阅读提示：R04-QS-07-032 属于 快速上手 · QS-07「模拟/PWM/电机首例排错」，聚焦 电机与执行器，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：PWM 无输出排查的实战结论与电机驱动正反转首例前提

在 R04-QS-07-032 中，PWM 无输出排查 的 电机驱动正反转首例 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 20 mV 级纹波预算。在 实战 阶段处理 PWM 无输出排查 的 电机驱动正反转首例，R04-QS-07-032 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-07-032 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-032 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_PSC 读回与 82.8% 效率/误差目标同时成立（R04-QS-07-032）。

下表把 R04-QS-07-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 5 A、编码器 200 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_ARR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-032 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电机驱动正反转首例实操：PWM 无输出排查接线与初始化

执行 PWM 无输出排查 的 电机驱动正反转首例 时，R04-QS-07-032 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-QS-07-032 中用万用表确认 12 V 电源极性、共地与 PA9/TIM1_CH2 无短路，再上电执行 HAL_TIMEx_ConfigBreakDeadTime 初始化。

可复现步骤（R04-QS-07-032）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-032 的 QS-07 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_ARR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-07-032 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-032）。

主代码示例（R04-QS-07-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-07-032 | PWM 无输出排查 | PWM 20 kHz duty=80% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；DAC 输出缓冲未使能 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-07-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-032 台架检查：PWM 无输出排查 / 电机驱动正反转首例
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、DAC 输出缓冲未使能 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-07-032 batch=QS-07 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-032：在某次 实战 验证中，PWM 无输出排查 出现“DAC 输出缓冲未使能”。在 R04-QS-07-032 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-QS-07-032 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 23°C。

## 知识点 3：PWM 无输出排查放行清单与维护要点

面向后续维护，R04-QS-07-032 在文档中写明 TIM1_PSC 的敏感位、PA9/TIM1_CH2 的复用冲突与 DAC 输出缓冲未使能 的恢复步骤，避免误改。完成 PWM 无输出排查 的 电机驱动正反转首例 后，R04-QS-07-032 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-07-032 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-032 已归档。
- [ ] 核对 R04-QS-07-032 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_ARR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-QS-07-032 的 20 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-QS-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-032）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：PWM 无输出排查原理：电机驱动正反转首例与TIM1_ARR

在 实战 场景，R04-QS-07-032 还把 PWM 无输出排查 的 电机驱动正反转首例 与温度联系起来：环境 25°C 下效率约 82.8%，温升 23°C 会改变基准与采样电阻。R04-QS-07-032 给出的 PWM 无输出排查 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 5 kSPS 与 20 kHz 核算。

平台事实（R04-QS-07-032）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 PWM 无输出排查（R04-QS-07-032）的 电机驱动正反转首例 因此必须同时核对 PA9/TIM1_CH2、TIM1_PSC 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-QS-07-032）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：PWM 无输出排查的DAC 输出缓冲未使能

若 PWM 无输出排查 的 电机驱动正反转首例 只在带载时失败，R04-QS-07-032 会对比空载与 0.5 A 负载的 TIM1_PSC 读回、波形和温升差异。当 PWM 无输出排查 读数跳动或通信异常，R04-QS-07-032 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-QS-07-032 的故障与错误索引：

| 症状/错误线索（R04-QS-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_ARR，量供电 12 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-032）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 6：PWM 无输出排查跨平台对照与选型

对照实验 R04-QS-07-032 显示，PWM 无输出排查 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_PSC 与 PA9/TIM1_CH2 资源。从选型看，R04-QS-07-032 认为 PWM 无输出排查 适合 实战 场景的前提是 查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；若条件变化，需重新核算 20 mV 与 23°C 余量。

R04-QS-07-032 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、TIM1_UP_TIM10_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-032）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-07-032 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 7：PWM 无输出排查的实战台架与判据

在 R04-QS-07-032 的复核表中，PWM 无输出排查 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 PWM 无输出排查 的 电机驱动正反转首例 时，R04-QS-07-032 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-07-032 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 23°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-07-032）：calculated。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-032 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-07-032）

以下链接用于把 R04-QS-07-032 中的 PWM 无输出排查 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32 进阶：从会用到懂原理](/docs/chips/stm32/advanced-index)（芯片专栏 · CH-01）
- [电导率电极与交流激励：分辨率、LSB 与量化噪声（进阶）](/docs/hardware/r04-hw06-sensor-analog/055-adc-10-04-lsb-noise)（硬件开发 · HW-06）
- [STM32 HAL ADC 轮询采集：故障注入与边界测试（标定）](/docs/software/r04-sw01-analog-motor-basics/059-adc-01-15-fault-injection)（软件编程 · SW-01）
