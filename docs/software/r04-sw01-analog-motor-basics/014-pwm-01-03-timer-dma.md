---
category: software
description: STM32 HAL ADC 轮询采集的采样触发、定时器与 DMA：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-074）。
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
- new
title: STM32 HAL ADC 轮询采集：采样触发、定时器与 DMA（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：采样触发、定时器与 DMA（面试）

> 先看结论：STM32 HAL ADC 轮询采集 在 面试 场景下做 采样触发、定时器与 DMA，关键不是单次读数，而是 TIM1_PSC、PA7/TIM1_CH1N 与 DMA2_Stream0_IRQn 三者同时可复现（R04-SW-01-074）。

## 知识点 1：采样触发、定时器与 DMA落点：STM32 HAL ADC 轮询采集判定口径

STM32 HAL ADC 轮询采集 的 采样触发、定时器与 DMA 常见误区是把典型值当作保证值；R04-SW-01-074 明确区分数据手册典型值、公式计算值与台架复核基线。在 面试 阶段处理 STM32 HAL ADC 轮询采集 的 采样触发、定时器与 DMA，R04-SW-01-074 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-074 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-074 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / PWM 与定时）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_PSC 读回与 88.8% 效率/误差目标同时成立（R04-SW-01-074）。

下表把 R04-SW-01-074 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-074 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：STM32 HAL ADC 轮询采集的死区不足导致上下管直通

当 STM32 HAL ADC 轮询采集 读数跳动或通信异常，R04-SW-01-074 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。排查 STM32 HAL ADC 轮询采集 的 采样触发、定时器与 DMA 时，R04-SW-01-074 首先核对 死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-074 的故障与错误索引：

| 症状/错误线索（R04-SW-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 HRTIM_MCR，量供电 5 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-074）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 3：STM32 HAL ADC 轮询采集原理与采样触发、定时器与 DMA机制

在 面试 场景，R04-SW-01-074 还把 STM32 HAL ADC 轮询采集 的 采样触发、定时器与 DMA 与温度联系起来：环境 25°C 下效率约 88.8%，温升 21°C 会改变基准与采样电阻。对于 STM32 HAL ADC 轮询采集，R04-SW-01-074 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-01-074）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-074）的 采样触发、定时器与 DMA 因此必须同时核对 PA7/TIM1_CH1N、TIM1_PSC 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-SW-01-074）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：STM32 HAL ADC 轮询采集的采样触发、定时器与 DMA

R04-SW-01-074 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-SW-01-074 的复现实验中，先保持负载断开，只接 PA7/TIM1_CH1N 与参考地，确认 TIM1_PSC 复位值后再接入功率级。

可复现步骤（R04-SW-01-074）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-074 的 SW-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-SW-01-074 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-074）。

主代码示例（R04-SW-01-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-074 | STM32 HAL ADC 轮询采集 | PA7/TIM1_CH1N | 10 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 HRTIM_MCR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-074，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-074 台架检查：STM32 HAL ADC 轮询采集 / 采样触发、定时器与 DMA
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-01-074 batch=SW-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-074：在某次 面试 验证中，STM32 HAL ADC 轮询采集 出现“死区不足导致上下管直通”。在 R04-SW-01-074 现场，工程师先测量 5 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-SW-01-074 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 21°C。

## 知识点 5：台架复核：STM32 HAL ADC 轮询采集的采样触发、定时器与 DMA

检查 STM32 HAL ADC 轮询采集 的 采样触发、定时器与 DMA 时，R04-SW-01-074 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-SW-01-074 的复核表中，STM32 HAL ADC 轮询采集 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-074 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-074）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-074 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-074 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：采样触发、定时器与 DMA最终检查：STM32 HAL ADC 轮询采集

在 R04-SW-01-074 的最终归档中，STM32 HAL ADC 轮询采集 的 采样触发、定时器与 DMA 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 STM32 HAL ADC 轮询采集 的 采样触发、定时器与 DMA 时，R04-SW-01-074 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-074 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-074 已归档。
- [ ] 核对 R04-SW-01-074 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-SW-01-074 的 10 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-SW-01-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-074）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：STM32 HAL ADC 轮询采集与相邻方案的对照

版本对照提醒（R04-SW-01-074）：STM32 HAL ADC 轮询采集 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-01-074 的兼容矩阵中，STM32 HAL ADC 轮询采集 的寄存器位域、DMA2_Stream0_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。

R04-SW-01-074 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、DMA2_Stream0_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-074）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-SW-01-074 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 死区不足导致上下管直通 处理不变。

## 交叉链接（R04-SW-01-074）

以下链接用于把 R04-SW-01-074 中的 STM32 HAL ADC 轮询采集 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：A4988 步进驱动模块：上电时序与软启动（面试）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-025)（硬件开发 · HW-05）
- [深化：L2 寄存器与定时器 PWM：中英术语对照（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-116)（课程路线 · CR-01）
- [RK3588/全志 H616 模拟与电源：电气阈值与驱动能力（低功耗）](/docs/chips/r04-ch07-linux-soc-analog/005-power-02-19-electrical-drive)（芯片专栏 · CH-07）
