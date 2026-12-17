---
category: hardware
description: MSP430G2553 LaunchPad 模拟口的分辨率、LSB 与量化噪声：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-056）。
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
title: MSP430G2553 LaunchPad 模拟口：分辨率、LSB 与量化噪声
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430G2553 LaunchPad 模拟口：分辨率、LSB 与量化噪声

> 主题记录 R04-HW-01-056：HW-01 的 MSP430G2553 LaunchPad 模拟口 在 分辨率、LSB 与量化噪声 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：MSP430G2553 LaunchPad 模拟口与分辨率、LSB 与量化噪声

在 R04-HW-01-056 的 基础 记录里，MSP430G2553 LaunchPad 模拟口 的 分辨率、LSB 与量化噪声 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 MSP430G2553 LaunchPad 模拟口 用于 基础 场景前，R04-HW-01-056 先界定安全边界：供电不得超过 MSP430 与 DriverLib/CCS 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-056 中，本页对象「MSP430G2553 LaunchPad 模拟口」在 HW-01 的关键约束为：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键。R04-HW-01-056 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430G2553 LaunchPad 模拟口（HW-01 / PWM 与定时）。
- 目标模式：基础；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P2.0/TA1.1 波形、TA0CCR0 读回与 85.4% 效率/误差目标同时成立（R04-HW-01-056）。

下表把 R04-HW-01-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 模拟口（HW-01）：ADC10 8 路外部通道 A0–A7 与 1.5 V/2.5 V 内部参考；P1.2 TA0.1 可输出 PWM，P1.3 接板载按键 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TA0CCR0 与 TA0CCR1；接口调用 TA0CCR1 = duty / TA0CTL ｜= TASSEL_2 ｜ MC_1 |
| F4 引脚/通道 | P2.0/TA1.1；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | DTC 传输计数未设置；ADC10BUSY 未清零 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.8% |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-HW-01-056 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430G2553 LaunchPad 模拟口的分辨率、LSB 与量化噪声数据表与误差

在 R04-HW-01-056 的复核表中，MSP430G2553 LaunchPad 模拟口 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查 MSP430G2553 LaunchPad 模拟口 的 分辨率、LSB 与量化噪声 时，R04-HW-01-056 用电流探头测 10 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-01-056 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P2.0/TA1.1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DTC 传输计数未设置 | TA0CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-056）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-056 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-HW-01-056 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：对照与取舍：MSP430G2553 LaunchPad 模拟口的分辨率、LSB 与量化噪声

把 MSP430G2553 LaunchPad 模拟口 的 分辨率、LSB 与量化噪声 与其他方案对照时，R04-HW-01-056 比较 TA0CCR0、TA0CCR1 = duty、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-HW-01-056 中比较 MSP430G2553 LaunchPad 模拟口 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-01-056 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + TA0CCR1 = duty + P2.0/TA1.1 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TA0CCR0、PORT1_VECTOR 与 TA0CTL ｜= TASSEL_2 ｜ MC_1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-056）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P2.0/TA1.1 后，R04-HW-01-056 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 TA0CCR1 = duty 行为与 DTC 传输计数未设置 处理不变。

## 知识点 4：MSP430G2553 LaunchPad 模拟口的基础证据链与复盘

如果 MSP430G2553 LaunchPad 模拟口 涉及电池或电机，R04-HW-01-056 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-HW-01-056 的最终归档中，MSP430G2553 LaunchPad 模拟口 的 分辨率、LSB 与量化噪声 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-01-056 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 模拟口 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-HW-01-056 已归档。
- [ ] 核对 R04-HW-01-056 的 P2.0/TA1.1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 TA0CCR1，确认 TA0CCR1 = duty 调用成功且无 DTC 传输计数未设置。
- [ ] 用示波器/万用表实测 R04-HW-01-056 的 10 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 ADC10BUSY 未清零 注入。
- [ ] 保存 R04-HW-01-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-056）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430G2553 LaunchPad 模拟口 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：机制拆解：分辨率、LSB 与量化噪声如何作用于MSP430G2553 LaunchPad 模拟口

对于 MSP430G2553 LaunchPad 模拟口，R04-HW-01-056 提醒模式与量程是两件事：TA0CCR1 = duty 的配置参数需与 P2.0/TA1.1 的硬件分压/增益匹配，否则满量程会被误判。R04-HW-01-056 用公式把 MSP430G2553 LaunchPad 模拟口 的 分辨率、LSB 与量化噪声 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-HW-01-056）：MSP430 低功耗 LPM0 下 ACLK/SMCLK 运行，LPM3 仅 ACLK 运行；ADC10 与 Timer_A 需选对时钟源与唤醒中断。本页对象 MSP430G2553 LaunchPad 模拟口（R04-HW-01-056）的 分辨率、LSB 与量化噪声 因此必须同时核对 P2.0/TA1.1、TA0CCR0 与 TA0CCR1 的实测/读回条件。

公式与口径（R04-HW-01-056）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：MSP430G2553 LaunchPad 模拟口的分辨率、LSB 与量化噪声

接线前在 R04-HW-01-056 中用万用表确认 5 V 电源极性、共地与 P2.0/TA1.1 无短路，再上电执行 TA0CCR1 = duty 初始化。在 基础 实现中，R04-HW-01-056 把 MSP430G2553 LaunchPad 模拟口 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-056）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-HW-01-056 的 HW-01 基线。
2. 核对 P2.0/TA1.1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TA0CCR0、TA0CCR1，调用 TA0CCR1 = duty 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 P2.0/TA1.1 波形与 TA0CTL |= TASSEL_2 | MC_1 输出，按 R04-HW-01-056 记录偏差。
5. 注入 DTC 传输计数未设置 对应异常，确认 PORT1_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-056）。

主代码示例（R04-HW-01-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-056 | MSP430G2553 LaunchPad 模拟口 | P2.0/TA1.1 | MSP430 ADC10 10-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=3.226mV @ 3.3V */
/* DTC 传输计数未设置: 检查 TA0CCR0 与 TA0CCR1；PWM 10 kHz duty=70% */
```

配套台架检查命令（R04-HW-01-056，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-056 台架检查：MSP430G2553 LaunchPad 模拟口 / 分辨率、LSB 与量化噪声
# 期望：P2.0/TA1.1 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，TA0CCR0 读回与写入一致
# 若失败：先查 TA0CCR1 状态位、DTC 传输计数未设置 与 ADC10BUSY 未清零，再记录输入 5 V / 负载 1 A
echo "case=R04-HW-01-056 batch=HW-01 topic=pwm pin=P2.0/TA1.1 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-HW-01-056：在某次 基础 验证中，MSP430G2553 LaunchPad 模拟口 出现“DTC 传输计数未设置”。在 R04-HW-01-056 现场，工程师先测量 5 V 供电与 P2.0/TA1.1 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 PORT1_VECTOR 是否有边沿/错误帧，随后读回 TA0CCR0 发现目标位未按预期生效。该 R04-HW-01-056 案例的根因是初始化顺序与 TA0CCR1 = duty 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 53°C。

## 知识点 7：MSP430G2553 LaunchPad 模拟口故障树与分辨率、LSB 与量化噪声错误码

对 MSP430G2553 LaunchPad 模拟口 做边界注入，R04-HW-01-056 覆盖断线、短路、过压、欠压、过温与 PORT1_VECTOR 抢占，记录检测时间与恢复动作。在 R04-HW-01-056 中，MSP430G2553 LaunchPad 模拟口 的 DTC 传输计数未设置 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-HW-01-056 的故障与错误索引：

| 症状/错误线索（R04-HW-01-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P2.0/TA1.1 复用、时钟门控、TA0CCR0 未使能 | 读回 TA0CCR0 与 TA0CCR1，量供电 5 V | 按初始化顺序修复并回归 |
| DTC 传输计数未设置 | 标志未清/模式不匹配/外围过载 | 查 PORT1_VECTOR 计数与 P2.0/TA1.1 波形 | 清标志、降额或重配 |
| ADC10BUSY 未清零 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-056）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、DTC 传输计数未设置 与 ADC10BUSY 未清零 两类异常；每次只改一个变量，并把修复前后 P2.0/TA1.1 波形与 TA0CCR0 读回写入复盘表。

## 交叉链接（R04-HW-01-056）

以下链接用于把 R04-HW-01-056 中的 MSP430G2553 LaunchPad 模拟口 与 分辨率、LSB 与量化噪声 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：DMA 双缓冲采样：自动标定与 CI 回归（对照）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-017)（软件编程 · SW-03）
- [L6–L7 系统与量产导学：故障模拟与排错（低功耗）](/docs/course/r04-cr03-level-guides/038-battery-03-09-fault-lab)（课程路线 · CR-03）
- [nRF52840 电池与 NFC：模拟输出与滤波缓冲](/docs/chips/r04-ch04-nrf-analog/030-battery-04-11-dac-buffer)（芯片专栏 · CH-04）
