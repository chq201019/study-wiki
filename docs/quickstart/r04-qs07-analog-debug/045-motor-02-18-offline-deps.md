---
category: quickstart
description: PWM 无输出排查的离线环境与依赖固定：面向 QS-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-060）。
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
title: PWM 无输出排查：离线环境与依赖固定
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 无输出排查：离线环境与依赖固定

> 一句话结论：先固定 PWM 无输出排查 的 PA7/TIM1_CH1N 与 TIM1_CR1 条件，再谈 离线环境与依赖固定；R04-QS-07-060 给出从接线到验收的完整路径。

## 知识点 1：先定边界：PWM 无输出排查的离线环境与依赖固定（R04-QS-07-060）

围绕 PWM 无输出排查 的 离线环境与依赖固定，R04-QS-07-060 把验收条件固定为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。R04-QS-07-060 将 PWM 无输出排查 的 离线环境与依赖固定 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-07-060 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-060 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CR1 读回与 86.4% 效率/误差目标同时成立（R04-QS-07-060）。

下表把 R04-QS-07-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_CR1 与 HRTIM_MCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 COMP_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；PVD 欠压复位 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-060 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：PWM 无输出排查的离线环境与依赖固定

面向后续维护，R04-QS-07-060 在文档中写明 TIM1_CR1 的敏感位、PA7/TIM1_CH1N 的复用冲突与 死区不足导致上下管直通 的恢复步骤，避免误改。在 R04-QS-07-060 的最终归档中，PWM 无输出排查 的 离线环境与依赖固定 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-07-060 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-060 已归档。
- [ ] 核对 R04-QS-07-060 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 HRTIM_MCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-QS-07-060 的 5 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-QS-07-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-060）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：异常定位：PWM 无输出排查的死区不足导致上下管直通

面对 PWM 无输出排查 的异常，R04-QS-07-060 按“供电 24 V→共地→参考/引脚复用→TIM1_CR1 配置→COMP_IRQn 计数→保护动作”六层排查。若 PWM 无输出排查 的 离线环境与依赖固定 只在带载时失败，R04-QS-07-060 会对比空载与 1 A 负载的 TIM1_CR1 读回、波形和温升差异。

R04-QS-07-060 的故障与错误索引：

| 症状/错误线索（R04-QS-07-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 HRTIM_MCR，量供电 24 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-060）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、死区不足导致上下管直通 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 4：公式与事实：PWM 无输出排查的离线环境与依赖固定

在 基础 场景，R04-QS-07-060 还把 PWM 无输出排查 的 离线环境与依赖固定 与温度联系起来：环境 25°C 下效率约 86.4%，温升 33°C 会改变基准与采样电阻。R04-QS-07-060 给出的 PWM 无输出排查 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 100 kSPS 与 5 kHz 核算。

平台事实（R04-QS-07-060）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 PWM 无输出排查（R04-QS-07-060）的 离线环境与依赖固定 因此必须同时核对 PA7/TIM1_CH1N、TIM1_CR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-QS-07-060）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：离线环境与依赖固定实操：PWM 无输出排查接线与初始化

执行 PWM 无输出排查 的 离线环境与依赖固定 时，R04-QS-07-060 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 PWM 无输出排查 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-07-060 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-07-060）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-060 的 QS-07 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、HRTIM_MCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-QS-07-060 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-060）。

主代码示例（R04-QS-07-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-07-060 | PWM 无输出排查 | PWM 5 kHz duty=40% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；死区不足导致上下管直通 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-07-060，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-060 台架检查：PWM 无输出排查 / 离线环境与依赖固定
# 期望：PA7/TIM1_CH1N 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、死区不足导致上下管直通 与 PVD 欠压复位，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-07-060 batch=QS-07 topic=motor pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-060：在某次 基础 验证中，PWM 无输出排查 出现“死区不足导致上下管直通”。在 R04-QS-07-060 现场，工程师先测量 24 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-QS-07-060 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 33°C。

## 知识点 6：PWM 无输出排查的离线环境与依赖固定数据表与误差

对 PWM 无输出排查 的效率测试，R04-QS-07-060 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/1 A 时，目标效率不低于 86.4%。检查 PWM 无输出排查 的 离线环境与依赖固定 时，R04-QS-07-060 用电流探头测 10 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-07-060 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-07-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 33°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-07-060）：calculated。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-060 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-060 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：PWM 无输出排查与相邻方案的对照

版本对照提醒（R04-QS-07-060）：PWM 无输出排查 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-07-060 中比较 PWM 无输出排查 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-07-060 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、COMP_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-060）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-QS-07-060 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 死区不足导致上下管直通 处理不变。

## 交叉链接（R04-QS-07-060）

以下链接用于把 R04-QS-07-060 中的 PWM 无输出排查 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S2 模拟与低功耗：中断/错误标志（安全）](/docs/chips/r04-ch02-esp-analog/016-pwm-06-06-irq-error-flags)（芯片专栏 · CH-02）
- [深化：看门狗复位定位：固件升级与量产部署（实战）](/docs/hardware/hw-10-deepen/002-shenhua-obj16-asp18)（硬件开发 · HW-10）
- [控制环 CPU 与栈水位：跨平台移植与抽象层（对照）](/docs/software/r04-sw06-realtime-rtos/026-motor-12-19-porting-abstraction)（软件编程 · SW-06）
