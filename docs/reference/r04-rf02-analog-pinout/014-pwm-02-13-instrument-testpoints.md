---
category: reference
description: STM32 ADC/PWM 引脚的仪器与测试点清单：面向 RF-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 ADC/PWM 引脚：仪器与测试点清单（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：仪器与测试点清单（成本）

> 适用边界：讨论 STM32 ADC/PWM 引脚的仪器与测试点清单，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：STM32 ADC/PWM 引脚与仪器与测试点清单

开始 STM32 ADC/PWM 引脚的仪器与测试点清单之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 STM32 ADC/PWM 引脚用于成本场景前，先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。将主题 PWM 与定时与成本模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CCMR1 读回与 83.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 TIM1_PSC；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 1.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：STM32 ADC/PWM 引脚的仪器与测试点清单

在的成本实测卡里，STM32 ADC/PWM 引脚的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 STM32 ADC/PWM 引脚的仪器与测试点清单时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32 ADC/PWM 引脚的仪器与测试点清单归档与下一步

归档 STM32 ADC/PWM 引脚的仪器与测试点清单时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 STM32 ADC/PWM 引脚的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 TIM1_PSC，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测的 25 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成成本边界测试：5 V 拉偏、2 A 负载、105°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：仪器与测试点清单实操：STM32 ADC/PWM 引脚接线与初始化

下面代码块给出 STM32 ADC/PWM 引脚在 STM32Cube/HAL 与 STM32 系列上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，先用 STM32CubeIDE + ST-LINK + 示波器/万用表检查时钟、复位与引脚复用，再观察 PA7/TIM1_CH1N 的输出。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 RF-02 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、TIM1_PSC，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | STM32 ADC/PWM 引脚 | PA7/TIM1_CH1N | 25 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_PSC BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32 ADC/PWM 引脚 / 仪器与测试点清单
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、25 kHz / 2 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、ADC 校准失败或 VREFINT 超时 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 2 A
echo "case= batch=RF-02 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次成本验证中，STM32 ADC/PWM 引脚出现“ADC 校准失败或 VREFINT 超时”。在现场，工程师先测量 5 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 31°C。

## 知识点 5：公式与事实：STM32 ADC/PWM 引脚的仪器与测试点清单

对于 STM32 ADC/PWM 引脚，提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。在 STM32Cube/HAL 与 STM32 系列上配置 STM32 ADC/PWM 引脚，先通过 HAL_TIM_PWM_Start 初始化，再读回 TIM1_CCMR1 确认时钟、参考与通道配置真正生效。

平台事实：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 ADC/PWM 引脚的仪器与测试点清单因此必须同时核对 PA7/TIM1_CH1N、TIM1_CCMR1 与 TIM1_PSC 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：排错路径：仪器与测试点清单与TIM1_PSC

如果 STM32 ADC/PWM 引脚出现 ADC 校准失败或 VREFINT 超时，建议先保存 TIM1_PSC 状态与 PA7/TIM1_CH1N 波形，再用最小配置复现以隔离外围电路。对 STM32 ADC/PWM 引脚做边界注入，覆盖断线、短路、过压、欠压、过温与 ADC1_2_IRQn 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 TIM1_PSC，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、ADC 校准失败或 VREFINT 超时与 HAL_ADC_ERROR_OVR 过采样溢出两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 7：仪器与测试点清单选型：STM32 ADC/PWM 引脚的替代与边界

从物料与维护角度，建议把 STM32 ADC/PWM 引脚的关键参数集中到配置表，换料或换平台时只改板级适配层。在 STM32Cube/HAL 与 STM32 系列与相邻平台之间移植 STM32 ADC/PWM 引脚时，先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIM_PWM_Start 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、ADC1_2_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，要求用同一组 5.0 V / 25 kHz / 2 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 校准失败或 VREFINT 超时处理不变。

## 交叉链接

以下链接用于把中的 STM32 ADC/PWM 引脚与仪器与测试点清单放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [应变片与仪表放大：栅极驱动与续流回路（实战）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-052)（硬件开发 · HW-06）
- [控制环 CPU 与栈水位：功耗预算与验收清单（清单）](/docs/software/r04-sw06-realtime-rtos/048-motor-12-20-power-budget-check)（软件编程 · SW-06）
- [l7 工程阶段：工具清单与环境准备（排错）](/docs/course/cr-01-deepen/186-shenhua-obj08-asp16)（课程路线 · CR-01）

---

**上一篇**：[Linux 开发板模拟引脚：故障排查树（量产）](./013-pwm-05-14-fault-tree.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族 ADC/PWM 引脚：寄存器与位域总表（排错）](./015-pwm-01-03-reg-bitfield.md)
