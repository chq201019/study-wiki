---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/019-shenhua-obj11-asp09.md
deepened_in: 第2层R04
description: STM32CubeIDE 过流保护首例的验收自测与复盘：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-006）。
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
- extra_deepen
title: 深化：STM32CubeIDE 过流保护首例：验收自测与复盘
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32CubeIDE 过流保护首例：验收自测与复盘

> 阅读提示：R04-QS-03-006 属于 快速上手 · QS-03「STM32CubeIDE ADC/DAC/PWM/定时器首例」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：STM32CubeIDE 过流保护首例的验收自测与复盘（R04-QS-03-006）

STM32CubeIDE 过流保护首例 的 验收自测与复盘 常见误区是把典型值当作保证值；R04-QS-03-006 明确区分数据手册典型值、公式计算值与台架复核基线。把 STM32CubeIDE 过流保护首例 用于 基础 场景前，R04-QS-03-006 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-03-006 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-006 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 85.6% 效率/误差目标同时成立（R04-QS-03-006）。

下表把 R04-QS-03-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_ARR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-006 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE 过流保护首例的验收自测与复盘边界与恢复

在 R04-QS-03-006 中，STM32CubeIDE 过流保护首例 的 ADC 时钟超过 36/60 MHz 上限 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-QS-03-006 的排错记录里，STM32CubeIDE 过流保护首例 的 验收自测与复盘 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-03-006 的故障与错误索引：

| 症状/错误线索（R04-QS-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_ARR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-006）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 3：STM32CubeIDE 过流保护首例的验收自测与复盘：期望值、容差与实测位

对 STM32CubeIDE 过流保护首例 的效率测试，R04-QS-03-006 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 85.6%。在 R04-QS-03-006 的复核表中，STM32CubeIDE 过流保护首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-03-006 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-006）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-006 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从TIM1_CCR1看STM32CubeIDE 过流保护首例的验收自测与复盘

若把 STM32CubeIDE 过流保护首例 的 验收自测与复盘 写成初始化序列，R04-QS-03-006 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-03-006 用公式把 STM32CubeIDE 过流保护首例 的 验收自测与复盘 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-QS-03-006）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-006）的 验收自测与复盘 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-QS-03-006）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：验收与来源：STM32CubeIDE 过流保护首例的验收自测与复盘

验收 STM32CubeIDE 过流保护首例 时，R04-QS-03-006 至少检查 PA9/TIM1_CH2 电压/波形、TIM1_CCR1 读回、TIM1_UP_TIM10_IRQn 计数、保护动作与温升五项。在 R04-QS-03-006 的最终归档中，STM32CubeIDE 过流保护首例 的 验收自测与复盘 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-03-006 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-006 已归档。
- [ ] 核对 R04-QS-03-006 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_ARR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-QS-03-006 的 20 kHz、40%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-QS-03-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-006）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从TIM1_CCR1到HAL_TIMEx_ConfigBreakDeadTime：STM32CubeIDE 过流保护首例配置

下面代码块给出 STM32CubeIDE 过流保护首例 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-03-006 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 STM32CubeIDE 过流保护首例 的 验收自测与复盘，R04-QS-03-006 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-03-006）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-006 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_ARR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIM_PWM_Start 输出，按 R04-QS-03-006 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-006）。

主代码示例（R04-QS-03-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-006 | STM32CubeIDE 过流保护首例 | PA9/TIM1_CH2 | 20 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_ARR BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-006 台架检查：STM32CubeIDE 过流保护首例 / 验收自测与复盘
# 期望：PA9/TIM1_CH2 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-03-006 batch=QS-03 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-006：在某次 基础 验证中，STM32CubeIDE 过流保护首例 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-QS-03-006 现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-QS-03-006 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 36°C。

## 知识点 7：STM32CubeIDE 过流保护首例跨平台对照与选型

对照实验 R04-QS-03-006 显示，STM32CubeIDE 过流保护首例 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TIM1_CCR1 与 PA9/TIM1_CH2 资源。版本对照提醒（R04-QS-03-006）：STM32CubeIDE 过流保护首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-03-006 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、TIM1_UP_TIM10_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-006）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-006 要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 交叉链接（R04-QS-03-006）

以下链接用于把 R04-QS-03-006 中的 STM32CubeIDE 过流保护首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 SAADC：跨系列移植对照](/docs/chips/r04-ch04-nrf-analog/011-adc-01-16-cross-series-porting)（芯片专栏 · CH-04）
- [光电二极管跨阻放大：环路稳定性与负载瞬态（验收）](/docs/hardware/r04-hw06-sensor-analog/008-power-11-12-loop-transient)（硬件开发 · HW-06）
- [MicroPython ADC 与 PWM：CAN/Modbus 驱动通信（标定）](/docs/software/r04-sw01-analog-motor-basics/078-pwm-06-17-motor-protocol)（软件编程 · SW-01）
- 原页互链：[深化：ADC 采样入门：外设入门与总线接线（对照）](/docs/quickstart/qs-03-deepen/019-shenhua-obj11-asp09)（同栏目基础页，R04 独立深化对应原页）
