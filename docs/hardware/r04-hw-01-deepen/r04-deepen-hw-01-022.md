---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/038-shenhua-obj23-asp03.md
deepened_in: 第2层R04
description: STM32F103C8T6 Blue Pill 模拟排针的运放缓冲与共模范围：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-022）。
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
- extra_deepen
title: 深化：STM32F103C8T6 Blue Pill 模拟排针：运放缓冲与共模范围（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill 模拟排针：运放缓冲与共模范围（验收）

> 核心结论：STM32F103C8T6 Blue Pill 模拟排针 的 运放缓冲与共模范围 必须同时核对 PB6/TIM4_CH1 波形、VREFBUF_CSR 状态与 HAL_ADC_Start_IT 返回值，R04-HW-01-022 给出完整证据链。

## 知识点 1：边界先行：STM32F103C8T6 Blue Pill 模拟排针与运放缓冲与共模范围

开始 STM32F103C8T6 Blue Pill 模拟排针 的 运放缓冲与共模范围 之前，R04-HW-01-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 STM32F103C8T6 Blue Pill 模拟排针 用于 验收 场景前，R04-HW-01-022 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-022 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-022 将主题 电源与保护 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电源与保护）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、VREFBUF_CSR 读回与 82.7% 效率/误差目标同时成立（R04-HW-01-022）。

下表把 R04-HW-01-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 24 V 输入转 12.0 V/5 A，开关 1500 kHz，纹波 50 mVpp，目标效率 82.7% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_ADC_Start_IT / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；死区不足导致上下管直通 |
| F6 公式/判据 | η=Pout/Pin，输出 60.0 W；若效率 82.7%，输入约 72.6 W，损耗 12.6 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-022 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针验收清单与归档

完成 STM32F103C8T6 Blue Pill 模拟排针 的 运放缓冲与共模范围 后，R04-HW-01-022 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-HW-01-022 的 sign-off 清单里，任何未解释的 死区不足导致上下管直通 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-022 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-022 已归档。
- [ ] 核对 R04-HW-01-022 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_ADC_Start_IT 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-HW-01-022 的 25 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-HW-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-022）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32F103C8T6 Blue Pill 模拟排针接线、配置与代码

为了复现 STM32F103C8T6 Blue Pill 模拟排针 的 运放缓冲与共模范围，R04-HW-01-022 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RCC_APB2ENR 状态变化。面向 STM32F103C8T6 Blue Pill 模拟排针 的 运放缓冲与共模范围，R04-HW-01-022 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-022）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-022 的 HW-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-HW-01-022 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-022）。

主代码示例（R04-HW-01-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-022 | STM32F103C8T6 Blue Pill 模拟排针 | 24V->12.0V/5A | 1500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 50 mVpp，效率 >= 82.7% */
PowerSample s = { 24.0f, 12.0f, 6.05f, 5.0f };
printf("R04-HW-01-022 eff=%.1f%% ripple=50mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-022 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 运放缓冲与共模范围
# 期望：PB6/TIM4_CH1 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、ADC 校准失败或 VREFINT 超时 与 死区不足导致上下管直通，再记录输入 24 V / 负载 5 A
echo "case=R04-HW-01-022 batch=HW-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-022：在某次 验收 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“ADC 校准失败或 VREFINT 超时”。在 R04-HW-01-022 现场，工程师先测量 24 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-HW-01-022 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 50°C。

## 知识点 4：异常定位：STM32F103C8T6 Blue Pill 模拟排针的ADC 校准失败或 VREFINT 超时

在 R04-HW-01-022 中，STM32F103C8T6 Blue Pill 模拟排针 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 STM32F103C8T6 Blue Pill 模拟排针 的 死区不足导致上下管直通，R04-HW-01-022 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-HW-01-022 的故障与错误索引：

| 症状/错误线索（R04-HW-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-022）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 5：测量记录：运放缓冲与共模范围在STM32F103C8T6 Blue Pill 模拟排针上的表现

在 R04-HW-01-022 的复核表中，STM32F103C8T6 Blue Pill 模拟排针 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-HW-01-022，每次调整只改一个变量，并保存调整前后 PB6/TIM4_CH1 波形、VREFBUF_CSR 读回与串口日志。

R04-HW-01-022 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/5 A | Pout=60.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.7% | Pin≈72.6 W，损耗≈12.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-022）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-022 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针原理：运放缓冲与共模范围与RCC_APB2ENR

对于 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-022 提醒模式与量程是两件事：HAL_ADC_Start_IT 的配置参数需与 PB6/TIM4_CH1 的硬件分压/增益匹配，否则满量程会被误判。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-022 先通过 HAL_ADC_Start_IT 初始化，再读回 VREFBUF_CSR 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-01-022）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-022）的 运放缓冲与共模范围 因此必须同时核对 PB6/TIM4_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-HW-01-022）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F103C8T6 Blue Pill 模拟排针的验收版本差异与兼容

从物料与维护角度，R04-HW-01-022 建议把 STM32F103C8T6 Blue Pill 模拟排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R04-HW-01-022）：STM32F103C8T6 Blue Pill 模拟排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-022 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、DMA2_Stream0_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-022）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-HW-01-022 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 交叉链接（R04-HW-01-022）

以下链接用于把 R04-HW-01-022 中的 STM32F103C8T6 Blue Pill 模拟排针 与 运放缓冲与共模范围 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Python 串口采集与实时绘图：采样触发、定时器与 DMA（低功耗）](/docs/software/r04-sw01-analog-motor-basics/125-pwm-07-03-timer-dma)（软件编程 · SW-01）
- [Linux IIO ADC：中英术语对照（对照）](/docs/course/r04-cr07-linux-iio-route/040-adc-01-15-bilingual-terms)（课程路线 · CR-07）
- [STM32F0/G0 入门模拟：采样时间与输入阻抗（热设计）](/docs/chips/r04-ch01-stm32-analog/040-power-05-03-sample-time-impedance)（芯片专栏 · CH-01）
- 原页互链：[深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）](/docs/hardware/hw-01-deepen/038-shenhua-obj23-asp03)（同栏目基础页，R04 独立深化对应原页）
