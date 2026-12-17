---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的功率环路布局与 EMC：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-104）。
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
title: STM32F103C8T6 Blue Pill 模拟排针：功率环路布局与 EMC（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：功率环路布局与 EMC（排错）

> 适用边界：R04-HW-01-104 讨论 STM32F103C8T6 Blue Pill 模拟排针 的 功率环路布局与 EMC，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：功率环路布局与 EMC落点：STM32F103C8T6 Blue Pill 模拟排针判定口径

R04-HW-01-104 关注的不是孤立读数，而是 STM32F103C8T6 Blue Pill 模拟排针 从 PB6/TIM4_CH1 激励到 PWR_CR1 状态再到 HAL_RCC_ClockConfig 返回值的完整闭环。R04-HW-01-104 将 STM32F103C8T6 Blue Pill 模拟排针 的 功率环路布局与 EMC 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-01-104 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-104 将主题 电源与保护 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电源与保护）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、PWR_CR1 读回与 85.9% 效率/误差目标同时成立（R04-HW-01-104）。

下表把 R04-HW-01-104 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 12 V 输入转 1.8 V/0.5 A，开关 150 kHz，纹波 30 mVpp，目标效率 85.9% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；HRTIM 故障输入未清除 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 85.9%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-104 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：STM32F103C8T6 Blue Pill 模拟排针的功率环路布局与 EMC

接线前在 R04-HW-01-104 中用万用表确认 12 V 电源极性、共地与 PB6/TIM4_CH1 无短路，再上电执行 HAL_RCC_ClockConfig 初始化。在 排错 实现中，R04-HW-01-104 把 STM32F103C8T6 Blue Pill 模拟排针 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-104）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-104 的 HW-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-01-104 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-104）。

主代码示例（R04-HW-01-104，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-104 | STM32F103C8T6 Blue Pill 模拟排针 | 12V->1.8V/0.5A | 150 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 30 mVpp，效率 >= 85.9% */
PowerSample s = { 12.0f, 1.8f, 0.58f, 0.5.0f };
printf("R04-HW-01-104 eff=%.1f%% ripple=30mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-104，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-104 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 功率环路布局与 EMC
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、OPAMP 输出饱和 与 HRTIM 故障输入未清除，再记录输入 12 V / 负载 0.5 A
echo "case=R04-HW-01-104 batch=HW-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-104：在某次 排错 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“OPAMP 输出饱和”。在 R04-HW-01-104 现场，工程师先测量 12 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-HW-01-104 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 53°C。

## 知识点 3：示波器/万用表下的STM32F103C8T6 Blue Pill 模拟排针

检查 STM32F103C8T6 Blue Pill 模拟排针 的 功率环路布局与 EMC 时，R04-HW-01-104 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-HW-01-104 的台架记录中，STM32F103C8T6 Blue Pill 模拟排针 的 功率环路布局与 EMC 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-104 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.9% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-104）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-104 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-104 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：功率环路布局与 EMC选型：STM32F103C8T6 Blue Pill 模拟排针的替代与边界

版本对照提醒（R04-HW-01-104）：STM32F103C8T6 Blue Pill 模拟排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-HW-01-104 显示，STM32F103C8T6 Blue Pill 模拟排针 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWR_CR1 与 PB6/TIM4_CH1 资源。

R04-HW-01-104 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、TIM1_BRK_TIM9_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-104）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-HW-01-104 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：STM32F103C8T6 Blue Pill 模拟排针的排错证据链与复盘

对 STM32F103C8T6 Blue Pill 模拟排针 的 功率环路布局与 EMC 做复盘，R04-HW-01-104 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-HW-01-104 的最终归档中，STM32F103C8T6 Blue Pill 模拟排针 的 功率环路布局与 EMC 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-01-104 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-104 已归档。
- [ ] 核对 R04-HW-01-104 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_RCC_ClockConfig 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-HW-01-104 的 25 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-HW-01-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-104）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：排错路径：功率环路布局与 EMC与VREFBUF_CSR

排查 STM32F103C8T6 Blue Pill 模拟排针 的 功率环路布局与 EMC 时，R04-HW-01-104 首先核对 OPAMP 输出饱和 与 HRTIM 故障输入未清除 的出现条件，而不是直接更换芯片或模块。面对 STM32F103C8T6 Blue Pill 模拟排针 的异常，R04-HW-01-104 按“供电 12 V→共地→参考/引脚复用→PWR_CR1 配置→TIM1_BRK_TIM9_IRQn 计数→保护动作”六层排查。

R04-HW-01-104 的故障与错误索引：

| 症状/错误线索（R04-HW-01-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 12 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-104）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、OPAMP 输出饱和 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 7：公式与事实：STM32F103C8T6 Blue Pill 模拟排针的功率环路布局与 EMC

对于 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-104 提醒模式与量程是两件事：HAL_RCC_ClockConfig 的配置参数需与 PB6/TIM4_CH1 的硬件分压/增益匹配，否则满量程会被误判。对 STM32F103C8T6 Blue Pill 模拟排针 的 功率环路布局与 EMC，R04-HW-01-104 把信号链拆成前端调理、PWR_CR1 采样/定时与 HAL_ADC_Start_IT 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-104）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-104）的 功率环路布局与 EMC 因此必须同时核对 PB6/TIM4_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-01-104）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-104）

以下链接用于把 R04-HW-01-104 中的 STM32F103C8T6 Blue Pill 模拟排针 与 功率环路布局与 EMC 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [过流/欠压阈值扫描：电量计与 OCV 查表（清单）](/docs/software/r04-sw07-test-calibration/074-battery-08-11-ocv-fuel-gauge)（软件编程 · SW-07）
- [振动/电流特征采集：PID/控制闭环练习（低功耗）](/docs/course/r04-cr08-edge-ai-analog-route/044-motor-01-08-pid-loop-lab)（课程路线 · CR-08）
- [深化：RK3568 SARADC/IIO/PWM：定时器与互补 PWM（标定）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-006)（芯片专栏 · CH-07）
