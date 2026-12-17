---
category: chips
description: STM32G4 混合信号与 HRTIM的PWM 定时器与死区：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-046）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32G4 混合信号与 HRTIM：PWM 定时器与死区（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32G4 混合信号与 HRTIM：PWM 定时器与死区（进阶）

> 阅读提示：R04-CH-01-046 属于 芯片专栏 · CH-01「STM32 全系 ADC/DAC/OPAMP/COMP 与电机定时器」，聚焦 电源与保护，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32G4 混合信号与 HRTIM：进阶场景下的PWM 定时器与死区结论

面向 STM32G4 混合信号与 HRTIM 的 PWM 定时器与死区，R04-CH-01-046 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、VREFBUF_CSR 读回与误差记录三类证据。在 R04-CH-01-046 的 进阶 记录里，STM32G4 混合信号与 HRTIM 的 PWM 定时器与死区 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-01-046 中，本页对象「STM32G4 混合信号与 HRTIM」在 CH-01 的关键约束为：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源。R04-CH-01-046 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32G4 混合信号与 HRTIM（CH-01 / 电源与保护）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、VREFBUF_CSR 读回与 82.7% 效率/误差目标同时成立（R04-CH-01-046）。

下表把 R04-CH-01-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 混合信号与 HRTIM（CH-01）：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源 |
| F2 关键条件 | 9 V 输入转 3.3 V/1 A，开关 500 kHz，纹波 10 mVpp，目标效率 82.7% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_ADC_Start_IT / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 82.7%，输入约 4.0 W，损耗 0.7 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-046 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：STM32G4 混合信号与 HRTIM的死区不足导致上下管直通

在 R04-CH-01-046 的排错记录里，STM32G4 混合信号与 HRTIM 的 PWM 定时器与死区 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 STM32G4 混合信号与 HRTIM 出现 死区不足导致上下管直通，R04-CH-01-046 建议先保存 RCC_APB2ENR 状态与 PA8/TIM1_CH1 波形，再用最小配置复现以隔离外围电路。

R04-CH-01-046 的故障与错误索引：

| 症状/错误线索（R04-CH-01-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-046）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 3：从VREFBUF_CSR到HAL_ADC_Start_IT：STM32G4 混合信号与 HRTIM配置

R04-CH-01-046 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-CH-01-046 的 进阶 版本里，参数按 9 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-01-046）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-046 的 CH-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-CH-01-046 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-046）。

主代码示例（R04-CH-01-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-046 | STM32G4 混合信号与 HRTIM | 9V->3.3V/1A | 500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 10 mVpp，效率 >= 82.7% */
PowerSample s = { 9.0f, 3.3f, 1.21f, 1.0f };
printf("R04-CH-01-046 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-046 台架检查：STM32G4 混合信号与 HRTIM / PWM 定时器与死区
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-01-046 batch=CH-01 topic=power pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-046：在某次 进阶 验证中，STM32G4 混合信号与 HRTIM 出现“死区不足导致上下管直通”。在 R04-CH-01-046 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-CH-01-046 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 50°C。

## 知识点 4：从VREFBUF_CSR看STM32G4 混合信号与 HRTIM的PWM 定时器与死区

STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦；因此在 R04-CH-01-046 中检查 STM32G4 混合信号与 HRTIM 时，PA8/TIM1_CH1 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。对 STM32G4 混合信号与 HRTIM 的 PWM 定时器与死区，R04-CH-01-046 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_RCC_ClockConfig 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-01-046）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32G4 混合信号与 HRTIM（R04-CH-01-046）的 PWM 定时器与死区 因此必须同时核对 PA8/TIM1_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-CH-01-046）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PWM 定时器与死区选型：STM32G4 混合信号与 HRTIM的替代与边界

在 R04-CH-01-046 中比较 STM32G4 混合信号与 HRTIM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-CH-01-046 的兼容矩阵中，STM32G4 混合信号与 HRTIM 的寄存器位域、COMP_IRQn 语义与 HAL_RCC_ClockConfig 返回码是迁移时最容易出错的三处。

R04-CH-01-046 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、COMP_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-046）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-CH-01-046 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 死区不足导致上下管直通 处理不变。

## 知识点 6：STM32G4 混合信号与 HRTIM的PWM 定时器与死区归档与下一步

完成 STM32G4 混合信号与 HRTIM 的 PWM 定时器与死区 后，R04-CH-01-046 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-CH-01-046 在文档中写明 VREFBUF_CSR 的敏感位、PA8/TIM1_CH1 的复用冲突与 死区不足导致上下管直通 的恢复步骤，避免误改。

R04-CH-01-046 交付前逐项勾选：
- [ ] 确认 STM32G4 混合信号与 HRTIM 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-046 已归档。
- [ ] 核对 R04-CH-01-046 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_ADC_Start_IT 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-CH-01-046 的 5 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-046）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32G4 混合信号与 HRTIM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：示波器/万用表下的STM32G4 混合信号与 HRTIM

在 R04-CH-01-046 中，STM32G4 混合信号与 HRTIM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32G4 混合信号与 HRTIM 的 PWM 定时器与死区 做拉偏测试，R04-CH-01-046 把输入电压调到 9 V 的 ±10%，观察 PA8/TIM1_CH1 与 3.3 V 输出是否仍在容差内。

R04-CH-01-046 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.7% | Pin≈4.0 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-046）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-046 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-046）

以下链接用于把 R04-CH-01-046 中的 STM32G4 混合信号与 HRTIM 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 互补死区首例：最小 ADC 采集首例（清单）](/docs/quickstart/r04-qs03-stm32cube-analog/049-pwm-04-05-adc-first-run)（快速上手 · QS-03）
- [ADC 采样与校准：把'读数'变成'物理量'](/docs/hardware/sensors/03-adc-calibration)（硬件开发 · HW-08）
- [中值滤波去除脉冲：采样触发、定时器与 DMA](/docs/software/r04-sw03-adc-sampling-dsp/149-pwm-03-03-timer-dma)（软件编程 · SW-03）
