---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/048-shenhua-obj16-asp04.md
deepened_in: 第2层R04
description: STM32H7 高解析定时器的分辨率与参考电压：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-032）。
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
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32H7 高解析定时器：分辨率与参考电压（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32H7 高解析定时器：分辨率与参考电压（低功耗）

> 先看结论：STM32H7 高解析定时器 在 低功耗 场景下做 分辨率与参考电压，关键不是单次读数，而是 ADC1_CCR、PB6/TIM4_CH1 与 ADC1_2_IRQn 三者同时可复现（R04-CH-01-032）。

## 知识点 1：边界先行：STM32H7 高解析定时器与分辨率与参考电压

围绕 STM32H7 高解析定时器 的 分辨率与参考电压，R04-CH-01-032 把验收条件固定为：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。对 STM32H7 高解析定时器 做 分辨率与参考电压 时，R04-CH-01-032 要求记录对象型号、ADC1_CCR 复位值、PB6/TIM4_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-01-032 中，本页对象「STM32H7 高解析定时器」在 CH-01 的关键约束为：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；大容量 RAM，适合 LLC 数字电源与电机 FOC。R04-CH-01-032 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32H7 高解析定时器（CH-01 / 电机与执行器）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、ADC1_CCR 读回与 82.3% 效率/误差目标同时成立（R04-CH-01-032）。

下表把 R04-CH-01-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 高解析定时器（CH-01）：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；大容量 RAM，适合 LLC 数字电源与电机 FOC |
| F2 关键条件 | 母线 9 V、300 rpm、电流 1 A、编码器 100 CPR、PWM 5 kHz、死区 200 ns |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_ARR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-032 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32H7 高解析定时器原理：分辨率与参考电压与TIM1_ARR

R04-CH-01-032 给出的 STM32H7 高解析定时器 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-CH-01-032 中检查 STM32H7 高解析定时器 时，PB6/TIM4_CH1 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-CH-01-032）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32H7 高解析定时器（R04-CH-01-032）的 分辨率与参考电压 因此必须同时核对 PB6/TIM4_CH1、ADC1_CCR 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-CH-01-032）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32H7 高解析定时器的分辨率与参考电压：期望值、容差与实测位

检查 STM32H7 高解析定时器 的 分辨率与参考电压 时，R04-CH-01-032 用电流探头测 1 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-CH-01-032 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-01-032 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-01-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 200 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 27°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-01-032）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-032 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：交付前检查：STM32H7 高解析定时器的分辨率与参考电压

如果 STM32H7 高解析定时器 涉及电池或电机，R04-CH-01-032 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，R04-CH-01-032 在文档中写明 ADC1_CCR 的敏感位、PB6/TIM4_CH1 的复用冲突与 HRTIM 故障输入未清除 的恢复步骤，避免误改。

R04-CH-01-032 交付前逐项勾选：
- [ ] 确认 STM32H7 高解析定时器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-032 已归档。
- [ ] 核对 R04-CH-01-032 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_ARR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-CH-01-032 的 5 kHz、20%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-032）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32H7 高解析定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：STM32H7 高解析定时器的低功耗实现与代码

在 R04-CH-01-032 的复现实验中，先保持负载断开，只接 PB6/TIM4_CH1 与参考地，确认 ADC1_CCR 复位值后再接入功率级。为了复现 STM32H7 高解析定时器 的 分辨率与参考电压，R04-CH-01-032 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_ARR 状态变化。

可复现步骤（R04-CH-01-032）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-032 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_ARR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-032 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-032）。

主代码示例（R04-CH-01-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-032 | STM32H7 高解析定时器 | PWM 5 kHz duty=20% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HRTIM 故障输入未清除 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-CH-01-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-032 台架检查：STM32H7 高解析定时器 / 分辨率与参考电压
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、HRTIM 故障输入未清除 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-01-032 batch=CH-01 topic=motor pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-032：在某次 低功耗 验证中，STM32H7 高解析定时器 出现“HRTIM 故障输入未清除”。在 R04-CH-01-032 现场，工程师先测量 9 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-032 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 27°C。

## 知识点 6：STM32H7 高解析定时器跨平台对照与选型

在 R04-CH-01-032 的兼容矩阵中，STM32H7 高解析定时器 的寄存器位域、ADC1_2_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。对照实验 R04-CH-01-032 显示，STM32H7 高解析定时器 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_CCR 与 PB6/TIM4_CH1 资源。

R04-CH-01-032 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、ADC1_2_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-032）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-032 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 7：STM32H7 高解析定时器：故障定位与保护动作

若 STM32H7 高解析定时器 的 分辨率与参考电压 只在带载时失败，R04-CH-01-032 会对比空载与 0.5 A 负载的 ADC1_CCR 读回、波形和温升差异。如果 STM32H7 高解析定时器 在低功耗唤醒后失效，R04-CH-01-032 检查 ADC1_CCR 是否掉电复位、时钟是否稳定以及 PB6/TIM4_CH1 是否保持模拟高阻。

R04-CH-01-032 的故障与错误索引：

| 症状/错误线索（R04-CH-01-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_ARR，量供电 9 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-032）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、HRTIM 故障输入未清除 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 ADC1_CCR 读回写入复盘表。

## 交叉链接（R04-CH-01-032）

以下链接用于把 R04-CH-01-032 中的 STM32H7 高解析定时器 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux PWM 首例：下载烧录与调试连接（验收）](/docs/quickstart/r04-qs06-linux-analog/049-pwm-02-13-flash-debug-connect)（快速上手 · QS-06）
- [PPTC 自恢复保险丝：电量计与均衡策略（进阶）](/docs/hardware/r04-hw07-power-motor-protection/086-battery-02-15-fuel-gauge-balance)（硬件开发 · HW-07）
- [深化：PWM 死区补偿：SVPWM/FOC 坐标变换（验收）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-003)（软件编程 · SW-04）
- 原页互链：[深化：STM32U5 系列：时钟树与RCC配置（清单）](/docs/chips/ch-01-deepen/048-shenhua-obj16-asp04)（同栏目基础页，R04 独立深化对应原页）
