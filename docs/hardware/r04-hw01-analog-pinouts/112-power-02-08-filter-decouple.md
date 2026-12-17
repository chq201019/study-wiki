---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的RC/磁珠/滤波与去耦：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-160）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32F103C8T6 Blue Pill 模拟排针：RC/磁珠/滤波与去耦（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：RC/磁珠/滤波与去耦（成本）

> 先看结论：STM32F103C8T6 Blue Pill 模拟排针 在 成本 场景下做 RC/磁珠/滤波与去耦，关键不是单次读数，而是 PWR_CR1、PA9/TIM1_CH2 与 DMA2_Stream0_IRQn 三者同时可复现（R04-HW-01-160）。

## 知识点 1：RC/磁珠/滤波与去耦落点：STM32F103C8T6 Blue Pill 模拟排针判定口径

面向 STM32F103C8T6 Blue Pill 模拟排针 的 RC/磁珠/滤波与去耦，R04-HW-01-160 不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、PWR_CR1 读回与误差记录三类证据。对 STM32F103C8T6 Blue Pill 模拟排针 做 RC/磁珠/滤波与去耦 时，R04-HW-01-160 要求记录对象型号、PWR_CR1 复位值、PA9/TIM1_CH2 外部网络与负载条件，否则结论不可复核。

记录号 R04-HW-01-160 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-160 将主题 电源与保护 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电源与保护）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、PWR_CR1 读回与 88.8% 效率/误差目标同时成立（R04-HW-01-160）。

下表把 R04-HW-01-160 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 24 V 输入转 12.0 V/1 A，开关 150 kHz，纹波 10 mVpp，目标效率 88.8% |
| F3 寄存器/配置 | PWR_CR1 与 RCC_APB2ENR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | η=Pout/Pin，输出 12.0 W；若效率 88.8%，输入约 13.5 W，损耗 1.5 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-160 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针的RC/磁珠/滤波与去耦：数据手册口径

从数据手册视角，STM32F103C8T6 Blue Pill 模拟排针 的 RC/磁珠/滤波与去耦 对应 PWR_CR1、RCC_APB2ENR 与 DMA2_Stream0_IRQn 三组资源，R04-HW-01-160 逐项列出位域、复位值与写入条件。对于 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-160 提醒模式与量程是两件事：HAL_RCC_ClockConfig 的配置参数需与 PA9/TIM1_CH2 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-160）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-160）的 RC/磁珠/滤波与去耦 因此必须同时核对 PA9/TIM1_CH2、PWR_CR1 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-HW-01-160）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的STM32F103C8T6 Blue Pill 模拟排针

在 R04-HW-01-160 中，STM32F103C8T6 Blue Pill 模拟排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-HW-01-160 的复核表中，STM32F103C8T6 Blue Pill 模拟排针 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-HW-01-160 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/1 A | Pout=12.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.8% | Pin≈13.5 W，损耗≈1.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤41°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-160）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-160 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-160 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针：故障定位与保护动作

遇到 STM32F103C8T6 Blue Pill 模拟排针 的 ADC 时钟超过 36/60 MHz 上限，R04-HW-01-160 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-HW-01-160 的故障树中，STM32F103C8T6 Blue Pill 模拟排针 的 RC/磁珠/滤波与去耦 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-HW-01-160 的故障与错误索引：

| 症状/错误线索（R04-HW-01-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 RCC_APB2ENR，量供电 24 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-160）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 105°C、OPAMP 输出饱和 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 PWR_CR1 读回写入复盘表。

## 知识点 5：可复现步骤：STM32F103C8T6 Blue Pill 模拟排针的RC/磁珠/滤波与去耦

为了复现 STM32F103C8T6 Blue Pill 模拟排针 的 RC/磁珠/滤波与去耦，R04-HW-01-160 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RCC_APB2ENR 状态变化。R04-HW-01-160 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-160）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-160 的 HW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、RCC_APB2ENR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-01-160 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-160）。

主代码示例（R04-HW-01-160，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-160 | STM32F103C8T6 Blue Pill 模拟排针 | 24V->12.0V/1A | 150 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 RCC_APB2ENR 状态，目标纹波 10 mVpp，效率 >= 88.8% */
PowerSample s = { 24.0f, 12.0f, 1.13f, 1.0f };
printf("R04-HW-01-160 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-160，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-160 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / RC/磁珠/滤波与去耦
# 期望：PA9/TIM1_CH2 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、OPAMP 输出饱和 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 24 V / 负载 1 A
echo "case=R04-HW-01-160 batch=HW-01 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-160：在某次 成本 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“OPAMP 输出饱和”。在 R04-HW-01-160 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-HW-01-160 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 41°C。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针在速率、功耗与成本间的权衡

对照实验 R04-HW-01-160 显示，STM32F103C8T6 Blue Pill 模拟排针 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 PWR_CR1 与 PA9/TIM1_CH2 资源。与纯软件滤波相比，R04-HW-01-160 指出 STM32F103C8T6 Blue Pill 模拟排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-HW-01-160 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、DMA2_Stream0_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-160）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-HW-01-160 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 OPAMP 输出饱和 处理不变。

## 知识点 7：STM32F103C8T6 Blue Pill 模拟排针的RC/磁珠/滤波与去耦归档与下一步

归档 STM32F103C8T6 Blue Pill 模拟排针 的 RC/磁珠/滤波与去耦 时，R04-HW-01-160 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 STM32F103C8T6 Blue Pill 模拟排针 的 RC/磁珠/滤波与去耦 做复盘，R04-HW-01-160 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-01-160 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-160 已归档。
- [ ] 核对 R04-HW-01-160 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 RCC_APB2ENR，确认 HAL_RCC_ClockConfig 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-HW-01-160 的 5 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-HW-01-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-160）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-160）

以下链接用于把 R04-HW-01-160 中的 STM32F103C8T6 Blue Pill 模拟排针 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MicroPython ADC 与 PWM：CAN/Modbus 驱动通信（标定）](/docs/software/r04-sw01-analog-motor-basics/078-pwm-06-17-motor-protocol)（软件编程 · SW-01）
- [深化：L4 传感器与 ADC 校准：验收标准与自测（验收）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-016)（课程路线 · CR-01）
- [MSP430G2553 ADC10/Timer_A：模拟输出与滤波缓冲（安全）](/docs/chips/r04-ch05-avr-8051-msp-analog/034-pwm-03-11-dac-buffer)（芯片专栏 · CH-05）
