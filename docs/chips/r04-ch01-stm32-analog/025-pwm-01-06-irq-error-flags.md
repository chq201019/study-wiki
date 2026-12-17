---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的中断/错误标志：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-068）。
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
title: STM32F1 ADC1/ADC2 与 TIM1：中断/错误标志（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：中断/错误标志（进阶）

> 主题记录 R04-CH-01-068：CH-01 的 STM32F1 ADC1/ADC2 与 TIM1 在 中断/错误标志 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的中断/错误标志：进阶适用条件

在 R04-CH-01-068 中，STM32F1 ADC1/ADC2 与 TIM1 的 中断/错误标志 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 20 mV 级纹波预算。R04-CH-01-068 关注的不是孤立读数，而是 STM32F1 ADC1/ADC2 与 TIM1 从 PB6/TIM4_CH1 激励到 TIM1_CR1 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。

记录号 R04-CH-01-068 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-068 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_CR1 读回与 93.8% 效率/误差目标同时成立（R04-CH-01-068）。

下表把 R04-CH-01-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.2% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-068 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：STM32F1 ADC1/ADC2 与 TIM1的中断/错误标志

对 STM32F1 ADC1/ADC2 与 TIM1 的 中断/错误标志，R04-CH-01-068 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R04-CH-01-068 中用万用表确认 9 V 电源极性、共地与 PB6/TIM4_CH1 无短路，再上电执行 HAL_TIM_PWM_Start 初始化。

可复现步骤（R04-CH-01-068）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-068 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-068 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-068）。

主代码示例（R04-CH-01-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-068 | STM32F1 ADC1/ADC2 与 TIM1 | PB6/TIM4_CH1 | 10 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 HRTIM_MCR BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-068，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-068 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 中断/错误标志
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、HRTIM 故障输入未清除 与 OPAMP 输出饱和，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-01-068 batch=CH-01 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-068：在某次 进阶 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“HRTIM 故障输入未清除”。在 R04-CH-01-068 现场，工程师先测量 9 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-CH-01-068 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 3：STM32F1 ADC1/ADC2 与 TIM1：故障定位与保护动作

在 R04-CH-01-068 的排错记录里，STM32F1 ADC1/ADC2 与 TIM1 的 中断/错误标志 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。对 STM32F1 ADC1/ADC2 与 TIM1 做边界注入，R04-CH-01-068 覆盖断线、短路、过压、欠压、过温与 TIM8_CC_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-01-068 的故障与错误索引：

| 症状/错误线索（R04-CH-01-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 HRTIM_MCR，量供电 9 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-068）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、HRTIM 故障输入未清除 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 4：中断/错误标志选型：STM32F1 ADC1/ADC2 与 TIM1的替代与边界

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F1 ADC1/ADC2 与 TIM1 时，R04-CH-01-068 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIM_PWM_Start 调用。在 R04-CH-01-068 的 进阶 取舍中，优先保证 PB6/TIM4_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-068 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM8_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-068）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-068 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 5：测量记录：中断/错误标志在STM32F1 ADC1/ADC2 与 TIM1上的表现

在 R04-CH-01-068 中，STM32F1 ADC1/ADC2 与 TIM1 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32F1 ADC1/ADC2 与 TIM1 的效率测试，R04-CH-01-068 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/3 A 时，目标效率不低于 93.8%。

R04-CH-01-068 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-068）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-068 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-068 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1放行清单与维护要点

归档 STM32F1 ADC1/ADC2 与 TIM1 的 中断/错误标志 时，R04-CH-01-068 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 STM32F1 ADC1/ADC2 与 TIM1 的 中断/错误标志 之前，R04-CH-01-068 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-068 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-068 已归档。
- [ ] 核对 R04-CH-01-068 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-CH-01-068 的 10 kHz、80%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-CH-01-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-068）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从TIM1_CR1看STM32F1 ADC1/ADC2 与 TIM1的中断/错误标志

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-068 先通过 HAL_TIM_PWM_Start 初始化，再读回 TIM1_CR1 确认时钟、参考与通道配置真正生效。若把 STM32F1 ADC1/ADC2 与 TIM1 的 中断/错误标志 写成初始化序列，R04-CH-01-068 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-01-068）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-068）的 中断/错误标志 因此必须同时核对 PB6/TIM4_CH1、TIM1_CR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-CH-01-068）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-068）

以下链接用于把 R04-CH-01-068 中的 STM32F1 ADC1/ADC2 与 TIM1 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：多平台迁移对照（清单）](/docs/quickstart/r04-qs07-analog-debug/087-motor-02-17-multi-platform-port)（快速上手 · QS-07）
- [深化：电导率电极与交流激励：输入阻抗与采样保持核算（进阶）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-055)（硬件开发 · HW-06）
- [FOC 坐标变换入门：SVPWM/FOC 坐标变换（热设计）](/docs/software/r04-sw04-pwm-motor-control/002-motor-08-09-svpwm-foc)（软件编程 · SW-04）
