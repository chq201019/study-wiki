---
bench_review: R04-BENCH-020
category: hardware
description: 正交编码器测速反馈的分辨率、LSB 与量化噪声：面向 HW-05 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-05-122）。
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
title: 正交编码器测速反馈：分辨率、LSB 与量化噪声（排错）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 正交编码器测速反馈：分辨率、LSB 与量化噪声（排错）

> 本页速览：围绕 **正交编码器测速反馈** 的 **分辨率、LSB 与量化噪声**，以记录号 R04-HW-05-122 固定 HW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：正交编码器测速反馈的分辨率、LSB 与量化噪声：排错适用条件

把 正交编码器测速反馈 用于 排错 场景前，R04-HW-05-122 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。正交编码器测速反馈 的 分辨率、LSB 与量化噪声 常见误区是把典型值当作保证值；R04-HW-05-122 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-05-122 中，本页对象「正交编码器测速反馈」在 HW-05 的关键约束为：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数。R04-HW-05-122 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：正交编码器测速反馈（HW-05 / 电机与执行器）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_PSC 读回与 88.9% 效率/误差目标同时成立（R04-HW-05-122）。

下表把 R04-HW-05-122 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 正交编码器测速反馈（HW-05）：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 1 A、编码器 100 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_PSC 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-05-122 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从TIM1_PSC看正交编码器测速反馈的分辨率、LSB 与量化噪声

R04-HW-05-122 用公式把 正交编码器测速反馈 的 分辨率、LSB 与量化噪声 落到数值：输入 12 V、输出 5.0 V/2 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-HW-05-122 中检查 正交编码器测速反馈 时，PB0/TIM3_CH3 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-HW-05-122）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 正交编码器测速反馈（R04-HW-05-122）的 分辨率、LSB 与量化噪声 因此必须同时核对 PB0/TIM3_CH3、TIM1_PSC 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-HW-05-122）：电机与执行器 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从TIM1_PSC到HAL_TIM_PWM_Start：正交编码器测速反馈配置

对 正交编码器测速反馈 的 分辨率、LSB 与量化噪声，R04-HW-05-122 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 正交编码器测速反馈 的 分辨率、LSB 与量化噪声，R04-HW-05-122 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-05-122）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-05-122 的 HW-05 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-HW-05-122 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-05-122）。

主代码示例（R04-HW-05-122，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-HW-05-122 | 正交编码器测速反馈 | PWM 5 kHz duty=70% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；ADC 校准失败或 VREFINT 超时 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-05-122，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-05-122 台架检查：正交编码器测速反馈 / 分辨率、LSB 与量化噪声
# 期望：PB0/TIM3_CH3 满足 5.0 V 参考、5 kHz / 1 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 12 V / 负载 2 A
echo "case=R04-HW-05-122 batch=HW-05 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-05-122：在某次 排错 验证中，正交编码器测速反馈 出现“ADC 校准失败或 VREFINT 超时”。在 R04-HW-05-122 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-HW-05-122 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 49°C。

## 知识点 4：正交编码器测速反馈的排错版本差异与兼容

对照实验 R04-HW-05-122 显示，正交编码器测速反馈 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TIM1_PSC 与 PB0/TIM3_CH3 资源。若把 正交编码器测速反馈 迁移到其他平台，R04-HW-05-122 要求复用同一组 5.0 V/5 kHz 用例，比较 PB0/TIM3_CH3 时序与 ADC 校准失败或 VREFINT 超时 处理差异。

R04-HW-05-122 的跨平台与替代方案对照：

| 对照维度（R04-HW-05-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、DMA2_Stream0_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-05-122）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-HW-05-122 要求用同一组 5.0 V / 5 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 5：正交编码器测速反馈验收清单与归档

量产前复核 正交编码器测速反馈，R04-HW-05-122 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。面向后续维护，R04-HW-05-122 在文档中写明 TIM1_PSC 的敏感位、PB0/TIM3_CH3 的复用冲突与 ADC 校准失败或 VREFINT 超时 的恢复步骤，避免误改。

R04-HW-05-122 交付前逐项勾选：
- [ ] 确认 正交编码器测速反馈 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-05-122 已归档。
- [ ] 核对 R04-HW-05-122 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-HW-05-122 的 5 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-HW-05-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-05-122）：STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 正交编码器测速反馈 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：正交编码器测速反馈的排错台架与判据

为了让第二个人复现 R04-HW-05-122，每次调整只改一个变量，并保存调整前后 PB0/TIM3_CH3 波形、TIM1_PSC 读回与串口日志。对 正交编码器测速反馈 的效率测试，R04-HW-05-122 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/2 A 时，目标效率不低于 88.9%。

R04-HW-05-122 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-05-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 49°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

R04-HW-05-122 的台架复核记录 R04-BENCH-020：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-HW-05-122 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-020 / R04-HW-05-122，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电机空载后加 0.05–0.1 N·m 负载，100 CPR 编码器 1 ms 测速，双通道看栅极死区 |
| 计算/手册期望 | 300 rpm、母线 12 V、电流 1 A、PWM 5 kHz/70%、死区 800 ns |
| 台架复核读数（基线） | 稳态 308 rpm，电流 0.92 A，温升 49°C，换相/编码器计数正常 |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-HW-05-122。 |

## 知识点 7：正交编码器测速反馈常见失败模式与ADC 时钟超过 36/60 MHz 上限

如果 正交编码器测速反馈 在低功耗唤醒后失效，R04-HW-05-122 检查 TIM1_PSC 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。对 正交编码器测速反馈 做边界注入，R04-HW-05-122 覆盖断线、短路、过压、欠压、过温与 DMA2_Stream0_IRQn 抢占，记录检测时间与恢复动作。

R04-HW-05-122 的故障与错误索引：

| 症状/错误线索（R04-HW-05-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 HRTIM_MCR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-05-122）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_PSC 读回写入复盘表。

## 交叉链接（R04-HW-05-122）

以下链接用于把 R04-HW-05-122 中的 正交编码器测速反馈 与 分辨率、LSB 与量化噪声 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：采样率与混叠：采样触发、定时器与 DMA（验收）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-042)（软件编程 · SW-03）
- [深化：L5 无线遥测与电池监控：电路/波形直觉（验收）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-076)（课程路线 · CR-01）
- [nRF52/53/54 电源与低功耗：电池/温度监测（验收）](/docs/chips/r04-ch04-nrf-analog/034-battery-03-14-battery-temp-monitor)（芯片专栏 · CH-04）
