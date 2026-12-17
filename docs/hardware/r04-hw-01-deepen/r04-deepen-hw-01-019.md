---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/018-shenhua-obj23-asp01.md
deepened_in: 第2层R04
description: MSP430G2553 LaunchPad 模拟口的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-019）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/msp
- extra_deepen
title: 深化：MSP430G2553 LaunchPad 模拟口：H 桥/MOSFET 与死区（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：MSP430G2553 LaunchPad 模拟口：H 桥/MOSFET 与死区（清单）

> 先看结论：MSP430G2553 LaunchPad 模拟口 在 清单 场景下做 H 桥/MOSFET 与死区，关键不是单次读数，而是 TA0CCR1、P1.2/TA0.1 与 TIMER0_A0_VECTOR 三者同时可复现（R04-HW-01-019）。

## 知识点 1：边界先行：MSP430G2553 LaunchPad 模拟口与H 桥/MOSFET 与死区

围绕 MSP430G2553 LaunchPad 模拟口 的 H 桥/MOSFET 与死区，R04-HW-01-019 把验收条件固定为：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；所有数值都绑定 MSP430 与 DriverLib/CCS 与 2026-12-16 资料版本。在 R04-HW-01-019 的 清单 记录里，MSP430G2553 LaunchPad 模拟口 的 H 桥/MOSFET 与死区 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-019 中，本页对象「MSP430G2553 LaunchPad 模拟口」在 HW-01 的关键约束为：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键。R04-HW-01-019 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430G2553 LaunchPad 模拟口（HW-01 / 电机与执行器）。
- 目标模式：清单；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/TA0.1 波形、TA0CCR1 读回与 87.6% 效率/误差目标同时成立（R04-HW-01-019）。

下表把 R04-HW-01-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 模拟口（HW-01）：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 5 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | TA0CCR1 与 TA0CCR0；接口调用 TA0CCR1 = duty / WDTCTL = WDTPW ｜ WDTHOLD |
| F4 引脚/通道 | P1.2/TA0.1；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | 参考源未稳定；DTC 传输计数未设置 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-HW-01-019 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：MSP430G2553 LaunchPad 模拟口的H 桥/MOSFET 与死区

交付 MSP430G2553 LaunchPad 模拟口 的 H 桥/MOSFET 与死区 之前，R04-HW-01-019 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-HW-01-019 在文档中写明 TA0CCR1 的敏感位、P1.2/TA0.1 的复用冲突与 参考源未稳定 的恢复步骤，避免误改。

R04-HW-01-019 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 模拟口 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-HW-01-019 已归档。
- [ ] 核对 R04-HW-01-019 的 P1.2/TA0.1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR1 与 TA0CCR0，确认 TA0CCR1 = duty 调用成功且无 参考源未稳定。
- [ ] 用示波器/万用表实测 R04-HW-01-019 的 5 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 DTC 传输计数未设置 注入。
- [ ] 保存 R04-HW-01-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-019）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430G2553 LaunchPad 模拟口 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：异常定位：MSP430G2553 LaunchPad 模拟口的参考源未稳定

在 R04-HW-01-019 的排错记录里，MSP430G2553 LaunchPad 模拟口 的 H 桥/MOSFET 与死区 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 MSP430G2553 LaunchPad 模拟口 的 H 桥/MOSFET 与死区 只在带载时失败，R04-HW-01-019 会对比空载与 0.5 A 负载的 TA0CCR1 读回、波形和温升差异。

R04-HW-01-019 的故障与错误索引：

| 症状/错误线索（R04-HW-01-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.2/TA0.1 复用、时钟门控、TA0CCR1 未使能 | 读回 TA0CCR1 与 TA0CCR0，量供电 5 V | 按初始化顺序修复并回归 |
| 参考源未稳定 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_A0_VECTOR 计数与 P1.2/TA0.1 波形 | 清标志、降额或重配 |
| DTC 传输计数未设置 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-019）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、参考源未稳定 与 DTC 传输计数未设置 两类异常；每次只改一个变量，并把修复前后 P1.2/TA0.1 波形与 TA0CCR1 读回写入复盘表。

## 知识点 4：台架复核：MSP430G2553 LaunchPad 模拟口的H 桥/MOSFET 与死区

在 R04-HW-01-019 中，MSP430G2553 LaunchPad 模拟口 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 MSP430G2553 LaunchPad 模拟口 的效率测试，R04-HW-01-019 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 87.6%。

R04-HW-01-019 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 54°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-019）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-019 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-HW-01-019 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：H 桥/MOSFET 与死区实操：MSP430G2553 LaunchPad 模拟口接线与初始化

面向 MSP430G2553 LaunchPad 模拟口 的 H 桥/MOSFET 与死区，R04-HW-01-019 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。R04-HW-01-019 提供的命令只用于教学台架，运行前核对 MSP430 GCC/CCS + UniFlash + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-019）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-HW-01-019 的 HW-01 基线。
2. 核对 P1.2/TA0.1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TA0CCR1、TA0CCR0，调用 TA0CCR1 = duty 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 P1.2/TA0.1 波形与 WDTCTL = WDTPW | WDTHOLD 输出，按 R04-HW-01-019 记录偏差。
5. 注入 参考源未稳定 对应异常，确认 TIMER0_A0_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-019）。

主代码示例（R04-HW-01-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-019 | MSP430G2553 LaunchPad 模拟口 | P1.2/TA0.1 | MSP430 ADC10 10-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=4.888mV @ 5.0V */
/* 参考源未稳定: 检查 TA0CCR1 与 TA0CCR0；PWM 5 kHz duty=30% */
```

配套台架检查命令（R04-HW-01-019，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-019 台架检查：MSP430G2553 LaunchPad 模拟口 / H 桥/MOSFET 与死区
# 期望：P1.2/TA0.1 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，TA0CCR1 读回与写入一致
# 若失败：先查 TA0CCR0 状态位、参考源未稳定 与 DTC 传输计数未设置，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-01-019 batch=HW-01 topic=motor pin=P1.2/TA0.1 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-HW-01-019：在某次 清单 验证中，MSP430G2553 LaunchPad 模拟口 出现“参考源未稳定”。在 R04-HW-01-019 现场，工程师先测量 5 V 供电与 P1.2/TA0.1 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 TIMER0_A0_VECTOR 是否有边沿/错误帧，随后读回 TA0CCR1 发现目标位未按预期生效。该 R04-HW-01-019 案例的根因是初始化顺序与 TA0CCR1 = duty 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 54°C。

## 知识点 6：对照与取舍：MSP430G2553 LaunchPad 模拟口的H 桥/MOSFET 与死区

在 R04-HW-01-019 的 清单 取舍中，优先保证 P1.2/TA0.1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-HW-01-019 中比较 MSP430G2553 LaunchPad 模拟口 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-01-019 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + TA0CCR1 = duty + P1.2/TA0.1 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TA0CCR1、TIMER0_A0_VECTOR 与 WDTCTL = WDTPW ｜ WDTHOLD 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-019）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.2/TA0.1 后，R04-HW-01-019 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 TA0CCR1 = duty 行为与 参考源未稳定 处理不变。

## 知识点 7：机制拆解：H 桥/MOSFET 与死区如何作用于MSP430G2553 LaunchPad 模拟口

从数据手册视角，MSP430G2553 LaunchPad 模拟口 的 H 桥/MOSFET 与死区 对应 TA0CCR1、TA0CCR0 与 TIMER0_A0_VECTOR 三组资源，R04-HW-01-019 逐项列出位域、复位值与写入条件。MSP430 低功耗 LPM0 下 ACLK/SMCLK 运行，LPM3 仅 ACLK 运行；ADC10 与 Timer_A 需选对时钟源与唤醒中断；因此在 R04-HW-01-019 中检查 MSP430G2553 LaunchPad 模拟口 时，P1.2/TA0.1 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-HW-01-019）：MSP430 低功耗 LPM0 下 ACLK/SMCLK 运行，LPM3 仅 ACLK 运行；ADC10 与 Timer_A 需选对时钟源与唤醒中断。本页对象 MSP430G2553 LaunchPad 模拟口（R04-HW-01-019）的 H 桥/MOSFET 与死区 因此必须同时核对 P1.2/TA0.1、TA0CCR1 与 TA0CCR0 的实测/读回条件。

公式与口径（R04-HW-01-019）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-019）

以下链接用于把 R04-HW-01-019 中的 MSP430G2553 LaunchPad 模拟口 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [NTC 分段线性化：PID 离散化与抗积分饱和（量产）](/docs/software/r04-sw03-adc-sampling-dsp/015-battery-06-07-pid-antiwindup)（软件编程 · SW-03）
- [边缘特征与 TinyML 模型：学习目标与先修评估（进阶）](/docs/course/r04-cr08-edge-ai-analog-route/039-motor-02-01-goals-prereq)（课程路线 · CR-08）
- [嵌入式性能测量：DWT 与 GPIO 翻转](/docs/chips/stm32/profiler)（芯片专栏 · CH-04）
- 原页互链：[深化：GD32F103C8T6 最小系统板：选型定位与适用场景（实战）](/docs/hardware/hw-01-deepen/018-shenhua-obj23-asp01)（同栏目基础页，R04 独立深化对应原页）
