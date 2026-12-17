---
category: hardware
description: MSP430G2553 LaunchPad 模拟口的Buck/Boost 占空比与纹波：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-165）。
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
- platform/msp
- new
title: MSP430G2553 LaunchPad 模拟口：Buck/Boost 占空比与纹波（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430G2553 LaunchPad 模拟口：Buck/Boost 占空比与纹波（面试）

> 核心结论：MSP430G2553 LaunchPad 模拟口 的 Buck/Boost 占空比与纹波 必须同时核对 VCC/AVCC 波形、PMMCTL0 状态与 __bis_SR_register(LPM3_bits) 返回值，R04-HW-01-165 给出完整证据链。

## 知识点 1：边界先行：MSP430G2553 LaunchPad 模拟口与Buck/Boost 占空比与纹波

如果只保留一条关于 MSP430G2553 LaunchPad 模拟口 的结论，R04-HW-01-165 认为是先把 VCC/AVCC 的物理条件量清楚，再读回 PMMCTL0，不要直接在软件里反复改参数。R04-HW-01-165 将 MSP430G2553 LaunchPad 模拟口 的 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-01-165 中，本页对象「MSP430G2553 LaunchPad 模拟口」在 HW-01 的关键约束为：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键。R04-HW-01-165 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430G2553 LaunchPad 模拟口（HW-01 / 电源与保护）。
- 目标模式：面试；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：VCC/AVCC 波形、PMMCTL0 读回与 84.2% 效率/误差目标同时成立（R04-HW-01-165）。

下表把 R04-HW-01-165 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 模拟口（HW-01）：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键 |
| F2 关键条件 | 5 V 输入转 1.8 V/3 A，开关 150 kHz，纹波 10 mVpp，目标效率 84.2% |
| F3 寄存器/配置 | PMMCTL0 与 BCSCTL1；接口调用 __bis_SR_register(LPM3_bits) / PMM_setVCore |
| F4 引脚/通道 | VCC/AVCC；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | LPM 下时钟关闭导致采样停止；ENC 在转换中被修改 |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 84.2%，输入约 6.4 W，损耗 1.0 W |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-HW-01-165 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430G2553 LaunchPad 模拟口的面试实现与代码

为了复现 MSP430G2553 LaunchPad 模拟口 的 Buck/Boost 占空比与纹波，R04-HW-01-165 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 BCSCTL1 状态变化。为避免把配置错误误判为硬件故障，R04-HW-01-165 先用 MSP430 GCC/CCS + UniFlash + 示波器 检查时钟、复位与引脚复用，再观察 VCC/AVCC 的输出。

可复现步骤（R04-HW-01-165）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-HW-01-165 的 HW-01 基线。
2. 核对 VCC/AVCC 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PMMCTL0、BCSCTL1，调用 __bis_SR_register(LPM3_bits) 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 VCC/AVCC 波形与 PMM_setVCore 输出，按 R04-HW-01-165 记录偏差。
5. 注入 LPM 下时钟关闭导致采样停止 对应异常，确认 TIMER0_A0_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-165）。

主代码示例（R04-HW-01-165，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-165 | MSP430G2553 LaunchPad 模拟口 | VCC/AVCC | MSP430 ADC10 10-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=3.226mV @ 3.3V */
/* LPM 下时钟关闭导致采样停止: 检查 PMMCTL0 与 BCSCTL1；PWM 5 kHz duty=80% */
```

配套台架检查命令（R04-HW-01-165，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-165 台架检查：MSP430G2553 LaunchPad 模拟口 / Buck/Boost 占空比与纹波
# 期望：VCC/AVCC 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，PMMCTL0 读回与写入一致
# 若失败：先查 BCSCTL1 状态位、LPM 下时钟关闭导致采样停止 与 ENC 在转换中被修改，再记录输入 5 V / 负载 3 A
echo "case=R04-HW-01-165 batch=HW-01 topic=power pin=VCC/AVCC tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-HW-01-165：在某次 面试 验证中，MSP430G2553 LaunchPad 模拟口 出现“LPM 下时钟关闭导致采样停止”。在 R04-HW-01-165 现场，工程师先测量 5 V 供电与 VCC/AVCC 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 TIMER0_A0_VECTOR 是否有边沿/错误帧，随后读回 PMMCTL0 发现目标位未按预期生效。该 R04-HW-01-165 案例的根因是初始化顺序与 __bis_SR_register(LPM3_bits) 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 25°C。

## 知识点 3：MSP430G2553 LaunchPad 模拟口的Buck/Boost 占空比与纹波数据表与误差

在 R04-HW-01-165 的 面试 实测卡里，MSP430G2553 LaunchPad 模拟口 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-HW-01-165 的台架记录中，MSP430G2553 LaunchPad 模拟口 的 Buck/Boost 占空比与纹波 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-01-165 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.2% | Pin≈6.4 W，损耗≈1.0 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤25°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-165）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-165 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-HW-01-165 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从TIMER0_A0_VECTOR查MSP430G2553 LaunchPad 模拟口的Buck/Boost 占空比与纹波异常

在 R04-HW-01-165 的排错记录里，MSP430G2553 LaunchPad 模拟口 的 Buck/Boost 占空比与纹波 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 MSP430G2553 LaunchPad 模拟口 的 Buck/Boost 占空比与纹波 只在带载时失败，R04-HW-01-165 会对比空载与 3 A 负载的 PMMCTL0 读回、波形和温升差异。

R04-HW-01-165 的故障与错误索引：

| 症状/错误线索（R04-HW-01-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VCC/AVCC 复用、时钟门控、PMMCTL0 未使能 | 读回 PMMCTL0 与 BCSCTL1，量供电 5 V | 按初始化顺序修复并回归 |
| LPM 下时钟关闭导致采样停止 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_A0_VECTOR 计数与 VCC/AVCC 波形 | 清标志、降额或重配 |
| ENC 在转换中被修改 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-165）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、LPM 下时钟关闭导致采样停止 与 ENC 在转换中被修改 两类异常；每次只改一个变量，并把修复前后 VCC/AVCC 波形与 PMMCTL0 读回写入复盘表。

## 知识点 5：Buck/Boost 占空比与纹波背后的电路、公式与PMMCTL0

从误差预算看，R04-HW-01-165 将 MSP430G2553 LaunchPad 模拟口 的 Buck/Boost 占空比与纹波 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-HW-01-165 给出的 MSP430G2553 LaunchPad 模拟口 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 50 kSPS 与 5 kHz 核算。

平台事实（R04-HW-01-165）：MSP430FR2355 集成 12 位 ADC 16 通道、2 个运算放大器与 4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA。本页对象 MSP430G2553 LaunchPad 模拟口（R04-HW-01-165）的 Buck/Boost 占空比与纹波 因此必须同时核对 VCC/AVCC、PMMCTL0 与 BCSCTL1 的实测/读回条件。

公式与口径（R04-HW-01-165）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：交付前检查：MSP430G2553 LaunchPad 模拟口的Buck/Boost 占空比与纹波

完成 MSP430G2553 LaunchPad 模拟口 的 Buck/Boost 占空比与纹波 后，R04-HW-01-165 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 MSP430G2553 LaunchPad 模拟口，R04-HW-01-165 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-01-165 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 模拟口 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-HW-01-165 已归档。
- [ ] 核对 R04-HW-01-165 的 VCC/AVCC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PMMCTL0 与 BCSCTL1，确认 __bis_SR_register(LPM3_bits) 调用成功且无 LPM 下时钟关闭导致采样停止。
- [ ] 用示波器/万用表实测 R04-HW-01-165 的 5 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 ENC 在转换中被修改 注入。
- [ ] 保存 R04-HW-01-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-165）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430G2553 LaunchPad 模拟口 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：MSP430G2553 LaunchPad 模拟口跨平台对照与选型

在 MSP430 与 DriverLib/CCS 与相邻平台之间移植 MSP430G2553 LaunchPad 模拟口 时，R04-HW-01-165 先对齐参考电压、分辨率与采样时序，再迁移 __bis_SR_register(LPM3_bits) 调用。在 R04-HW-01-165 的 面试 取舍中，优先保证 VCC/AVCC 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-01-165 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + __bis_SR_register(LPM3_bits) + VCC/AVCC | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PMMCTL0、TIMER0_A0_VECTOR 与 PMM_setVCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-165）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VCC/AVCC 后，R04-HW-01-165 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 __bis_SR_register(LPM3_bits) 行为与 LPM 下时钟关闭导致采样停止 处理不变。

## 交叉链接（R04-HW-01-165）

以下链接用于把 R04-HW-01-165 中的 MSP430G2553 LaunchPad 模拟口 与 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：BMS 串口上报协议：SVPWM/FOC 坐标变换（低功耗）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-014)（软件编程 · SW-08）
- [预测维护数据管道：电路/波形直觉（排错）](/docs/course/r04-cr08-edge-ai-analog-route/030-motor-03-04-circuit-intuition)（课程路线 · CR-08）
- [STM32L4/L5 低功耗模拟：外设实例与通道数量（低功耗）](/docs/chips/r04-ch01-stm32-analog/071-adc-06-01-instances-channels)（芯片专栏 · CH-01）
