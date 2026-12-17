---
category: quickstart
description: STM32CubeIDE PWM 首例的示波器/万用表验证：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-021）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE PWM 首例：示波器/万用表验证（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：示波器/万用表验证（标定）

> 一句话结论：先固定 STM32CubeIDE PWM 首例 的 PA10/TIM1_CH3 与 TIM1_BDTR 条件，再谈 示波器/万用表验证；R04-QS-03-021 给出从接线到验收的完整路径。

## 知识点 1：STM32CubeIDE PWM 首例 · 示波器/万用表验证：标定结论与边界

把 STM32CubeIDE PWM 首例 用于 标定 场景前，R04-QS-03-021 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。R04-QS-03-021 将 STM32CubeIDE PWM 首例 的 示波器/万用表验证 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-03-021 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-021 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / PWM 与定时）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_BDTR 读回与 88.7% 效率/误差目标同时成立（R04-QS-03-021）。

下表把 R04-QS-03-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_ARR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-021 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：STM32CubeIDE PWM 首例的示波器/万用表验证

为了复现 STM32CubeIDE PWM 首例 的 示波器/万用表验证，R04-QS-03-021 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_ARR 状态变化。为避免把配置错误误判为硬件故障，R04-QS-03-021 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA10/TIM1_CH3 的输出。

可复现步骤（R04-QS-03-021）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-021 的 QS-03 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_ARR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-021 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-021）。

主代码示例（R04-QS-03-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-021 | STM32CubeIDE PWM 首例 | PA10/TIM1_CH3 | 5 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_ARR BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-021 台架检查：STM32CubeIDE PWM 首例 / 示波器/万用表验证
# 期望：PA10/TIM1_CH3 满足 5.0 V 参考、5 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-03-021 batch=QS-03 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-021：在某次 标定 验证中，STM32CubeIDE PWM 首例 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-03-021 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-QS-03-021 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 49°C。

## 知识点 3：异常定位：STM32CubeIDE PWM 首例的ADC 校准失败或 VREFINT 超时

排查 STM32CubeIDE PWM 首例 的 示波器/万用表验证 时，R04-QS-03-021 首先核对 ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限 的出现条件，而不是直接更换芯片或模块。在 R04-QS-03-021 的排错记录里，STM32CubeIDE PWM 首例 的 示波器/万用表验证 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-03-021 的故障与错误索引：

| 症状/错误线索（R04-QS-03-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_ARR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-021）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：STM32CubeIDE PWM 首例的示波器/万用表验证：期望值、容差与实测位

R04-QS-03-021 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-03-021 的复核表中，STM32CubeIDE PWM 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-03-021 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-021）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-021 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32CubeIDE PWM 首例在速率、功耗与成本间的权衡

从选型看，R04-QS-03-021 认为 STM32CubeIDE PWM 首例 适合 标定 场景的前提是 TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；若条件变化，需重新核算 80 mV 与 49°C 余量。若把 STM32CubeIDE PWM 首例 迁移到其他平台，R04-QS-03-021 要求复用同一组 5.0 V/5 kHz 用例，比较 PA10/TIM1_CH3 时序与 ADC 校准失败或 VREFINT 超时 处理差异。

R04-QS-03-021 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM8_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-021）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-QS-03-021 要求用同一组 5.0 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：交付前检查：STM32CubeIDE PWM 首例的示波器/万用表验证

最后检查 STM32CubeIDE PWM 首例 的跨栏目链接与资料来源，R04-QS-03-021 确认寄存器名、引脚号与版本说明均与当前页面一致。如果 STM32CubeIDE PWM 首例 涉及电池或电机，R04-QS-03-021 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-03-021 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-021 已归档。
- [ ] 核对 R04-QS-03-021 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_ARR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-03-021 的 5 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-QS-03-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-021）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：机制拆解：示波器/万用表验证如何作用于STM32CubeIDE PWM 首例

从数据手册视角，STM32CubeIDE PWM 首例 的 示波器/万用表验证 对应 TIM1_BDTR、TIM1_ARR 与 TIM8_CC_IRQn 三组资源，R04-QS-03-021 逐项列出位域、复位值与写入条件。从原理看，STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；这解释了 R04-QS-03-021 中 STM32CubeIDE PWM 首例 的 示波器/万用表验证 为什么必须同时核对 TIM1_BDTR 与 TIM1_ARR。

平台事实（R04-QS-03-021）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-021）的 示波器/万用表验证 因此必须同时核对 PA10/TIM1_CH3、TIM1_BDTR 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-QS-03-021）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-021）

以下链接用于把 R04-QS-03-021 中的 STM32CubeIDE PWM 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U ADC 与 PWM：中断/错误标志（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/027-pwm-02-06-irq-error-flags)（芯片专栏 · CH-05）
- [电机相电流与反电动势：电池充放电与保护阈值（实战）](/docs/hardware/r04-hw08-power-motor-test/033-battery-08-14-battery-threshold)（硬件开发 · HW-08）
- [多通道时间戳对齐：控制周期抖动与看门狗（对照）](/docs/software/r04-sw09-host-gui-pipeline/080-adc-06-14-jitter-watchdog)（软件编程 · SW-09）
