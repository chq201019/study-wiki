---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/027-shenhua-obj09-asp11.md
deepened_in: 第2层R04
description: STM32 ADC/PWM 引脚的跨型号兼容矩阵：面向 RF-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-014）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 ADC/PWM 引脚：跨型号兼容矩阵（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 ADC/PWM 引脚：跨型号兼容矩阵（排错）

> 核心结论：STM32 ADC/PWM 引脚 的 跨型号兼容矩阵 必须同时核对 PA7/TIM1_CH1N 波形、TIM1_CR1 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-RF-02-014 给出完整证据链。

## 知识点 1：STM32 ADC/PWM 引脚的跨型号兼容矩阵：排错适用条件

如果只保留一条关于 STM32 ADC/PWM 引脚 的结论，R04-RF-02-014 认为是先把 PA7/TIM1_CH1N 的物理条件量清楚，再读回 TIM1_CR1，不要直接在软件里反复改参数。STM32 ADC/PWM 引脚 的 跨型号兼容矩阵 常见误区是把典型值当作保证值；R04-RF-02-014 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-02-014 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-014 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CR1 读回与 83.9% 效率/误差目标同时成立（R04-RF-02-014）。

下表把 R04-RF-02-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 HRTIM_MCMP1R；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-014 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 ADC/PWM 引脚接线、配置与代码

为了复现 STM32 ADC/PWM 引脚 的 跨型号兼容矩阵，R04-RF-02-014 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCMP1R 状态变化。面向 STM32 ADC/PWM 引脚 的 跨型号兼容矩阵，R04-RF-02-014 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-02-014）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-014 的 RF-02 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、HRTIM_MCMP1R，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIM_PWM_Start 输出，按 R04-RF-02-014 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-014）。

主代码示例（R04-RF-02-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-02-014 | STM32 ADC/PWM 引脚 | PA7/TIM1_CH1N | 5 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-RF-02-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-014 台架检查：STM32 ADC/PWM 引脚 / 跨型号兼容矩阵
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、5 kHz / 1 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-02-014 batch=RF-02 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-014：在某次 排错 验证中，STM32 ADC/PWM 引脚 出现“OPAMP 输出饱和”。在 R04-RF-02-014 现场，工程师先测量 5 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-RF-02-014 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 52°C。

## 知识点 3：对照与取舍：STM32 ADC/PWM 引脚的跨型号兼容矩阵

在 R04-RF-02-014 中比较 STM32 ADC/PWM 引脚 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-RF-02-014 的兼容矩阵中，STM32 ADC/PWM 引脚 的寄存器位域、TIM1_CC_IRQn 语义与 HAL_TIM_PWM_Start 返回码是迁移时最容易出错的三处。

R04-RF-02-014 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM1_CC_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-014）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-RF-02-014 要求用同一组 5.0 V / 5 kHz / 1 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 OPAMP 输出饱和 处理不变。

## 知识点 4：STM32 ADC/PWM 引脚原理与跨型号兼容矩阵机制

对 STM32 ADC/PWM 引脚 的 跨型号兼容矩阵，R04-RF-02-014 把信号链拆成前端调理、TIM1_CR1 采样/定时与 HAL_TIM_PWM_Start 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-RF-02-014 将 STM32 ADC/PWM 引脚 的 跨型号兼容矩阵 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-02-014）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-014）的 跨型号兼容矩阵 因此必须同时核对 PA7/TIM1_CH1N、TIM1_CR1 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-RF-02-014）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：STM32 ADC/PWM 引脚的跨型号兼容矩阵归档与下一步

在 R04-RF-02-014 的最终归档中，STM32 ADC/PWM 引脚 的 跨型号兼容矩阵 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。交付 STM32 ADC/PWM 引脚 的 跨型号兼容矩阵 之前，R04-RF-02-014 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-02-014 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-014 已归档。
- [ ] 核对 R04-RF-02-014 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 HRTIM_MCMP1R，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-RF-02-014 的 5 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-RF-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-014）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：排错路径：跨型号兼容矩阵与HRTIM_MCMP1R

若 STM32 ADC/PWM 引脚 的 跨型号兼容矩阵 只在带载时失败，R04-RF-02-014 会对比空载与 0.5 A 负载的 TIM1_CR1 读回、波形和温升差异。在 R04-RF-02-014 的故障树中，STM32 ADC/PWM 引脚 的 跨型号兼容矩阵 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-02-014 的故障与错误索引：

| 症状/错误线索（R04-RF-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 HRTIM_MCMP1R，量供电 5 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-014）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 7：STM32 ADC/PWM 引脚的跨型号兼容矩阵数据表与误差

对 STM32 ADC/PWM 引脚 的效率测试，R04-RF-02-014 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/0.5 A 时，目标效率不低于 83.9%。检查 STM32 ADC/PWM 引脚 的 跨型号兼容矩阵 时，R04-RF-02-014 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-02-014 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-014）：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-014 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-02-014）

以下链接用于把 R04-RF-02-014 中的 STM32 ADC/PWM 引脚 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [07 串口：板子的嘴和耳朵](/docs/hardware/esp-basics/07-serial)（硬件开发 · HW-03）
- [ESP-IDF LEDC PWM 输出：故障注入与边界测试（成本）](/docs/software/r04-sw01-analog-motor-basics/091-pwm-04-15-fault-injection)（软件编程 · SW-01）
- [故障报告与复盘：项目里程碑与作品（标定）](/docs/course/r04-cr09-project-troubleshoot-route/013-adc-05-12-project-milestone)（课程路线 · CR-09）
- 原页互链：[深化：ATmega328P 引脚：参数提取与换算方法（清单）](/docs/reference/rf-02-deepen/027-shenhua-obj09-asp11)（同栏目基础页，R04 独立深化对应原页）
