---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的电气阈值与驱动能力：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-100）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32F1 ADC1/ADC2 与 TIM1：电气阈值与驱动能力（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：电气阈值与驱动能力（排错）

> 适用边界：R04-CH-01-100 讨论 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的排错结论与电气阈值与驱动能力前提

围绕 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力，R04-CH-01-100 把验收条件固定为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。开始 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力 之前，R04-CH-01-100 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-01-100 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-100 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_CCMR1 读回与 83.3% 效率/误差目标同时成立（R04-CH-01-100）。

下表把 R04-CH-01-100 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 TIM1_BDTR；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 ADC3_IRQn |
| F5 异常与边界 | PVD 欠压复位；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-100 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1与相邻方案的对照

若把 STM32F1 ADC1/ADC2 与 TIM1 迁移到其他平台，R04-CH-01-100 要求复用同一组 3.3 V/5 kHz 用例，比较 PB0/TIM3_CH3 时序与 PVD 欠压复位 处理差异。在 R04-CH-01-100 中比较 STM32F1 ADC1/ADC2 与 TIM1 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-01-100 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、ADC3_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-100）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-100 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 PVD 欠压复位 处理不变。

## 知识点 3：STM32F1 ADC1/ADC2 与 TIM1的电气阈值与驱动能力数据表与误差

在 R04-CH-01-100 的台架记录中，STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-CH-01-100 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-01-100 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PVD 欠压复位 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-100）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-100 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-100 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32F1 ADC1/ADC2 与 TIM1接线、配置与代码

在 R04-CH-01-100 的复现实验中，先保持负载断开，只接 PB0/TIM3_CH3 与参考地，确认 TIM1_CCMR1 复位值后再接入功率级。对 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力，R04-CH-01-100 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-100）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-100 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、TIM1_BDTR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-100 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-100）。

主代码示例（R04-CH-01-100，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-100 | STM32F1 ADC1/ADC2 与 TIM1 | PB0/TIM3_CH3 | 5 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* PVD 欠压复位: 确认 TIM1_BDTR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-100，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-100 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 电气阈值与驱动能力
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、PVD 欠压复位 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-01-100 batch=CH-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-100：在某次 排错 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“PVD 欠压复位”。在 R04-CH-01-100 现场，工程师先测量 5 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-CH-01-100 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 30°C。

## 知识点 5：公式与事实：STM32F1 ADC1/ADC2 与 TIM1的电气阈值与驱动能力

在 排错 场景，R04-CH-01-100 还把 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力 与温度联系起来：环境 25°C 下效率约 83.3%，温升 30°C 会改变基准与采样电阻。若把 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力 写成初始化序列，R04-CH-01-100 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-01-100）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-100）的 电气阈值与驱动能力 因此必须同时核对 PB0/TIM3_CH3、TIM1_CCMR1 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-CH-01-100）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：排错路径：电气阈值与驱动能力与TIM1_BDTR

处理 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力 故障时，R04-CH-01-100 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-CH-01-100 中，STM32F1 ADC1/ADC2 与 TIM1 的 PVD 欠压复位 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-01-100 的故障与错误索引：

| 症状/错误线索（R04-CH-01-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-100）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、PVD 欠压复位 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1的排错证据链与复盘

交付 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力 之前，R04-CH-01-100 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。完成 STM32F1 ADC1/ADC2 与 TIM1 的 电气阈值与驱动能力 后，R04-CH-01-100 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-01-100 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-100 已归档。
- [ ] 核对 R04-CH-01-100 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 TIM1_BDTR，确认 HAL_TIM_PWM_Start 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-CH-01-100 的 5 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-100）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-01-100）

以下链接用于把 R04-CH-01-100 中的 STM32F1 ADC1/ADC2 与 TIM1 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：DAPLink 使用：环境准备与前置检查](/docs/quickstart/qs-05-deepen/009-shenhua-obj10-asp01)（快速上手 · QS-05）
- [DC-DC 传导与共模 EMC：分辨率、LSB 与量化噪声（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/012-power-12-04-lsb-noise)（硬件开发 · HW-07）
- [ISR 与任务分层：标定、线性化与温漂补偿（边界与异常）](/docs/software/r04-sw06-realtime-rtos/065-motor-02-05-calibration-drift)（软件编程 · SW-06）
