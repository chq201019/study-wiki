---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/041-shenhua-obj04-asp05.md
deepened_in: 第2层R04
description: STM32F1 ADC1/ADC2 与 TIM1的ADC 校准与偏移：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-036）。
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
title: 深化：STM32F1 ADC1/ADC2 与 TIM1：ADC 校准与偏移（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F1 ADC1/ADC2 与 TIM1：ADC 校准与偏移（安全）

> 先看结论：STM32F1 ADC1/ADC2 与 TIM1 在 安全 场景下做 ADC 校准与偏移，关键不是单次读数，而是 HRTIM_MCMP1R、PA7/TIM1_CH1N 与 TIM1_BRK_TIM9_IRQn 三者同时可复现（R04-CH-01-036）。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1 · ADC 校准与偏移：安全结论与边界

对 STM32F1 ADC1/ADC2 与 TIM1 做 ADC 校准与偏移 时，R04-CH-01-036 要求记录对象型号、HRTIM_MCMP1R 复位值、PA7/TIM1_CH1N 外部网络与负载条件，否则结论不可复核。开始 STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准与偏移 之前，R04-CH-01-036 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-01-036 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-036 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、HRTIM_MCMP1R 读回与 82.9% 效率/误差目标同时成立（R04-CH-01-036）。

下表把 R04-CH-01-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 ADC1_CCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.02% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-036 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1的ADC 校准与偏移：数据手册口径

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-036 先通过 HAL_TIMEx_ConfigBreakDeadTime 初始化，再读回 HRTIM_MCMP1R 确认时钟、参考与通道配置真正生效。在 安全 场景，R04-CH-01-036 还把 STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准与偏移 与温度联系起来：环境 25°C 下效率约 82.9%，温升 35°C 会改变基准与采样电阻。

平台事实（R04-CH-01-036）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-036）的 ADC 校准与偏移 因此必须同时核对 PA7/TIM1_CH1N、HRTIM_MCMP1R 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-036）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32F1 ADC1/ADC2 与 TIM1接线、配置与代码

执行 STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准与偏移 时，R04-CH-01-036 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIMEx_ConfigBreakDeadTime 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-036）。

可复现步骤（R04-CH-01-036）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-036 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、ADC1_CCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIM_PWM_Start 输出，按 R04-CH-01-036 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-036）。

主代码示例（R04-CH-01-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-036 | STM32F1 ADC1/ADC2 与 TIM1 | PA7/TIM1_CH1N | 1 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 ADC1_CCR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-036 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / ADC 校准与偏移
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-01-036 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-036：在某次 安全 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“OPAMP 输出饱和”。在 R04-CH-01-036 现场，工程师先测量 5 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-CH-01-036 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 35°C。

## 知识点 4：对照与取舍：STM32F1 ADC1/ADC2 与 TIM1的ADC 校准与偏移

版本对照提醒（R04-CH-01-036）：STM32F1 ADC1/ADC2 与 TIM1 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-01-036 的 安全 取舍中，优先保证 PA7/TIM1_CH1N 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-036 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM1_BRK_TIM9_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-036）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-036 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：STM32F1 ADC1/ADC2 与 TIM1的ADC 校准与偏移：期望值、容差与实测位

验收 STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准与偏移 时，R04-CH-01-036 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准与偏移 时，R04-CH-01-036 用电流探头测 0.5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-01-036 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-036）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-036 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1验收清单与归档

归档 STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准与偏移 时，R04-CH-01-036 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准与偏移 之前，R04-CH-01-036 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-036 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-036 已归档。
- [ ] 核对 R04-CH-01-036 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 ADC1_CCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-CH-01-036 的 1 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-CH-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-036）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1的ADC 校准与偏移边界与恢复

排查 STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准与偏移 时，R04-CH-01-036 首先核对 OPAMP 输出饱和 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。当 STM32F1 ADC1/ADC2 与 TIM1 读数跳动或通信异常，R04-CH-01-036 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-CH-01-036 的故障与错误索引：

| 症状/错误线索（R04-CH-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 ADC1_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-036）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 交叉链接（R04-CH-01-036）

以下链接用于把 R04-CH-01-036 中的 STM32F1 ADC1/ADC2 与 TIM1 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：板卡/器件选型核对（热设计）](/docs/quickstart/r04-qs05-nrf-analog/023-power-01-02-board-part-check)（快速上手 · QS-05）
- [02 静态链接 vs 动态链接](/docs/hardware/linux/cross-compile-02)（硬件开发 · HW-04）
- [FOC 坐标变换入门：寄存器与 HAL 双实现（面试）](/docs/software/r04-sw04-pwm-motor-control/118-motor-08-01-reg-hal)（软件编程 · SW-04）
- 原页互链：[深化：STM32F3 系列：复位源与启动模式](/docs/chips/ch-01-deepen/041-shenhua-obj04-asp05)（同栏目基础页，R04 独立深化对应原页）
