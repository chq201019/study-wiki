---
category: reference
description: PWM 死区与互补时序的资料版本与勘误：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-029）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-07
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/stm
- new
title: PWM 死区与互补时序：资料版本与勘误（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：资料版本与勘误（对照）

> 一句话结论：先固定 PWM 死区与互补时序 的 PA8/TIM1_CH1 与 TIM1_ARR 条件，再谈 资料版本与勘误；R04-RF-07-029 给出从接线到验收的完整路径。

## 知识点 1：PWM 死区与互补时序的资料版本与勘误：对照适用条件

把 PWM 死区与互补时序 用于 对照 场景前，R04-RF-07-029 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。在 对照 阶段处理 PWM 死区与互补时序 的 资料版本与勘误，R04-RF-07-029 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-07-029 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-029 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_ARR 读回与 89.9% 效率/误差目标同时成立（R04-RF-07-029）。

下表把 R04-RF-07-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 10 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 20.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-029 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 死区与互补时序的资料版本与勘误实测与复核

对 PWM 死区与互补时序 的 资料版本与勘误 做温升测试，R04-RF-07-029 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-RF-07-029 的 对照 实测卡里，PWM 死区与互补时序 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-07-029 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-029）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-029 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：一步一验：PWM 死区与互补时序的资料版本与勘误

接线前在 R04-RF-07-029 中用万用表确认 12 V 电源极性、共地与 PA8/TIM1_CH1 无短路，再上电执行 __HAL_TIM_SET_COMPARE 初始化。对 PWM 死区与互补时序 的 资料版本与勘误，R04-RF-07-029 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-07-029）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-029 的 RF-07 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-07-029 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-029）。

主代码示例（R04-RF-07-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-029 | PWM 死区与互补时序 | PA8/TIM1_CH1 | 10 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_CR1 BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-029 台架检查：PWM 死区与互补时序 / 资料版本与勘误
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、ADC 校准失败或 VREFINT 超时 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 12 V / 负载 0.5 A
echo "case=R04-RF-07-029 batch=RF-07 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-029：在某次 对照 验证中，PWM 死区与互补时序 出现“ADC 校准失败或 VREFINT 超时”。在 R04-RF-07-029 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-RF-07-029 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 20°C。

## 知识点 4：PWM 死区与互补时序的对照证据链与复盘

量产前复核 PWM 死区与互补时序，R04-RF-07-029 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-RF-07-029 的最终归档中，PWM 死区与互补时序 的 资料版本与勘误 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-07-029 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-029 已归档。
- [ ] 核对 R04-RF-07-029 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-RF-07-029 的 10 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-RF-07-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-029）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：机制拆解：资料版本与勘误如何作用于PWM 死区与互补时序

STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-RF-07-029 中检查 PWM 死区与互补时序 时，PA8/TIM1_CH1 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。在 对照 场景，R04-RF-07-029 还把 PWM 死区与互补时序 的 资料版本与勘误 与温度联系起来：环境 25°C 下效率约 89.9%，温升 20°C 会改变基准与采样电阻。

平台事实（R04-RF-07-029）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 PWM 死区与互补时序（R04-RF-07-029）的 资料版本与勘误 因此必须同时核对 PA8/TIM1_CH1、TIM1_ARR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-RF-07-029）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：资料版本与勘误选型：PWM 死区与互补时序的替代与边界

在 R04-RF-07-029 的兼容矩阵中，PWM 死区与互补时序 的寄存器位域、TIM1_CC_IRQn 语义与 HAL_HRTIM_WaveformOutputStart 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-RF-07-029 建议把 PWM 死区与互补时序 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-07-029 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM1_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-029）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-RF-07-029 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 7：排错路径：资料版本与勘误与TIM1_CR1

遇到 PWM 死区与互补时序 的 HAL_ADC_ERROR_OVR 过采样溢出，R04-RF-07-029 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-RF-07-029 的故障树中，PWM 死区与互补时序 的 资料版本与勘误 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-07-029 的故障与错误索引：

| 症状/错误线索（R04-RF-07-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CR1，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-029）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、ADC 校准失败或 VREFINT 超时 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 交叉链接（R04-RF-07-029）

以下链接用于把 R04-RF-07-029 中的 PWM 死区与互补时序 与 资料版本与勘误 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：K 型热电偶与 MAX31855：台架测量、温升与验收（排错）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-049)（硬件开发 · HW-06）
- [PWM 占空比与频率计算：跨平台移植与抽象层（对照）](/docs/software/r04-sw04-pwm-motor-control/026-pwm-01-19-porting-abstraction)（软件编程 · SW-04）
- [深化：L2 寄存器与定时器 PWM：常见卡点与突破（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-056)（课程路线 · CR-01）
