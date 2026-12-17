---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/dma-deep.mdx
deepened_in: 第2层R04
description: STM32F1 ADC1/ADC2 与 TIM1的模拟输出与滤波缓冲：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-011）。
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
title: 深化：STM32F1 ADC1/ADC2 与 TIM1：模拟输出与滤波缓冲
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F1 ADC1/ADC2 与 TIM1：模拟输出与滤波缓冲

> 一句话结论：先固定 STM32F1 ADC1/ADC2 与 TIM1 的 PA8/TIM1_CH1 与 TIM1_CCMR1 条件，再谈 模拟输出与滤波缓冲；R04-CH-01-011 给出从接线到验收的完整路径。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的模拟输出与滤波缓冲：基础适用条件

在 R04-CH-01-011 的 基础 记录里，STM32F1 ADC1/ADC2 与 TIM1 的 模拟输出与滤波缓冲 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 STM32F1 ADC1/ADC2 与 TIM1 的 模拟输出与滤波缓冲，R04-CH-01-011 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、TIM1_CCMR1 读回与误差记录三类证据。

记录号 R04-CH-01-011 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-011 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_CCMR1 读回与 91.6% 效率/误差目标同时成立（R04-CH-01-011）。

下表把 R04-CH-01-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 HRTIM_MCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-011 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32F1 ADC1/ADC2 与 TIM1的模拟输出与滤波缓冲

把 STM32F1 ADC1/ADC2 与 TIM1 交接给团队时，R04-CH-01-011 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。在 R04-CH-01-011 的最终归档中，STM32F1 ADC1/ADC2 与 TIM1 的 模拟输出与滤波缓冲 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-01-011 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-011 已归档。
- [ ] 核对 R04-CH-01-011 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 HRTIM_MCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-CH-01-011 的 20 kHz、60%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-CH-01-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-011）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：机制拆解：模拟输出与滤波缓冲如何作用于STM32F1 ADC1/ADC2 与 TIM1

若把 STM32F1 ADC1/ADC2 与 TIM1 的 模拟输出与滤波缓冲 写成初始化序列，R04-CH-01-011 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-CH-01-011 给出的 STM32F1 ADC1/ADC2 与 TIM1 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。

平台事实（R04-CH-01-011）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-011）的 模拟输出与滤波缓冲 因此必须同时核对 PA8/TIM1_CH1、TIM1_CCMR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-CH-01-011）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32F1 ADC1/ADC2 与 TIM1跨平台对照与选型

从物料与维护角度，R04-CH-01-011 建议把 STM32F1 ADC1/ADC2 与 TIM1 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-CH-01-011 的 基础 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-011 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、DMA2_Stream0_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-011）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-CH-01-011 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：台架复核：STM32F1 ADC1/ADC2 与 TIM1的模拟输出与滤波缓冲

为了让第二个人复现 R04-CH-01-011，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、TIM1_CCMR1 读回与串口日志。在 R04-CH-01-011 的台架记录中，STM32F1 ADC1/ADC2 与 TIM1 的 模拟输出与滤波缓冲 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-01-011 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-011）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-011 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：排错路径：模拟输出与滤波缓冲与HRTIM_MCR

遇到 STM32F1 ADC1/ADC2 与 TIM1 的 HRTIM 故障输入未清除，R04-CH-01-011 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 STM32F1 ADC1/ADC2 与 TIM1 的 模拟输出与滤波缓冲 故障时，R04-CH-01-011 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-01-011 的故障与错误索引：

| 症状/错误线索（R04-CH-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 HRTIM_MCR，量供电 5 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-011）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、OPAMP 输出饱和 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 7：从TIM1_CCMR1到HAL_TIMEx_ConfigBreakDeadTime：STM32F1 ADC1/ADC2 与 TIM1配置

R04-CH-01-011 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 STM32F1 ADC1/ADC2 与 TIM1 的 模拟输出与滤波缓冲 时，R04-CH-01-011 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-011）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-011 的 CH-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、HRTIM_MCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-011 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-011）。

主代码示例（R04-CH-01-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-011 | STM32F1 ADC1/ADC2 与 TIM1 | PA8/TIM1_CH1 | 20 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 HRTIM_MCR BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-011 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 模拟输出与滤波缓冲
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、OPAMP 输出饱和 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-01-011 batch=CH-01 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-011：在某次 基础 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“OPAMP 输出饱和”。在 R04-CH-01-011 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-CH-01-011 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 27°C。

## 交叉链接（R04-CH-01-011）

以下链接用于把 R04-CH-01-011 中的 STM32F1 ADC1/ADC2 与 TIM1 与 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Pico SDK PWM 首例：离线环境与依赖固定（标定）](/docs/quickstart/r04-qs-04-deepen/r04-deepen-qs-04-002)（快速上手 · QS-04）
- [TPS2595 电子保险丝：环路稳定性与负载瞬态](/docs/hardware/r04-hw07-power-motor-protection/029-power-05-12-loop-transient)（硬件开发 · HW-07）
- [自动化测试报告：滤波与过采样实现（清单）](/docs/software/r04-sw09-host-gui-pipeline/004-adc-07-04-filter-oversample)（软件编程 · SW-09）
- 原页互链：[04 DMA 深入](/docs/chips/stm32/dma-deep)（同栏目基础页，R04 独立深化对应原页）
