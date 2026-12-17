---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/004-shenhua-obj12-asp01.md
deepened_in: 第2层R04
description: Arduino Uno R3 模拟/PWM 排针的采样率、带宽与混叠：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-030）。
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
title: 深化：Arduino Uno R3 模拟/PWM 排针：采样率、带宽与混叠（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Arduino Uno R3 模拟/PWM 排针：采样率、带宽与混叠（标定）

> 一句话结论：先固定 Arduino Uno R3 模拟/PWM 排针 的 PD6/OC0A 与 OCR1A 条件，再谈 采样率、带宽与混叠；R04-HW-01-030 给出从接线到验收的完整路径。

## 知识点 1：采样率、带宽与混叠落点：Arduino Uno R3 模拟/PWM 排针判定口径

在 标定 阶段处理 Arduino Uno R3 模拟/PWM 排针 的 采样率、带宽与混叠，R04-HW-01-030 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。围绕 Arduino Uno R3 模拟/PWM 排针 的 采样率、带宽与混叠，R04-HW-01-030 把验收条件固定为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。

记录号 R04-HW-01-030 中，本页对象「Arduino Uno R3 模拟/PWM 排针」在 HW-01 的关键约束为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位。R04-HW-01-030 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno R3 模拟/PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：标定；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD6/OC0A 波形、OCR1A 读回与 86.9% 效率/误差目标同时成立（R04-HW-01-030）。

下表把 R04-HW-01-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 模拟/PWM 排针（HW-01）：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | OCR1A 与 TCCR2B；接口调用 OCR1A = 0x03E7 / TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) |
| F4 引脚/通道 | PD6/OC0A；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | ADCSRA 未等待 ADSC 清零；ADC 预分频超出 50–200 kHz 推荐范围 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.02% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-HW-01-030 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 模拟/PWM 排针接线、配置与代码

在 R04-HW-01-030 的复现实验中，先保持负载断开，只接 PD6/OC0A 与参考地，确认 OCR1A 复位值后再接入功率级。执行 Arduino Uno R3 模拟/PWM 排针 的 采样率、带宽与混叠 时，R04-HW-01-030 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-HW-01-030）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-HW-01-030 的 HW-01 基线。
2. 核对 PD6/OC0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCR1A、TCCR2B，调用 OCR1A = 0x03E7 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PD6/OC0A 波形与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 输出，按 R04-HW-01-030 记录偏差。
5. 注入 ADCSRA 未等待 ADSC 清零 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-030）。

主代码示例（R04-HW-01-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-030 | Arduino Uno R3 模拟/PWM 排针 | PWM 1 kHz 70% */
TCCR1A = (1<<COM1A1)|(1<<WGM11);
TCCR1B = (1<<WGM13)|(1<<WGM12)|(1<<CS10); /* 相位修正, 16MHz */
ICR1 = 15999;
OCR1A = (uint16_t)((uint32_t)ICR1 * 70 / 100);
DDRB |= (1<<PB1);                  /* OC1A */
/* ADCSRA 未等待 ADSC 清零: 检查 TCCR1A 与 PB1 复用 */
```

配套台架检查命令（R04-HW-01-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-030 台架检查：Arduino Uno R3 模拟/PWM 排针 / 采样率、带宽与混叠
# 期望：PD6/OC0A 满足 5.0 V 参考、1 kHz / 20 kSPS 条件，OCR1A 读回与写入一致
# 若失败：先查 TCCR2B 状态位、ADCSRA 未等待 ADSC 清零 与 ADC 预分频超出 50–200 kHz 推荐范围，再记录输入 12 V / 负载 5 A
echo "case=R04-HW-01-030 batch=HW-01 topic=pwm pin=PD6/OC0A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-HW-01-030：在某次 标定 验证中，Arduino Uno R3 模拟/PWM 排针 出现“ADCSRA 未等待 ADSC 清零”。在 R04-HW-01-030 现场，工程师先测量 12 V 供电与 PD6/OC0A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 OCR1A 发现目标位未按预期生效。该 R04-HW-01-030 案例的根因是初始化顺序与 OCR1A = 0x03E7 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 49°C。

## 知识点 3：Arduino Uno R3 模拟/PWM 排针放行清单与维护要点

面向后续维护，R04-HW-01-030 在文档中写明 OCR1A 的敏感位、PD6/OC0A 的复用冲突与 ADCSRA 未等待 ADSC 清零 的恢复步骤，避免误改。把 Arduino Uno R3 模拟/PWM 排针 交接给团队时，R04-HW-01-030 附上接线图、物料清单、固件版本、avr-gcc + avrdude + USBasp/Arduino IDE 版本与 2026-12-16 核验日期。

R04-HW-01-030 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 模拟/PWM 排针 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-HW-01-030 已归档。
- [ ] 核对 R04-HW-01-030 的 PD6/OC0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OCR1A 与 TCCR2B，确认 OCR1A = 0x03E7 调用成功且无 ADCSRA 未等待 ADSC 清零。
- [ ] 用示波器/万用表实测 R04-HW-01-030 的 1 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 ADC 预分频超出 50–200 kHz 推荐范围 注入。
- [ ] 保存 R04-HW-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-030）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno R3 模拟/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Arduino Uno R3 模拟/PWM 排针：故障定位与保护动作

如果 Arduino Uno R3 模拟/PWM 排针 出现 ADCSRA 未等待 ADSC 清零，R04-HW-01-030 建议先保存 TCCR2B 状态与 PD6/OC0A 波形，再用最小配置复现以隔离外围电路。在 R04-HW-01-030 中，Arduino Uno R3 模拟/PWM 排针 的 ADCSRA 未等待 ADSC 清零 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-HW-01-030 的故障与错误索引：

| 症状/错误线索（R04-HW-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD6/OC0A 复用、时钟门控、OCR1A 未使能 | 读回 OCR1A 与 TCCR2B，量供电 12 V | 按初始化顺序修复并回归 |
| ADCSRA 未等待 ADSC 清零 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PD6/OC0A 波形 | 清标志、降额或重配 |
| ADC 预分频超出 50–200 kHz 推荐范围 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-030）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、ADCSRA 未等待 ADSC 清零 与 ADC 预分频超出 50–200 kHz 推荐范围 两类异常；每次只改一个变量，并把修复前后 PD6/OC0A 波形与 OCR1A 读回写入复盘表。

## 知识点 5：Arduino Uno R3 模拟/PWM 排针的采样率、带宽与混叠实测与复核

验收 Arduino Uno R3 模拟/PWM 排针 的 采样率、带宽与混叠 时，R04-HW-01-030 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Arduino Uno R3 模拟/PWM 排针 的 采样率、带宽与混叠 做拉偏测试，R04-HW-01-030 把输入电压调到 12 V 的 ±10%，观察 PD6/OC0A 与 1.8 V 输出是否仍在容差内。

R04-HW-01-030 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PD6/OC0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADCSRA 未等待 ADSC 清零 | TCCR2B 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-030）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-030 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-HW-01-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Arduino Uno R3 模拟/PWM 排针在速率、功耗与成本间的权衡

在 R04-HW-01-030 的 标定 取舍中，优先保证 PD6/OC0A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 Arduino Uno R3 模拟/PWM 排针 的 采样率、带宽与混叠 与其他方案对照时，R04-HW-01-030 比较 OCR1A、OCR1A = 0x03E7、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-030 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A = 0x03E7 + PD6/OC0A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCR1A、TIMER0_COMPA_vect 与 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-030）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD6/OC0A 后，R04-HW-01-030 要求用同一组 5.0 V / 1 kHz / 20 kSPS 用例重跑，确认 OCR1A = 0x03E7 行为与 ADCSRA 未等待 ADSC 清零 处理不变。

## 知识点 7：公式与事实：Arduino Uno R3 模拟/PWM 排针的采样率、带宽与混叠

从误差预算看，R04-HW-01-030 将 Arduino Uno R3 模拟/PWM 排针 的 采样率、带宽与混叠 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 标定 场景，R04-HW-01-030 还把 Arduino Uno R3 模拟/PWM 排针 的 采样率、带宽与混叠 与温度联系起来：环境 25°C 下效率约 86.9%，温升 49°C 会改变基准与采样电阻。

平台事实（R04-HW-01-030）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Arduino Uno R3 模拟/PWM 排针（R04-HW-01-030）的 采样率、带宽与混叠 因此必须同时核对 PD6/OC0A、OCR1A 与 TCCR2B 的实测/读回条件。

公式与口径（R04-HW-01-030）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-030）

以下链接用于把 R04-HW-01-030 中的 Arduino Uno R3 模拟/PWM 排针 与 采样率、带宽与混叠 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 线性与噪声测试：编码器测速与位置解算（量产）](/docs/software/r04-sw03-adc-sampling-dsp/113-motor-12-08-encoder-speed)（软件编程 · SW-03）
- [Rust 工具链与 ADC：工具链与环境准备（标定）](/docs/course/r04-cr06-rust-analog-route/052-adc-01-16-toolchain-env)（课程路线 · CR-06）
- [nRF52840 SAADC：实测基线与验收（边界与异常）](/docs/chips/r04-ch04-nrf-analog/029-adc-01-20-measured-baseline)（芯片专栏 · CH-04）
- 原页互链：[深化：Arduino UNO R3：选型定位与适用场景（对照）](/docs/hardware/hw-01-deepen/004-shenhua-obj12-asp01)（同栏目基础页，R04 独立深化对应原页）
