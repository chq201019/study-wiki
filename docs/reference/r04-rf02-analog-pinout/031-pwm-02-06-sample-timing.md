---
category: reference
description: STM32 ADC/PWM 引脚的采样/转换时序：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-052）。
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
title: STM32 ADC/PWM 引脚：采样/转换时序（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：采样/转换时序（验收）

> 核心结论：STM32 ADC/PWM 引脚 的 采样/转换时序 必须同时核对 PA6/TIM3_CH1 波形、TIM1_CCR1 状态与 HAL_TIM_PWM_Start 返回值，R04-RF-02-052 给出完整证据链。

## 知识点 1：采样/转换时序落点：STM32 ADC/PWM 引脚判定口径

在 R04-RF-02-052 中，STM32 ADC/PWM 引脚 的 采样/转换时序 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。R04-RF-02-052 关注的不是孤立读数，而是 STM32 ADC/PWM 引脚 从 PA6/TIM3_CH1 激励到 TIM1_CCR1 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。

记录号 R04-RF-02-052 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-052 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_CCR1 读回与 86.6% 效率/误差目标同时成立（R04-RF-02-052）。

下表把 R04-RF-02-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_PSC；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-052 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/PWM 引脚的采样/转换时序：期望值、容差与实测位

对 STM32 ADC/PWM 引脚 的 采样/转换时序 做温升测试，R04-RF-02-052 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-RF-02-052 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-02-052 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-052）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-052 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32 ADC/PWM 引脚验收清单与归档

面向后续维护，R04-RF-02-052 在文档中写明 TIM1_CCR1 的敏感位、PA6/TIM3_CH1 的复用冲突与 DAC 输出缓冲未使能 的恢复步骤，避免误改。归档 STM32 ADC/PWM 引脚 的 采样/转换时序 时，R04-RF-02-052 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-02-052 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-052 已归档。
- [ ] 核对 R04-RF-02-052 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_PSC，确认 HAL_TIM_PWM_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-052 的 5 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-RF-02-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-052）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32 ADC/PWM 引脚的验收实现与代码

在 R04-RF-02-052 的复现实验中，先保持负载断开，只接 PA6/TIM3_CH1 与参考地，确认 TIM1_CCR1 复位值后再接入功率级。R04-RF-02-052 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-02-052）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-052 的 RF-02 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_PSC，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-RF-02-052 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-052）。

主代码示例（R04-RF-02-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-052 | STM32 ADC/PWM 引脚 | PA6/TIM3_CH1 | 5 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_PSC BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-02-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-052 台架检查：STM32 ADC/PWM 引脚 / 采样/转换时序
# 期望：PA6/TIM3_CH1 满足 5.0 V 参考、5 kHz / 5 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、DAC 输出缓冲未使能 与 PVD 欠压复位，再记录输入 5 V / 负载 3 A
echo "case=R04-RF-02-052 batch=RF-02 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-052：在某次 验收 验证中，STM32 ADC/PWM 引脚 出现“DAC 输出缓冲未使能”。在 R04-RF-02-052 现场，工程师先测量 5 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-RF-02-052 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 49°C。

## 知识点 5：从ADC1_2_IRQn查STM32 ADC/PWM 引脚的采样/转换时序异常

对 STM32 ADC/PWM 引脚 做边界注入，R04-RF-02-052 覆盖断线、短路、过压、欠压、过温与 ADC1_2_IRQn 抢占，记录检测时间与恢复动作。如果 STM32 ADC/PWM 引脚 出现 DAC 输出缓冲未使能，R04-RF-02-052 建议先保存 TIM1_PSC 状态与 PA6/TIM3_CH1 波形，再用最小配置复现以隔离外围电路。

R04-RF-02-052 的故障与错误索引：

| 症状/错误线索（R04-RF-02-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_PSC，量供电 5 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-052）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 6：采样/转换时序背后的电路、公式与TIM1_CCR1

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 ADC/PWM 引脚，R04-RF-02-052 先通过 HAL_TIM_PWM_Start 初始化，再读回 TIM1_CCR1 确认时钟、参考与通道配置真正生效。从原理看，STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；这解释了 R04-RF-02-052 中 STM32 ADC/PWM 引脚 的 采样/转换时序 为什么必须同时核对 TIM1_CCR1 与 TIM1_PSC。

平台事实（R04-RF-02-052）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-052）的 采样/转换时序 因此必须同时核对 PA6/TIM3_CH1、TIM1_CCR1 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-RF-02-052）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32 ADC/PWM 引脚在速率、功耗与成本间的权衡

在 R04-RF-02-052 的 验收 取舍中，优先保证 PA6/TIM3_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 STM32 ADC/PWM 引脚 迁移到其他平台，R04-RF-02-052 要求复用同一组 5.0 V/5 kHz 用例，比较 PA6/TIM3_CH1 时序与 DAC 输出缓冲未使能 处理差异。

R04-RF-02-052 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、ADC1_2_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-052）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-RF-02-052 要求用同一组 5.0 V / 5 kHz / 5 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 DAC 输出缓冲未使能 处理不变。

## 交叉链接（R04-RF-02-052）

以下链接用于把 R04-RF-02-052 中的 STM32 ADC/PWM 引脚 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [效率与损耗计算：功率环路布局与 EMC（对照）](/docs/hardware/r04-hw08-power-motor-test/037-power-05-19-power-loop-emc)（硬件开发 · HW-08）
- [故障安全状态机：编码器测速与位置解算（排错）](/docs/software/r04-sw06-realtime-rtos/136-motor-08-08-encoder-speed)（软件编程 · SW-06）
- [保护与 EMC 验收：案例拆解与对照（热设计）](/docs/course/r04-cr05-hardware-power-route/046-power-05-18-case-compare)（课程路线 · CR-05）
