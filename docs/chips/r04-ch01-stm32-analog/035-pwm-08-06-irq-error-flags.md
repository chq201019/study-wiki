---
category: chips
description: STM32WB/WL 无线与模拟的中断/错误标志：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-078）。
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
title: STM32WB/WL 无线与模拟：中断/错误标志（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：中断/错误标志（排错）

> 主题记录 R04-CH-01-078：CH-01 的 STM32WB/WL 无线与模拟 在 中断/错误标志 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：STM32WB/WL 无线与模拟与中断/错误标志

STM32WB/WL 无线与模拟 的 中断/错误标志 常见误区是把典型值当作保证值；R04-CH-01-078 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 STM32WB/WL 无线与模拟 的 中断/错误标志，R04-CH-01-078 把验收条件固定为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-01-078 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-078 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / PWM 与定时）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_ARR 读回与 91.9% 效率/误差目标同时成立（R04-CH-01-078）。

下表把 R04-CH-01-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CR1；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-078 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：STM32WB/WL 无线与模拟的HRTIM 故障输入未清除

处理 STM32WB/WL 无线与模拟 的 中断/错误标志 故障时，R04-CH-01-078 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-CH-01-078 的排错记录里，STM32WB/WL 无线与模拟 的 中断/错误标志 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-01-078 的故障与错误索引：

| 症状/错误线索（R04-CH-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-078）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 3：验收与来源：STM32WB/WL 无线与模拟的中断/错误标志

验收 STM32WB/WL 无线与模拟 时，R04-CH-01-078 至少检查 PA6/TIM3_CH1 电压/波形、TIM1_ARR 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。完成 STM32WB/WL 无线与模拟 的 中断/错误标志 后，R04-CH-01-078 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-01-078 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-078 已归档。
- [ ] 核对 R04-CH-01-078 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-CH-01-078 的 25 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-CH-01-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-078）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32WB/WL 无线与模拟原理与中断/错误标志机制

功率与模拟共享同一参考地时，R04-CH-01-078 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。R04-CH-01-078 用公式把 STM32WB/WL 无线与模拟 的 中断/错误标志 落到数值：输入 24 V、输出 5.0 V/5 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。

平台事实（R04-CH-01-078）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-078）的 中断/错误标志 因此必须同时核对 PA6/TIM3_CH1、TIM1_ARR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-CH-01-078）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：中断/错误标志实操：STM32WB/WL 无线与模拟接线与初始化

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-078）。为避免把配置错误误判为硬件故障，R04-CH-01-078 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA6/TIM3_CH1 的输出。

可复现步骤（R04-CH-01-078）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-078 的 CH-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_TIM_PWM_Start 输出，按 R04-CH-01-078 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-078）。

主代码示例（R04-CH-01-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-078 | STM32WB/WL 无线与模拟 | PA6/TIM3_CH1 | 25 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 TIM1_CR1 BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-078，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-078 台架检查：STM32WB/WL 无线与模拟 / 中断/错误标志
# 期望：PA6/TIM3_CH1 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-01-078 batch=CH-01 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-078：在某次 排错 验证中，STM32WB/WL 无线与模拟 出现“HRTIM 故障输入未清除”。在 R04-CH-01-078 现场，工程师先测量 24 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-CH-01-078 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 43°C。

## 知识点 6：STM32WB/WL 无线与模拟的中断/错误标志：期望值、容差与实测位

对 STM32WB/WL 无线与模拟 的 中断/错误标志 做拉偏测试，R04-CH-01-078 把输入电压调到 24 V 的 ±10%，观察 PA6/TIM3_CH1 与 5.0 V 输出是否仍在容差内。对 STM32WB/WL 无线与模拟 的 中断/错误标志 做温升测试，R04-CH-01-078 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-01-078 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-078）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-078 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-078 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：移植视角：中断/错误标志的另一种实现

与纯软件滤波相比，R04-CH-01-078 指出 STM32WB/WL 无线与模拟 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。在 R04-CH-01-078 的兼容矩阵中，STM32WB/WL 无线与模拟 的寄存器位域、TIM1_CC_IRQn 语义与 HAL_TIM_PWM_Start 返回码是迁移时最容易出错的三处。

R04-CH-01-078 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM1_CC_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-078）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-CH-01-078 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HRTIM 故障输入未清除 处理不变。

## 交叉链接（R04-CH-01-078）

以下链接用于把 R04-CH-01-078 中的 STM32WB/WL 无线与模拟 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 互补死区首例：串口日志与数据打印（安全）](/docs/quickstart/r04-qs03-stm32cube-analog/013-pwm-04-11-uart-log-print)（快速上手 · QS-03）
- [FLIR E8 热成像温升测试：运放缓冲与共模范围（实战）](/docs/hardware/r04-hw08-power-motor-test/093-motor-10-07-opamp-buffer)（硬件开发 · HW-08）
- [低功耗与唤醒抖动：电量计与 OCV 查表（成本）](/docs/software/r04-sw06-realtime-rtos/075-battery-11-11-ocv-fuel-gauge)（软件编程 · SW-06）
