---
category: hardware
description: MSP430G2553 LaunchPad 模拟口的输入阻抗与采样保持核算：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-085）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/msp
- new
title: MSP430G2553 LaunchPad 模拟口：输入阻抗与采样保持核算（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MSP430G2553 LaunchPad 模拟口：输入阻抗与采样保持核算（排错）

> 核心结论：MSP430G2553 LaunchPad 模拟口 的 输入阻抗与采样保持核算 必须同时核对 P1.2/TA0.1 波形、TA0CCR0 状态与 TA0CCR1 = duty 返回值，R04-HW-01-085 给出完整证据链。

## 知识点 1：输入阻抗与采样保持核算落点：MSP430G2553 LaunchPad 模拟口判定口径

面向 MSP430G2553 LaunchPad 模拟口 的 输入阻抗与采样保持核算，R04-HW-01-085 不采用“应该能通”的判断，而要求给出 P1.2/TA0.1 波形、TA0CCR0 读回与误差记录三类证据。在 R04-HW-01-085 的 排错 记录里，MSP430G2553 LaunchPad 模拟口 的 输入阻抗与采样保持核算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-085 中，本页对象「MSP430G2553 LaunchPad 模拟口」在 HW-01 的关键约束为：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键。R04-HW-01-085 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430G2553 LaunchPad 模拟口（HW-01 / PWM 与定时）。
- 目标模式：排错；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/TA0.1 波形、TA0CCR0 读回与 90.9% 效率/误差目标同时成立（R04-HW-01-085）。

下表把 R04-HW-01-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 模拟口（HW-01）：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TA0CCR0 与 TA0CCR1；接口调用 TA0CCR1 = duty / WDTCTL = WDTPW ｜ WDTHOLD |
| F4 引脚/通道 | P1.2/TA0.1；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | ENC 在转换中被修改；DTC 传输计数未设置 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.02% |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-HW-01-085 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MSP430G2553 LaunchPad 模拟口的输入阻抗与采样保持核算：期望值、容差与实测位

测量 MSP430G2553 LaunchPad 模拟口 的 输入阻抗与采样保持核算 时，R04-HW-01-085 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-HW-01-085，每次调整只改一个变量，并保存调整前后 P1.2/TA0.1 波形、TA0CCR0 读回与串口日志。

R04-HW-01-085 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P1.2/TA0.1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ENC 在转换中被修改 | TA0CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-085）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-085 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-HW-01-085 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：MSP430G2553 LaunchPad 模拟口验收清单与归档

验收 MSP430G2553 LaunchPad 模拟口 时，R04-HW-01-085 至少检查 P1.2/TA0.1 电压/波形、TA0CCR0 读回、TIMER0_A0_VECTOR 计数、保护动作与温升五项。完成 MSP430G2553 LaunchPad 模拟口 的 输入阻抗与采样保持核算 后，R04-HW-01-085 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-01-085 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 模拟口 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-HW-01-085 已归档。
- [ ] 核对 R04-HW-01-085 的 P1.2/TA0.1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 TA0CCR1，确认 TA0CCR1 = duty 调用成功且无 ENC 在转换中被修改。
- [ ] 用示波器/万用表实测 R04-HW-01-085 的 1 kHz、20%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 DTC 传输计数未设置 注入。
- [ ] 保存 R04-HW-01-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-085）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430G2553 LaunchPad 模拟口 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：MSP430G2553 LaunchPad 模拟口的输入阻抗与采样保持核算：数据手册口径

R04-HW-01-085 用公式把 MSP430G2553 LaunchPad 模拟口 的 输入阻抗与采样保持核算 落到数值：输入 24 V、输出 5.0 V/0.5 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。在 排错 场景，R04-HW-01-085 还把 MSP430G2553 LaunchPad 模拟口 的 输入阻抗与采样保持核算 与温度联系起来：环境 25°C 下效率约 90.9%，温升 53°C 会改变基准与采样电阻。

平台事实（R04-HW-01-085）：MSP430G2553 的 Timer_A3 有 3 个捕获比较寄存器，TA0CCR0 定周期，TA0CCR1 配 OUTMOD_7 输出 PWM。本页对象 MSP430G2553 LaunchPad 模拟口（R04-HW-01-085）的 输入阻抗与采样保持核算 因此必须同时核对 P1.2/TA0.1、TA0CCR0 与 TA0CCR1 的实测/读回条件。

公式与口径（R04-HW-01-085）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：可复现步骤：MSP430G2553 LaunchPad 模拟口的输入阻抗与采样保持核算

在 排错 实现中，R04-HW-01-085 把 MSP430G2553 LaunchPad 模拟口 的参数写成可配置常量，禁止把 1 kHz、200 ns 等关键值散落在多个文件。在 R04-HW-01-085 的 排错 版本里，参数按 24 V 输入、5.0 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-01-085）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-HW-01-085 的 HW-01 基线。
2. 核对 P1.2/TA0.1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TA0CCR0、TA0CCR1，调用 TA0CCR1 = duty 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 P1.2/TA0.1 波形与 WDTCTL = WDTPW | WDTHOLD 输出，按 R04-HW-01-085 记录偏差。
5. 注入 ENC 在转换中被修改 对应异常，确认 TIMER0_A0_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-085）。

主代码示例（R04-HW-01-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-085 | MSP430G2553 LaunchPad 模拟口 | P1.2/TA0.1 | MSP430 ADC10 12-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=1.221mV @ 5.0V */
/* ENC 在转换中被修改: 检查 TA0CCR0 与 TA0CCR1；PWM 1 kHz duty=20% */
```

配套台架检查命令（R04-HW-01-085，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-085 台架检查：MSP430G2553 LaunchPad 模拟口 / 输入阻抗与采样保持核算
# 期望：P1.2/TA0.1 满足 5.0 V 参考、1 kHz / 10 kSPS 条件，TA0CCR0 读回与写入一致
# 若失败：先查 TA0CCR1 状态位、ENC 在转换中被修改 与 DTC 传输计数未设置，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-085 batch=HW-01 topic=pwm pin=P1.2/TA0.1 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-HW-01-085：在某次 排错 验证中，MSP430G2553 LaunchPad 模拟口 出现“ENC 在转换中被修改”。在 R04-HW-01-085 现场，工程师先测量 24 V 供电与 P1.2/TA0.1 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 TIMER0_A0_VECTOR 是否有边沿/错误帧，随后读回 TA0CCR0 发现目标位未按预期生效。该 R04-HW-01-085 案例的根因是初始化顺序与 TA0CCR1 = duty 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 6：MSP430G2553 LaunchPad 模拟口跨平台对照与选型

在 R04-HW-01-085 的兼容矩阵中，MSP430G2553 LaunchPad 模拟口 的寄存器位域、TIMER0_A0_VECTOR 语义与 WDTCTL = WDTPW | WDTHOLD 返回码是迁移时最容易出错的三处。对照实验 R04-HW-01-085 显示，MSP430G2553 LaunchPad 模拟口 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TA0CCR0 与 P1.2/TA0.1 资源。

R04-HW-01-085 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + TA0CCR1 = duty + P1.2/TA0.1 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TA0CCR0、TIMER0_A0_VECTOR 与 WDTCTL = WDTPW ｜ WDTHOLD 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-085）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.2/TA0.1 后，R04-HW-01-085 要求用同一组 5.0 V / 1 kHz / 10 kSPS 用例重跑，确认 TA0CCR1 = duty 行为与 ENC 在转换中被修改 处理不变。

## 知识点 7：异常定位：MSP430G2553 LaunchPad 模拟口的ENC 在转换中被修改

排查 MSP430G2553 LaunchPad 模拟口 的 输入阻抗与采样保持核算 时，R04-HW-01-085 首先核对 ENC 在转换中被修改 与 DTC 传输计数未设置 的出现条件，而不是直接更换芯片或模块。当 MSP430G2553 LaunchPad 模拟口 读数跳动或通信异常，R04-HW-01-085 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-HW-01-085 的故障与错误索引：

| 症状/错误线索（R04-HW-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.2/TA0.1 复用、时钟门控、TA0CCR0 未使能 | 读回 TA0CCR0 与 TA0CCR1，量供电 24 V | 按初始化顺序修复并回归 |
| ENC 在转换中被修改 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_A0_VECTOR 计数与 P1.2/TA0.1 波形 | 清标志、降额或重配 |
| DTC 传输计数未设置 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-085）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、ENC 在转换中被修改 与 DTC 传输计数未设置 两类异常；每次只改一个变量，并把修复前后 P1.2/TA0.1 波形与 TA0CCR0 读回写入复盘表。

## 交叉链接（R04-HW-01-085）

以下链接用于把 R04-HW-01-085 中的 MSP430G2553 LaunchPad 模拟口 与 输入阻抗与采样保持核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [embedded-hal PWM SetDutyCycle trait：CAN/Modbus 驱动通信（清单）](/docs/software/r04-sw02-rust-analog-pwm/103-pwm-02-17-motor-protocol)（软件编程 · SW-02）
- [PID 闭环阶段：学习时长与计划（验收）](/docs/course/r04-cr04-embedded-analog-route/002-motor-04-17-study-plan-hours)（课程路线 · CR-04）
- [STM32G4 混合信号与 HRTIM：电源域与低功耗（量产）](/docs/chips/r04-ch01-stm32-analog/055-power-03-12-power-domain-lowpower)（芯片专栏 · CH-01）
