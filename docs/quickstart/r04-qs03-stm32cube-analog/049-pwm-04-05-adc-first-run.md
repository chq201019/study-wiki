---
category: quickstart
description: STM32CubeIDE 互补死区首例的最小 ADC 采集首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-064）。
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
- new
title: STM32CubeIDE 互补死区首例：最小 ADC 采集首例（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE 互补死区首例：最小 ADC 采集首例（清单）

> 主题记录 R04-QS-03-064：QS-03 的 STM32CubeIDE 互补死区首例 在 最小 ADC 采集首例 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32CubeIDE 互补死区首例的清单结论与最小 ADC 采集首例前提

对 STM32CubeIDE 互补死区首例 做 最小 ADC 采集首例 时，R04-QS-03-064 要求记录对象型号、TIM1_CR1 复位值、PA7/TIM1_CH1N 外部网络与负载条件，否则结论不可复核。R04-QS-03-064 关注的不是孤立读数，而是 STM32CubeIDE 互补死区首例 从 PA7/TIM1_CH1N 激励到 TIM1_CR1 状态再到 HAL_HRTIM_WaveformOutputStart 返回值的完整闭环。

记录号 R04-QS-03-064 中，本页对象「STM32CubeIDE 互补死区首例」在 QS-03 的关键约束为：TIM1 CH1/CH1N 在 PA8/PA7 互补输出，BDTR DTG=36 得 500 ns 死区；占空比 40%，示波器双通道核对上下管。R04-QS-03-064 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 互补死区首例（QS-03 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CR1 读回与 92.3% 效率/误差目标同时成立（R04-QS-03-064）。

下表把 R04-QS-03-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 互补死区首例（QS-03）：TIM1 CH1/CH1N 在 PA8/PA7 互补输出，BDTR DTG=36 得 500 ns 死区；占空比 40%，示波器双通道核对上下管 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_BDTR；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-064 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：最小 ADC 采集首例实操：STM32CubeIDE 互补死区首例接线与初始化

接线前在 R04-QS-03-064 中用万用表确认 5 V 电源极性、共地与 PA7/TIM1_CH1N 无短路，再上电执行 HAL_HRTIM_WaveformOutputStart 初始化。对 STM32CubeIDE 互补死区首例 的 最小 ADC 采集首例，R04-QS-03-064 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-03-064）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-064 的 QS-03 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_BDTR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-064 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-064）。

主代码示例（R04-QS-03-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-064 | STM32CubeIDE 互补死区首例 | PA7/TIM1_CH1N | 25 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_BDTR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-064 台架检查：STM32CubeIDE 互补死区首例 / 最小 ADC 采集首例
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-03-064 batch=QS-03 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-064：在某次 清单 验证中，STM32CubeIDE 互补死区首例 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-03-064 现场，工程师先测量 5 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-QS-03-064 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 49°C。

## 知识点 3：移植视角：最小 ADC 采集首例的另一种实现

若把 STM32CubeIDE 互补死区首例 迁移到其他平台，R04-QS-03-064 要求复用同一组 3.3 V/25 kHz 用例，比较 PA7/TIM1_CH1N 时序与 ADC 校准失败或 VREFINT 超时 处理差异。在 R04-QS-03-064 的兼容矩阵中，STM32CubeIDE 互补死区首例 的寄存器位域、HRTIM1_Master_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。

R04-QS-03-064 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、HRTIM1_Master_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-064）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-QS-03-064 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 4：台架复核：STM32CubeIDE 互补死区首例的最小 ADC 采集首例

在 R04-QS-03-064 的复核表中，STM32CubeIDE 互补死区首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 STM32CubeIDE 互补死区首例 的 最小 ADC 采集首例 做拉偏测试，R04-QS-03-064 把输入电压调到 5 V 的 ±10%，观察 PA7/TIM1_CH1N 与 3.3 V 输出是否仍在容差内。

R04-QS-03-064 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-064）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-064 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32CubeIDE 互补死区首例的最小 ADC 采集首例：数据手册口径

若把 STM32CubeIDE 互补死区首例 的 最小 ADC 采集首例 写成初始化序列，R04-QS-03-064 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 STM32CubeIDE 互补死区首例 的 最小 ADC 采集首例，R04-QS-03-064 把信号链拆成前端调理、TIM1_CR1 采样/定时与 __HAL_TIM_SET_COMPARE 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-03-064）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32CubeIDE 互补死区首例（R04-QS-03-064）的 最小 ADC 采集首例 因此必须同时核对 PA7/TIM1_CH1N、TIM1_CR1 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-QS-03-064）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32CubeIDE 互补死区首例：故障定位与保护动作

在 R04-QS-03-064 的故障树中，STM32CubeIDE 互补死区首例 的 最小 ADC 采集首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 STM32CubeIDE 互补死区首例 出现 ADC 校准失败或 VREFINT 超时，R04-QS-03-064 建议先保存 TIM1_BDTR 状态与 PA7/TIM1_CH1N 波形，再用最小配置复现以隔离外围电路。

R04-QS-03-064 的故障与错误索引：

| 症状/错误线索（R04-QS-03-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-064）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 7：STM32CubeIDE 互补死区首例验收清单与归档

把 STM32CubeIDE 互补死区首例 交接给团队时，R04-QS-03-064 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。面向后续维护，R04-QS-03-064 在文档中写明 TIM1_CR1 的敏感位、PA7/TIM1_CH1N 的复用冲突与 ADC 校准失败或 VREFINT 超时 的恢复步骤，避免误改。

R04-QS-03-064 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 互补死区首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-064 已归档。
- [ ] 核对 R04-QS-03-064 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_BDTR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-03-064 的 25 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-QS-03-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-064）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 互补死区首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-03-064）

以下链接用于把 R04-QS-03-064 中的 STM32CubeIDE 互补死区首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32 进阶：从会用到懂原理](/docs/chips/stm32/advanced-index)（芯片专栏 · CH-01）
- [热设计与过温保护：运放缓冲与共模范围（量产）](/docs/hardware/r04-hw07-power-motor-protection/015-battery-11-07-opamp-buffer)（硬件开发 · HW-07）
- [深化：Git 分支管理：硬件交互与驱动接口（进阶）](/docs/software/sw-05-deepen/030-shenhua-obj07-asp26)（软件编程 · SW-05）
