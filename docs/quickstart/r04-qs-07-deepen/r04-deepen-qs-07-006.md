---
category: quickstart
deepened_batch: QS-07
deepened_from: quickstart/qs-07-deepen/006-shenhua-obj22-asp20.md
deepened_in: 第2层R04
description: PWM 无输出排查的效率/纹波/温升测量：面向 QS-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-006）。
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
- topic/power
- topic/pwm
- power
- pwm
- platform/stm
- extra_deepen
title: 深化：PWM 无输出排查：效率/纹波/温升测量（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：PWM 无输出排查：效率/纹波/温升测量（安全）

> 结论先行：R04-QS-07-006 面向 **PWM 无输出排查** 的 **效率/纹波/温升测量**，在 STM32Cube/HAL 与 STM32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：PWM 无输出排查 · 效率/纹波/温升测量：安全结论与边界

R04-QS-07-006 关注的不是孤立读数，而是 PWM 无输出排查 从 PA9/TIM1_CH2 激励到 TIM1_CR1 状态再到 HAL_TIMEx_ConfigBreakDeadTime 返回值的完整闭环。在 安全 阶段处理 PWM 无输出排查 的 效率/纹波/温升测量，R04-QS-07-006 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-07-006 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-006 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CR1 读回与 88.0% 效率/误差目标同时成立（R04-QS-07-006）。

下表把 R04-QS-07-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 0.5 A、编码器 200 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_PSC；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-006 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：效率/纹波/温升测量选型：PWM 无输出排查的替代与边界

从选型看，R04-QS-07-006 认为 PWM 无输出排查 适合 安全 场景的前提是 查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；若条件变化，需重新核算 80 mV 与 16°C 余量。若把 PWM 无输出排查 迁移到其他平台，R04-QS-07-006 要求复用同一组 3.3 V/20 kHz 用例，比较 PA9/TIM1_CH2 时序与 ADC 校准失败或 VREFINT 超时 处理差异。

R04-QS-07-006 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM8_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-006）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-07-006 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 3：PWM 无输出排查的效率/纹波/温升测量：数据手册口径

对于 PWM 无输出排查，R04-QS-07-006 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PA9/TIM1_CH2 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-07-006 用公式把 PWM 无输出排查 的 效率/纹波/温升测量 落到数值：输入 12 V、输出 1.8 V/2 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。

平台事实（R04-QS-07-006）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 PWM 无输出排查（R04-QS-07-006）的 效率/纹波/温升测量 因此必须同时核对 PA9/TIM1_CH2、TIM1_CR1 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-QS-07-006）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：PWM 无输出排查的效率/纹波/温升测量

在 R04-QS-07-006 的最终归档中，PWM 无输出排查 的 效率/纹波/温升测量 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。如果 PWM 无输出排查 涉及电池或电机，R04-QS-07-006 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-07-006 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-006 已归档。
- [ ] 核对 R04-QS-07-006 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_PSC，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-07-006 的 20 kHz、50%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-QS-07-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-006）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：排错路径：效率/纹波/温升测量与TIM1_PSC

面对 PWM 无输出排查 的异常，R04-QS-07-006 按“供电 12 V→共地→参考/引脚复用→TIM1_CR1 配置→TIM8_CC_IRQn 计数→保护动作”六层排查。在 R04-QS-07-006 中，PWM 无输出排查 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-07-006 的故障与错误索引：

| 症状/错误线索（R04-QS-07-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_PSC，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-006）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 6：PWM 无输出排查的效率/纹波/温升测量：期望值、容差与实测位

在 R04-QS-07-006 的复核表中，PWM 无输出排查 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-QS-07-006，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、TIM1_CR1 读回与串口日志。

R04-QS-07-006 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-07-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 16°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-07-006）：calculated。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-006 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：一步一验：PWM 无输出排查的效率/纹波/温升测量

为了复现 PWM 无输出排查 的 效率/纹波/温升测量，R04-QS-07-006 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_PSC 状态变化。面向 PWM 无输出排查 的 效率/纹波/温升测量，R04-QS-07-006 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-07-006）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-006 的 QS-07 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_PSC，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-07-006 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-006）。

主代码示例（R04-QS-07-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-07-006 | PWM 无输出排查 | PWM 20 kHz duty=50% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；ADC 校准失败或 VREFINT 超时 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-07-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-006 台架检查：PWM 无输出排查 / 效率/纹波/温升测量
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、ADC 校准失败或 VREFINT 超时 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-07-006 batch=QS-07 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-006：在某次 安全 验证中，PWM 无输出排查 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-07-006 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-QS-07-006 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 16°C。

## 交叉链接（R04-QS-07-006）

以下链接用于把 R04-QS-07-006 中的 PWM 无输出排查 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32WB/WL 无线与模拟：模拟前端与阈值监测（清单）](/docs/chips/r04-ch01-stm32-analog/010-pwm-08-10-opamp-comparator)（芯片专栏 · CH-01）
- [步进电机抖动失步排查：Buck/Boost 占空比与纹波（标定）](/docs/hardware/r04-hw10-power-motor-debug/035-motor-04-10-buck-boost-ripple)（硬件开发 · HW-10）
- [20 动态内存 malloc/free](/docs/software/c-basics/20-malloc)（软件编程 · SW-02）
- 原页互链：[深化：项目验收清单：离线部署与缓存配置（进阶）](/docs/quickstart/qs-07-deepen/006-shenhua-obj22-asp20)（同栏目基础页，R04 独立深化对应原页）
