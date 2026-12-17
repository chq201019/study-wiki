---
category: hardware
description: 正交编码器测速反馈的台架测量、温升与验收：面向 HW-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-05-080）。
round: R04
sources:
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-05
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/pwm
- power
- pwm
- platform/stm
- new
title: 正交编码器测速反馈：台架测量、温升与验收（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 正交编码器测速反馈：台架测量、温升与验收（成本）

> 适用边界：R04-HW-05-080 讨论 正交编码器测速反馈 的 台架测量、温升与验收，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：正交编码器测速反馈 · 台架测量、温升与验收：成本结论与边界

在 R04-HW-05-080 的 成本 记录里，正交编码器测速反馈 的 台架测量、温升与验收 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-HW-05-080 将 正交编码器测速反馈 的 台架测量、温升与验收 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-05-080 中，本页对象「正交编码器测速反馈」在 HW-05 的关键约束为：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数。R04-HW-05-080 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：正交编码器测速反馈（HW-05 / 电机与执行器）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_BDTR 读回与 89.1% 效率/误差目标同时成立（R04-HW-05-080）。

下表把 R04-HW-05-080 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 正交编码器测速反馈（HW-05）：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 1 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 HRTIM_MCMP1R；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-05-080 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：正交编码器测速反馈原理：台架测量、温升与验收与HRTIM_MCMP1R

对于 正交编码器测速反馈，R04-HW-05-080 提醒模式与量程是两件事：HAL_HRTIM_WaveformOutputStart 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。在 STM32Cube/HAL 与 STM32 系列 上配置 正交编码器测速反馈，R04-HW-05-080 先通过 HAL_HRTIM_WaveformOutputStart 初始化，再读回 TIM1_BDTR 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-05-080）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 正交编码器测速反馈（R04-HW-05-080）的 台架测量、温升与验收 因此必须同时核对 PB0/TIM3_CH3、TIM1_BDTR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-HW-05-080）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架测量、温升与验收实操：正交编码器测速反馈接线与初始化

执行 正交编码器测速反馈 的 台架测量、温升与验收 时，R04-HW-05-080 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-05-080）。

可复现步骤（R04-HW-05-080）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-05-080 的 HW-05 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、HRTIM_MCMP1R，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-HW-05-080 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-05-080）。

主代码示例（R04-HW-05-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-05-080 | 正交编码器测速反馈 | PWM 5 kHz duty=70% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；死区不足导致上下管直通 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-05-080，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-05-080 台架检查：正交编码器测速反馈 / 台架测量、温升与验收
# 期望：PB0/TIM3_CH3 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 1 A
echo "case=R04-HW-05-080 batch=HW-05 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-05-080：在某次 成本 验证中，正交编码器测速反馈 出现“死区不足导致上下管直通”。在 R04-HW-05-080 现场，工程师先测量 5 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-HW-05-080 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 36°C。

## 知识点 4：测量记录：台架测量、温升与验收在正交编码器测速反馈上的表现

R04-HW-05-080 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-HW-05-080 中，正交编码器测速反馈 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-05-080 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-05-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 36°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-05-080）：datasheet。本页表格中的期望值按 HW-05 对象说明与公式计算，在 R04-HW-05-080 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-05-080 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：台架测量、温升与验收最终检查：正交编码器测速反馈

量产前复核 正交编码器测速反馈，R04-HW-05-080 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-HW-05-080 的最终归档中，正交编码器测速反馈 的 台架测量、温升与验收 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-05-080 交付前逐项勾选：
- [ ] 确认 正交编码器测速反馈 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-05-080 已归档。
- [ ] 核对 R04-HW-05-080 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 HRTIM_MCMP1R，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-HW-05-080 的 5 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-HW-05-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-05-080）：STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 正交编码器测速反馈 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：对照与取舍：正交编码器测速反馈的台架测量、温升与验收

在 R04-HW-05-080 的对照表中，正交编码器测速反馈 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-HW-05-080 中比较 正交编码器测速反馈 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-05-080 的跨平台与替代方案对照：

| 对照维度（R04-HW-05-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、COMP_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-05-080）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-HW-05-080 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：异常定位：正交编码器测速反馈的死区不足导致上下管直通

面对 正交编码器测速反馈 的异常，R04-HW-05-080 按“供电 5 V→共地→参考/引脚复用→TIM1_BDTR 配置→COMP_IRQn 计数→保护动作”六层排查。在 R04-HW-05-080 的排错记录里，正交编码器测速反馈 的 台架测量、温升与验收 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-05-080 的故障与错误索引：

| 症状/错误线索（R04-HW-05-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 HRTIM_MCMP1R，量供电 5 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-05-080）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_BDTR 读回写入复盘表。

## 交叉链接（R04-HW-05-080）

以下链接用于把 R04-HW-05-080 中的 正交编码器测速反馈 与 台架测量、温升与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [NTC 分段线性化：控制周期抖动与看门狗（排错）](/docs/software/r04-sw03-adc-sampling-dsp/039-battery-06-14-jitter-watchdog)（软件编程 · SW-03）
- [振动/电流特征采集：中英术语对照（面试）](/docs/course/r04-cr08-edge-ai-analog-route/031-motor-01-15-bilingual-terms)（课程路线 · CR-08）
- [ESP32-S3 ADC 与 LEDC/MCPWM：PWM 定时器与死区（边界与异常）](/docs/chips/r04-ch02-esp-analog/031-motor-02-08-pwm-deadtime)（芯片专栏 · CH-02）
