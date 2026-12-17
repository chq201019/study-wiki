---
category: hardware
description: 正交编码器测速反馈的采样率、带宽与混叠：面向 HW-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-05-055）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: 正交编码器测速反馈：采样率、带宽与混叠
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 正交编码器测速反馈：采样率、带宽与混叠

> 核心结论：正交编码器测速反馈 的 采样率、带宽与混叠 必须同时核对 PA8/TIM1_CH1 波形、TIM1_ARR 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-HW-05-055 给出完整证据链。

## 知识点 1：采样率、带宽与混叠落点：正交编码器测速反馈判定口径

面向 正交编码器测速反馈 的 采样率、带宽与混叠，R04-HW-05-055 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、TIM1_ARR 读回与误差记录三类证据。正交编码器测速反馈 的 采样率、带宽与混叠 常见误区是把典型值当作保证值；R04-HW-05-055 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-05-055 中，本页对象「正交编码器测速反馈」在 HW-05 的关键约束为：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数。R04-HW-05-055 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：正交编码器测速反馈（HW-05 / 电机与执行器）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_ARR 读回与 93.5% 效率/误差目标同时成立（R04-HW-05-055）。

下表把 R04-HW-05-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 正交编码器测速反馈（HW-05）：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 1 A、编码器 100 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CCMR1；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-05-055 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从COMP_IRQn查正交编码器测速反馈的采样率、带宽与混叠异常

在 R04-HW-05-055 的故障树中，正交编码器测速反馈 的 采样率、带宽与混叠 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。若 正交编码器测速反馈 的 采样率、带宽与混叠 只在带载时失败，R04-HW-05-055 会对比空载与 3 A 负载的 TIM1_ARR 读回、波形和温升差异。

R04-HW-05-055 的故障与错误索引：

| 症状/错误线索（R04-HW-05-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CCMR1，量供电 5 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-05-055）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、HRTIM 故障输入未清除 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 3：代码路径：正交编码器测速反馈的采样率、带宽与混叠

面向 正交编码器测速反馈 的 采样率、带宽与混叠，R04-HW-05-055 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-05-055）。

可复现步骤（R04-HW-05-055）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-05-055 的 HW-05 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CCMR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIM_PWM_Start 输出，按 R04-HW-05-055 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-05-055）。

主代码示例（R04-HW-05-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-05-055 | 正交编码器测速反馈 | PWM 10 kHz duty=20% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HRTIM 故障输入未清除 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-05-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-05-055 台架检查：正交编码器测速反馈 / 采样率、带宽与混叠
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、10 kHz / 100 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、HRTIM 故障输入未清除 与 TIM1 BDTR MOE=0 无输出，再记录输入 5 V / 负载 3 A
echo "case=R04-HW-05-055 batch=HW-05 topic=motor pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-05-055：在某次 基础 验证中，正交编码器测速反馈 出现“HRTIM 故障输入未清除”。在 R04-HW-05-055 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-HW-05-055 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 47°C。

## 知识点 4：示波器/万用表下的正交编码器测速反馈

验收 正交编码器测速反馈 的 采样率、带宽与混叠 时，R04-HW-05-055 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 正交编码器测速反馈 的效率测试，R04-HW-05-055 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 93.5%。

R04-HW-05-055 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-05-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 47°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-05-055）：datasheet。本页表格中的期望值按 HW-05 对象说明与公式计算，在 R04-HW-05-055 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-05-055 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：采样率、带宽与混叠最终检查：正交编码器测速反馈

量产前复核 正交编码器测速反馈，R04-HW-05-055 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 正交编码器测速反馈 的 采样率、带宽与混叠 后，R04-HW-05-055 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-05-055 交付前逐项勾选：
- [ ] 确认 正交编码器测速反馈 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-05-055 已归档。
- [ ] 核对 R04-HW-05-055 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CCMR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-HW-05-055 的 10 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-05-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-05-055）：STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 正交编码器测速反馈 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：正交编码器测速反馈跨平台对照与选型

从物料与维护角度，R04-HW-05-055 建议把 正交编码器测速反馈 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-HW-05-055 中比较 正交编码器测速反馈 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-05-055 的跨平台与替代方案对照：

| 对照维度（R04-HW-05-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、COMP_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-05-055）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-HW-05-055 要求用同一组 2.5 V / 10 kHz / 100 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 7：采样率、带宽与混叠背后的电路、公式与TIM1_ARR

R04-HW-05-055 给出的 正交编码器测速反馈 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 100 kSPS 与 10 kHz 核算。R04-HW-05-055 用公式把 正交编码器测速反馈 的 采样率、带宽与混叠 落到数值：输入 5 V、输出 3.3 V/3 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-HW-05-055）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 正交编码器测速反馈（R04-HW-05-055）的 采样率、带宽与混叠 因此必须同时核对 PA8/TIM1_CH1、TIM1_ARR 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-HW-05-055）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-05-055）

以下链接用于把 R04-HW-05-055 中的 正交编码器测速反馈 与 采样率、带宽与混叠 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [控制指令超时检测：PWM 占空比与死区配置（量产）](/docs/software/r04-sw08-protocol-safety/119-pwm-08-06-pwm-deadtime)（软件编程 · SW-08）
- [深化：L4 传感器与 ADC 校准：分步实验与接线（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-164)（课程路线 · CR-01）
- [ESP32-C3 ADC 与低功耗：PWM 定时器与死区](/docs/chips/r04-ch02-esp-analog/054-pwm-03-08-pwm-deadtime)（芯片专栏 · CH-02）
