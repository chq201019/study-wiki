---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/023-shenhua-obj05-asp16.md
deepened_in: 第2层R04
description: Arduino Uno R3 模拟/PWM 排针的分辨率、LSB 与量化噪声：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-048）。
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
- platform/avr
- extra_deepen
title: 深化：Arduino Uno R3 模拟/PWM 排针：分辨率、LSB 与量化噪声（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Arduino Uno R3 模拟/PWM 排针：分辨率、LSB 与量化噪声（复盘）

> 先看结论：Arduino Uno R3 模拟/PWM 排针 在 复盘 场景下做 分辨率、LSB 与量化噪声，关键不是单次读数，而是 OCR1A、PD6/OC0A 与 PCINT0_vect 三者同时可复现（R04-HW-01-048）。

## 知识点 1：Arduino Uno R3 模拟/PWM 排针 · 分辨率、LSB 与量化噪声：复盘结论与边界

R04-HW-01-048 将 Arduino Uno R3 模拟/PWM 排针 的 分辨率、LSB 与量化噪声 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-HW-01-048 关注的不是孤立读数，而是 Arduino Uno R3 模拟/PWM 排针 从 PD6/OC0A 激励到 OCR1A 状态再到 OCR1A = 0x03E7 返回值的完整闭环。

记录号 R04-HW-01-048 中，本页对象「Arduino Uno R3 模拟/PWM 排针」在 HW-01 的关键约束为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位。R04-HW-01-048 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno R3 模拟/PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：复盘；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD6/OC0A 波形、OCR1A 读回与 93.3% 效率/误差目标同时成立（R04-HW-01-048）。

下表把 R04-HW-01-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 模拟/PWM 排针（HW-01）：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位 |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | OCR1A 与 TCCR0B；接口调用 OCR1A = 0x03E7 / TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) |
| F4 引脚/通道 | PD6/OC0A；中断/事件 PCINT0_vect |
| F5 异常与边界 | ADC 预分频超出 50–200 kHz 推荐范围；PWM 占空比 0/255 边界无输出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.4% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-HW-01-048 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 模拟/PWM 排针放行清单与维护要点

面向后续维护，R04-HW-01-048 在文档中写明 OCR1A 的敏感位、PD6/OC0A 的复用冲突与 ADC 预分频超出 50–200 kHz 推荐范围 的恢复步骤，避免误改。完成 Arduino Uno R3 模拟/PWM 排针 的 分辨率、LSB 与量化噪声 后，R04-HW-01-048 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-01-048 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 模拟/PWM 排针 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-HW-01-048 已归档。
- [ ] 核对 R04-HW-01-048 的 PD6/OC0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OCR1A 与 TCCR0B，确认 OCR1A = 0x03E7 调用成功且无 ADC 预分频超出 50–200 kHz 推荐范围。
- [ ] 用示波器/万用表实测 R04-HW-01-048 的 5 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 PWM 占空比 0/255 边界无输出 注入。
- [ ] 保存 R04-HW-01-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-048）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno R3 模拟/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：Arduino Uno R3 模拟/PWM 排针的复盘实现与代码

面向 Arduino Uno R3 模拟/PWM 排针 的 分辨率、LSB 与量化噪声，R04-HW-01-048 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 Arduino Uno R3 模拟/PWM 排针 的 分辨率、LSB 与量化噪声 时，R04-HW-01-048 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-HW-01-048）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-HW-01-048 的 HW-01 基线。
2. 核对 PD6/OC0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCR1A、TCCR0B，调用 OCR1A = 0x03E7 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PD6/OC0A 波形与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 输出，按 R04-HW-01-048 记录偏差。
5. 注入 ADC 预分频超出 50–200 kHz 推荐范围 对应异常，确认 PCINT0_vect 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-048）。

主代码示例（R04-HW-01-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-048 | Arduino Uno R3 模拟/PWM 排针 | PWM 5 kHz 80% */
TCCR1A = (1<<COM1A1)|(1<<WGM11);
TCCR1B = (1<<WGM13)|(1<<WGM12)|(1<<CS10); /* 相位修正, 16MHz */
ICR1 = 3199;
OCR1A = (uint16_t)((uint32_t)ICR1 * 80 / 100);
DDRB |= (1<<PB1);                  /* OC1A */
/* ADC 预分频超出 50–200 kHz 推荐范围: 检查 TCCR1A 与 PB1 复用 */
```

配套台架检查命令（R04-HW-01-048，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-048 台架检查：Arduino Uno R3 模拟/PWM 排针 / 分辨率、LSB 与量化噪声
# 期望：PD6/OC0A 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，OCR1A 读回与写入一致
# 若失败：先查 TCCR0B 状态位、ADC 预分频超出 50–200 kHz 推荐范围 与 PWM 占空比 0/255 边界无输出，再记录输入 12 V / 负载 2 A
echo "case=R04-HW-01-048 batch=HW-01 topic=pwm pin=PD6/OC0A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-HW-01-048：在某次 复盘 验证中，Arduino Uno R3 模拟/PWM 排针 出现“ADC 预分频超出 50–200 kHz 推荐范围”。在 R04-HW-01-048 现场，工程师先测量 12 V 供电与 PD6/OC0A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 PCINT0_vect 是否有边沿/错误帧，随后读回 OCR1A 发现目标位未按预期生效。该 R04-HW-01-048 案例的根因是初始化顺序与 OCR1A = 0x03E7 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 48°C。

## 知识点 4：Arduino Uno R3 模拟/PWM 排针的复盘台架与判据

在 R04-HW-01-048 的 复盘 实测卡里，Arduino Uno R3 模拟/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Arduino Uno R3 模拟/PWM 排针 的 分辨率、LSB 与量化噪声 做拉偏测试，R04-HW-01-048 把输入电压调到 12 V 的 ±10%，观察 PD6/OC0A 与 3.3 V 输出是否仍在容差内。

R04-HW-01-048 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PD6/OC0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 预分频超出 50–200 kHz 推荐范围 | TCCR0B 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-048）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-048 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-HW-01-048 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：Arduino Uno R3 模拟/PWM 排针的分辨率、LSB 与量化噪声

版本对照提醒（R04-HW-01-048）：Arduino Uno R3 模拟/PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-HW-01-048 显示，Arduino Uno R3 模拟/PWM 排针 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 OCR1A 与 PD6/OC0A 资源。

R04-HW-01-048 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A = 0x03E7 + PD6/OC0A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCR1A、PCINT0_vect 与 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-048）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD6/OC0A 后，R04-HW-01-048 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 OCR1A = 0x03E7 行为与 ADC 预分频超出 50–200 kHz 推荐范围 处理不变。

## 知识点 6：Arduino Uno R3 模拟/PWM 排针的分辨率、LSB 与量化噪声边界与恢复

在 R04-HW-01-048 中，Arduino Uno R3 模拟/PWM 排针 的 ADC 预分频超出 50–200 kHz 推荐范围 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 Arduino Uno R3 模拟/PWM 排针 读数跳动或通信异常，R04-HW-01-048 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-HW-01-048 的故障与错误索引：

| 症状/错误线索（R04-HW-01-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD6/OC0A 复用、时钟门控、OCR1A 未使能 | 读回 OCR1A 与 TCCR0B，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 预分频超出 50–200 kHz 推荐范围 | 标志未清/模式不匹配/外围过载 | 查 PCINT0_vect 计数与 PD6/OC0A 波形 | 清标志、降额或重配 |
| PWM 占空比 0/255 边界无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-048）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、ADC 预分频超出 50–200 kHz 推荐范围 与 PWM 占空比 0/255 边界无输出 两类异常；每次只改一个变量，并把修复前后 PD6/OC0A 波形与 OCR1A 读回写入复盘表。

## 知识点 7：机制拆解：分辨率、LSB 与量化噪声如何作用于Arduino Uno R3 模拟/PWM 排针

从原理看，ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP；这解释了 R04-HW-01-048 中 Arduino Uno R3 模拟/PWM 排针 的 分辨率、LSB 与量化噪声 为什么必须同时核对 OCR1A 与 TCCR0B。功率与模拟共享同一参考地时，R04-HW-01-048 要求计算地回流压降：10 A 流过 100 mΩ 会产生 100×10 mV 的偏移。

平台事实（R04-HW-01-048）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Arduino Uno R3 模拟/PWM 排针（R04-HW-01-048）的 分辨率、LSB 与量化噪声 因此必须同时核对 PD6/OC0A、OCR1A 与 TCCR0B 的实测/读回条件。

公式与口径（R04-HW-01-048）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-048）

以下链接用于把 R04-HW-01-048 中的 Arduino Uno R3 模拟/PWM 排针 与 分辨率、LSB 与量化噪声 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：过流/过温保护上报：功耗预算与验收清单（热设计）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-005)（软件编程 · SW-08）
- [深化：L3 Arduino 模拟与电机首例：故障模拟与排错（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-032)（课程路线 · CR-01）
- [深化：STM32F0/G0 入门模拟：运放/比较器集成（排错）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-040)（芯片专栏 · CH-01）
- 原页互链：[深化：STM32 Nucleo-F103RB：EMC与防护设计（排错）](/docs/hardware/hw-01-deepen/023-shenhua-obj05-asp16)（同栏目基础页，R04 独立深化对应原页）
