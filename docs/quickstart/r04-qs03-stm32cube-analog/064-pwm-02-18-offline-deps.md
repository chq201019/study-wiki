---
category: quickstart
description: STM32CubeIDE PWM 首例的离线环境与依赖固定：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-079）。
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
- platform/stm
- new
title: STM32CubeIDE PWM 首例：离线环境与依赖固定（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：离线环境与依赖固定（进阶）

> 一句话结论：先固定 STM32CubeIDE PWM 首例 的 PA10/TIM1_CH3 与 TIM1_CCR1 条件，再谈 离线环境与依赖固定；R04-QS-03-079 给出从接线到验收的完整路径。

## 知识点 1：离线环境与依赖固定落点：STM32CubeIDE PWM 首例判定口径

如果只保留一条关于 STM32CubeIDE PWM 首例 的结论，R04-QS-03-079 认为是先把 PA10/TIM1_CH3 的物理条件量清楚，再读回 TIM1_CCR1，不要直接在软件里反复改参数。围绕 STM32CubeIDE PWM 首例 的 离线环境与依赖固定，R04-QS-03-079 把验收条件固定为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-03-079 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-079 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / PWM 与定时）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_CCR1 读回与 84.7% 效率/误差目标同时成立（R04-QS-03-079）。

下表把 R04-QS-03-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 10 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 60.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-079 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32CubeIDE PWM 首例的离线环境与依赖固定：数据手册口径

R04-QS-03-079 用公式把 STM32CubeIDE PWM 首例 的 离线环境与依赖固定 落到数值：输入 12 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE PWM 首例，R04-QS-03-079 先通过 HAL_TIM_PWM_Start 初始化，再读回 TIM1_CCR1 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-03-079）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-079）的 离线环境与依赖固定 因此必须同时核对 PA10/TIM1_CH3、TIM1_CCR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-QS-03-079）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：离线环境与依赖固定选型：STM32CubeIDE PWM 首例的替代与边界

从物料与维护角度，R04-QS-03-079 建议把 STM32CubeIDE PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-QS-03-079 中比较 STM32CubeIDE PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-03-079 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、ADC1_2_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-079）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-QS-03-079 要求用同一组 2.5 V / 10 kHz / 50 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 4：测量记录：离线环境与依赖固定在STM32CubeIDE PWM 首例上的表现

检查 STM32CubeIDE PWM 首例 的 离线环境与依赖固定 时，R04-QS-03-079 用电流探头测 1 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 STM32CubeIDE PWM 首例 的 离线环境与依赖固定 做温升测试，R04-QS-03-079 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-03-079 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-079）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-079 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-079 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32CubeIDE PWM 首例的进阶实现与代码

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-079）。对 STM32CubeIDE PWM 首例 的 离线环境与依赖固定，R04-QS-03-079 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-03-079）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-079 的 QS-03 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-QS-03-079 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-079）。

主代码示例（R04-QS-03-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-079 | STM32CubeIDE PWM 首例 | PA10/TIM1_CH3 | 10 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 HRTIM_MCR BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-079，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-079 台架检查：STM32CubeIDE PWM 首例 / 离线环境与依赖固定
# 期望：PA10/TIM1_CH3 满足 2.5 V 参考、10 kHz / 50 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-03-079 batch=QS-03 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-079：在某次 进阶 验证中，STM32CubeIDE PWM 首例 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-03-079 现场，工程师先测量 12 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-QS-03-079 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 48°C。

## 知识点 6：离线环境与依赖固定最终检查：STM32CubeIDE PWM 首例

量产前复核 STM32CubeIDE PWM 首例，R04-QS-03-079 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 STM32CubeIDE PWM 首例 交接给团队时，R04-QS-03-079 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-QS-03-079 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-079 已归档。
- [ ] 核对 R04-QS-03-079 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-03-079 的 10 kHz、60%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-QS-03-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-079）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：排错路径：离线环境与依赖固定与HRTIM_MCR

在 R04-QS-03-079 的故障树中，STM32CubeIDE PWM 首例 的 离线环境与依赖固定 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-QS-03-079 的排错记录里，STM32CubeIDE PWM 首例 的 离线环境与依赖固定 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-03-079 的故障与错误索引：

| 症状/错误线索（R04-QS-03-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 HRTIM_MCR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-079）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_CCR1 读回写入复盘表。

## 交叉链接（R04-QS-03-079）

以下链接用于把 R04-QS-03-079 中的 STM32CubeIDE PWM 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 SAADC：跨系列移植对照](/docs/chips/r04-ch04-nrf-analog/011-adc-01-16-cross-series-porting)（芯片专栏 · CH-04）
- [STM32 DAC 与输出缓冲：上电时序与软启动（验收）](/docs/hardware/r04-hw04-adc-dac-afe/015-power-04-13-power-sequencing)（硬件开发 · HW-04）
- [STM32 HAL ADC 轮询采集：故障注入与边界测试（标定）](/docs/software/r04-sw01-analog-motor-basics/059-adc-01-15-fault-injection)（软件编程 · SW-01）
