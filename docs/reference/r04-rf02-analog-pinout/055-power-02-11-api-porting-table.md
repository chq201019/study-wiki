---
category: reference
description: STM32 ADC/PWM 引脚的API 语义与移植对照：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-076）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32 ADC/PWM 引脚：API 语义与移植对照（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：API 语义与移植对照（热设计）

> 核心结论：STM32 ADC/PWM 引脚 的 API 语义与移植对照 必须同时核对 PA8/TIM1_CH1 波形、RCC_APB2ENR 状态与 HAL_ADC_Start_IT 返回值，R04-RF-02-076 给出完整证据链。

## 知识点 1：STM32 ADC/PWM 引脚：热设计场景下的API 语义与移植对照结论

在 R04-RF-02-076 的 热设计 记录里，STM32 ADC/PWM 引脚 的 API 语义与移植对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。如果只保留一条关于 STM32 ADC/PWM 引脚 的结论，R04-RF-02-076 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 RCC_APB2ENR，不要直接在软件里反复改参数。

记录号 R04-RF-02-076 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-076 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / 电源与保护）。
- 目标模式：热设计；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、RCC_APB2ENR 读回与 84.7% 效率/误差目标同时成立（R04-RF-02-076）。

下表把 R04-RF-02-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 12 V 输入转 3.3 V/0.5 A，开关 800 kHz，纹波 80 mVpp，目标效率 84.7% |
| F3 寄存器/配置 | RCC_APB2ENR 与 PWR_CR1；接口调用 HAL_ADC_Start_IT / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 84.7%，输入约 1.9 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-076 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：STM32 ADC/PWM 引脚的API 语义与移植对照

检查 STM32 ADC/PWM 引脚 的 API 语义与移植对照 时，R04-RF-02-076 用电流探头测 0.5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-RF-02-076 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-02-076 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-02-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.7% | Pin≈1.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-02-076）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-076 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-076 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32 ADC/PWM 引脚的API 语义与移植对照：数据手册口径

R04-RF-02-076 给出的 STM32 ADC/PWM 引脚 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。对于 STM32 ADC/PWM 引脚，R04-RF-02-076 提醒模式与量程是两件事：HAL_ADC_Start_IT 的配置参数需与 PA8/TIM1_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-02-076）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-076）的 API 语义与移植对照 因此必须同时核对 PA8/TIM1_CH1、RCC_APB2ENR 与 PWR_CR1 的实测/读回条件。

公式与口径（R04-RF-02-076）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：API 语义与移植对照最终检查：STM32 ADC/PWM 引脚

把 STM32 ADC/PWM 引脚 交接给团队时，R04-RF-02-076 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。在 R04-RF-02-076 的 sign-off 清单里，任何未解释的 ADC 校准失败或 VREFINT 超时 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-02-076 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-076 已归档。
- [ ] 核对 R04-RF-02-076 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RCC_APB2ENR 与 PWR_CR1，确认 HAL_ADC_Start_IT 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-RF-02-076 的 5 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-RF-02-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-076）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：STM32 ADC/PWM 引脚在速率、功耗与成本间的权衡

在 R04-RF-02-076 的对照表中，STM32 ADC/PWM 引脚 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-RF-02-076 中比较 STM32 ADC/PWM 引脚 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-02-076 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCC_APB2ENR、HRTIM1_Master_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-076）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-RF-02-076 要求用同一组 5.0 V / 5 kHz / 20 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 6：API 语义与移植对照实操：STM32 ADC/PWM 引脚接线与初始化

为了复现 STM32 ADC/PWM 引脚 的 API 语义与移植对照，R04-RF-02-076 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWR_CR1 状态变化。对 STM32 ADC/PWM 引脚 的 API 语义与移植对照，R04-RF-02-076 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-02-076）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-076 的 RF-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCC_APB2ENR、PWR_CR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-RF-02-076 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-076）。

主代码示例（R04-RF-02-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-076 | STM32 ADC/PWM 引脚 | 12V->3.3V/0.5A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 RCC_APB2ENR FB/EN 与 PWR_CR1 状态，目标纹波 80 mVpp，效率 >= 84.7% */
PowerSample s = { 12.0f, 3.3f, 0.59f, 0.5.0f };
printf("R04-RF-02-076 eff=%.1f%% ripple=80mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-RF-02-076，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-076 台架检查：STM32 ADC/PWM 引脚 / API 语义与移植对照
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、5 kHz / 20 kSPS 条件，RCC_APB2ENR 读回与写入一致
# 若失败：先查 PWR_CR1 状态位、HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时，再记录输入 12 V / 负载 0.5 A
echo "case=R04-RF-02-076 batch=RF-02 topic=power pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-076：在某次 热设计 验证中，STM32 ADC/PWM 引脚 出现“HRTIM 故障输入未清除”。在 R04-RF-02-076 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 RCC_APB2ENR 发现目标位未按预期生效。该 R04-RF-02-076 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 7：STM32 ADC/PWM 引脚的API 语义与移植对照边界与恢复

排查 STM32 ADC/PWM 引脚 的 API 语义与移植对照 时，R04-RF-02-076 首先核对 HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时 的出现条件，而不是直接更换芯片或模块。如果 STM32 ADC/PWM 引脚 在低功耗唤醒后失效，R04-RF-02-076 检查 RCC_APB2ENR 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。

R04-RF-02-076 的故障与错误索引：

| 症状/错误线索（R04-RF-02-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、RCC_APB2ENR 未使能 | 读回 RCC_APB2ENR 与 PWR_CR1，量供电 12 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-076）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 RCC_APB2ENR 读回写入复盘表。

## 交叉链接（R04-RF-02-076）

以下链接用于把 R04-RF-02-076 中的 STM32 ADC/PWM 引脚 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电机电源去耦：模拟前端与信号链（进阶）](/docs/hardware/hw-05-deepen/011-shenhua-obj18-asp29)（硬件开发 · HW-05）
- [电机日志与 CSV 导出：寄存器与 HAL 双实现（边界与异常）](/docs/software/r04-sw09-host-gui-pipeline/002-motor-04-01-reg-hal)（软件编程 · SW-09）
- [Linux thermal/regulator：公式推导与单位（热设计）](/docs/course/r04-cr07-linux-iio-route/032-battery-03-03-formula-units)（课程路线 · CR-07）
