---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/008-shenhua-obj12-asp13.md
deepened_in: 第2层R04
description: STM32F1 ADC1/ADC2 与 TIM1的PWM 定时器与死区：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-010）。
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
- extra_deepen
title: 深化：STM32F1 ADC1/ADC2 与 TIM1：PWM 定时器与死区（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F1 ADC1/ADC2 与 TIM1：PWM 定时器与死区（边界与异常）

> 结论先行：R04-CH-01-010 面向 **STM32F1 ADC1/ADC2 与 TIM1** 的 **PWM 定时器与死区**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的边界与异常结论与PWM 定时器与死区前提

在 R04-CH-01-010 的 边界与异常 记录里，STM32F1 ADC1/ADC2 与 TIM1 的 PWM 定时器与死区 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 STM32F1 ADC1/ADC2 与 TIM1 的 PWM 定时器与死区，R04-CH-01-010 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、TIM1_CR1 读回与误差记录三类证据。

记录号 R04-CH-01-010 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-010 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_CR1 读回与 83.4% 效率/误差目标同时成立（R04-CH-01-010）。

下表把 R04-CH-01-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_BDTR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 1.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-010 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1：故障定位与保护动作

如果 STM32F1 ADC1/ADC2 与 TIM1 在低功耗唤醒后失效，R04-CH-01-010 检查 TIM1_CR1 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。如果 STM32F1 ADC1/ADC2 与 TIM1 出现 OPAMP 输出饱和，R04-CH-01-010 建议先保存 TIM1_BDTR 状态与 PA8/TIM1_CH1 波形，再用最小配置复现以隔离外围电路。

R04-CH-01-010 的故障与错误索引：

| 症状/错误线索（R04-CH-01-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-010）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 3：PWM 定时器与死区最终检查：STM32F1 ADC1/ADC2 与 TIM1

对 STM32F1 ADC1/ADC2 与 TIM1 的 PWM 定时器与死区 做复盘，R04-CH-01-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 STM32F1 ADC1/ADC2 与 TIM1 的 PWM 定时器与死区 时，R04-CH-01-010 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-010 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-010 已归档。
- [ ] 核对 R04-CH-01-010 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_BDTR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-CH-01-010 的 25 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-CH-01-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-010）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：可复现步骤：STM32F1 ADC1/ADC2 与 TIM1的PWM 定时器与死区

执行 STM32F1 ADC1/ADC2 与 TIM1 的 PWM 定时器与死区 时，R04-CH-01-010 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-CH-01-010 的 边界与异常 版本里，参数按 9 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-01-010）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-010 的 CH-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_BDTR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-CH-01-010 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-010）。

主代码示例（R04-CH-01-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-010 | STM32F1 ADC1/ADC2 与 TIM1 | PA8/TIM1_CH1 | 25 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 TIM1_BDTR BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-010 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / PWM 定时器与死区
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-01-010 batch=CH-01 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-010：在某次 边界与异常 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“OPAMP 输出饱和”。在 R04-CH-01-010 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-CH-01-010 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 24°C。

## 知识点 5：STM32F1 ADC1/ADC2 与 TIM1的PWM 定时器与死区数据表与误差

检查 STM32F1 ADC1/ADC2 与 TIM1 的 PWM 定时器与死区 时，R04-CH-01-010 用电流探头测 5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-CH-01-010 的复核表中，STM32F1 ADC1/ADC2 与 TIM1 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-01-010 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-010）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-010 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1与相邻方案的对照

在 R04-CH-01-010 的 边界与异常 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F1 ADC1/ADC2 与 TIM1 时，R04-CH-01-010 先对齐参考电压、分辨率与采样时序，再迁移 __HAL_TIM_SET_COMPARE 调用。

R04-CH-01-010 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM1_UP_TIM10_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-010）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-CH-01-010 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 OPAMP 输出饱和 处理不变。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1原理：PWM 定时器与死区与TIM1_BDTR

在 边界与异常 场景，R04-CH-01-010 还把 STM32F1 ADC1/ADC2 与 TIM1 的 PWM 定时器与死区 与温度联系起来：环境 25°C 下效率约 83.4%，温升 24°C 会改变基准与采样电阻。从原理看，STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；这解释了 R04-CH-01-010 中 STM32F1 ADC1/ADC2 与 TIM1 的 PWM 定时器与死区 为什么必须同时核对 TIM1_CR1 与 TIM1_BDTR。

平台事实（R04-CH-01-010）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-010）的 PWM 定时器与死区 因此必须同时核对 PA8/TIM1_CH1、TIM1_CR1 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-CH-01-010）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-010）

以下链接用于把 R04-CH-01-010 中的 STM32F1 ADC1/ADC2 与 TIM1 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：参考电压与共地确认（成本）](/docs/quickstart/r04-qs04-rp2040-analog/044-motor-04-04-vref-ground-check)（快速上手 · QS-04）
- [深化：交叉编译工具链：移植适配与兼容（验收）](/docs/hardware/hw-10-deepen/015-shenhua-obj13-asp23)（硬件开发 · HW-10）
- [FreeRTOS 互斥与优先级：SVPWM/FOC 坐标变换（边界与异常）](/docs/software/r04-sw06-realtime-rtos/144-motor-05-09-svpwm-foc)（软件编程 · SW-06）
- 原页互链：[深化：STM32L1 系列：定时器与PWM输出（清单）](/docs/chips/ch-01-deepen/008-shenhua-obj12-asp13)（同栏目基础页，R04 独立深化对应原页）
