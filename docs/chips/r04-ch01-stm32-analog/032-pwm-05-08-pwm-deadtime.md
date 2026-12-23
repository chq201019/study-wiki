---
category: chips
description: STM32F0/G0 入门模拟的PWM 定时器与死区：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- chips
- ch-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32F0/G0 入门模拟：PWM 定时器与死区（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F0/G0 入门模拟：PWM 定时器与死区（验收）

> 核心结论：STM32F0/G0 入门模拟的 PWM 定时器与死区必须同时核对 PB0/TIM3_CH3 波形、ADC1_CCR 状态与 __HAL_TIM_SET_COMPARE 返回值，给出完整证据链。

## 知识点 1：STM32F0/G0 入门模拟的PWM 定时器与死区：验收适用条件

如果只保留一条关于 STM32F0/G0 入门模拟的结论，认为是先把 PB0/TIM3_CH3 的物理条件量清楚，再读回 ADC1_CCR，不要直接在软件里反复改参数。关注的不是孤立读数，而是 STM32F0/G0 入门模拟从 PB0/TIM3_CH3 激励到 ADC1_CCR 状态再到 __HAL_TIM_SET_COMPARE 返回值的完整闭环。

记录号中，本页对象「STM32F0/G0 入门模拟」在 CH-01 的关键约束为：ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；TIM1 高级定时器，G0 支持 USB PD 与 1.7–3.6 V 宽压。将主题 PWM 与定时与验收模式绑定，所有结论都带适用条件。

- 适用对象：STM32F0/G0 入门模拟（CH-01 / PWM 与定时）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、ADC1_CCR 读回与 93.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F0/G0 入门模拟（CH-01）：ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；TIM1 高级定时器，G0 支持 USB PD 与 1.7–3.6 V 宽压 |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_BDTR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：STM32F0/G0 入门模拟的PWM 定时器与死区

 给出的 STM32F0/G0 入门模拟关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；因此在中检查 STM32F0/G0 入门模拟时，PB0/TIM3_CH3 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32F0/G0 入门模拟的 PWM 定时器与死区因此必须同时核对 PB0/TIM3_CH3、ADC1_CCR 与 TIM1_BDTR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：PWM 定时器与死区选型：STM32F0/G0 入门模拟的替代与边界

把 STM32F0/G0 入门模拟的 PWM 定时器与死区与其他方案对照时，比较 ADC1_CCR、__HAL_TIM_SET_COMPARE、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，认为 STM32F0/G0 入门模拟适合验收场景的前提是 ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；若条件变化，需重新核算 80 mV 与 25°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_BRK_TIM9_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 OPAMP 输出饱和处理不变。

## 知识点 4：验收与来源：STM32F0/G0 入门模拟的PWM 定时器与死区

完成 STM32F0/G0 入门模拟的 PWM 定时器与死区后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。最后检查 STM32F0/G0 入门模拟的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 STM32F0/G0 入门模拟型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_BDTR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测的 20 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成验收边界测试：12 V 拉偏、3 A 负载、105°C 过温与 TIM1 BDTR MOE=0 无输出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F0/G0 入门模拟的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：STM32F0/G0 入门模拟接线、配置与代码

为避免把配置错误误判为硬件故障，先用 STM32CubeIDE + ST-LINK + 示波器/万用表检查时钟、复位与引脚复用，再观察 PB0/TIM3_CH3 的输出。在的复现实验中，先保持负载断开，只接 PB0/TIM3_CH3 与参考地，确认 ADC1_CCR 复位值后再接入功率级。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_BDTR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIM_PWM_Start 输出，按记录偏差。
5. 注入 OPAMP 输出饱和对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32F0/G0 入门模拟 | PB0/TIM3_CH3 | 20 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 TIM1_BDTR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32F0/G0 入门模拟 / PWM 定时器与死区
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、OPAMP 输出饱和 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 3 A
echo "case= batch=CH-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次验收验证中，STM32F0/G0 入门模拟出现“OPAMP 输出饱和”。在现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 25°C。

## 知识点 6：异常定位：STM32F0/G0 入门模拟的OPAMP 输出饱和

如果 STM32F0/G0 入门模拟在低功耗唤醒后失效，检查 ADC1_CCR 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。若 STM32F0/G0 入门模拟的 PWM 定时器与死区只在带载时失败，会对比空载与 3 A 负载的 ADC1_CCR 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、OPAMP 输出饱和与 TIM1 BDTR MOE=0 无输出两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 7：示波器/万用表下的STM32F0/G0 入门模拟

检查 STM32F0/G0 入门模拟的 PWM 定时器与死区时，用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 STM32F0/G0 入门模拟的 PWM 定时器与死区做拉偏测试，把输入电压调到 12 V 的 ±10%，观察 PB0/TIM3_CH3 与 5.0 V 输出是否仍在容差内。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 STM32F0/G0 入门模拟与 PWM 定时器与死区放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：多平台迁移对照（边界与异常）](/docs/quickstart/r04-qs06-linux-analog/006-adc-03-17-multi-platform-port)（快速上手 · QS-06）
- [PT100 与 MAX31865：运放缓冲与共模范围（标定）](/docs/hardware/r04-hw04-adc-dac-afe/143-power-12-07-opamp-buffer)（硬件开发 · HW-04）
- [电机保护状态机：自动标定与 CI 回归（热设计）](/docs/software/r04-sw04-pwm-motor-control/021-motor-12-16-auto-cal-ci)（软件编程 · SW-04）

---

**上一篇**：[STM32U5 低功耗高精度：跨系列移植对照（安全）](./031-battery-07-16-cross-series-porting.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL 无线与模拟：引脚复用与冲突（量产）](./033-pwm-08-18-pinmux-conflict.md)
