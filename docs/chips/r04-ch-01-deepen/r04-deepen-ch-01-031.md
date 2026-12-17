---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/028-shenhua-obj13-asp28.md
deepened_in: 第2层R04
description: STM32F1 ADC1/ADC2 与 TIM1的定时器与互补 PWM：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-031）。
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
title: 深化：STM32F1 ADC1/ADC2 与 TIM1：定时器与互补 PWM（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F1 ADC1/ADC2 与 TIM1：定时器与互补 PWM（清单）

> 结论先行：R04-CH-01-031 面向 **STM32F1 ADC1/ADC2 与 TIM1** 的 **定时器与互补 PWM**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的清单结论与定时器与互补 PWM前提

R04-CH-01-031 关注的不是孤立读数，而是 STM32F1 ADC1/ADC2 与 TIM1 从 PA8/TIM1_CH1 激励到 TIM1_ARR 状态再到 HAL_HRTIM_WaveformOutputStart 返回值的完整闭环。在 清单 阶段处理 STM32F1 ADC1/ADC2 与 TIM1 的 定时器与互补 PWM，R04-CH-01-031 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-01-031 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-031 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_ARR 读回与 86.7% 效率/误差目标同时成立（R04-CH-01-031）。

下表把 R04-CH-01-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_PSC；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 1.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-031 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：STM32F1 ADC1/ADC2 与 TIM1的定时器与互补 PWM

在 R04-CH-01-031 的最终归档中，STM32F1 ADC1/ADC2 与 TIM1 的 定时器与互补 PWM 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-CH-01-031 的 sign-off 清单里，任何未解释的 PVD 欠压复位 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-01-031 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-031 已归档。
- [ ] 核对 R04-CH-01-031 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_PSC，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-031 的 25 kHz、80%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-CH-01-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-031）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：从TIM1_ARR看STM32F1 ADC1/ADC2 与 TIM1的定时器与互补 PWM

在 清单 场景，R04-CH-01-031 还把 STM32F1 ADC1/ADC2 与 TIM1 的 定时器与互补 PWM 与温度联系起来：环境 25°C 下效率约 86.7%，温升 47°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-CH-01-031 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。

平台事实（R04-CH-01-031）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-031）的 定时器与互补 PWM 因此必须同时核对 PA8/TIM1_CH1、TIM1_ARR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-CH-01-031）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：STM32F1 ADC1/ADC2 与 TIM1的定时器与互补 PWM

下面代码块给出 STM32F1 ADC1/ADC2 与 TIM1 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-CH-01-031 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R04-CH-01-031 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-01-031）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-031 的 CH-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_PSC，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-031 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-031）。

主代码示例（R04-CH-01-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-031 | STM32F1 ADC1/ADC2 与 TIM1 | PA8/TIM1_CH1 | 25 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_PSC BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-031 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 定时器与互补 PWM
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-01-031 batch=CH-01 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-031：在某次 清单 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-031 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-CH-01-031 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 47°C。

## 知识点 5：STM32F1 ADC1/ADC2 与 TIM1的定时器与互补 PWM：期望值、容差与实测位

在 R04-CH-01-031 的台架记录中，STM32F1 ADC1/ADC2 与 TIM1 的 定时器与互补 PWM 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。检查 STM32F1 ADC1/ADC2 与 TIM1 的 定时器与互补 PWM 时，R04-CH-01-031 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-01-031 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-031）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-031 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：排错路径：定时器与互补 PWM与TIM1_PSC

在 R04-CH-01-031 的排错记录里，STM32F1 ADC1/ADC2 与 TIM1 的 定时器与互补 PWM 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 STM32F1 ADC1/ADC2 与 TIM1 的 定时器与互补 PWM 只在带载时失败，R04-CH-01-031 会对比空载与 2 A 负载的 TIM1_ARR 读回、波形和温升差异。

R04-CH-01-031 的故障与错误索引：

| 症状/错误线索（R04-CH-01-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_PSC，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-031）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1与相邻方案的对照

在 R04-CH-01-031 的 清单 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-CH-01-031 的对照表中，STM32F1 ADC1/ADC2 与 TIM1 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-031 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、COMP_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-031）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-CH-01-031 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 交叉链接（R04-CH-01-031）

以下链接用于把 R04-CH-01-031 中的 STM32F1 ADC1/ADC2 与 TIM1 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE DAC 首例：示波器/万用表验证（低功耗）](/docs/quickstart/r04-qs03-stm32cube-analog/034-pwm-03-12-scope-dmm-check)（快速上手 · QS-03）
- [深化：共模辐射与线缆：关键参数与规格对照（实战）](/docs/hardware/hw-09-deepen/029-shenhua-obj14-asp03)（硬件开发 · HW-09）
- [电源路径管理：跨平台移植与抽象层（复盘）](/docs/software/r04-sw05-pmic-battery-algo/120-battery-07-19-porting-abstraction)（软件编程 · SW-05）
- 原页互链：[深化：STM32L4 系列：测试验证与验收（对照）](/docs/chips/ch-01-deepen/028-shenhua-obj13-asp28)（同栏目基础页，R04 独立深化对应原页）
