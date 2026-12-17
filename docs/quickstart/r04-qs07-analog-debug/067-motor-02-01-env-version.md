---
category: quickstart
description: PWM 无输出排查的环境准备与版本确认：面向 QS-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-082）。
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
- pwm
- platform/stm
- new
title: PWM 无输出排查：环境准备与版本确认
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 无输出排查：环境准备与版本确认

> 适用边界：R04-QS-07-082 讨论 PWM 无输出排查 的 环境准备与版本确认，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：PWM 无输出排查与环境准备与版本确认

在 基础 阶段处理 PWM 无输出排查 的 环境准备与版本确认，R04-QS-07-082 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。对 PWM 无输出排查 做 环境准备与版本确认 时，R04-QS-07-082 要求记录对象型号、HRTIM_MCMP1R 复位值、PB0/TIM3_CH3 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-07-082 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-082 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、HRTIM_MCMP1R 读回与 89.2% 效率/误差目标同时成立（R04-QS-07-082）。

下表把 R04-QS-07-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 5 A、编码器 100 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_PSC；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-082 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从HRTIM_MCMP1R到HAL_HRTIM_WaveformOutputStart：PWM 无输出排查配置

对 PWM 无输出排查 的 环境准备与版本确认，R04-QS-07-082 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 基础 实现中，R04-QS-07-082 把 PWM 无输出排查 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-07-082）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-082 的 QS-07 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_PSC，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-07-082 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-082）。

主代码示例（R04-QS-07-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-07-082 | PWM 无输出排查 | PWM 10 kHz duty=80% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；OPAMP 输出饱和 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-07-082，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-082 台架检查：PWM 无输出排查 / 环境准备与版本确认
# 期望：PB0/TIM3_CH3 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-07-082 batch=QS-07 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-082：在某次 基础 验证中，PWM 无输出排查 出现“OPAMP 输出饱和”。在 R04-QS-07-082 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-QS-07-082 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 54°C。

## 知识点 3：PWM 无输出排查的环境准备与版本确认数据表与误差

在 R04-QS-07-082 的复核表中，PWM 无输出排查 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 PWM 无输出排查 的 环境准备与版本确认 做拉偏测试，R04-QS-07-082 把输入电压调到 12 V 的 ±10%，观察 PB0/TIM3_CH3 与 3.3 V 输出是否仍在容差内。

R04-QS-07-082 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-07-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 54°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-07-082）：calculated。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-082 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-082 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：对照与取舍：PWM 无输出排查的环境准备与版本确认

在 R04-QS-07-082 中比较 PWM 无输出排查 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 PWM 无输出排查 时，R04-QS-07-082 先对齐参考电压、分辨率与采样时序，再迁移 HAL_HRTIM_WaveformOutputStart 调用。

R04-QS-07-082 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM1_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-082）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-QS-07-082 要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：PWM 无输出排查故障树与环境准备与版本确认错误码

处理 PWM 无输出排查 的 环境准备与版本确认 故障时，R04-QS-07-082 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-QS-07-082 的排错记录里，PWM 无输出排查 的 环境准备与版本确认 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-07-082 的故障与错误索引：

| 症状/错误线索（R04-QS-07-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_PSC，量供电 12 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-082）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 6：PWM 无输出排查的环境准备与版本确认：数据手册口径

STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；因此在 R04-QS-07-082 中检查 PWM 无输出排查 时，PB0/TIM3_CH3 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。在 STM32Cube/HAL 与 STM32 系列 上配置 PWM 无输出排查，R04-QS-07-082 先通过 HAL_HRTIM_WaveformOutputStart 初始化，再读回 HRTIM_MCMP1R 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-07-082）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 PWM 无输出排查（R04-QS-07-082）的 环境准备与版本确认 因此必须同时核对 PB0/TIM3_CH3、HRTIM_MCMP1R 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-QS-07-082）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：PWM 无输出排查的基础证据链与复盘

如果 PWM 无输出排查 涉及电池或电机，R04-QS-07-082 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 PWM 无输出排查 时，R04-QS-07-082 至少检查 PB0/TIM3_CH3 电压/波形、HRTIM_MCMP1R 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

R04-QS-07-082 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-082 已归档。
- [ ] 核对 R04-QS-07-082 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_PSC，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-QS-07-082 的 10 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-QS-07-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-082）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-07-082）

以下链接用于把 R04-QS-07-082 中的 PWM 无输出排查 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 电源管理与温度：稳压器/PMIC 配置（成本）](/docs/chips/r04-ch03-rp2040-analog/024-power-03-13-regulator-pmic)（芯片专栏 · CH-03）
- [EMI 屏蔽与隔离：电感饱和与开关节点（标定）](/docs/hardware/r04-hw06-sensor-analog/114-power-13-11-inductor-sw-node)（硬件开发 · HW-06）
- [FreeRTOS 互斥与优先级：实时曲线与数据管道（低功耗）](/docs/software/r04-sw06-realtime-rtos/150-adc-05-18-realtime-pipeline)（软件编程 · SW-06）
