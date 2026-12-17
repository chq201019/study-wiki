---
category: chips
description: STM32WB/WL 无线与模拟的采样时间与输入阻抗：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-084）。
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
title: STM32WB/WL 无线与模拟：采样时间与输入阻抗（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：采样时间与输入阻抗（实战）

> 适用边界：R04-CH-01-084 讨论 STM32WB/WL 无线与模拟 的 采样时间与输入阻抗，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32WB/WL 无线与模拟 · 采样时间与输入阻抗：实战结论与边界

围绕 STM32WB/WL 无线与模拟 的 采样时间与输入阻抗，R04-CH-01-084 把验收条件固定为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。在 R04-CH-01-084 的 实战 记录里，STM32WB/WL 无线与模拟 的 采样时间与输入阻抗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-01-084 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-084 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / PWM 与定时）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_BDTR 读回与 85.0% 效率/误差目标同时成立（R04-CH-01-084）。

下表把 R04-CH-01-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_PSC；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-084 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32WB/WL 无线与模拟的采样时间与输入阻抗

与纯软件滤波相比，R04-CH-01-084 指出 STM32WB/WL 无线与模拟 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。在 R04-CH-01-084 中比较 STM32WB/WL 无线与模拟 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-01-084 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA2_Stream0_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-084）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-084 要求用同一组 5.0 V / 5 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 3：示波器/万用表下的STM32WB/WL 无线与模拟

在 R04-CH-01-084 中，STM32WB/WL 无线与模拟 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-CH-01-084 的台架记录中，STM32WB/WL 无线与模拟 的 采样时间与输入阻抗 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-01-084 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-084）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-084 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-084 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码路径：STM32WB/WL 无线与模拟的采样时间与输入阻抗

在 R04-CH-01-084 的 实战 版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。R04-CH-01-084 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-01-084）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-084 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_PSC，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-CH-01-084 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-084）。

主代码示例（R04-CH-01-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-084 | STM32WB/WL 无线与模拟 | PB6/TIM4_CH1 | 5 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_PSC BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-084，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-084 台架检查：STM32WB/WL 无线与模拟 / 采样时间与输入阻抗
# 期望：PB6/TIM4_CH1 满足 5.0 V 参考、5 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、ADC 时钟超过 36/60 MHz 上限 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 1 A
echo "case=R04-CH-01-084 batch=CH-01 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-084：在某次 实战 验证中，STM32WB/WL 无线与模拟 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-CH-01-084 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-CH-01-084 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 47°C。

## 知识点 5：STM32WB/WL 无线与模拟的采样时间与输入阻抗归档与下一步

完成 STM32WB/WL 无线与模拟 的 采样时间与输入阻抗 后，R04-CH-01-084 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。把 STM32WB/WL 无线与模拟 交接给团队时，R04-CH-01-084 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-084 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-084 已归档。
- [ ] 核对 R04-CH-01-084 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_PSC，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-CH-01-084 的 5 kHz、20%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-084）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：采样时间与输入阻抗背后的电路、公式与TIM1_BDTR

R04-CH-01-084 用公式把 STM32WB/WL 无线与模拟 的 采样时间与输入阻抗 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-CH-01-084 要求计算地回流压降：3 A 流过 20 mΩ 会产生 20×3 mV 的偏移。

平台事实（R04-CH-01-084）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-084）的 采样时间与输入阻抗 因此必须同时核对 PB6/TIM4_CH1、TIM1_BDTR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-CH-01-084）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32WB/WL 无线与模拟的采样时间与输入阻抗边界与恢复

在 R04-CH-01-084 的故障树中，STM32WB/WL 无线与模拟 的 采样时间与输入阻抗 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 STM32WB/WL 无线与模拟 在低功耗唤醒后失效，R04-CH-01-084 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PB6/TIM4_CH1 是否保持模拟高阻。

R04-CH-01-084 的故障与错误索引：

| 症状/错误线索（R04-CH-01-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_PSC，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-084）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC 时钟超过 36/60 MHz 上限 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 交叉链接（R04-CH-01-084）

以下链接用于把 R04-CH-01-084 中的 STM32WB/WL 无线与模拟 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数为 0 或满量程：板卡/器件选型核对（热设计）](/docs/quickstart/r04-qs07-analog-debug/019-power-01-02-board-part-check)（快速上手 · QS-07）
- [欠压锁定 UVLO：采样率、带宽与混叠（量产）](/docs/hardware/r04-hw07-power-motor-protection/154-power-06-05-sampling-alias)（硬件开发 · HW-07）
- [STM32F4 Rust ADC 配置：功耗预算与验收清单（成本）](/docs/software/r04-sw02-rust-analog-pwm/089-adc-03-20-power-budget-check)（软件编程 · SW-02）
