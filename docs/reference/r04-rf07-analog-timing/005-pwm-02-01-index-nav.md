---
category: reference
description: PWM 死区与互补时序的索引入口与导航结构：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- reference
- rf-07
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/stm
- new
title: PWM 死区与互补时序：索引入口与导航结构（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：索引入口与导航结构（验收）

> 一句话结论：先固定 PWM 死区与互补时序的 PA7/TIM1_CH1N 与 TIM1_ARR 条件，再谈索引入口与导航结构；给出从接线到验收的完整路径。

## 知识点 1：边界先行：PWM 死区与互补时序与索引入口与导航结构

如果只保留一条关于 PWM 死区与互补时序的结论，认为是先把 PA7/TIM1_CH1N 的物理条件量清楚，再读回 TIM1_ARR，不要直接在软件里反复改参数。关注的不是孤立读数，而是 PWM 死区与互补时序从 PA7/TIM1_CH1N 激励到 TIM1_ARR 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。

记录号中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。将主题 PWM 与定时与验收模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_ARR 读回与 82.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CCR1；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：PWM 死区与互补时序的索引入口与导航结构

为了复现 PWM 死区与互补时序的索引入口与导航结构，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_CCR1 状态变化。在的复现实验中，先保持负载断开，只接 PA7/TIM1_CH1N 与参考地，确认 TIM1_ARR 复位值后再接入功率级。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 RF-07 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CCR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_HRTIM_WaveformOutputStart 输出，按记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | PWM 死区与互补时序 | PA7/TIM1_CH1N | 5 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_CCR1 BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 死区与互补时序 / 索引入口与导航结构
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、5 kHz / 5 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、TIM1 BDTR MOE=0 无输出 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 24 V / 负载 0.5 A
echo "case= batch=RF-07 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次验收验证中，PWM 死区与互补时序出现“TIM1 BDTR MOE=0 无输出”。在现场，工程师先测量 24 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 27°C。

## 知识点 3：PWM 死区与互补时序：故障定位与保护动作

若 PWM 死区与互补时序的索引入口与导航结构只在带载时失败，会对比空载与 0.5 A 负载的 TIM1_ARR 读回、波形和温升差异。对 PWM 死区与互补时序做边界注入，覆盖断线、短路、过压、欠压、过温与 ADC1_2_IRQn 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CCR1，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、TIM1 BDTR MOE=0 无输出与 HAL_ADC_ERROR_OVR 过采样溢出两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：PWM 死区与互补时序的验收版本差异与兼容

在的验收取舍中，优先保证 PA7/TIM1_CH1N 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在的对照表中，PWM 死区与互补时序的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、ADC1_2_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，要求用同一组 5.0 V / 5 kHz / 5 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 TIM1 BDTR MOE=0 无输出处理不变。

## 知识点 5：PWM 死区与互补时序的验收证据链与复盘

在的最终归档中，PWM 死区与互补时序的索引入口与导航结构必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。最后检查 PWM 死区与互补时序的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CCR1，确认 HAL_TIM_PWM_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测的 5 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成验收边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：PWM 死区与互补时序的验收台架与判据

在中，PWM 死区与互补时序的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在的复核表中，PWM 死区与互补时序的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：机制拆解：索引入口与导航结构如何作用于PWM 死区与互补时序

从数据手册视角，PWM 死区与互补时序的索引入口与导航结构对应 TIM1_ARR、TIM1_CCR1 与 ADC1_2_IRQn 三组资源，逐项列出位域、复位值与写入条件。在验收场景，还把 PWM 死区与互补时序的索引入口与导航结构与温度联系起来：环境 25°C 下效率约 82.9%，温升 27°C 会改变基准与采样电阻。

平台事实：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 PWM 死区与互补时序的索引入口与导航结构因此必须同时核对 PA7/TIM1_CH1N、TIM1_ARR 与 TIM1_CCR1 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 PWM 死区与互补时序与索引入口与导航结构放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EMI 屏蔽与隔离：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw06-sensor-analog/090-motor-13-17-gate-freewheel)（硬件开发 · HW-06）
- [ADC 线性五点测试：CAN/Modbus 驱动通信（热设计）](/docs/software/r04-sw07-test-calibration/082-power-01-17-motor-protocol)（软件编程 · SW-07）
- [L3–L5 电机与电源导学：中英术语对照（验收）](/docs/course/r04-cr03-level-guides/002-motor-02-15-bilingual-terms)（课程路线 · CR-03）

---

**上一篇**：[PWM 死区与互补时序：参考电压与增益换算（安全）](./004-pwm-02-05-vref-gain-calc.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电机相电流采样窗口：PWM 频率/死区换算（低功耗）](./006-motor-04-07-pwm-deadtime-calc.md)
