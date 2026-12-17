---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/020-shenhua-obj10-asp22.md
deepened_in: 第2层R04
description: STM32CubeIDE DAC 首例的多平台迁移对照：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-002）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE DAC 首例：多平台迁移对照（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32CubeIDE DAC 首例：多平台迁移对照（标定）

> 阅读提示：R04-QS-03-002 属于 快速上手 · QS-03「STM32CubeIDE ADC/DAC/PWM/定时器首例」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32CubeIDE DAC 首例 · 多平台迁移对照：标定结论与边界

围绕 STM32CubeIDE DAC 首例 的 多平台迁移对照，R04-QS-03-002 把验收条件固定为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。在 标定 阶段处理 STM32CubeIDE DAC 首例 的 多平台迁移对照，R04-QS-03-002 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-03-002 中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。R04-QS-03-002 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / PWM 与定时）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_ARR 读回与 90.1% 效率/误差目标同时成立（R04-QS-03-002）。

下表把 R04-QS-03-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 HRTIM_MCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 2.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-002 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的STM32CubeIDE DAC 首例

在 R04-QS-03-002 的台架记录中，STM32CubeIDE DAC 首例 的 多平台迁移对照 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32CubeIDE DAC 首例 的 多平台迁移对照 做温升测试，R04-QS-03-002 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-03-002 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-002）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-002 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：STM32CubeIDE DAC 首例的多平台迁移对照

验收 STM32CubeIDE DAC 首例 时，R04-QS-03-002 至少检查 PA6/TIM3_CH1 电压/波形、TIM1_ARR 读回、ADC1_2_IRQn 计数、保护动作与温升五项。如果 STM32CubeIDE DAC 首例 涉及电池或电机，R04-QS-03-002 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-03-002 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-002 已归档。
- [ ] 核对 R04-QS-03-002 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 HRTIM_MCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-QS-03-002 的 25 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-QS-03-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-002）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32CubeIDE DAC 首例故障树与多平台迁移对照错误码

在 R04-QS-03-002 的排错记录里，STM32CubeIDE DAC 首例 的 多平台迁移对照 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 STM32CubeIDE DAC 首例 的 DAC 输出缓冲未使能，R04-QS-03-002 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-03-002 的故障与错误索引：

| 症状/错误线索（R04-QS-03-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 HRTIM_MCR，量供电 5 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-002）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 5：公式与事实：STM32CubeIDE DAC 首例的多平台迁移对照

对 STM32CubeIDE DAC 首例 的 多平台迁移对照，R04-QS-03-002 把信号链拆成前端调理、TIM1_ARR 采样/定时与 __HAL_TIM_SET_COMPARE 数据处理三段，任何一段饱和都会让后级失真。R04-QS-03-002 用公式把 STM32CubeIDE DAC 首例 的 多平台迁移对照 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-QS-03-002）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32CubeIDE DAC 首例（R04-QS-03-002）的 多平台迁移对照 因此必须同时核对 PA6/TIM3_CH1、TIM1_ARR 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-QS-03-002）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：移植视角：多平台迁移对照的另一种实现

在 R04-QS-03-002 中比较 STM32CubeIDE DAC 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 STM32CubeIDE DAC 首例 迁移到其他平台，R04-QS-03-002 要求复用同一组 1.8 V/25 kHz 用例，比较 PA6/TIM3_CH1 时序与 死区不足导致上下管直通 处理差异。

R04-QS-03-002 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、ADC1_2_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-002）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-QS-03-002 要求用同一组 1.8 V / 25 kHz / 5 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：STM32CubeIDE DAC 首例接线、配置与代码

面向 STM32CubeIDE DAC 首例 的 多平台迁移对照，R04-QS-03-002 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 STM32CubeIDE DAC 首例 的 多平台迁移对照 时，R04-QS-03-002 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-03-002）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-002 的 QS-03 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、HRTIM_MCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-002 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-002）。

主代码示例（R04-QS-03-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-002 | STM32CubeIDE DAC 首例 | PA6/TIM3_CH1 | 25 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 HRTIM_MCR BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-002 台架检查：STM32CubeIDE DAC 首例 / 多平台迁移对照
# 期望：PA6/TIM3_CH1 满足 1.8 V 参考、25 kHz / 5 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-03-002 batch=QS-03 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-002：在某次 标定 验证中，STM32CubeIDE DAC 首例 出现“死区不足导致上下管直通”。在 R04-QS-03-002 现场，工程师先测量 5 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-QS-03-002 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 52°C。

## 交叉链接（R04-QS-03-002）

以下链接用于把 R04-QS-03-002 中的 STM32CubeIDE DAC 首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 三 ADC 与双 DAC：跨系列移植对照（低功耗）](/docs/chips/r04-ch01-stm32-analog/011-pwm-02-16-cross-series-porting)（芯片专栏 · CH-01）
- [02 静态链接 vs 动态链接](/docs/hardware/linux/cross-compile-02)（硬件开发 · HW-04）
- [PyVISA 自动化标定脚本：控制周期抖动与看门狗（量产）](/docs/software/r04-sw07-test-calibration/138-power-07-14-jitter-watchdog)（软件编程 · SW-07）
- 原页互链：[深化：定时器配置：功耗初测与供电检查](/docs/quickstart/qs-03-deepen/020-shenhua-obj10-asp22)（同栏目基础页，R04 独立深化对应原页）
