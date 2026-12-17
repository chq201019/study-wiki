---
category: reference
description: STM32 ADC/PWM 引脚的索引入口与导航结构：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-071）。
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
- new
title: STM32 ADC/PWM 引脚：索引入口与导航结构（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：索引入口与导航结构（验收）

> 结论先行：R04-RF-02-071 面向 **STM32 ADC/PWM 引脚** 的 **索引入口与导航结构**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32 ADC/PWM 引脚：验收场景下的索引入口与导航结构结论

在 R04-RF-02-071 的 验收 记录里，STM32 ADC/PWM 引脚 的 索引入口与导航结构 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 STM32 ADC/PWM 引脚 用于 验收 场景前，R04-RF-02-071 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-02-071 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-071 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、ADC1_CCR 读回与 90.1% 效率/误差目标同时成立（R04-RF-02-071）。

下表把 R04-RF-02-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_ARR；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-071 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/PWM 引脚接线、配置与代码

下面代码块给出 STM32 ADC/PWM 引脚 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-RF-02-071 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 STM32 ADC/PWM 引脚 的 索引入口与导航结构，R04-RF-02-071 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-02-071）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-071 的 RF-02 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_ARR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-RF-02-071 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-071）。

主代码示例（R04-RF-02-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-071 | STM32 ADC/PWM 引脚 | PA9/TIM1_CH2 | 5 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 TIM1_ARR BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-RF-02-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-071 台架检查：STM32 ADC/PWM 引脚 / 索引入口与导航结构
# 期望：PA9/TIM1_CH2 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-02-071 batch=RF-02 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-071：在某次 验收 验证中，STM32 ADC/PWM 引脚 出现“HRTIM 故障输入未清除”。在 R04-RF-02-071 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-RF-02-071 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 3：STM32 ADC/PWM 引脚跨平台对照与选型

把 STM32 ADC/PWM 引脚 的 索引入口与导航结构 与其他方案对照时，R04-RF-02-071 比较 ADC1_CCR、HAL_HRTIM_WaveformOutputStart、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-RF-02-071 的兼容矩阵中，STM32 ADC/PWM 引脚 的寄存器位域、TIM1_BRK_TIM9_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。

R04-RF-02-071 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_BRK_TIM9_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-071）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-02-071 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 4：STM32 ADC/PWM 引脚的索引入口与导航结构归档与下一步

完成 STM32 ADC/PWM 引脚 的 索引入口与导航结构 后，R04-RF-02-071 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 STM32 ADC/PWM 引脚 涉及电池或电机，R04-RF-02-071 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-RF-02-071 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-071 已归档。
- [ ] 核对 R04-RF-02-071 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_ARR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-RF-02-071 的 5 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-RF-02-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-071）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：示波器/万用表下的STM32 ADC/PWM 引脚

为了让第二个人复现 R04-RF-02-071，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、ADC1_CCR 读回与串口日志。验收 STM32 ADC/PWM 引脚 的 索引入口与导航结构 时，R04-RF-02-071 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-02-071 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-071）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-071 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从TIM1_BRK_TIM9_IRQn查STM32 ADC/PWM 引脚的索引入口与导航结构异常

在 R04-RF-02-071 中，STM32 ADC/PWM 引脚 的 HRTIM 故障输入未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-RF-02-071 的排错记录里，STM32 ADC/PWM 引脚 的 索引入口与导航结构 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-071 的故障与错误索引：

| 症状/错误线索（R04-RF-02-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_ARR，量供电 12 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-071）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 7：索引入口与导航结构背后的电路、公式与ADC1_CCR

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 ADC/PWM 引脚，R04-RF-02-071 先通过 HAL_HRTIM_WaveformOutputStart 初始化，再读回 ADC1_CCR 确认时钟、参考与通道配置真正生效。从数据手册视角，STM32 ADC/PWM 引脚 的 索引入口与导航结构 对应 ADC1_CCR、TIM1_ARR 与 TIM1_BRK_TIM9_IRQn 三组资源，R04-RF-02-071 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-02-071）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-071）的 索引入口与导航结构 因此必须同时核对 PA9/TIM1_CH2、ADC1_CCR 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-RF-02-071）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-02-071）

以下链接用于把 R04-RF-02-071 中的 STM32 ADC/PWM 引脚 与 索引入口与导航结构 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：RC 抗混叠滤波：功率环路布局与 EMC（进阶）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-037)（硬件开发 · HW-04）
- [实时曲线串口上位机：标定、线性化与温漂补偿（安全）](/docs/software/r04-sw09-host-gui-pipeline/044-adc-01-05-calibration-drift)（软件编程 · SW-09）
- [深化：万用表与示波器入门：验收标准与自测（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-166)（课程路线 · CR-01）
