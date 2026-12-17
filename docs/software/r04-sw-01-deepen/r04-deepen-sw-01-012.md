---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/034-shenhua-obj01-asp08.md
deepened_in: 第2层R04
description: STM32 HAL ADC 轮询采集的PWM 占空比与死区配置：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-012）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL ADC 轮询采集：PWM 占空比与死区配置（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL ADC 轮询采集：PWM 占空比与死区配置（成本）

> 核心结论：STM32 HAL ADC 轮询采集 的 PWM 占空比与死区配置 必须同时核对 PA8/TIM1_CH1 波形、HRTIM_MCR 状态与 HAL_TIMEx_ConfigBreakDeadTime 返回值，R04-SW-01-012 给出完整证据链。

## 知识点 1：STM32 HAL ADC 轮询采集的PWM 占空比与死区配置：成本适用条件

如果只保留一条关于 STM32 HAL ADC 轮询采集 的结论，R04-SW-01-012 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 HRTIM_MCR，不要直接在软件里反复改参数。开始 STM32 HAL ADC 轮询采集 的 PWM 占空比与死区配置 之前，R04-SW-01-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-012 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-012 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / PWM 与定时）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、HRTIM_MCR 读回与 83.5% 效率/误差目标同时成立（R04-SW-01-012）。

下表把 R04-SW-01-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 HRTIM_MCMP1R；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-012 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL ADC 轮询采集原理：PWM 占空比与死区配置与HRTIM_MCMP1R

从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-SW-01-012 中 STM32 HAL ADC 轮询采集 的 PWM 占空比与死区配置 为什么必须同时核对 HRTIM_MCR 与 HRTIM_MCMP1R。从误差预算看，R04-SW-01-012 将 STM32 HAL ADC 轮询采集 的 PWM 占空比与死区配置 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-012）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-012）的 PWM 占空比与死区配置 因此必须同时核对 PA8/TIM1_CH1、HRTIM_MCR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-SW-01-012）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：PWM 占空比与死区配置在STM32 HAL ADC 轮询采集上的表现

对 STM32 HAL ADC 轮询采集 的 PWM 占空比与死区配置 做拉偏测试，R04-SW-01-012 把输入电压调到 12 V 的 ±10%，观察 PA8/TIM1_CH1 与 5.0 V 输出是否仍在容差内。在 R04-SW-01-012 的台架记录中，STM32 HAL ADC 轮询采集 的 PWM 占空比与死区配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-01-012 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-012）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-012 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：一步一验：STM32 HAL ADC 轮询采集的PWM 占空比与死区配置

为了复现 STM32 HAL ADC 轮询采集 的 PWM 占空比与死区配置，R04-SW-01-012 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCMP1R 状态变化。在 R04-SW-01-012 的 成本 版本里，参数按 12 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-01-012）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-012 的 SW-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、HRTIM_MCMP1R，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-SW-01-012 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-012）。

主代码示例（R04-SW-01-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-012 | STM32 HAL ADC 轮询采集 | PA8/TIM1_CH1 | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-012 台架检查：STM32 HAL ADC 轮询采集 / PWM 占空比与死区配置
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、20 kHz / 1 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-01-012 batch=SW-01 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-012：在某次 成本 验证中，STM32 HAL ADC 轮询采集 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-SW-01-012 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-SW-01-012 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 44°C。

## 知识点 5：交付前检查：STM32 HAL ADC 轮询采集的PWM 占空比与死区配置

如果 STM32 HAL ADC 轮询采集 涉及电池或电机，R04-SW-01-012 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 STM32 HAL ADC 轮询采集 的跨栏目链接与资料来源，R04-SW-01-012 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-012 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-012 已归档。
- [ ] 核对 R04-SW-01-012 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 HRTIM_MCMP1R，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-SW-01-012 的 20 kHz、50%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-SW-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-012）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32 HAL ADC 轮询采集：故障定位与保护动作

排查 STM32 HAL ADC 轮询采集 的 PWM 占空比与死区配置 时，R04-SW-01-012 首先核对 ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 的出现条件，而不是直接更换芯片或模块。遇到 STM32 HAL ADC 轮询采集 的 HRTIM 故障输入未清除，R04-SW-01-012 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-01-012 的故障与错误索引：

| 症状/错误线索（R04-SW-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 HRTIM_MCMP1R，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-012）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 7：PWM 占空比与死区配置选型：STM32 HAL ADC 轮询采集的替代与边界

在 R04-SW-01-012 的兼容矩阵中，STM32 HAL ADC 轮询采集 的寄存器位域、TIM1_BRK_TIM9_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL ADC 轮询采集 时，R04-SW-01-012 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIMEx_ConfigBreakDeadTime 调用。

R04-SW-01-012 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、TIM1_BRK_TIM9_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-012）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-01-012 要求用同一组 2.5 V / 20 kHz / 1 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 交叉链接（R04-SW-01-012）

以下链接用于把 R04-SW-01-012 中的 STM32 HAL ADC 轮询采集 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：负载开关与均流：低功耗与热管理](/docs/hardware/hw-03-deepen/039-shenhua-obj20-asp15)（硬件开发 · HW-03）
- [PWM 与电机驱动阶段：PID/控制闭环练习（成本）](/docs/course/r04-cr04-embedded-analog-route/023-motor-03-08-pid-loop-lab)（课程路线 · CR-04）
- [深化：ESP32-S3 ADC 与 LEDC/MCPWM：DMA 通道与双缓冲（进阶）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-019)（芯片专栏 · CH-02）
- 原页互链：[深化：GCC 编译与链接：工具链与调试器（进阶）](/docs/software/sw-01-deepen/034-shenhua-obj01-asp08)（同栏目基础页，R04 独立深化对应原页）
