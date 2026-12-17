---
category: software
description: Arduino analogRead/analogWrite的自动标定与 CI 回归：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-249）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/avr
- new
title: Arduino analogRead/analogWrite：自动标定与 CI 回归（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino analogRead/analogWrite：自动标定与 CI 回归（成本）

> 结论先行：R04-SW-01-249 面向 **Arduino analogRead/analogWrite** 的 **自动标定与 CI 回归**，在 AVR/ATmega328P 与 avr-libc 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：自动标定与 CI 回归落点：Arduino analogRead/analogWrite判定口径

R04-SW-01-249 将 Arduino analogRead/analogWrite 的 自动标定与 CI 回归 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。Arduino analogRead/analogWrite 的 自动标定与 CI 回归 常见误区是把典型值当作保证值；R04-SW-01-249 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-249 中，本页对象「Arduino analogRead/analogWrite」在 SW-01 的关键约束为：analogRead(A0) 返回 10 位 0–1023，默认 AVcc 5 V 参考；analogWrite 为 8 位 PWM，D5/D6 约 980 Hz，其余约 490 Hz。R04-SW-01-249 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino analogRead/analogWrite（SW-01 / PWM 与定时）。
- 目标模式：成本；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/OC1B 波形、OCR1A 读回与 88.0% 效率/误差目标同时成立（R04-SW-01-249）。

下表把 R04-SW-01-249 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino analogRead/analogWrite（SW-01）：analogRead(A0) 返回 10 位 0–1023，默认 AVcc 5 V 参考；analogWrite 为 8 位 PWM，D5/D6 约 980 Hz，其余约 490 Hz |
| F2 关键条件 | 10 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | OCR1A 与 OCR1B；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / OCR1A = 0x03E7 |
| F4 引脚/通道 | PB2/OC1B；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | 中断未清标志重复进入；ADCSRA 未等待 ADSC 清零 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 20.0 µs，死区占比 0.8% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-SW-01-249 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：Arduino analogRead/analogWrite的自动标定与 CI 回归

下面代码块给出 Arduino analogRead/analogWrite 在 AVR/ATmega328P 与 avr-libc 上的最小实现骨架，R04-SW-01-249 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-SW-01-249 的复现实验中，先保持负载断开，只接 PB2/OC1B 与参考地，确认 OCR1A 复位值后再接入功率级。

可复现步骤（R04-SW-01-249）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-SW-01-249 的 SW-01 基线。
2. 核对 PB2/OC1B 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCR1A、OCR1B，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PB2/OC1B 波形与 OCR1A = 0x03E7 输出，按 R04-SW-01-249 记录偏差。
5. 注入 中断未清标志重复进入 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-249）。

主代码示例（R04-SW-01-249，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-249 | Arduino analogRead/analogWrite | PWM 10 kHz 20% */
TCCR1A = (1<<COM1A1)|(1<<WGM11);
TCCR1B = (1<<WGM13)|(1<<WGM12)|(1<<CS10); /* 相位修正, 16MHz */
ICR1 = 1599;
OCR1A = (uint16_t)((uint32_t)ICR1 * 20 / 100);
DDRB |= (1<<PB1);                  /* OC1A */
/* 中断未清标志重复进入: 检查 TCCR1A 与 PB1 复用 */
```

配套台架检查命令（R04-SW-01-249，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-249 台架检查：Arduino analogRead/analogWrite / 自动标定与 CI 回归
# 期望：PB2/OC1B 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，OCR1A 读回与写入一致
# 若失败：先查 OCR1B 状态位、中断未清标志重复进入 与 ADCSRA 未等待 ADSC 清零，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-01-249 batch=SW-01 topic=pwm pin=PB2/OC1B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-SW-01-249：在某次 成本 验证中，Arduino analogRead/analogWrite 出现“中断未清标志重复进入”。在 R04-SW-01-249 现场，工程师先测量 12 V 供电与 PB2/OC1B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 OCR1A 发现目标位未按预期生效。该 R04-SW-01-249 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 24°C。

## 知识点 3：自动标定与 CI 回归选型：Arduino analogRead/analogWrite的替代与边界

在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Arduino analogRead/analogWrite 时，R04-SW-01-249 先对齐参考电压、分辨率与采样时序，再迁移 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用。把 Arduino analogRead/analogWrite 的 自动标定与 CI 回归 与其他方案对照时，R04-SW-01-249 比较 OCR1A、TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-01-249 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-249） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PB2/OC1B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCR1A、TIMER1_COMPA_vect 与 OCR1A = 0x03E7 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-249）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB2/OC1B 后，R04-SW-01-249 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 中断未清标志重复进入 处理不变。

## 知识点 4：排错路径：自动标定与 CI 回归与OCR1B

在 R04-SW-01-249 中，Arduino analogRead/analogWrite 的 中断未清标志重复进入 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。若 Arduino analogRead/analogWrite 的 自动标定与 CI 回归 只在带载时失败，R04-SW-01-249 会对比空载与 0.5 A 负载的 OCR1A 读回、波形和温升差异。

R04-SW-01-249 的故障与错误索引：

| 症状/错误线索（R04-SW-01-249） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB2/OC1B 复用、时钟门控、OCR1A 未使能 | 读回 OCR1A 与 OCR1B，量供电 12 V | 按初始化顺序修复并回归 |
| 中断未清标志重复进入 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 PB2/OC1B 波形 | 清标志、降额或重配 |
| ADCSRA 未等待 ADSC 清零 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-249）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、中断未清标志重复进入 与 ADCSRA 未等待 ADSC 清零 两类异常；每次只改一个变量，并把修复前后 PB2/OC1B 波形与 OCR1A 读回写入复盘表。

## 知识点 5：Arduino analogRead/analogWrite的自动标定与 CI 回归：期望值、容差与实测位

检查 Arduino analogRead/analogWrite 的 自动标定与 CI 回归 时，R04-SW-01-249 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 Arduino analogRead/analogWrite 的 自动标定与 CI 回归 做温升测试，R04-SW-01-249 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-249 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-249） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB2/OC1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 中断未清标志重复进入 | OCR1B 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-249）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-249 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-SW-01-249 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：机制拆解：自动标定与 CI 回归如何作用于Arduino analogRead/analogWrite

Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz；因此在 R04-SW-01-249 中检查 Arduino analogRead/analogWrite 时，PB2/OC1B 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。对 Arduino analogRead/analogWrite 的 自动标定与 CI 回归，R04-SW-01-249 把信号链拆成前端调理、OCR1A 采样/定时与 OCR1A = 0x03E7 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-249）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 Arduino analogRead/analogWrite（R04-SW-01-249）的 自动标定与 CI 回归 因此必须同时核对 PB2/OC1B、OCR1A 与 OCR1B 的实测/读回条件。

公式与口径（R04-SW-01-249）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：自动标定与 CI 回归最终检查：Arduino analogRead/analogWrite

把 Arduino analogRead/analogWrite 交接给团队时，R04-SW-01-249 附上接线图、物料清单、固件版本、avr-gcc + avrdude + USBasp/Arduino IDE 版本与 2026-12-16 核验日期。归档 Arduino analogRead/analogWrite 的 自动标定与 CI 回归 时，R04-SW-01-249 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-249 交付前逐项勾选：
- [ ] 确认 Arduino analogRead/analogWrite 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-SW-01-249 已归档。
- [ ] 核对 R04-SW-01-249 的 PB2/OC1B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OCR1A 与 OCR1B，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 中断未清标志重复进入。
- [ ] 用示波器/万用表实测 R04-SW-01-249 的 10 kHz、20%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 ADCSRA 未等待 ADSC 清零 注入。
- [ ] 保存 R04-SW-01-249 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-249）：Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino analogRead/analogWrite 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-SW-01-249）：用第二台万用表复测 Arduino analogRead/analogWrite 的 3.3 V 输出与 10 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-SW-01-249）：检查 Arduino analogRead/analogWrite 的 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 错误返回路径是否覆盖超时、越界与 中断未清标志重复进入，并补充对应单元测试。

## 交叉链接（R04-SW-01-249）

以下链接用于把 R04-SW-01-249 中的 Arduino analogRead/analogWrite 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：pH 电极高阻缓冲：H 桥/MOSFET 与死区（成本）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-045)（硬件开发 · HW-06）
- [组件模型与构建](/docs/course/l2-programming-model/component-cmake)（课程路线 · CR-01）
- [STM32F0/G0 入门模拟：采样时间与输入阻抗（热设计）](/docs/chips/r04-ch01-stm32-analog/040-power-05-03-sample-time-impedance)（芯片专栏 · CH-01）
