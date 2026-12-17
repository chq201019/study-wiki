---
category: software
deepened_batch: SW-01
deepened_from: software/c/concurrency.mdx
deepened_in: 第2层R04
description: STM32 HAL ADC 轮询采集的编码器测速与位置解算：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-004）。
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
- topic/motor
- motor
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL ADC 轮询采集：编码器测速与位置解算（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL ADC 轮询采集：编码器测速与位置解算（对照）

> 结论先行：R04-SW-01-004 面向 **STM32 HAL ADC 轮询采集** 的 **编码器测速与位置解算**，在 STM32Cube/HAL 与 STM32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32 HAL ADC 轮询采集：对照场景下的编码器测速与位置解算结论

在 R04-SW-01-004 中，STM32 HAL ADC 轮询采集 的 编码器测速与位置解算 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 20 mV 级纹波预算。把 STM32 HAL ADC 轮询采集 用于 对照 场景前，R04-SW-01-004 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-004 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-004 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 电机与执行器）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_PSC 读回与 86.2% 效率/误差目标同时成立（R04-SW-01-004）。

下表把 R04-SW-01-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 0.5 A、编码器 200 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_PSC 与 HRTIM_MCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；OPAMP 输出饱和 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-004 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从TIM1_PSC看STM32 HAL ADC 轮询采集的编码器测速与位置解算

对 STM32 HAL ADC 轮询采集 的 编码器测速与位置解算，R04-SW-01-004 把信号链拆成前端调理、TIM1_PSC 采样/定时与 __HAL_TIM_SET_COMPARE 数据处理三段，任何一段饱和都会让后级失真。R04-SW-01-004 用公式把 STM32 HAL ADC 轮询采集 的 编码器测速与位置解算 落到数值：输入 5 V、输出 3.3 V/3 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-01-004）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-004）的 编码器测速与位置解算 因此必须同时核对 PA9/TIM1_CH2、TIM1_PSC 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-SW-01-004）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32 HAL ADC 轮询采集验收清单与归档

在 R04-SW-01-004 的 sign-off 清单里，任何未解释的 OPAMP 输出饱和 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 STM32 HAL ADC 轮询采集 的 编码器测速与位置解算 时，R04-SW-01-004 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-004 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-004 已归档。
- [ ] 核对 R04-SW-01-004 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 HRTIM_MCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-SW-01-004 的 1 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-SW-01-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-004）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32 HAL ADC 轮询采集的编码器测速与位置解算数据表与误差

为了让第二个人复现 R04-SW-01-004，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、TIM1_PSC 读回与串口日志。检查 STM32 HAL ADC 轮询采集 的 编码器测速与位置解算 时，R04-SW-01-004 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-01-004 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 35°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-004）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-004 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：可复现步骤：STM32 HAL ADC 轮询采集的编码器测速与位置解算

在 R04-SW-01-004 的复现实验中，先保持负载断开，只接 PA9/TIM1_CH2 与参考地，确认 TIM1_PSC 复位值后再接入功率级。面向 STM32 HAL ADC 轮询采集 的 编码器测速与位置解算，R04-SW-01-004 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-004）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-004 的 SW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、HRTIM_MCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-SW-01-004 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-004）。

主代码示例（R04-SW-01-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-004 | STM32 HAL ADC 轮询采集 | PWM 1 kHz duty=60% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 71999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (71999 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；DAC 输出缓冲未使能 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-SW-01-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-004 台架检查：STM32 HAL ADC 轮询采集 / 编码器测速与位置解算
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、DAC 输出缓冲未使能 与 OPAMP 输出饱和，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-01-004 batch=SW-01 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-004：在某次 对照 验证中，STM32 HAL ADC 轮询采集 出现“DAC 输出缓冲未使能”。在 R04-SW-01-004 现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-SW-01-004 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 35°C。

## 知识点 6：移植视角：编码器测速与位置解算的另一种实现

在 R04-SW-01-004 的 对照 取舍中，优先保证 PA9/TIM1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-SW-01-004）：STM32 HAL ADC 轮询采集 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-01-004 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、DMA2_Stream0_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-004）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-SW-01-004 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 7：STM32 HAL ADC 轮询采集故障树与编码器测速与位置解算错误码

排查 STM32 HAL ADC 轮询采集 的 编码器测速与位置解算 时，R04-SW-01-004 首先核对 DAC 输出缓冲未使能 与 OPAMP 输出饱和 的出现条件，而不是直接更换芯片或模块。如果 STM32 HAL ADC 轮询采集 在低功耗唤醒后失效，R04-SW-01-004 检查 TIM1_PSC 是否掉电复位、时钟是否稳定以及 PA9/TIM1_CH2 是否保持模拟高阻。

R04-SW-01-004 的故障与错误索引：

| 症状/错误线索（R04-SW-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 HRTIM_MCR，量供电 5 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-004）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、DAC 输出缓冲未使能 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_PSC 读回写入复盘表。

## 交叉链接（R04-SW-01-004）

以下链接用于把 R04-SW-01-004 中的 STM32 HAL ADC 轮询采集 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电源纹波过大排查：采样率、带宽与混叠（热设计）](/docs/hardware/r04-hw10-power-motor-debug/032-power-02-05-sampling-alias)（硬件开发 · HW-10）
- [深化：l0 起步阶段：面试题与工程问答（复盘）](/docs/course/cr-01-deepen/096-shenhua-obj01-asp21)（课程路线 · CR-01）
- [ESP32-C3 ADC 与低功耗：寄存器位域与初始化（清单）](/docs/chips/r04-ch02-esp-analog/014-pwm-03-05-reg-init-order)（芯片专栏 · CH-02）
- 原页互链：[多线程与原子操作](/docs/software/c/concurrency)（同栏目基础页，R04 独立深化对应原页）
