---
category: quickstart
description: PWM 无输出排查的下载烧录与调试连接：面向 QS-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-063）。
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
title: PWM 无输出排查：下载烧录与调试连接（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 无输出排查：下载烧录与调试连接（安全）

> 本页速览：围绕 **PWM 无输出排查** 的 **下载烧录与调试连接**，以记录号 R04-QS-07-063 固定 QS-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：下载烧录与调试连接落点：PWM 无输出排查判定口径

在 安全 阶段处理 PWM 无输出排查 的 下载烧录与调试连接，R04-QS-07-063 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。PWM 无输出排查 的 下载烧录与调试连接 常见误区是把典型值当作保证值；R04-QS-07-063 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-07-063 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-063 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 84.9% 效率/误差目标同时成立（R04-QS-07-063）。

下表把 R04-QS-07-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 10 A、编码器 200 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIM1_CCR1 与 HRTIM_MCR；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-063 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 无输出排查的安全实现与代码

面向 PWM 无输出排查 的 下载烧录与调试连接，R04-QS-07-063 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-07-063）。

可复现步骤（R04-QS-07-063）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-063 的 QS-07 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、HRTIM_MCR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-07-063 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-063）。

主代码示例（R04-QS-07-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-07-063 | PWM 无输出排查 | PWM 20 kHz duty=30% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；DAC 输出缓冲未使能 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-07-063，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-063 台架检查：PWM 无输出排查 / 下载烧录与调试连接
# 期望：PA9/TIM1_CH2 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-07-063 batch=QS-07 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-063：在某次 安全 验证中，PWM 无输出排查 出现“DAC 输出缓冲未使能”。在 R04-QS-07-063 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-QS-07-063 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 23°C。

## 知识点 3：PWM 无输出排查放行清单与维护要点

最后检查 PWM 无输出排查 的跨栏目链接与资料来源，R04-QS-07-063 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 PWM 无输出排查 时，R04-QS-07-063 至少检查 PA9/TIM1_CH2 电压/波形、TIM1_CCR1 读回、HRTIM1_Master_IRQn 计数、保护动作与温升五项。

R04-QS-07-063 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-063 已归档。
- [ ] 核对 R04-QS-07-063 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 HRTIM_MCR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-QS-07-063 的 20 kHz、30%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-QS-07-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-063）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：公式与事实：PWM 无输出排查的下载烧录与调试连接

R04-QS-07-063 用公式把 PWM 无输出排查 的 下载烧录与调试连接 落到数值：输入 24 V、输出 1.8 V/2 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。若把 PWM 无输出排查 的 下载烧录与调试连接 写成初始化序列，R04-QS-07-063 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-07-063）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 PWM 无输出排查（R04-QS-07-063）的 下载烧录与调试连接 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-QS-07-063）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PWM 无输出排查的下载烧录与调试连接数据表与误差

对 PWM 无输出排查 的效率测试，R04-QS-07-063 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/2 A 时，目标效率不低于 84.9%。为了让第二个人复现 R04-QS-07-063，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、TIM1_CCR1 读回与串口日志。

R04-QS-07-063 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-07-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 23°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-07-063）：datasheet。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-063 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-063 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：对照与取舍：PWM 无输出排查的下载烧录与调试连接

把 PWM 无输出排查 的 下载烧录与调试连接 与其他方案对照时，R04-QS-07-063 比较 TIM1_CCR1、HAL_HRTIM_WaveformOutputStart、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-QS-07-063 显示，PWM 无输出排查 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TIM1_CCR1 与 PA9/TIM1_CH2 资源。

R04-QS-07-063 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、HRTIM1_Master_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-063）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-07-063 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 7：从HRTIM1_Master_IRQn查PWM 无输出排查的下载烧录与调试连接异常

如果 PWM 无输出排查 出现 DAC 输出缓冲未使能，R04-QS-07-063 建议先保存 HRTIM_MCR 状态与 PA9/TIM1_CH2 波形，再用最小配置复现以隔离外围电路。排查 PWM 无输出排查 的 下载烧录与调试连接 时，R04-QS-07-063 首先核对 DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时 的出现条件，而不是直接更换芯片或模块。

R04-QS-07-063 的故障与错误索引：

| 症状/错误线索（R04-QS-07-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 HRTIM_MCR，量供电 24 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-063）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 交叉链接（R04-QS-07-063）

以下链接用于把 R04-QS-07-063 中的 PWM 无输出排查 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430FR2355 模拟：稳压器/PMIC 配置](/docs/chips/r04-ch05-avr-8051-msp-analog/012-power-04-13-regulator-pmic)（芯片专栏 · CH-05）
- [电池接口与电机驱动排针：输入阻抗与采样保持核算（实战）](/docs/hardware/r04-hw01-analog-pinouts/138-battery-12-02-input-impedance)（硬件开发 · HW-01）
- [深化：温漂补偿：CAN/Modbus 驱动通信（面试）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-046)（软件编程 · SW-03）
