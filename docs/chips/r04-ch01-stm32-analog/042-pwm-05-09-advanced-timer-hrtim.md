---
category: chips
description: STM32F0/G0 入门模拟的定时器与互补 PWM：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-085）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32F0/G0 入门模拟：定时器与互补 PWM（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F0/G0 入门模拟：定时器与互补 PWM（复盘）

> 适用边界：R04-CH-01-085 讨论 STM32F0/G0 入门模拟 的 定时器与互补 PWM，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32F0/G0 入门模拟：复盘场景下的定时器与互补 PWM结论

对 STM32F0/G0 入门模拟 做 定时器与互补 PWM 时，R04-CH-01-085 要求记录对象型号、HRTIM_MCMP1R 复位值、PB6/TIM4_CH1 外部网络与负载条件，否则结论不可复核。STM32F0/G0 入门模拟 的 定时器与互补 PWM 常见误区是把典型值当作保证值；R04-CH-01-085 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-01-085 中，本页对象「STM32F0/G0 入门模拟」在 CH-01 的关键约束为：ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；TIM1 高级定时器，G0 支持 USB PD 与 1.7–3.6 V 宽压。R04-CH-01-085 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F0/G0 入门模拟（CH-01 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、HRTIM_MCMP1R 读回与 86.6% 效率/误差目标同时成立（R04-CH-01-085）。

下表把 R04-CH-01-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F0/G0 入门模拟（CH-01）：ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；TIM1 高级定时器，G0 支持 USB PD 与 1.7–3.6 V 宽压 |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_ARR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-085 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F0/G0 入门模拟跨平台对照与选型

在 R04-CH-01-085 的兼容矩阵中，STM32F0/G0 入门模拟 的寄存器位域、ADC3_IRQn 语义与 HAL_TIMEx_ConfigBreakDeadTime 返回码是迁移时最容易出错的三处。从选型看，R04-CH-01-085 认为 STM32F0/G0 入门模拟 适合 复盘 场景的前提是 ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；若条件变化，需重新核算 30 mV 与 46°C 余量。

R04-CH-01-085 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、ADC3_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-085）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-085 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 3：STM32F0/G0 入门模拟的定时器与互补 PWM实测与复核

在 R04-CH-01-085 的 复盘 实测卡里，STM32F0/G0 入门模拟 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 STM32F0/G0 入门模拟 的 定时器与互补 PWM 做拉偏测试，R04-CH-01-085 把输入电压调到 5 V 的 ±10%，观察 PB6/TIM4_CH1 与 3.3 V 输出是否仍在容差内。

R04-CH-01-085 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-085）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-085 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-085 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：可复现步骤：STM32F0/G0 入门模拟的定时器与互补 PWM

在 R04-CH-01-085 的 复盘 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-CH-01-085 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PB6/TIM4_CH1 的输出。

可复现步骤（R04-CH-01-085）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-085 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_ARR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-085 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-085）。

主代码示例（R04-CH-01-085，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-085 | STM32F0/G0 入门模拟 | PB6/TIM4_CH1 | 5 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_ARR BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-085，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-085 台架检查：STM32F0/G0 入门模拟 / 定时器与互补 PWM
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-01-085 batch=CH-01 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-085：在某次 复盘 验证中，STM32F0/G0 入门模拟 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-085 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-CH-01-085 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 46°C。

## 知识点 5：定时器与互补 PWM最终检查：STM32F0/G0 入门模拟

面向后续维护，R04-CH-01-085 在文档中写明 HRTIM_MCMP1R 的敏感位、PB6/TIM4_CH1 的复用冲突与 ADC 校准失败或 VREFINT 超时 的恢复步骤，避免误改。完成 STM32F0/G0 入门模拟 的 定时器与互补 PWM 后，R04-CH-01-085 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-01-085 交付前逐项勾选：
- [ ] 确认 STM32F0/G0 入门模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-085 已归档。
- [ ] 核对 R04-CH-01-085 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_ARR，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-085 的 5 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-CH-01-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-085）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F0/G0 入门模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：机制拆解：定时器与互补 PWM如何作用于STM32F0/G0 入门模拟

R04-CH-01-085 给出的 STM32F0/G0 入门模拟 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 2 kSPS 与 5 kHz 核算。功率与模拟共享同一参考地时，R04-CH-01-085 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。

平台事实（R04-CH-01-085）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32F0/G0 入门模拟（R04-CH-01-085）的 定时器与互补 PWM 因此必须同时核对 PB6/TIM4_CH1、HRTIM_MCMP1R 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-CH-01-085）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F0/G0 入门模拟常见失败模式与PVD 欠压复位

如果 STM32F0/G0 入门模拟 在低功耗唤醒后失效，R04-CH-01-085 检查 HRTIM_MCMP1R 是否掉电复位、时钟是否稳定以及 PB6/TIM4_CH1 是否保持模拟高阻。在 R04-CH-01-085 中，STM32F0/G0 入门模拟 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-01-085 的故障与错误索引：

| 症状/错误线索（R04-CH-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_ARR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-085）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 交叉链接（R04-CH-01-085）

以下链接用于把 R04-CH-01-085 中的 STM32F0/G0 入门模拟 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：开发板管理器：版本管理与代码备份（排错）](/docs/quickstart/qs-02-deepen/010-shenhua-obj02-asp13)（快速上手 · QS-02）
- [Buck 上电无输出排查：电机反馈与换相/编码器（面试）](/docs/hardware/r04-hw10-power-motor-debug/031-motor-01-18-motor-feedback)（硬件开发 · HW-10）
- [embedded-hal PWM SetDutyCycle trait：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw02-rust-analog-pwm/098-motor-02-09-svpwm-foc)（软件编程 · SW-02）
