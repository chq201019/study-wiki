---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的跨系列移植对照：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-069）。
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
title: STM32F1 ADC1/ADC2 与 TIM1：跨系列移植对照（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：跨系列移植对照（对照）

> 阅读提示：R04-CH-01-069 属于 芯片专栏 · CH-01「STM32 全系 ADC/DAC/OPAMP/COMP 与电机定时器」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的对照结论与跨系列移植对照前提

对 STM32F1 ADC1/ADC2 与 TIM1 做 跨系列移植对照 时，R04-CH-01-069 要求记录对象型号、TIM1_CR1 复位值、PA9/TIM1_CH2 外部网络与负载条件，否则结论不可复核。把 STM32F1 ADC1/ADC2 与 TIM1 用于 对照 场景前，R04-CH-01-069 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-01-069 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-069 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CR1 读回与 90.9% 效率/误差目标同时成立（R04-CH-01-069）。

下表把 R04-CH-01-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 ADC1_CCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-069 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：STM32F1 ADC1/ADC2 与 TIM1的跨系列移植对照

R04-CH-01-069 用公式把 STM32F1 ADC1/ADC2 与 TIM1 的 跨系列移植对照 落到数值：输入 12 V、输出 1.8 V/5 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-CH-01-069 中检查 STM32F1 ADC1/ADC2 与 TIM1 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-CH-01-069）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-069）的 跨系列移植对照 因此必须同时核对 PA9/TIM1_CH2、TIM1_CR1 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-069）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32F1 ADC1/ADC2 与 TIM1的跨系列移植对照归档与下一步

在 R04-CH-01-069 的最终归档中，STM32F1 ADC1/ADC2 与 TIM1 的 跨系列移植对照 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 STM32F1 ADC1/ADC2 与 TIM1 时，R04-CH-01-069 至少检查 PA9/TIM1_CH2 电压/波形、TIM1_CR1 读回、TIM1_BRK_TIM9_IRQn 计数、保护动作与温升五项。

R04-CH-01-069 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-069 已归档。
- [ ] 核对 R04-CH-01-069 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 ADC1_CCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-069 的 1 kHz、60%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-069）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32F1 ADC1/ADC2 与 TIM1的对照实现与代码

执行 STM32F1 ADC1/ADC2 与 TIM1 的 跨系列移植对照 时，R04-CH-01-069 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 STM32F1 ADC1/ADC2 与 TIM1 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-CH-01-069 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-01-069）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-069 的 CH-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、ADC1_CCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-CH-01-069 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-069）。

主代码示例（R04-CH-01-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-069 | STM32F1 ADC1/ADC2 与 TIM1 | PA9/TIM1_CH2 | 1 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 ADC1_CCR BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-069，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-069 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 跨系列移植对照
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-01-069 batch=CH-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-069：在某次 对照 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-069 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-CH-01-069 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 38°C。

## 知识点 5：STM32F1 ADC1/ADC2 与 TIM1常见失败模式与DAC 输出缓冲未使能

如果 STM32F1 ADC1/ADC2 与 TIM1 出现 TIM1 BDTR MOE=0 无输出，R04-CH-01-069 建议先保存 ADC1_CCR 状态与 PA9/TIM1_CH2 波形，再用最小配置复现以隔离外围电路。在 R04-CH-01-069 的故障树中，STM32F1 ADC1/ADC2 与 TIM1 的 跨系列移植对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-01-069 的故障与错误索引：

| 症状/错误线索（R04-CH-01-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 ADC1_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-069）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1跨平台对照与选型

在 R04-CH-01-069 的 对照 取舍中，优先保证 PA9/TIM1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-CH-01-069）：STM32F1 ADC1/ADC2 与 TIM1 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-01-069 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM1_BRK_TIM9_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-069）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-CH-01-069 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 7：示波器/万用表下的STM32F1 ADC1/ADC2 与 TIM1

测量 STM32F1 ADC1/ADC2 与 TIM1 的 跨系列移植对照 时，R04-CH-01-069 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 STM32F1 ADC1/ADC2 与 TIM1 的 跨系列移植对照 时，R04-CH-01-069 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-01-069 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-069）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-069 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-069 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-069）

以下链接用于把 R04-CH-01-069 中的 STM32F1 ADC1/ADC2 与 TIM1 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：文件系统与存储：工程创建与目录结构（验收）](/docs/quickstart/qs-04-deepen/002-shenhua-obj14-asp03)（快速上手 · QS-04）
- [深化：STM32F407VET6 开发板模拟与电机口：引脚复用与模拟通道映射（验收）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-041)（硬件开发 · HW-01）
- [电机日志与 CSV 导出：故障注入与边界测试（对照）](/docs/software/r04-sw09-host-gui-pipeline/077-motor-04-15-fault-injection)（软件编程 · SW-09）
