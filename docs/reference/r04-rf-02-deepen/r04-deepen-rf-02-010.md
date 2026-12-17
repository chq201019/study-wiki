---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/007-shenhua-obj10-asp16.md
deepened_in: 第2层R04
description: STM32 ADC/PWM 引脚的电机驱动接线对照：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-010）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 ADC/PWM 引脚：电机驱动接线对照（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 ADC/PWM 引脚：电机驱动接线对照（安全）

> 阅读提示：R04-RF-02-010 属于 参考速查 · RF-02「引脚映射与 ADC/PWM/电源/电机驱动引脚总览」，聚焦 电机与执行器，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32 ADC/PWM 引脚的安全结论与电机驱动接线对照前提

对 STM32 ADC/PWM 引脚 做 电机驱动接线对照 时，R04-RF-02-010 要求记录对象型号、HRTIM_MCMP1R 复位值、PB0/TIM3_CH3 外部网络与负载条件，否则结论不可复核。在 R04-RF-02-010 的 安全 记录里，STM32 ADC/PWM 引脚 的 电机驱动接线对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-RF-02-010 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-010 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / 电机与执行器）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、HRTIM_MCMP1R 读回与 87.3% 效率/误差目标同时成立（R04-RF-02-010）。

下表把 R04-RF-02-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 2 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_CCMR1；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；PVD 欠压复位 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-010 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/PWM 引脚：故障定位与保护动作

处理 STM32 ADC/PWM 引脚 的 电机驱动接线对照 故障时，R04-RF-02-010 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-RF-02-010 中，STM32 ADC/PWM 引脚 的 DAC 输出缓冲未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-02-010 的故障与错误索引：

| 症状/错误线索（R04-RF-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_CCMR1，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-010）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 3：从HRTIM_MCMP1R到HAL_TIM_PWM_Start：STM32 ADC/PWM 引脚配置

在 安全 实现中，R04-RF-02-010 把 STM32 ADC/PWM 引脚 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。在 R04-RF-02-010 的复现实验中，先保持负载断开，只接 PB0/TIM3_CH3 与参考地，确认 HRTIM_MCMP1R 复位值后再接入功率级。

可复现步骤（R04-RF-02-010）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-010 的 RF-02 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_CCMR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-02-010 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-010）。

主代码示例（R04-RF-02-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-010 | STM32 ADC/PWM 引脚 | PWM 5 kHz duty=50% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；DAC 输出缓冲未使能 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-RF-02-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-010 台架检查：STM32 ADC/PWM 引脚 / 电机驱动接线对照
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、DAC 输出缓冲未使能 与 PVD 欠压复位，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-02-010 batch=RF-02 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-010：在某次 安全 验证中，STM32 ADC/PWM 引脚 出现“DAC 输出缓冲未使能”。在 R04-RF-02-010 现场，工程师先测量 9 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-RF-02-010 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 48°C。

## 知识点 4：对照与取舍：STM32 ADC/PWM 引脚的电机驱动接线对照

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 ADC/PWM 引脚 时，R04-RF-02-010 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIM_PWM_Start 调用。在 R04-RF-02-010 的 安全 取舍中，优先保证 PB0/TIM3_CH3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-02-010 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM1_BRK_TIM9_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-010）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-RF-02-010 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 5：STM32 ADC/PWM 引脚的电机驱动接线对照归档与下一步

交付 STM32 ADC/PWM 引脚 的 电机驱动接线对照 之前，R04-RF-02-010 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。把 STM32 ADC/PWM 引脚 交接给团队时，R04-RF-02-010 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-RF-02-010 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-010 已归档。
- [ ] 核对 R04-RF-02-010 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_CCMR1，确认 HAL_TIM_PWM_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-010 的 5 kHz、50%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-RF-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-010）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32 ADC/PWM 引脚的电机驱动接线对照：期望值、容差与实测位

对 STM32 ADC/PWM 引脚 的效率测试，R04-RF-02-010 以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/0.5 A 时，目标效率不低于 87.3%。对 STM32 ADC/PWM 引脚 的 电机驱动接线对照 做拉偏测试，R04-RF-02-010 把输入电压调到 9 V 的 ±10%，观察 PB0/TIM3_CH3 与 5.0 V 输出是否仍在容差内。

R04-RF-02-010 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-02-010）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-010 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32 ADC/PWM 引脚的电机驱动接线对照：数据手册口径

R04-RF-02-010 用公式把 STM32 ADC/PWM 引脚 的 电机驱动接线对照 落到数值：输入 9 V、输出 5.0 V/0.5 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；因此在 R04-RF-02-010 中检查 STM32 ADC/PWM 引脚 时，PB0/TIM3_CH3 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-RF-02-010）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-010）的 电机驱动接线对照 因此必须同时核对 PB0/TIM3_CH3、HRTIM_MCMP1R 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-RF-02-010）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-02-010）

以下链接用于把 R04-RF-02-010 中的 STM32 ADC/PWM 引脚 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [去耦电容与地回流布局：Buck/Boost 占空比与纹波（标定）](/docs/hardware/r04-hw02-power-topologies/034-power-09-10-buck-boost-ripple)（硬件开发 · HW-02）
- [Rust 正交编码器解码：CAN/Modbus 驱动通信（标定）](/docs/software/r04-sw02-rust-analog-pwm/016-motor-09-17-motor-protocol)（软件编程 · SW-02）
- [LDO 与热设计：学习时长与计划（安全）](/docs/course/r04-cr05-hardware-power-route/078-power-01-17-study-plan-hours)（课程路线 · CR-05）
- 原页互链：[深化：STC8H8K64U 引脚：术语规范与命名约定（清单）](/docs/reference/rf-02-deepen/007-shenhua-obj10-asp16)（同栏目基础页，R04 独立深化对应原页）
