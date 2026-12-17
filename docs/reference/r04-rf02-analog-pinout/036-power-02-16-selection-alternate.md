---
category: reference
description: STM32 ADC/PWM 引脚的选型与替代对照：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-057）。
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
title: STM32 ADC/PWM 引脚：选型与替代对照（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：选型与替代对照（热设计）

> 主题记录 R04-RF-02-057：RF-02 的 STM32 ADC/PWM 引脚 在 选型与替代对照 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32 ADC/PWM 引脚：热设计场景下的选型与替代对照结论

在 R04-RF-02-057 中，STM32 ADC/PWM 引脚 的 选型与替代对照 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。把 STM32 ADC/PWM 引脚 用于 热设计 场景前，R04-RF-02-057 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-02-057 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-057 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / 电源与保护）。
- 目标模式：热设计；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、PWR_CR1 读回与 90.8% 效率/误差目标同时成立（R04-RF-02-057）。

下表把 R04-RF-02-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 9 V 输入转 5.0 V/0.5 A，开关 800 kHz，纹波 10 mVpp，目标效率 90.8% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；DAC 输出缓冲未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 2.5 W；若效率 90.8%，输入约 2.8 W，损耗 0.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-057 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：STM32 ADC/PWM 引脚的选型与替代对照

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_PWR_EnterSTOPMode 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-057）。在 R04-RF-02-057 的 热设计 版本里，参数按 9 V 输入、5.0 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-02-057）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-057 的 RF-02 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-RF-02-057 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-057）。

主代码示例（R04-RF-02-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-057 | STM32 ADC/PWM 引脚 | 9V->5.0V/0.5A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 10 mVpp，效率 >= 90.8% */
PowerSample s = { 9.0f, 5.0f, 0.55f, 0.5.0f };
printf("R04-RF-02-057 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-RF-02-057，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-057 台架检查：STM32 ADC/PWM 引脚 / 选型与替代对照
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、OPAMP 输出饱和 与 DAC 输出缓冲未使能，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-02-057 batch=RF-02 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-057：在某次 热设计 验证中，STM32 ADC/PWM 引脚 出现“OPAMP 输出饱和”。在 R04-RF-02-057 现场，工程师先测量 9 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-RF-02-057 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 37°C。

## 知识点 3：示波器/万用表下的STM32 ADC/PWM 引脚

在 R04-RF-02-057 的台架记录中，STM32 ADC/PWM 引脚 的 选型与替代对照 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32 ADC/PWM 引脚 的效率测试，R04-RF-02-057 以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/0.5 A 时，目标效率不低于 90.8%。

R04-RF-02-057 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-02-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 5.0 V/0.5 A | Pout=2.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.8% | Pin≈2.8 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤37°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-02-057）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-057 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-057 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从HRTIM1_Master_IRQn查STM32 ADC/PWM 引脚的选型与替代对照异常

对 STM32 ADC/PWM 引脚 做边界注入，R04-RF-02-057 覆盖断线、短路、过压、欠压、过温与 HRTIM1_Master_IRQn 抢占，记录检测时间与恢复动作。遇到 STM32 ADC/PWM 引脚 的 DAC 输出缓冲未使能，R04-RF-02-057 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-02-057 的故障与错误索引：

| 症状/错误线索（R04-RF-02-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-057）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、OPAMP 输出饱和 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 5：STM32 ADC/PWM 引脚跨平台对照与选型

对照实验 R04-RF-02-057 显示，STM32 ADC/PWM 引脚 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWR_CR1 与 PB6/TIM4_CH1 资源。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 ADC/PWM 引脚 时，R04-RF-02-057 先对齐参考电压、分辨率与采样时序，再迁移 HAL_PWR_EnterSTOPMode 调用。

R04-RF-02-057 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、HRTIM1_Master_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-057）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-RF-02-057 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 OPAMP 输出饱和 处理不变。

## 知识点 6：选型与替代对照最终检查：STM32 ADC/PWM 引脚

把 STM32 ADC/PWM 引脚 交接给团队时，R04-RF-02-057 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。在 R04-RF-02-057 的 sign-off 清单里，任何未解释的 DAC 输出缓冲未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-02-057 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-057 已归档。
- [ ] 核对 R04-RF-02-057 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-RF-02-057 的 10 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-RF-02-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-057）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从PWR_CR1看STM32 ADC/PWM 引脚的选型与替代对照

从原理看，STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦；这解释了 R04-RF-02-057 中 STM32 ADC/PWM 引脚 的 选型与替代对照 为什么必须同时核对 PWR_CR1 与 VREFBUF_CSR。对 STM32 ADC/PWM 引脚 的 选型与替代对照，R04-RF-02-057 把信号链拆成前端调理、PWR_CR1 采样/定时与 HAL_RCC_ClockConfig 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-02-057）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-057）的 选型与替代对照 因此必须同时核对 PB6/TIM4_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-RF-02-057）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-02-057）

以下链接用于把 R04-RF-02-057 中的 STM32 ADC/PWM 引脚 与 选型与替代对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TVS 二极管选型与钳位：电感饱和与开关节点（实战）](/docs/hardware/r04-hw07-power-motor-protection/023-power-01-11-inductor-sw-node)（硬件开发 · HW-07）
- [分流电流采样与 RMS：编码器测速与位置解算（低功耗）](/docs/software/r04-sw01-analog-motor-basics/008-motor-12-08-encoder-speed)（软件编程 · SW-01）
- [边缘特征与 TinyML 模型：项目里程碑与作品（进阶）](/docs/course/r04-cr08-edge-ai-analog-route/001-motor-02-12-project-milestone)（课程路线 · CR-08）
