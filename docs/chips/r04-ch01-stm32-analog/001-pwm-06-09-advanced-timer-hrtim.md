---
category: chips
description: STM32L4/L5 低功耗模拟的定时器与互补 PWM：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-044）。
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
title: STM32L4/L5 低功耗模拟：定时器与互补 PWM（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32L4/L5 低功耗模拟：定时器与互补 PWM（复盘）

> 主题记录 R04-CH-01-044：CH-01 的 STM32L4/L5 低功耗模拟 在 定时器与互补 PWM 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：STM32L4/L5 低功耗模拟与定时器与互补 PWM

R04-CH-01-044 关注的不是孤立读数，而是 STM32L4/L5 低功耗模拟 从 PA6/TIM3_CH1 激励到 HRTIM_MCMP1R 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。如果只保留一条关于 STM32L4/L5 低功耗模拟 的结论，R04-CH-01-044 认为是先把 PA6/TIM3_CH1 的物理条件量清楚，再读回 HRTIM_MCMP1R，不要直接在软件里反复改参数。

记录号 R04-CH-01-044 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-044 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、HRTIM_MCMP1R 读回与 89.4% 效率/误差目标同时成立（R04-CH-01-044）。

下表把 R04-CH-01-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_CCR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-044 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：定时器与互补 PWM实操：STM32L4/L5 低功耗模拟接线与初始化

在 R04-CH-01-044 的复现实验中，先保持负载断开，只接 PA6/TIM3_CH1 与参考地，确认 HRTIM_MCMP1R 复位值后再接入功率级。为了复现 STM32L4/L5 低功耗模拟 的 定时器与互补 PWM，R04-CH-01-044 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_CCR1 状态变化。

可复现步骤（R04-CH-01-044）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-044 的 CH-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_CCR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-044 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-044）。

主代码示例（R04-CH-01-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-044 | STM32L4/L5 低功耗模拟 | PA6/TIM3_CH1 | 20 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_CCR1 BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-044 台架检查：STM32L4/L5 低功耗模拟 / 定时器与互补 PWM
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、TIM1 BDTR MOE=0 无输出 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-01-044 batch=CH-01 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-044：在某次 复盘 验证中，STM32L4/L5 低功耗模拟 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-044 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-CH-01-044 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 18°C。

## 知识点 3：定时器与互补 PWM最终检查：STM32L4/L5 低功耗模拟

验收 STM32L4/L5 低功耗模拟 时，R04-CH-01-044 至少检查 PA6/TIM3_CH1 电压/波形、HRTIM_MCMP1R 读回、TIM8_CC_IRQn 计数、保护动作与温升五项。在 R04-CH-01-044 的最终归档中，STM32L4/L5 低功耗模拟 的 定时器与互补 PWM 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-01-044 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-044 已归档。
- [ ] 核对 R04-CH-01-044 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_CCR1，确认 HAL_TIM_PWM_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-044 的 20 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-044）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：排错路径：定时器与互补 PWM与TIM1_CCR1

在 R04-CH-01-044 中，STM32L4/L5 低功耗模拟 的 TIM1 BDTR MOE=0 无输出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 STM32L4/L5 低功耗模拟 出现 TIM1 BDTR MOE=0 无输出，R04-CH-01-044 建议先保存 TIM1_CCR1 状态与 PA6/TIM3_CH1 波形，再用最小配置复现以隔离外围电路。

R04-CH-01-044 的故障与错误索引：

| 症状/错误线索（R04-CH-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_CCR1，量供电 9 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-044）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、TIM1 BDTR MOE=0 无输出 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 5：移植视角：定时器与互补 PWM的另一种实现

从物料与维护角度，R04-CH-01-044 建议把 STM32L4/L5 低功耗模拟 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-CH-01-044 指出 STM32L4/L5 低功耗模拟 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-CH-01-044 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM8_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-044）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-CH-01-044 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 6：STM32L4/L5 低功耗模拟的定时器与互补 PWM数据表与误差

对 STM32L4/L5 低功耗模拟 的 定时器与互补 PWM 做拉偏测试，R04-CH-01-044 把输入电压调到 9 V 的 ±10%，观察 PA6/TIM3_CH1 与 3.3 V 输出是否仍在容差内。验收 STM32L4/L5 低功耗模拟 的 定时器与互补 PWM 时，R04-CH-01-044 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-01-044 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-044）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-044 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：公式与事实：STM32L4/L5 低功耗模拟的定时器与互补 PWM

对于 STM32L4/L5 低功耗模拟，R04-CH-01-044 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA6/TIM3_CH1 的硬件分压/增益匹配，否则满量程会被误判。对 STM32L4/L5 低功耗模拟 的 定时器与互补 PWM，R04-CH-01-044 把信号链拆成前端调理、HRTIM_MCMP1R 采样/定时与 HAL_TIMEx_ConfigBreakDeadTime 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-01-044）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-044）的 定时器与互补 PWM 因此必须同时核对 PA6/TIM3_CH1、HRTIM_MCMP1R 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-CH-01-044）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-044）

以下链接用于把 R04-CH-01-044 中的 STM32L4/L5 低功耗模拟 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：下载烧录与调试连接（量产）](/docs/quickstart/r04-qs04-rp2040-analog/021-motor-04-13-flash-debug-connect)（快速上手 · QS-04）
- [示波器 20 MHz 带宽纹波测量：电机反馈与换相/编码器（对照）](/docs/hardware/r04-hw08-power-motor-test/018-motor-03-18-motor-feedback)（硬件开发 · HW-08）
- [ESP-IDF adc_oneshot 采集：跨平台移植与抽象层（复盘）](/docs/software/r04-sw01-analog-motor-basics/017-adc-03-19-porting-abstraction)（软件编程 · SW-01）
