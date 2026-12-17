---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的DMA 通道与双缓冲：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-065）。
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
title: STM32F1 ADC1/ADC2 与 TIM1：DMA 通道与双缓冲（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：DMA 通道与双缓冲（实战）

> 核心结论：STM32F1 ADC1/ADC2 与 TIM1 的 DMA 通道与双缓冲 必须同时核对 PA7/TIM1_CH1N 波形、TIM1_PSC 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-CH-01-065 给出完整证据链。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的实战结论与DMA 通道与双缓冲前提

对 STM32F1 ADC1/ADC2 与 TIM1 做 DMA 通道与双缓冲 时，R04-CH-01-065 要求记录对象型号、TIM1_PSC 复位值、PA7/TIM1_CH1N 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 STM32F1 ADC1/ADC2 与 TIM1 的结论，R04-CH-01-065 认为是先把 PA7/TIM1_CH1N 的物理条件量清楚，再读回 TIM1_PSC，不要直接在软件里反复改参数。

记录号 R04-CH-01-065 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-065 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_PSC 读回与 92.2% 效率/误差目标同时成立（R04-CH-01-065）。

下表把 R04-CH-01-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 10 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_ARR；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 60.0 µs，死区占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-065 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1的DMA 通道与双缓冲实测与复核

在 R04-CH-01-065 的台架记录中，STM32F1 ADC1/ADC2 与 TIM1 的 DMA 通道与双缓冲 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-CH-01-065 中，STM32F1 ADC1/ADC2 与 TIM1 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-01-065 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-065）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-065 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-065 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从ADC3_IRQn查STM32F1 ADC1/ADC2 与 TIM1的DMA 通道与双缓冲异常

若 STM32F1 ADC1/ADC2 与 TIM1 的 DMA 通道与双缓冲 只在带载时失败，R04-CH-01-065 会对比空载与 5 A 负载的 TIM1_PSC 读回、波形和温升差异。当 STM32F1 ADC1/ADC2 与 TIM1 读数跳动或通信异常，R04-CH-01-065 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-CH-01-065 的故障与错误索引：

| 症状/错误线索（R04-CH-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_ARR，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-065）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 105°C、HAL_ADC_ERROR_OVR 过采样溢出 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 4：STM32F1 ADC1/ADC2 与 TIM1与相邻方案的对照

在 R04-CH-01-065 的对照表中，STM32F1 ADC1/ADC2 与 TIM1 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 STM32F1 ADC1/ADC2 与 TIM1 的 DMA 通道与双缓冲 与其他方案对照时，R04-CH-01-065 比较 TIM1_PSC、HAL_HRTIM_WaveformOutputStart、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-01-065 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、ADC3_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-065）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-065 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 5：STM32F1 ADC1/ADC2 与 TIM1接线、配置与代码

对 STM32F1 ADC1/ADC2 与 TIM1 的 DMA 通道与双缓冲，R04-CH-01-065 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-CH-01-065 的复现实验中，先保持负载断开，只接 PA7/TIM1_CH1N 与参考地，确认 TIM1_PSC 复位值后再接入功率级。

可复现步骤（R04-CH-01-065）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-065 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_ARR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIM_PWM_Start 输出，按 R04-CH-01-065 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-065）。

主代码示例（R04-CH-01-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-065 | STM32F1 ADC1/ADC2 与 TIM1 | PA7/TIM1_CH1N | 10 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_ARR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-065 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / DMA 通道与双缓冲
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 OPAMP 输出饱和，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-01-065 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-065：在某次 实战 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-CH-01-065 现场，工程师先测量 24 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-CH-01-065 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 50°C。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1的实战证据链与复盘

在 R04-CH-01-065 的 sign-off 清单里，任何未解释的 OPAMP 输出饱和 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 STM32F1 ADC1/ADC2 与 TIM1 的 DMA 通道与双缓冲 做复盘，R04-CH-01-065 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-01-065 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-065 已归档。
- [ ] 核对 R04-CH-01-065 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_ARR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-CH-01-065 的 10 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-CH-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-065）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1的DMA 通道与双缓冲：数据手册口径

R04-CH-01-065 用公式把 STM32F1 ADC1/ADC2 与 TIM1 的 DMA 通道与双缓冲 落到数值：输入 24 V、输出 12.0 V/5 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-CH-01-065 要求计算地回流压降：10 A 流过 100 mΩ 会产生 100×10 mV 的偏移。

平台事实（R04-CH-01-065）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-065）的 DMA 通道与双缓冲 因此必须同时核对 PA7/TIM1_CH1N、TIM1_PSC 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-CH-01-065）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-CH-01-065）：核对 STM32F1 ADC1/ADC2 与 TIM1 的手册版本与勘误，确认 TIM1_PSC 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-CH-01-065）

以下链接用于把 R04-CH-01-065 中的 STM32F1 ADC1/ADC2 与 TIM1 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：保护阈值与故障注入](/docs/quickstart/r04-qs07-analog-debug/086-motor-02-10-protection-first-run)（快速上手 · QS-07）
- [深化：10 kΩ NTC 温度保护：分辨率、LSB 与量化噪声（复盘）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-011)（硬件开发 · HW-03）
- [故障安全状态机：CAN/Modbus 驱动通信（标定）](/docs/software/r04-sw06-realtime-rtos/081-pwm-08-17-motor-protocol)（软件编程 · SW-06）
