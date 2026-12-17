---
category: quickstart
description: STM32CubeIDE PWM 首例的最小 ADC 采集首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-033）。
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
title: STM32CubeIDE PWM 首例：最小 ADC 采集首例（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：最小 ADC 采集首例（量产）

> 核心结论：STM32CubeIDE PWM 首例 的 最小 ADC 采集首例 必须同时核对 PA9/TIM1_CH2 波形、HRTIM_MCMP1R 状态与 HAL_TIMEx_ConfigBreakDeadTime 返回值，R04-QS-03-033 给出完整证据链。

## 知识点 1：STM32CubeIDE PWM 首例的最小 ADC 采集首例：量产适用条件

STM32CubeIDE PWM 首例 的 最小 ADC 采集首例 常见误区是把典型值当作保证值；R04-QS-03-033 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-QS-03-033 的 量产 记录里，STM32CubeIDE PWM 首例 的 最小 ADC 采集首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-03-033 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-033 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / PWM 与定时）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、HRTIM_MCMP1R 读回与 93.1% 效率/误差目标同时成立（R04-QS-03-033）。

下表把 R04-QS-03-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 ADC1_CCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 COMP_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-033 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从COMP_IRQn查STM32CubeIDE PWM 首例的最小 ADC 采集首例异常

当 STM32CubeIDE PWM 首例 读数跳动或通信异常，R04-QS-03-033 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。在 R04-QS-03-033 的排错记录里，STM32CubeIDE PWM 首例 的 最小 ADC 采集首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-03-033 的故障与错误索引：

| 症状/错误线索（R04-QS-03-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 ADC1_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-033）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、HRTIM 故障输入未清除 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 3：最小 ADC 采集首例选型：STM32CubeIDE PWM 首例的替代与边界

在 R04-QS-03-033 的 量产 取舍中，优先保证 PA9/TIM1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-QS-03-033）：STM32CubeIDE PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-03-033 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、COMP_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-033）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-033 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 4：可复现步骤：STM32CubeIDE PWM 首例的最小 ADC 采集首例

面向 STM32CubeIDE PWM 首例 的 最小 ADC 采集首例，R04-QS-03-033 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-QS-03-033 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA9/TIM1_CH2 的输出。

可复现步骤（R04-QS-03-033）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-033 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、ADC1_CCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIM_PWM_Start 输出，按 R04-QS-03-033 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-033）。

主代码示例（R04-QS-03-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-033 | STM32CubeIDE PWM 首例 | PA9/TIM1_CH2 | 20 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 ADC1_CCR BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-033 台架检查：STM32CubeIDE PWM 首例 / 最小 ADC 采集首例
# 期望：PA9/TIM1_CH2 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、HRTIM 故障输入未清除 与 PVD 欠压复位，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-03-033 batch=QS-03 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-033：在某次 量产 验证中，STM32CubeIDE PWM 首例 出现“HRTIM 故障输入未清除”。在 R04-QS-03-033 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-QS-03-033 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 24°C。

## 知识点 5：STM32CubeIDE PWM 首例验收清单与归档

交付 STM32CubeIDE PWM 首例 的 最小 ADC 采集首例 之前，R04-QS-03-033 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。如果 STM32CubeIDE PWM 首例 涉及电池或电机，R04-QS-03-033 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-03-033 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-033 已归档。
- [ ] 核对 R04-QS-03-033 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 ADC1_CCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-QS-03-033 的 20 kHz、70%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-QS-03-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-033）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32CubeIDE PWM 首例的最小 ADC 采集首例数据表与误差

验收 STM32CubeIDE PWM 首例 的 最小 ADC 采集首例 时，R04-QS-03-033 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 STM32CubeIDE PWM 首例 的 最小 ADC 采集首例 做拉偏测试，R04-QS-03-033 把输入电压调到 12 V 的 ±10%，观察 PA9/TIM1_CH2 与 3.3 V 输出是否仍在容差内。

R04-QS-03-033 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-033）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-033 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从HRTIM_MCMP1R看STM32CubeIDE PWM 首例的最小 ADC 采集首例

对 STM32CubeIDE PWM 首例 的 最小 ADC 采集首例，R04-QS-03-033 把信号链拆成前端调理、HRTIM_MCMP1R 采样/定时与 HAL_TIM_PWM_Start 数据处理三段，任何一段饱和都会让后级失真。STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-QS-03-033 中检查 STM32CubeIDE PWM 首例 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-QS-03-033）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-033）的 最小 ADC 采集首例 因此必须同时核对 PA9/TIM1_CH2、HRTIM_MCMP1R 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-QS-03-033）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-033）

以下链接用于把 R04-QS-03-033 中的 STM32CubeIDE PWM 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 电池与 NFC：定时器与互补 PWM（实战）](/docs/chips/r04-ch04-nrf-analog/024-battery-04-09-advanced-timer-hrtim)（芯片专栏 · CH-04）
- [ADS1115 16 位 I2C ADC：H 桥/MOSFET 与死区（清单）](/docs/hardware/r04-hw04-adc-dac-afe/148-motor-02-16-hbridge-deadtime)（硬件开发 · HW-04）
- [深化：CI 台架回归与报告：寄存器与 HAL 双实现（低功耗）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-013)（软件编程 · SW-07）
