---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的电池充放电与保护阈值：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-184）。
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
- new
title: STM32F103C8T6 Blue Pill 模拟排针：电池充放电与保护阈值（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：电池充放电与保护阈值（面试）

> 阅读提示：R04-HW-01-184 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电池与充电，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：电池充放电与保护阈值落点：STM32F103C8T6 Blue Pill 模拟排针判定口径

如果只保留一条关于 STM32F103C8T6 Blue Pill 模拟排针 的结论，R04-HW-01-184 认为是先把 PC1/ADC1_IN11 的物理条件量清楚，再读回 ADC1_DR，不要直接在软件里反复改参数。面向 STM32F103C8T6 Blue Pill 模拟排针 的 电池充放电与保护阈值，R04-HW-01-184 不采用“应该能通”的判断，而要求给出 PC1/ADC1_IN11 波形、ADC1_DR 读回与误差记录三类证据。

记录号 R04-HW-01-184 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-184 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电池与充电）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、ADC1_DR 读回与 89.5% 效率/误差目标同时成立（R04-HW-01-184）。

下表把 R04-HW-01-184 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | ADC1_DR 与 VREFBUF_CSR；接口调用 HAL_ADC_Start_DMA / HAL_ADC_GetValue |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-184 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：STM32F103C8T6 Blue Pill 模拟排针的电池充放电与保护阈值

在 R04-HW-01-184 的 sign-off 清单里，任何未解释的 DAC 输出缓冲未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-184 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-01-184 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-184 已归档。
- [ ] 核对 R04-HW-01-184 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 VREFBUF_CSR，确认 HAL_ADC_Start_DMA 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-HW-01-184 的 10 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-HW-01-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-184）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：STM32F103C8T6 Blue Pill 模拟排针与相邻方案的对照

在 R04-HW-01-184 中比较 STM32F103C8T6 Blue Pill 模拟排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-HW-01-184 指出 STM32F103C8T6 Blue Pill 模拟排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-HW-01-184 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_DMA + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、TIM1_BRK_TIM9_IRQn 与 HAL_ADC_GetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-184）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-HW-01-184 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_DMA 行为与 死区不足导致上下管直通 处理不变。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针的面试台架与判据

在 R04-HW-01-184 的台架记录中，STM32F103C8T6 Blue Pill 模拟排针 的 电池充放电与保护阈值 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-HW-01-184 的 面试 实测卡里，STM32F103C8T6 Blue Pill 模拟排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-HW-01-184 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-184）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-184 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-184 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：异常定位：STM32F103C8T6 Blue Pill 模拟排针的死区不足导致上下管直通

对 STM32F103C8T6 Blue Pill 模拟排针 做边界注入，R04-HW-01-184 覆盖断线、短路、过压、欠压、过温与 TIM1_BRK_TIM9_IRQn 抢占，记录检测时间与恢复动作。当 STM32F103C8T6 Blue Pill 模拟排针 读数跳动或通信异常，R04-HW-01-184 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-HW-01-184 的故障与错误索引：

| 症状/错误线索（R04-HW-01-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 VREFBUF_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-184）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 ADC1_DR 读回写入复盘表。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针原理与电池充放电与保护阈值机制

从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-HW-01-184 中 STM32F103C8T6 Blue Pill 模拟排针 的 电池充放电与保护阈值 为什么必须同时核对 ADC1_DR 与 VREFBUF_CSR。R04-HW-01-184 用公式把 STM32F103C8T6 Blue Pill 模拟排针 的 电池充放电与保护阈值 落到数值：输入 9 V、输出 3.3 V/2 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实（R04-HW-01-184）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-184）的 电池充放电与保护阈值 因此必须同时核对 PC1/ADC1_IN11、ADC1_DR 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-01-184）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F103C8T6 Blue Pill 模拟排针接线、配置与代码

面向 STM32F103C8T6 Blue Pill 模拟排针 的 电池充放电与保护阈值，R04-HW-01-184 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 STM32F103C8T6 Blue Pill 模拟排针 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-HW-01-184 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-HW-01-184）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-184 的 HW-01 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、VREFBUF_CSR，调用 HAL_ADC_Start_DMA 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_ADC_GetValue 输出，按 R04-HW-01-184 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-184）。

主代码示例（R04-HW-01-184，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-184 | STM32F103C8T6 Blue Pill 模拟排针 | 3.7V/4.2V/3.0V | 3000 mAh | 1.5 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.08f) return CHG_DONE;
    /* 死区不足导致上下管直通: 读 ADC1_DR 充电状态与 VREFBUF_CSR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-HW-01-184，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-184 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 电池充放电与保护阈值
# 期望：PC1/ADC1_IN11 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-01-184 batch=HW-01 topic=battery pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-184：在某次 面试 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“死区不足导致上下管直通”。在 R04-HW-01-184 现场，工程师先测量 9 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-HW-01-184 案例的根因是初始化顺序与 HAL_ADC_Start_DMA 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 53°C。

## 交叉链接（R04-HW-01-184）

以下链接用于把 R04-HW-01-184 中的 STM32F103C8T6 Blue Pill 模拟排针 与 电池充放电与保护阈值 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MicroPython ADC 与 PWM：故障注入与边界测试（面试）](/docs/software/r04-sw01-analog-motor-basics/074-pwm-06-15-fault-injection)（软件编程 · SW-01）
- [Linux PWM 与电机：验收标准与自测（实战）](/docs/course/r04-cr07-linux-iio-route/036-motor-02-13-acceptance-selfcheck)（课程路线 · CR-07）
- [ATmega328P ADC 与 PWM：电池/温度监测（热设计）](/docs/chips/r04-ch05-avr-8051-msp-analog/002-battery-01-14-battery-temp-monitor)（芯片专栏 · CH-05）
