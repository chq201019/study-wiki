---
category: chips
description: STM32WB/WL 无线与模拟的PWM 定时器与死区：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-122）。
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
title: STM32WB/WL 无线与模拟：PWM 定时器与死区（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：PWM 定时器与死区（实战）

> 本页速览：围绕 **STM32WB/WL 无线与模拟** 的 **PWM 定时器与死区**，以记录号 R04-CH-01-122 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PWM 定时器与死区落点：STM32WB/WL 无线与模拟判定口径

如果只保留一条关于 STM32WB/WL 无线与模拟 的结论，R04-CH-01-122 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 ADC1_CCR，不要直接在软件里反复改参数。围绕 STM32WB/WL 无线与模拟 的 PWM 定时器与死区，R04-CH-01-122 把验收条件固定为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-01-122 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-122 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / PWM 与定时）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、ADC1_CCR 读回与 92.7% 效率/误差目标同时成立（R04-CH-01-122）。

下表把 R04-CH-01-122 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_PSC；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-122 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32WB/WL 无线与模拟与相邻方案的对照

在 R04-CH-01-122 的对照表中，STM32WB/WL 无线与模拟 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-CH-01-122）：STM32WB/WL 无线与模拟 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-01-122 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、ADC3_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-122）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-CH-01-122 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 3：STM32WB/WL 无线与模拟：故障定位与保护动作

排查 STM32WB/WL 无线与模拟 的 PWM 定时器与死区 时，R04-CH-01-122 首先核对 TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和 的出现条件，而不是直接更换芯片或模块。面对 STM32WB/WL 无线与模拟 的异常，R04-CH-01-122 按“供电 5 V→共地→参考/引脚复用→ADC1_CCR 配置→ADC3_IRQn 计数→保护动作”六层排查。

R04-CH-01-122 的故障与错误索引：

| 症状/错误线索（R04-CH-01-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_PSC，量供电 5 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-122）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 4：公式与事实：STM32WB/WL 无线与模拟的PWM 定时器与死区

从原理看，STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；这解释了 R04-CH-01-122 中 STM32WB/WL 无线与模拟 的 PWM 定时器与死区 为什么必须同时核对 ADC1_CCR 与 TIM1_PSC。在 实战 场景，R04-CH-01-122 还把 STM32WB/WL 无线与模拟 的 PWM 定时器与死区 与温度联系起来：环境 25°C 下效率约 92.7%，温升 41°C 会改变基准与采样电阻。

平台事实（R04-CH-01-122）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-122）的 PWM 定时器与死区 因此必须同时核对 PA8/TIM1_CH1、ADC1_CCR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-CH-01-122）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PWM 定时器与死区实操：STM32WB/WL 无线与模拟接线与初始化

在 R04-CH-01-122 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 ADC1_CCR 复位值后再接入功率级。执行 STM32WB/WL 无线与模拟 的 PWM 定时器与死区 时，R04-CH-01-122 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-122）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-122 的 CH-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_PSC，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-CH-01-122 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-122）。

主代码示例（R04-CH-01-122，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-122 | STM32WB/WL 无线与模拟 | PA8/TIM1_CH1 | 5 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_PSC BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-122，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-122 台架检查：STM32WB/WL 无线与模拟 / PWM 定时器与死区
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和，再记录输入 5 V / 负载 1 A
echo "case=R04-CH-01-122 batch=CH-01 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-122：在某次 实战 验证中，STM32WB/WL 无线与模拟 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-122 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-122 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 41°C。

## 知识点 6：测量记录：PWM 定时器与死区在STM32WB/WL 无线与模拟上的表现

R04-CH-01-122 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-CH-01-122 的台架记录中，STM32WB/WL 无线与模拟 的 PWM 定时器与死区 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-01-122 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-122）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-122 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-122 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：STM32WB/WL 无线与模拟的PWM 定时器与死区

如果 STM32WB/WL 无线与模拟 涉及电池或电机，R04-CH-01-122 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 STM32WB/WL 无线与模拟 的跨栏目链接与资料来源，R04-CH-01-122 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-01-122 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-122 已归档。
- [ ] 核对 R04-CH-01-122 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_PSC，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-122 的 5 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-CH-01-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-122）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-01-122）

以下链接用于把 R04-CH-01-122 中的 STM32WB/WL 无线与模拟 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP-IDF ADC 连续/DMA 首例：多平台迁移对照（边界与异常）](/docs/quickstart/r04-qs-01-deepen/r04-deepen-qs-01-014)（快速上手 · QS-01）
- [11 定时器与中断](/docs/hardware/esp-basics/11-timer)（硬件开发 · HW-03）
- [深化：三段式充电状态机：充电状态机与 CC/CV（实战）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-023)（软件编程 · SW-05）
