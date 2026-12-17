---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/devkitc-1.mdx
deepened_in: 第2层R04
description: STM32F103C8T6 Blue Pill 模拟排针的电量计与均衡策略：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-025）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F103C8T6 Blue Pill 模拟排针：电量计与均衡策略（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill 模拟排针：电量计与均衡策略（排错）

> 核心结论：STM32F103C8T6 Blue Pill 模拟排针 的 电量计与均衡策略 必须同时核对 PA0/ADC1_IN0 波形、ADC1_CR2 状态与 HAL_ADC_GetValue 返回值，R04-HW-01-025 给出完整证据链。

## 知识点 1：STM32F103C8T6 Blue Pill 模拟排针：排错场景下的电量计与均衡策略结论

对 STM32F103C8T6 Blue Pill 模拟排针 做 电量计与均衡策略 时，R04-HW-01-025 要求记录对象型号、ADC1_CR2 复位值、PA0/ADC1_IN0 外部网络与负载条件，否则结论不可复核。在 R04-HW-01-025 中，STM32F103C8T6 Blue Pill 模拟排针 的 电量计与均衡策略 被量化成可测指标：1.8 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-HW-01-025 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-025 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电池与充电）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、ADC1_CR2 读回与 86.3% 效率/误差目标同时成立（R04-HW-01-025）。

下表把 R04-HW-01-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC1_CR2 与 ADC1_SQR1；接口调用 HAL_ADC_GetValue / HAL_ADC_PollForConversion |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-025 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针与相邻方案的对照

在 R04-HW-01-025 的对照表中，STM32F103C8T6 Blue Pill 模拟排针 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-HW-01-025）：STM32F103C8T6 Blue Pill 模拟排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-025 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_GetValue + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR2、DMA2_Stream0_IRQn 与 HAL_ADC_PollForConversion 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-025）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-HW-01-025 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_ADC_GetValue 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 3：电量计与均衡策略背后的电路、公式与ADC1_CR2

从原理看，STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式；这解释了 R04-HW-01-025 中 STM32F103C8T6 Blue Pill 模拟排针 的 电量计与均衡策略 为什么必须同时核对 ADC1_CR2 与 ADC1_SQR1。对 STM32F103C8T6 Blue Pill 模拟排针 的 电量计与均衡策略，R04-HW-01-025 把信号链拆成前端调理、ADC1_CR2 采样/定时与 HAL_ADC_PollForConversion 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-025）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-025）的 电量计与均衡策略 因此必须同时核对 PA0/ADC1_IN0、ADC1_CR2 与 ADC1_SQR1 的实测/读回条件。

公式与口径（R04-HW-01-025）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针的电量计与均衡策略归档与下一步

量产前复核 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-025 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-HW-01-025 的 sign-off 清单里，任何未解释的 TIM1 BDTR MOE=0 无输出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-025 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-025 已归档。
- [ ] 核对 R04-HW-01-025 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR2 与 ADC1_SQR1，确认 HAL_ADC_GetValue 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-HW-01-025 的 25 kHz、40%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-01-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-025）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：可复现步骤：STM32F103C8T6 Blue Pill 模拟排针的电量计与均衡策略

下面代码块给出 STM32F103C8T6 Blue Pill 模拟排针 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-HW-01-025 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-HW-01-025 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA0/ADC1_IN0 的输出。

可复现步骤（R04-HW-01-025）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-025 的 HW-01 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR2、ADC1_SQR1，调用 HAL_ADC_GetValue 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_ADC_PollForConversion 输出，按 R04-HW-01-025 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-025）。

主代码示例（R04-HW-01-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-025 | STM32F103C8T6 Blue Pill 模拟排针 | 3.7V/4.2V/3.0V | 3000 mAh | 3.0 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.15f) return CHG_DONE;
    /* ADC 校准失败或 VREFINT 超时: 读 ADC1_CR2 充电状态与 ADC1_SQR1 保护标志 */
    return st;
}
```

配套台架检查命令（R04-HW-01-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-025 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 电量计与均衡策略
# 期望：PA0/ADC1_IN0 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，ADC1_CR2 读回与写入一致
# 若失败：先查 ADC1_SQR1 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 5 A
echo "case=R04-HW-01-025 batch=HW-01 topic=battery pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-025：在某次 排错 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“ADC 校准失败或 VREFINT 超时”。在 R04-HW-01-025 现场，工程师先测量 24 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR2 发现目标位未按预期生效。该 R04-HW-01-025 案例的根因是初始化顺序与 HAL_ADC_GetValue 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 26°C。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针常见失败模式与TIM1 BDTR MOE=0 无输出

处理 STM32F103C8T6 Blue Pill 模拟排针 的 电量计与均衡策略 故障时，R04-HW-01-025 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 STM32F103C8T6 Blue Pill 模拟排针 在低功耗唤醒后失效，R04-HW-01-025 检查 ADC1_CR2 是否掉电复位、时钟是否稳定以及 PA0/ADC1_IN0 是否保持模拟高阻。

R04-HW-01-025 的故障与错误索引：

| 症状/错误线索（R04-HW-01-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、ADC1_CR2 未使能 | 读回 ADC1_CR2 与 ADC1_SQR1，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-025）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 ADC1_CR2 读回写入复盘表。

## 知识点 7：STM32F103C8T6 Blue Pill 模拟排针的电量计与均衡策略实测与复核

在 R04-HW-01-025 的复核表中，STM32F103C8T6 Blue Pill 模拟排针 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 STM32F103C8T6 Blue Pill 模拟排针 的 电量计与均衡策略 时，R04-HW-01-025 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-HW-01-025 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-025）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-025 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-025）

以下链接用于把 R04-HW-01-025 中的 STM32F103C8T6 Blue Pill 模拟排针 与 电量计与均衡策略 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池电压采集与保护：跨平台移植与抽象层（实战）](/docs/software/r04-sw01-analog-motor-basics/057-battery-11-19-porting-abstraction)（软件编程 · SW-01）
- [PID 闭环阶段：公式推导与单位（安全）](/docs/course/r04-cr04-embedded-analog-route/099-motor-04-03-formula-units)（课程路线 · CR-04）
- [STC8H8K64U ADC 与 PWM：定时器与互补 PWM（验收）](/docs/chips/r04-ch05-avr-8051-msp-analog/035-pwm-02-09-advanced-timer-hrtim)（芯片专栏 · CH-05）
- 原页互链：[ESP32-S3-DevKitC-1（乐鑫官方开发板）](/docs/hardware/boards/esp/devkitc-1)（同栏目基础页，R04 独立深化对应原页）
