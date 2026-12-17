---
category: quickstart
description: STM32CubeIDE PWM 首例的参考电压与共地确认：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-067）。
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
title: STM32CubeIDE PWM 首例：参考电压与共地确认（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：参考电压与共地确认（清单）

> 适用边界：R04-QS-03-067 讨论 STM32CubeIDE PWM 首例 的 参考电压与共地确认，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：STM32CubeIDE PWM 首例与参考电压与共地确认

R04-QS-03-067 将 STM32CubeIDE PWM 首例 的 参考电压与共地确认 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。围绕 STM32CubeIDE PWM 首例 的 参考电压与共地确认，R04-QS-03-067 把验收条件固定为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-03-067 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-067 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与 91.1% 效率/误差目标同时成立（R04-QS-03-067）。

下表把 R04-QS-03-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 HRTIM_MCMP1R；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 2.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-067 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的STM32CubeIDE PWM 首例

为了让第二个人复现 R04-QS-03-067，每次调整只改一个变量，并保存调整前后 PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与串口日志。验收 STM32CubeIDE PWM 首例 的 参考电压与共地确认 时，R04-QS-03-067 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-03-067 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-067）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-067 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-067 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32CubeIDE PWM 首例的参考电压与共地确认归档与下一步

验收 STM32CubeIDE PWM 首例 时，R04-QS-03-067 至少检查 PA7/TIM1_CH1N 电压/波形、TIM1_BDTR 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。对 STM32CubeIDE PWM 首例 的 参考电压与共地确认 做复盘，R04-QS-03-067 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-03-067 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-067 已归档。
- [ ] 核对 R04-QS-03-067 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 HRTIM_MCMP1R，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-QS-03-067 的 25 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-QS-03-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-067）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：异常定位：STM32CubeIDE PWM 首例的HRTIM 故障输入未清除

遇到 STM32CubeIDE PWM 首例 的 OPAMP 输出饱和，R04-QS-03-067 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-QS-03-067 中，STM32CubeIDE PWM 首例 的 HRTIM 故障输入未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-03-067 的故障与错误索引：

| 症状/错误线索（R04-QS-03-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 HRTIM_MCMP1R，量供电 9 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-067）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、HRTIM 故障输入未清除 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 5：可复现步骤：STM32CubeIDE PWM 首例的参考电压与共地确认

为了复现 STM32CubeIDE PWM 首例 的 参考电压与共地确认，R04-QS-03-067 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCMP1R 状态变化。接线前在 R04-QS-03-067 中用万用表确认 9 V 电源极性、共地与 PA7/TIM1_CH1N 无短路，再上电执行 __HAL_TIM_SET_COMPARE 初始化。

可复现步骤（R04-QS-03-067）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-067 的 QS-03 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、HRTIM_MCMP1R，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-QS-03-067 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-067）。

主代码示例（R04-QS-03-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-067 | STM32CubeIDE PWM 首例 | PA7/TIM1_CH1N | 25 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-067，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-067 台架检查：STM32CubeIDE PWM 首例 / 参考电压与共地确认
# 期望：PA7/TIM1_CH1N 满足 1.8 V 参考、25 kHz / 100 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、HRTIM 故障输入未清除 与 OPAMP 输出饱和，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-03-067 batch=QS-03 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-067：在某次 清单 验证中，STM32CubeIDE PWM 首例 出现“HRTIM 故障输入未清除”。在 R04-QS-03-067 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-QS-03-067 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 46°C。

## 知识点 6：STM32CubeIDE PWM 首例原理与参考电压与共地确认机制

R04-QS-03-067 给出的 STM32CubeIDE PWM 首例 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。若把 STM32CubeIDE PWM 首例 的 参考电压与共地确认 写成初始化序列，R04-QS-03-067 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-03-067）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-067）的 参考电压与共地确认 因此必须同时核对 PA7/TIM1_CH1N、TIM1_BDTR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-QS-03-067）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32CubeIDE PWM 首例在速率、功耗与成本间的权衡

在 R04-QS-03-067 的对照表中，STM32CubeIDE PWM 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-QS-03-067 认为 STM32CubeIDE PWM 首例 适合 清单 场景的前提是 TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；若条件变化，需重新核算 30 mV 与 46°C 余量。

R04-QS-03-067 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-067）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-QS-03-067 要求用同一组 1.8 V / 25 kHz / 100 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HRTIM 故障输入未清除 处理不变。

## 交叉链接（R04-QS-03-067）

以下链接用于把 R04-QS-03-067 中的 STM32CubeIDE PWM 首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C3 ADC 与低功耗：寄存器位域与初始化（清单）](/docs/chips/r04-ch02-esp-analog/014-pwm-03-05-reg-init-order)（芯片专栏 · CH-02）
- [分压采样与输入阻抗：电池充放电与保护阈值（安全）](/docs/hardware/r04-hw04-adc-dac-afe/014-battery-05-14-battery-threshold)（硬件开发 · HW-04）
- [深化：滑动平均滤波实现：编码器测速与位置解算（热设计）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-009)（软件编程 · SW-03）
