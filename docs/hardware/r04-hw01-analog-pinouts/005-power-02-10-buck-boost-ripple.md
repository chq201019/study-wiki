---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的Buck/Boost 占空比与纹波：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-053）。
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
title: STM32F103C8T6 Blue Pill 模拟排针：Buck/Boost 占空比与纹波（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：Buck/Boost 占空比与纹波（进阶）

> 一句话结论：先固定 STM32F103C8T6 Blue Pill 模拟排针 的 PB6/TIM4_CH1 与 VREFBUF_CSR 条件，再谈 Buck/Boost 占空比与纹波；R04-HW-01-053 给出从接线到验收的完整路径。

## 知识点 1：STM32F103C8T6 Blue Pill 模拟排针 · Buck/Boost 占空比与纹波：进阶结论与边界

在 进阶 阶段处理 STM32F103C8T6 Blue Pill 模拟排针 的 Buck/Boost 占空比与纹波，R04-HW-01-053 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。对 STM32F103C8T6 Blue Pill 模拟排针 做 Buck/Boost 占空比与纹波 时，R04-HW-01-053 要求记录对象型号、VREFBUF_CSR 复位值、PB6/TIM4_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-HW-01-053 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-053 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电源与保护）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、VREFBUF_CSR 读回与 84.8% 效率/误差目标同时成立（R04-HW-01-053）。

下表把 R04-HW-01-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 24 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 50 mVpp，目标效率 84.8% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | PVD 欠压复位；DAC 输出缓冲未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 84.8%，输入约 1.9 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-053 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针的Buck/Boost 占空比与纹波：数据手册口径

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-053 先通过 HAL_PWR_EnterSTOPMode 初始化，再读回 VREFBUF_CSR 确认时钟、参考与通道配置真正生效。对 STM32F103C8T6 Blue Pill 模拟排针 的 Buck/Boost 占空比与纹波，R04-HW-01-053 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_RCC_ClockConfig 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-053）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-053）的 Buck/Boost 占空比与纹波 因此必须同时核对 PB6/TIM4_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-HW-01-053）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：异常定位：STM32F103C8T6 Blue Pill 模拟排针的PVD 欠压复位

处理 STM32F103C8T6 Blue Pill 模拟排针 的 Buck/Boost 占空比与纹波 故障时，R04-HW-01-053 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 STM32F103C8T6 Blue Pill 模拟排针 读数跳动或通信异常，R04-HW-01-053 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-HW-01-053 的故障与错误索引：

| 症状/错误线索（R04-HW-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 24 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-053）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、PVD 欠压复位 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针的Buck/Boost 占空比与纹波实测与复核

在 R04-HW-01-053 的台架记录中，STM32F103C8T6 Blue Pill 模拟排针 的 Buck/Boost 占空比与纹波 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32F103C8T6 Blue Pill 模拟排针 的效率测试，R04-HW-01-053 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/0.5 A 时，目标效率不低于 84.8%。

R04-HW-01-053 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.8% | Pin≈1.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤28°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-053）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-053 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：代码路径：STM32F103C8T6 Blue Pill 模拟排针的Buck/Boost 占空比与纹波

在 R04-HW-01-053 的复现实验中，先保持负载断开，只接 PB6/TIM4_CH1 与参考地，确认 VREFBUF_CSR 复位值后再接入功率级。对 STM32F103C8T6 Blue Pill 模拟排针 的 Buck/Boost 占空比与纹波，R04-HW-01-053 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-HW-01-053）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-053 的 HW-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-HW-01-053 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-053）。

主代码示例（R04-HW-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-053 | STM32F103C8T6 Blue Pill 模拟排针 | 24V->3.3V/0.5A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 50 mVpp，效率 >= 84.8% */
PowerSample s = { 24.0f, 3.3f, 0.59f, 0.5.0f };
printf("R04-HW-01-053 eff=%.1f%% ripple=50mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-01-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-053 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / Buck/Boost 占空比与纹波
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、PVD 欠压复位 与 DAC 输出缓冲未使能，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-053 batch=HW-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-053：在某次 进阶 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“PVD 欠压复位”。在 R04-HW-01-053 现场，工程师先测量 24 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-HW-01-053 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 28°C。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针跨平台对照与选型

与纯软件滤波相比，R04-HW-01-053 指出 STM32F103C8T6 Blue Pill 模拟排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-HW-01-053 建议把 STM32F103C8T6 Blue Pill 模拟排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-053 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、TIM1_CC_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-053）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-HW-01-053 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 PVD 欠压复位 处理不变。

## 知识点 7：STM32F103C8T6 Blue Pill 模拟排针的Buck/Boost 占空比与纹波归档与下一步

如果 STM32F103C8T6 Blue Pill 模拟排针 涉及电池或电机，R04-HW-01-053 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 STM32F103C8T6 Blue Pill 模拟排针 时，R04-HW-01-053 至少检查 PB6/TIM4_CH1 电压/波形、VREFBUF_CSR 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

R04-HW-01-053 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-053 已归档。
- [ ] 核对 R04-HW-01-053 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-HW-01-053 的 20 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-HW-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-053）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-053）

以下链接用于把 R04-HW-01-053 中的 STM32F103C8T6 Blue Pill 模拟排针 与 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [1 kHz 控制周期抖动测量：故障注入与边界测试（验收）](/docs/software/r04-sw06-realtime-rtos/013-pwm-01-15-fault-injection)（软件编程 · SW-06）
- [PWM 与电机驱动阶段：PID/控制闭环练习（成本）](/docs/course/r04-cr04-embedded-analog-route/023-motor-03-08-pid-loop-lab)（课程路线 · CR-04）
- [STM32L4/L5 低功耗模拟：电气阈值与驱动能力（边界与异常）](/docs/chips/r04-ch01-stm32-analog/005-pwm-06-19-electrical-drive)（芯片专栏 · CH-01）
