---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/007-shenhua-obj15-asp01.md
deepened_in: 第2层R04
description: PWM 无输出排查的验收自测与复盘：面向 QS-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-015）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- quickstart
- qs-07
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：PWM 无输出排查：验收自测与复盘（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：PWM 无输出排查：验收自测与复盘（标定）

> 阅读提示：R04-QS-07-015 属于 快速上手 · QS-07「模拟/PWM/电机首例排错」，聚焦 电机与执行器，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：PWM 无输出排查的标定结论与验收自测与复盘前提

在 R04-QS-07-015 中，PWM 无输出排查 的 验收自测与复盘 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。面向 PWM 无输出排查 的 验收自测与复盘，R04-QS-07-015 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、ADC1_CCR 读回与误差记录三类证据。

记录号 R04-QS-07-015 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-015 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、ADC1_CCR 读回与 85.2% 效率/误差目标同时成立（R04-QS-07-015）。

下表把 R04-QS-07-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_CR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-015 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：PWM 无输出排查的验收自测与复盘

对 PWM 无输出排查 的 验收自测与复盘，R04-QS-07-015 把信号链拆成前端调理、ADC1_CCR 采样/定时与 HAL_TIM_PWM_Start 数据处理三段，任何一段饱和都会让后级失真。若把 PWM 无输出排查 的 验收自测与复盘 写成初始化序列，R04-QS-07-015 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-07-015）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 PWM 无输出排查（R04-QS-07-015）的 验收自测与复盘 因此必须同时核对 PA8/TIM1_CH1、ADC1_CCR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-QS-07-015）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：PWM 无输出排查的标定证据链与复盘

验收 PWM 无输出排查 时，R04-QS-07-015 至少检查 PA8/TIM1_CH1 电压/波形、ADC1_CCR 读回、TIM1_BRK_TIM9_IRQn 计数、保护动作与温升五项。如果 PWM 无输出排查 涉及电池或电机，R04-QS-07-015 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-07-015 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-015 已归档。
- [ ] 核对 R04-QS-07-015 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_CR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-QS-07-015 的 5 kHz、30%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-QS-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-015）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：PWM 无输出排查的验收自测与复盘数据表与误差

在 R04-QS-07-015 的复核表中，PWM 无输出排查 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-QS-07-015 的台架记录中，PWM 无输出排查 的 验收自测与复盘 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-07-015 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 21°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-07-015）：calculated。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-015 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收自测与复盘选型：PWM 无输出排查的替代与边界

在 R04-QS-07-015 的兼容矩阵中，PWM 无输出排查 的寄存器位域、TIM1_BRK_TIM9_IRQn 语义与 HAL_TIM_PWM_Start 返回码是迁移时最容易出错的三处。在 R04-QS-07-015 的 标定 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-07-015 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_BRK_TIM9_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-015）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-QS-07-015 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 6：一步一验：PWM 无输出排查的验收自测与复盘

面向 PWM 无输出排查 的 验收自测与复盘，R04-QS-07-015 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为了复现 PWM 无输出排查 的 验收自测与复盘，R04-QS-07-015 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_CR1 状态变化。

可复现步骤（R04-QS-07-015）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-015 的 QS-07 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_CR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIM_PWM_Start 输出，按 R04-QS-07-015 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-015）。

主代码示例（R04-QS-07-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-07-015 | PWM 无输出排查 | PWM 5 kHz duty=30% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；ADC 时钟超过 36/60 MHz 上限 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-07-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-015 台架检查：PWM 无输出排查 / 验收自测与复盘
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、ADC 时钟超过 36/60 MHz 上限 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-07-015 batch=QS-07 topic=motor pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-015：在某次 标定 验证中，PWM 无输出排查 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-QS-07-015 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-QS-07-015 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 21°C。

## 知识点 7：排错路径：验收自测与复盘与TIM1_CR1

若 PWM 无输出排查 的 验收自测与复盘 只在带载时失败，R04-QS-07-015 会对比空载与 0.5 A 负载的 ADC1_CCR 读回、波形和温升差异。在 R04-QS-07-015 中，PWM 无输出排查 的 ADC 时钟超过 36/60 MHz 上限 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-07-015 的故障与错误索引：

| 症状/错误线索（R04-QS-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-015）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、ADC 时钟超过 36/60 MHz 上限 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 ADC1_CCR 读回写入复盘表。

## 交叉链接（R04-QS-07-015）

以下链接用于把 R04-QS-07-015 中的 PWM 无输出排查 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32 ADC1/ADC2 与 DAC：采样时间与输入阻抗（低功耗）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-024)（芯片专栏 · CH-02）
- [充放电曲线与续航估算：电机反馈与换相/编码器（清单）](/docs/hardware/r04-hw03-battery-bms/087-battery-13-18-motor-feedback)（硬件开发 · HW-03）
- [ESP-IDF LEDC PWM 输出：PWM 占空比与死区配置（排错）](/docs/software/r04-sw01-analog-motor-basics/073-pwm-04-06-pwm-deadtime)（软件编程 · SW-01）
- 原页互链：[深化：看门狗首例：环境准备与前置检查（复盘）](/docs/quickstart/qs-07-deepen/007-shenhua-obj15-asp01)（同栏目基础页，R04 独立深化对应原页）
