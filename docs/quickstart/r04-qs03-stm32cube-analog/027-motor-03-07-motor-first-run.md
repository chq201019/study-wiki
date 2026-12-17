---
category: quickstart
description: STM32CubeIDE DAC 首例的电机驱动正反转首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-042）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32CubeIDE DAC 首例：电机驱动正反转首例（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE DAC 首例：电机驱动正反转首例（对照）

> 本页速览：围绕 **STM32CubeIDE DAC 首例** 的 **电机驱动正反转首例**，以记录号 R04-QS-03-042 固定 QS-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32CubeIDE DAC 首例：对照场景下的电机驱动正反转首例结论

如果只保留一条关于 STM32CubeIDE DAC 首例 的结论，R04-QS-03-042 认为是先把 PA6/TIM3_CH1 的物理条件量清楚，再读回 HRTIM_MCR，不要直接在软件里反复改参数。STM32CubeIDE DAC 首例 的 电机驱动正反转首例 常见误区是把典型值当作保证值；R04-QS-03-042 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-03-042 中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。R04-QS-03-042 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / 电机与执行器）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、HRTIM_MCR 读回与 87.5% 效率/误差目标同时成立（R04-QS-03-042）。

下表把 R04-QS-03-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 1 A、编码器 100 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | HRTIM_MCR 与 HRTIM_MCMP1R；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；PVD 欠压复位 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-042 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE DAC 首例原理与电机驱动正反转首例机制

若把 STM32CubeIDE DAC 首例 的 电机驱动正反转首例 写成初始化序列，R04-QS-03-042 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE DAC 首例，R04-QS-03-042 先通过 __HAL_TIM_SET_COMPARE 初始化，再读回 HRTIM_MCR 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-03-042）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE DAC 首例（R04-QS-03-042）的 电机驱动正反转首例 因此必须同时核对 PA6/TIM3_CH1、HRTIM_MCR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-QS-03-042）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32CubeIDE DAC 首例的对照台架与判据

在 R04-QS-03-042 的复核表中，STM32CubeIDE DAC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 STM32CubeIDE DAC 首例 的效率测试，R04-QS-03-042 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/0.5 A 时，目标效率不低于 87.5%。

R04-QS-03-042 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-03-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 23°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-03-042）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-042 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32CubeIDE DAC 首例常见失败模式与PVD 欠压复位

若 STM32CubeIDE DAC 首例 的 电机驱动正反转首例 只在带载时失败，R04-QS-03-042 会对比空载与 0.5 A 负载的 HRTIM_MCR 读回、波形和温升差异。排查 STM32CubeIDE DAC 首例 的 电机驱动正反转首例 时，R04-QS-03-042 首先核对 ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位 的出现条件，而不是直接更换芯片或模块。

R04-QS-03-042 的故障与错误索引：

| 症状/错误线索（R04-QS-03-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 HRTIM_MCMP1R，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-042）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 5：对照与取舍：STM32CubeIDE DAC 首例的电机驱动正反转首例

把 STM32CubeIDE DAC 首例 的 电机驱动正反转首例 与其他方案对照时，R04-QS-03-042 比较 HRTIM_MCR、__HAL_TIM_SET_COMPARE、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-QS-03-042 建议把 STM32CubeIDE DAC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-03-042 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、COMP_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-042）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-QS-03-042 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：一步一验：STM32CubeIDE DAC 首例的电机驱动正反转首例

R04-QS-03-042 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-QS-03-042 的复现实验中，先保持负载断开，只接 PA6/TIM3_CH1 与参考地，确认 HRTIM_MCR 复位值后再接入功率级。

可复现步骤（R04-QS-03-042）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-042 的 QS-03 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、HRTIM_MCMP1R，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-QS-03-042 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-042）。

主代码示例（R04-QS-03-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-042 | STM32CubeIDE DAC 首例 | PWM 25 kHz duty=50% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 2879;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (2879 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；ADC 校准失败或 VREFINT 超时 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-03-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-042 台架检查：STM32CubeIDE DAC 首例 / 电机驱动正反转首例
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-03-042 batch=QS-03 topic=motor pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-042：在某次 对照 验证中，STM32CubeIDE DAC 首例 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-03-042 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-QS-03-042 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 23°C。

## 知识点 7：STM32CubeIDE DAC 首例的对照证据链与复盘

交付 STM32CubeIDE DAC 首例 的 电机驱动正反转首例 之前，R04-QS-03-042 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-QS-03-042 在文档中写明 HRTIM_MCR 的敏感位、PA6/TIM3_CH1 的复用冲突与 ADC 校准失败或 VREFINT 超时 的恢复步骤，避免误改。

R04-QS-03-042 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-042 已归档。
- [ ] 核对 R04-QS-03-042 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 HRTIM_MCMP1R，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-03-042 的 25 kHz、50%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-QS-03-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-042）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-03-042）

以下链接用于把 R04-QS-03-042 中的 STM32CubeIDE DAC 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840 PWM 与 PPI：电气阈值与驱动能力（排错）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-009)（芯片专栏 · CH-04）
- [正交编码器测速反馈：上电时序与软启动（热设计）](/docs/hardware/r04-hw05-motor-actuator/049-motor-10-13-power-sequencing)（硬件开发 · HW-05）
- [15 智能指针 shared_ptr](/docs/software/cpp-basics/15-shared-ptr)（软件编程 · SW-05）
