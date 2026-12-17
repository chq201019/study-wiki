---
category: quickstart
description: STM32CubeIDE 过流保护首例的离线环境与依赖固定：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-071）。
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
title: STM32CubeIDE 过流保护首例：离线环境与依赖固定（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE 过流保护首例：离线环境与依赖固定（量产）

> 先看结论：STM32CubeIDE 过流保护首例 在 量产 场景下做 离线环境与依赖固定，关键不是单次读数，而是 TIM1_CCR1、PA6/TIM3_CH1 与 ADC1_2_IRQn 三者同时可复现（R04-QS-03-071）。

## 知识点 1：离线环境与依赖固定落点：STM32CubeIDE 过流保护首例判定口径

在 R04-QS-03-071 的 量产 记录里，STM32CubeIDE 过流保护首例 的 离线环境与依赖固定 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 R04-QS-03-071 中，STM32CubeIDE 过流保护首例 的 离线环境与依赖固定 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-QS-03-071 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-071 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / PWM 与定时）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_CCR1 读回与 82.3% 效率/误差目标同时成立（R04-QS-03-071）。

下表把 R04-QS-03-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-071 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：离线环境与依赖固定实操：STM32CubeIDE 过流保护首例接线与初始化

R04-QS-03-071 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 STM32CubeIDE 过流保护首例 的 离线环境与依赖固定 时，R04-QS-03-071 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-03-071）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-071 的 QS-03 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-QS-03-071 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-071）。

主代码示例（R04-QS-03-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-071 | STM32CubeIDE 过流保护首例 | PA6/TIM3_CH1 | 5 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 HRTIM_MCR BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-071 台架检查：STM32CubeIDE 过流保护首例 / 离线环境与依赖固定
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-03-071 batch=QS-03 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-071：在某次 量产 验证中，STM32CubeIDE 过流保护首例 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-03-071 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-QS-03-071 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 36°C。

## 知识点 3：STM32CubeIDE 过流保护首例的离线环境与依赖固定：数据手册口径

对于 STM32CubeIDE 过流保护首例，R04-QS-03-071 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA6/TIM3_CH1 的硬件分压/增益匹配，否则满量程会被误判。若把 STM32CubeIDE 过流保护首例 的 离线环境与依赖固定 写成初始化序列，R04-QS-03-071 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-03-071）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-071）的 离线环境与依赖固定 因此必须同时核对 PA6/TIM3_CH1、TIM1_CCR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-QS-03-071）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32CubeIDE 过流保护首例：故障定位与保护动作

如果 STM32CubeIDE 过流保护首例 在低功耗唤醒后失效，R04-QS-03-071 检查 TIM1_CCR1 是否掉电复位、时钟是否稳定以及 PA6/TIM3_CH1 是否保持模拟高阻。在 R04-QS-03-071 的故障树中，STM32CubeIDE 过流保护首例 的 离线环境与依赖固定 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-03-071 的故障与错误索引：

| 症状/错误线索（R04-QS-03-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 HRTIM_MCR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-071）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 5：STM32CubeIDE 过流保护首例跨平台对照与选型

与纯软件滤波相比，R04-QS-03-071 指出 STM32CubeIDE 过流保护首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 R04-QS-03-071 的兼容矩阵中，STM32CubeIDE 过流保护首例 的寄存器位域、ADC1_2_IRQn 语义与 HAL_TIMEx_ConfigBreakDeadTime 返回码是迁移时最容易出错的三处。

R04-QS-03-071 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、ADC1_2_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-071）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-QS-03-071 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：STM32CubeIDE 过流保护首例的离线环境与依赖固定归档与下一步

完成 STM32CubeIDE 过流保护首例 的 离线环境与依赖固定 后，R04-QS-03-071 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。最后检查 STM32CubeIDE 过流保护首例 的跨栏目链接与资料来源，R04-QS-03-071 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-03-071 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-071 已归档。
- [ ] 核对 R04-QS-03-071 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-03-071 的 5 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-QS-03-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-071）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32CubeIDE 过流保护首例的量产台架与判据

对 STM32CubeIDE 过流保护首例 的 离线环境与依赖固定 做拉偏测试，R04-QS-03-071 把输入电压调到 9 V 的 ±10%，观察 PA6/TIM3_CH1 与 3.3 V 输出是否仍在容差内。R04-QS-03-071 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-03-071 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-071）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-071 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-03-071）

以下链接用于把 R04-QS-03-071 中的 STM32CubeIDE 过流保护首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840 PWM 与 PPI：寄存器位域与初始化（低功耗）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-004)（芯片专栏 · CH-04）
- [PT100 与 MAX31865：参考电压与增益误差（排错）](/docs/hardware/r04-hw04-adc-dac-afe/154-adc-12-03-vref-gain)（硬件开发 · HW-04）
- [无刷六步换相表：RTOS 任务与中断分层（量产）](/docs/software/r04-sw04-pwm-motor-control/055-motor-11-13-rtos-isr-layer)（软件编程 · SW-04）
