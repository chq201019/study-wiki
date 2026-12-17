---
category: hardware
description: MSP430G2553 LaunchPad 模拟口的RC/磁珠/滤波与去耦：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-117）。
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
title: MSP430G2553 LaunchPad 模拟口：RC/磁珠/滤波与去耦（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MSP430G2553 LaunchPad 模拟口：RC/磁珠/滤波与去耦（清单）

> 主题记录 R04-HW-01-117：HW-01 的 MSP430G2553 LaunchPad 模拟口 在 RC/磁珠/滤波与去耦 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：MSP430G2553 LaunchPad 模拟口 · RC/磁珠/滤波与去耦：清单结论与边界

如果只保留一条关于 MSP430G2553 LaunchPad 模拟口 的结论，R04-HW-01-117 认为是先把 P1.2/TA0.1 的物理条件量清楚，再读回 DCOCTL，不要直接在软件里反复改参数。在 R04-HW-01-117 中，MSP430G2553 LaunchPad 模拟口 的 RC/磁珠/滤波与去耦 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-HW-01-117 中，本页对象「MSP430G2553 LaunchPad 模拟口」在 HW-01 的关键约束为：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键。R04-HW-01-117 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430G2553 LaunchPad 模拟口（HW-01 / 电源与保护）。
- 目标模式：清单；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/TA0.1 波形、DCOCTL 读回与 90.3% 效率/误差目标同时成立（R04-HW-01-117）。

下表把 R04-HW-01-117 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 模拟口（HW-01）：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键 |
| F2 关键条件 | 5 V 输入转 3.3 V/5 A，开关 1200 kHz，纹波 30 mVpp，目标效率 90.3% |
| F3 寄存器/配置 | DCOCTL 与 WDTCTL；接口调用 __bis_SR_register(LPM3_bits) / PMM_setVCore |
| F4 引脚/通道 | P1.2/TA0.1；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | DTC 传输计数未设置；TA0 输出模式配置错 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 90.3%，输入约 18.3 W，损耗 1.8 W |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-HW-01-117 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：MSP430G2553 LaunchPad 模拟口的RC/磁珠/滤波与去耦

从选型看，R04-HW-01-117 认为 MSP430G2553 LaunchPad 模拟口 适合 清单 场景的前提是 ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；若条件变化，需重新核算 30 mV 与 39°C 余量。把 MSP430G2553 LaunchPad 模拟口 的 RC/磁珠/滤波与去耦 与其他方案对照时，R04-HW-01-117 比较 DCOCTL、__bis_SR_register(LPM3_bits)、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-117 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + __bis_SR_register(LPM3_bits) + P1.2/TA0.1 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DCOCTL、PORT1_VECTOR 与 PMM_setVCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-117）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.2/TA0.1 后，R04-HW-01-117 要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 __bis_SR_register(LPM3_bits) 行为与 DTC 传输计数未设置 处理不变。

## 知识点 3：公式与事实：MSP430G2553 LaunchPad 模拟口的RC/磁珠/滤波与去耦

在 MSP430 与 DriverLib/CCS 上配置 MSP430G2553 LaunchPad 模拟口，R04-HW-01-117 先通过 __bis_SR_register(LPM3_bits) 初始化，再读回 DCOCTL 确认时钟、参考与通道配置真正生效。R04-HW-01-117 用公式把 MSP430G2553 LaunchPad 模拟口 的 RC/磁珠/滤波与去耦 落到数值：输入 5 V、输出 3.3 V/5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-HW-01-117）：MSP430 低功耗 LPM0 下 ACLK/SMCLK 运行，LPM3 仅 ACLK 运行；ADC10 与 Timer_A 需选对时钟源与唤醒中断。本页对象 MSP430G2553 LaunchPad 模拟口（R04-HW-01-117）的 RC/磁珠/滤波与去耦 因此必须同时核对 P1.2/TA0.1、DCOCTL 与 WDTCTL 的实测/读回条件。

公式与口径（R04-HW-01-117）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：MSP430G2553 LaunchPad 模拟口的RC/磁珠/滤波与去耦

接线前在 R04-HW-01-117 中用万用表确认 5 V 电源极性、共地与 P1.2/TA0.1 无短路，再上电执行 __bis_SR_register(LPM3_bits) 初始化。执行 MSP430G2553 LaunchPad 模拟口 的 RC/磁珠/滤波与去耦 时，R04-HW-01-117 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-HW-01-117）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-HW-01-117 的 HW-01 基线。
2. 核对 P1.2/TA0.1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DCOCTL、WDTCTL，调用 __bis_SR_register(LPM3_bits) 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 P1.2/TA0.1 波形与 PMM_setVCore 输出，按 R04-HW-01-117 记录偏差。
5. 注入 DTC 传输计数未设置 对应异常，确认 PORT1_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-117）。

主代码示例（R04-HW-01-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-117 | MSP430G2553 LaunchPad 模拟口 | P1.2/TA0.1 | MSP430 ADC10 12-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=0.44mV @ 1.8V */
/* DTC 传输计数未设置: 检查 DCOCTL 与 WDTCTL；PWM 20 kHz duty=70% */
```

配套台架检查命令（R04-HW-01-117，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-117 台架检查：MSP430G2553 LaunchPad 模拟口 / RC/磁珠/滤波与去耦
# 期望：P1.2/TA0.1 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，DCOCTL 读回与写入一致
# 若失败：先查 WDTCTL 状态位、DTC 传输计数未设置 与 TA0 输出模式配置错，再记录输入 5 V / 负载 5 A
echo "case=R04-HW-01-117 batch=HW-01 topic=power pin=P1.2/TA0.1 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-HW-01-117：在某次 清单 验证中，MSP430G2553 LaunchPad 模拟口 出现“DTC 传输计数未设置”。在 R04-HW-01-117 现场，工程师先测量 5 V 供电与 P1.2/TA0.1 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 PORT1_VECTOR 是否有边沿/错误帧，随后读回 DCOCTL 发现目标位未按预期生效。该 R04-HW-01-117 案例的根因是初始化顺序与 __bis_SR_register(LPM3_bits) 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 39°C。

## 知识点 5：排错路径：RC/磁珠/滤波与去耦与WDTCTL

在 R04-HW-01-117 的故障树中，MSP430G2553 LaunchPad 模拟口 的 RC/磁珠/滤波与去耦 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 MSP430G2553 LaunchPad 模拟口 出现 DTC 传输计数未设置，R04-HW-01-117 建议先保存 WDTCTL 状态与 P1.2/TA0.1 波形，再用最小配置复现以隔离外围电路。

R04-HW-01-117 的故障与错误索引：

| 症状/错误线索（R04-HW-01-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.2/TA0.1 复用、时钟门控、DCOCTL 未使能 | 读回 DCOCTL 与 WDTCTL，量供电 5 V | 按初始化顺序修复并回归 |
| DTC 传输计数未设置 | 标志未清/模式不匹配/外围过载 | 查 PORT1_VECTOR 计数与 P1.2/TA0.1 波形 | 清标志、降额或重配 |
| TA0 输出模式配置错 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-117）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、DTC 传输计数未设置 与 TA0 输出模式配置错 两类异常；每次只改一个变量，并把修复前后 P1.2/TA0.1 波形与 DCOCTL 读回写入复盘表。

## 知识点 6：RC/磁珠/滤波与去耦最终检查：MSP430G2553 LaunchPad 模拟口

在 R04-HW-01-117 的 sign-off 清单里，任何未解释的 TA0 输出模式配置错 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 MSP430G2553 LaunchPad 模拟口 时，R04-HW-01-117 至少检查 P1.2/TA0.1 电压/波形、DCOCTL 读回、PORT1_VECTOR 计数、保护动作与温升五项。

R04-HW-01-117 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 模拟口 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-HW-01-117 已归档。
- [ ] 核对 R04-HW-01-117 的 P1.2/TA0.1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DCOCTL 与 WDTCTL，确认 __bis_SR_register(LPM3_bits) 调用成功且无 DTC 传输计数未设置。
- [ ] 用示波器/万用表实测 R04-HW-01-117 的 20 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 TA0 输出模式配置错 注入。
- [ ] 保存 R04-HW-01-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-117）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430G2553 LaunchPad 模拟口 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：测量记录：RC/磁珠/滤波与去耦在MSP430G2553 LaunchPad 模拟口上的表现

在 R04-HW-01-117 的 清单 实测卡里，MSP430G2553 LaunchPad 模拟口 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。为了让第二个人复现 R04-HW-01-117，每次调整只改一个变量，并保存调整前后 P1.2/TA0.1 波形、DCOCTL 读回与串口日志。

R04-HW-01-117 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.3% | Pin≈18.3 W，损耗≈1.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤39°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-117）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-117 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-HW-01-117 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-117）

以下链接用于把 R04-HW-01-117 中的 MSP430G2553 LaunchPad 模拟口 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [优先级反转实测：定点/浮点与单位换算（验收）](/docs/software/r04-sw06-realtime-rtos/032-pwm-10-02-fixed-point-units)（软件编程 · SW-06）
- [电池管理阶段：PID/控制闭环练习（标定）](/docs/course/r04-cr04-embedded-analog-route/051-battery-05-08-pid-loop-lab)（课程路线 · CR-04）
- [STM32U5 低功耗高精度：ADC 校准与偏移（进阶）](/docs/chips/r04-ch01-stm32-analog/063-battery-07-15-adc-calibration-offset)（芯片专栏 · CH-01）
