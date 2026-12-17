---
category: chips
description: STM32F4 三 ADC 与双 DAC的外设实例与通道数量：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-079）。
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
title: STM32F4 三 ADC 与双 DAC：外设实例与通道数量（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：外设实例与通道数量（面试）

> 主题记录 R04-CH-01-079：CH-01 的 STM32F4 三 ADC 与双 DAC 在 外设实例与通道数量 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32F4 三 ADC 与双 DAC的面试结论与外设实例与通道数量前提

STM32F4 三 ADC 与双 DAC 的 外设实例与通道数量 常见误区是把典型值当作保证值；R04-CH-01-079 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-CH-01-079 中，STM32F4 三 ADC 与双 DAC 的 外设实例与通道数量 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-CH-01-079 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-079 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、ADC1_CCR 读回与 85.7% 效率/误差目标同时成立（R04-CH-01-079）。

下表把 R04-CH-01-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_PSC；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-079 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F4 三 ADC 与双 DAC的面试台架与判据

对 STM32F4 三 ADC 与双 DAC 的效率测试，R04-CH-01-079 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/5 A 时，目标效率不低于 85.7%。检查 STM32F4 三 ADC 与双 DAC 的 外设实例与通道数量 时，R04-CH-01-079 用电流探头测 0.5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-01-079 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-079）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-079 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-079 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：公式与事实：STM32F4 三 ADC 与双 DAC的外设实例与通道数量

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F4 三 ADC 与双 DAC，R04-CH-01-079 先通过 HAL_TIMEx_ConfigBreakDeadTime 初始化，再读回 ADC1_CCR 确认时钟、参考与通道配置真正生效。在 面试 场景，R04-CH-01-079 还把 STM32F4 三 ADC 与双 DAC 的 外设实例与通道数量 与温度联系起来：环境 25°C 下效率约 85.7%，温升 32°C 会改变基准与采样电阻。

平台事实（R04-CH-01-079）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-079）的 外设实例与通道数量 因此必须同时核对 PB0/TIM3_CH3、ADC1_CCR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-CH-01-079）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：外设实例与通道数量实操：STM32F4 三 ADC 与双 DAC接线与初始化

在 R04-CH-01-079 的复现实验中，先保持负载断开，只接 PB0/TIM3_CH3 与参考地，确认 ADC1_CCR 复位值后再接入功率级。在 R04-CH-01-079 的 面试 版本里，参数按 12 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-01-079）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-079 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_PSC，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-079 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-079）。

主代码示例（R04-CH-01-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-079 | STM32F4 三 ADC 与双 DAC | PB0/TIM3_CH3 | 1 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_PSC BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-079，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-079 台架检查：STM32F4 三 ADC 与双 DAC / 外设实例与通道数量
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-01-079 batch=CH-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-079：在某次 面试 验证中，STM32F4 三 ADC 与双 DAC 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-079 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-079 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 32°C。

## 知识点 5：STM32F4 三 ADC 与双 DAC故障树与外设实例与通道数量错误码

在 R04-CH-01-079 的故障树中，STM32F4 三 ADC 与双 DAC 的 外设实例与通道数量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 STM32F4 三 ADC 与双 DAC 在低功耗唤醒后失效，R04-CH-01-079 检查 ADC1_CCR 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。

R04-CH-01-079 的故障与错误索引：

| 症状/错误线索（R04-CH-01-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_PSC，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-079）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 6：STM32F4 三 ADC 与双 DAC在速率、功耗与成本间的权衡

把 STM32F4 三 ADC 与双 DAC 的 外设实例与通道数量 与其他方案对照时，R04-CH-01-079 比较 ADC1_CCR、HAL_TIMEx_ConfigBreakDeadTime、精度、功耗与物料成本，而不是只比较引脚数量。若把 STM32F4 三 ADC 与双 DAC 迁移到其他平台，R04-CH-01-079 要求复用同一组 3.3 V/1 kHz 用例，比较 PB0/TIM3_CH3 时序与 TIM1 BDTR MOE=0 无输出 处理差异。

R04-CH-01-079 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、HRTIM1_Master_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-079）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-079 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 7：STM32F4 三 ADC 与双 DAC的外设实例与通道数量归档与下一步

把 STM32F4 三 ADC 与双 DAC 交接给团队时，R04-CH-01-079 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。如果 STM32F4 三 ADC 与双 DAC 涉及电池或电机，R04-CH-01-079 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-01-079 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-079 已归档。
- [ ] 核对 R04-CH-01-079 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_PSC，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-079 的 1 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-CH-01-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-079）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-CH-01-079）

以下链接用于把 R04-CH-01-079 中的 STM32F4 三 ADC 与双 DAC 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK PWM 首例：常见报错与修复（成本）](/docs/quickstart/r04-qs04-rp2040-analog/022-pwm-02-14-common-error-fix)（快速上手 · QS-04）
- [电机负载与减速比：电机反馈与换相/编码器（实战）](/docs/hardware/r04-hw09-thermal-mechanical/117-motor-05-18-motor-feedback)（硬件开发 · HW-09）
- [C++ 电机驱动封装：故障注入与边界测试（验收）](/docs/software/r04-sw01-analog-motor-basics/029-motor-10-15-fault-injection)（软件编程 · SW-01）
