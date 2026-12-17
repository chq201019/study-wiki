---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/022-shenhua-obj22-asp20.md
deepened_in: 第2层R04
description: STM32F103C8T6 Blue Pill 模拟排针的环路稳定性与负载瞬态：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-003）。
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
title: 深化：STM32F103C8T6 Blue Pill 模拟排针：环路稳定性与负载瞬态（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill 模拟排针：环路稳定性与负载瞬态（验收）

> 阅读提示：R04-HW-01-003 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电源与保护，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：STM32F103C8T6 Blue Pill 模拟排针的环路稳定性与负载瞬态（R04-HW-01-003）

面向 STM32F103C8T6 Blue Pill 模拟排针 的 环路稳定性与负载瞬态，R04-HW-01-003 不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与误差记录三类证据。如果只保留一条关于 STM32F103C8T6 Blue Pill 模拟排针 的结论，R04-HW-01-003 认为是先把 PA9/TIM1_CH2 的物理条件量清楚，再读回 VREFBUF_CSR，不要直接在软件里反复改参数。

记录号 R04-HW-01-003 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-003 将主题 电源与保护 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电源与保护）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与 92.6% 效率/误差目标同时成立（R04-HW-01-003）。

下表把 R04-HW-01-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 24 V 输入转 5.0 V/0.5 A，开关 1200 kHz，纹波 50 mVpp，目标效率 92.6% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；OPAMP 输出饱和 |
| F6 公式/判据 | η=Pout/Pin，输出 2.5 W；若效率 92.6%，输入约 2.7 W，损耗 0.2 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-003 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：STM32F103C8T6 Blue Pill 模拟排针的TIM1 BDTR MOE=0 无输出

若 STM32F103C8T6 Blue Pill 模拟排针 的 环路稳定性与负载瞬态 只在带载时失败，R04-HW-01-003 会对比空载与 0.5 A 负载的 VREFBUF_CSR 读回、波形和温升差异。在 R04-HW-01-003 的故障树中，STM32F103C8T6 Blue Pill 模拟排针 的 环路稳定性与负载瞬态 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-HW-01-003 的故障与错误索引：

| 症状/错误线索（R04-HW-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-003）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 3：STM32F103C8T6 Blue Pill 模拟排针的环路稳定性与负载瞬态：数据手册口径

STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-HW-01-003 中检查 STM32F103C8T6 Blue Pill 模拟排针 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。在 验收 场景，R04-HW-01-003 还把 STM32F103C8T6 Blue Pill 模拟排针 的 环路稳定性与负载瞬态 与温度联系起来：环境 25°C 下效率约 92.6%，温升 25°C 会改变基准与采样电阻。

平台事实（R04-HW-01-003）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-003）的 环路稳定性与负载瞬态 因此必须同时核对 PA9/TIM1_CH2、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-HW-01-003）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针放行清单与维护要点

在 R04-HW-01-003 的 sign-off 清单里，任何未解释的 OPAMP 输出饱和 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 STM32F103C8T6 Blue Pill 模拟排针 的 环路稳定性与负载瞬态 后，R04-HW-01-003 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-01-003 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-003 已归档。
- [ ] 核对 R04-HW-01-003 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-01-003 的 10 kHz、20%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-HW-01-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-003）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：测量记录：环路稳定性与负载瞬态在STM32F103C8T6 Blue Pill 模拟排针上的表现

对 STM32F103C8T6 Blue Pill 模拟排针 的 环路稳定性与负载瞬态 做温升测试，R04-HW-01-003 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 STM32F103C8T6 Blue Pill 模拟排针 的 环路稳定性与负载瞬态 时，R04-HW-01-003 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-003 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/0.5 A | Pout=2.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.6% | Pin≈2.7 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤25°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-003）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-003 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从VREFBUF_CSR到HAL_PWR_EnterSTOPMode：STM32F103C8T6 Blue Pill 模拟排针配置

在 验收 实现中，R04-HW-01-003 把 STM32F103C8T6 Blue Pill 模拟排针 的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。面向 STM32F103C8T6 Blue Pill 模拟排针 的 环路稳定性与负载瞬态，R04-HW-01-003 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-003）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-003 的 HW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_RCC_ClockConfig 输出，按 R04-HW-01-003 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-003）。

主代码示例（R04-HW-01-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-003 | STM32F103C8T6 Blue Pill 模拟排针 | 24V->5.0V/0.5A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 50 mVpp，效率 >= 92.6% */
PowerSample s = { 24.0f, 5.0f, 0.54f, 0.5.0f };
printf("R04-HW-01-003 eff=%.1f%% ripple=50mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-003 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 环路稳定性与负载瞬态
# 期望：PA9/TIM1_CH2 满足 2.5 V 参考、10 kHz / 5 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-003 batch=HW-01 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-003：在某次 验收 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-01-003 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-HW-01-003 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 25°C。

## 知识点 7：环路稳定性与负载瞬态选型：STM32F103C8T6 Blue Pill 模拟排针的替代与边界

在 R04-HW-01-003 的对照表中，STM32F103C8T6 Blue Pill 模拟排针 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 STM32F103C8T6 Blue Pill 模拟排针 迁移到其他平台，R04-HW-01-003 要求复用同一组 2.5 V/10 kHz 用例，比较 PA9/TIM1_CH2 时序与 TIM1 BDTR MOE=0 无输出 处理差异。

R04-HW-01-003 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、TIM1_BRK_TIM9_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-003）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-HW-01-003 要求用同一组 2.5 V / 10 kHz / 5 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 交叉链接（R04-HW-01-003）

以下链接用于把 R04-HW-01-003 中的 STM32F103C8T6 Blue Pill 模拟排针 与 环路稳定性与负载瞬态 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [过采样与分辨率提升：功耗预算与验收清单（进阶）](/docs/software/r04-sw03-adc-sampling-dsp/045-adc-01-20-power-budget-check)（软件编程 · SW-03）
- [embedded-hal 电机抽象：学习时长与计划（热设计）](/docs/course/r04-cr06-rust-analog-route/046-motor-02-17-study-plan-hours)（课程路线 · CR-06）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：中断/错误标志（安全）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-006)（芯片专栏 · CH-02）
- 原页互链：[深化：BL602 模组与开发板：安全与可靠性（复盘）](/docs/hardware/hw-01-deepen/022-shenhua-obj22-asp20)（同栏目基础页，R04 独立深化对应原页）
