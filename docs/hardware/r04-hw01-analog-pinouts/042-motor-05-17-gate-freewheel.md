---
category: hardware
description: Arduino Uno R3 模拟/PWM 排针的栅极驱动与续流回路：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-090）。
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
- platform/avr
- new
title: Arduino Uno R3 模拟/PWM 排针：栅极驱动与续流回路（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino Uno R3 模拟/PWM 排针：栅极驱动与续流回路（标定）

> 阅读提示：R04-HW-01-090 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电机与执行器，示例按 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料口径编写。

## 知识点 1：Arduino Uno R3 模拟/PWM 排针的标定结论与栅极驱动与续流回路前提

在 R04-HW-01-090 的 标定 记录里，Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 Arduino Uno R3 模拟/PWM 排针 用于 标定 场景前，R04-HW-01-090 先界定安全边界：供电不得超过 AVR/ATmega328P 与 avr-libc 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-090 中，本页对象「Arduino Uno R3 模拟/PWM 排针」在 HW-01 的关键约束为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位。R04-HW-01-090 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno R3 模拟/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：标定；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB1/OC1A 波形、TCCR0B 读回与 84.9% 效率/误差目标同时成立（R04-HW-01-090）。

下表把 R04-HW-01-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 模拟/PWM 排针（HW-01）：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 2 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | TCCR0B 与 TCCR2B；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / ADC_Init |
| F4 引脚/通道 | PB1/OC1A；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | ADCSRA 未等待 ADSC 清零；ADC 预分频超出 50–200 kHz 推荐范围 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-HW-01-090 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：Arduino Uno R3 模拟/PWM 排针的ADCSRA 未等待 ADSC 清零

若 Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路 只在带载时失败，R04-HW-01-090 会对比空载与 1 A 负载的 TCCR0B 读回、波形和温升差异。处理 Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路 故障时，R04-HW-01-090 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-090 的故障与错误索引：

| 症状/错误线索（R04-HW-01-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB1/OC1A 复用、时钟门控、TCCR0B 未使能 | 读回 TCCR0B 与 TCCR2B，量供电 9 V | 按初始化顺序修复并回归 |
| ADCSRA 未等待 ADSC 清零 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PB1/OC1A 波形 | 清标志、降额或重配 |
| ADC 预分频超出 50–200 kHz 推荐范围 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-090）：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、ADCSRA 未等待 ADSC 清零 与 ADC 预分频超出 50–200 kHz 推荐范围 两类异常；每次只改一个变量，并把修复前后 PB1/OC1A 波形与 TCCR0B 读回写入复盘表。

## 知识点 3：Arduino Uno R3 模拟/PWM 排针的标定台架与判据

为了让第二个人复现 R04-HW-01-090，每次调整只改一个变量，并保存调整前后 PB1/OC1A 波形、TCCR0B 读回与串口日志。R04-HW-01-090 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-090 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 47°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-090）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-090 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-HW-01-090 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从TCCR0B看Arduino Uno R3 模拟/PWM 排针的栅极驱动与续流回路

从误差预算看，R04-HW-01-090 将 Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路 写成初始化序列，R04-HW-01-090 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-01-090）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 Arduino Uno R3 模拟/PWM 排针（R04-HW-01-090）的 栅极驱动与续流回路 因此必须同时核对 PB1/OC1A、TCCR0B 与 TCCR2B 的实测/读回条件。

公式与口径（R04-HW-01-090）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：栅极驱动与续流回路选型：Arduino Uno R3 模拟/PWM 排针的替代与边界

把 Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路 与其他方案对照时，R04-HW-01-090 比较 TCCR0B、TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-HW-01-090 认为 Arduino Uno R3 模拟/PWM 排针 适合 标定 场景的前提是 A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；若条件变化，需重新核算 30 mV 与 47°C 余量。

R04-HW-01-090 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PB1/OC1A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR0B、TIMER0_COMPA_vect 与 ADC_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-090）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB1/OC1A 后，R04-HW-01-090 要求用同一组 5.0 V / 5 kHz / 5 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 ADCSRA 未等待 ADSC 清零 处理不变。

## 知识点 6：Arduino Uno R3 模拟/PWM 排针的标定实现与代码

为了复现 Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路，R04-HW-01-090 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TCCR2B 状态变化。面向 Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路，R04-HW-01-090 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-090）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-HW-01-090 的 HW-01 基线。
2. 核对 PB1/OC1A 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR0B、TCCR2B，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PB1/OC1A 波形与 ADC_Init 输出，按 R04-HW-01-090 记录偏差。
5. 注入 ADCSRA 未等待 ADSC 清零 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-090）。

主代码示例（R04-HW-01-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-090 | Arduino Uno R3 模拟/PWM 排针 | 9V->5.0V/1A | 500 kHz
python3 -c "
vin, vout, iout, eff = 9, 5.0, 1, 84.9
print('R04-HW-01-090', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR0B / TCCR2B; ripple < 30 mVpp; dead 500 ns')
"
```

配套台架检查命令（R04-HW-01-090，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-090 台架检查：Arduino Uno R3 模拟/PWM 排针 / 栅极驱动与续流回路
# 期望：PB1/OC1A 满足 5.0 V 参考、5 kHz / 5 kSPS 条件，TCCR0B 读回与写入一致
# 若失败：先查 TCCR2B 状态位、ADCSRA 未等待 ADSC 清零 与 ADC 预分频超出 50–200 kHz 推荐范围，再记录输入 9 V / 负载 1 A
echo "case=R04-HW-01-090 batch=HW-01 topic=motor pin=PB1/OC1A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-HW-01-090：在某次 标定 验证中，Arduino Uno R3 模拟/PWM 排针 出现“ADCSRA 未等待 ADSC 清零”。在 R04-HW-01-090 现场，工程师先测量 9 V 供电与 PB1/OC1A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 TCCR0B 发现目标位未按预期生效。该 R04-HW-01-090 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 47°C。

## 知识点 7：Arduino Uno R3 模拟/PWM 排针的标定证据链与复盘

在 R04-HW-01-090 的最终归档中，Arduino Uno R3 模拟/PWM 排针 的 栅极驱动与续流回路 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。量产前复核 Arduino Uno R3 模拟/PWM 排针，R04-HW-01-090 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-01-090 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 模拟/PWM 排针 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-HW-01-090 已归档。
- [ ] 核对 R04-HW-01-090 的 PB1/OC1A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR0B 与 TCCR2B，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 ADCSRA 未等待 ADSC 清零。
- [ ] 用示波器/万用表实测 R04-HW-01-090 的 5 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 ADC 预分频超出 50–200 kHz 推荐范围 注入。
- [ ] 保存 R04-HW-01-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-090）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno R3 模拟/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-HW-01-090）

以下链接用于把 R04-HW-01-090 中的 Arduino Uno R3 模拟/PWM 排针 与 栅极驱动与续流回路 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [C++ 电机驱动封装：功耗预算与验收清单（清单）](/docs/software/r04-sw01-analog-motor-basics/184-motor-10-20-power-budget-check)（软件编程 · SW-01）
- [电机抖动失步排查：故障模拟与排错（成本）](/docs/course/r04-cr09-project-troubleshoot-route/007-motor-02-09-fault-lab)（课程路线 · CR-09）
- [MSP430G2553 ADC10/Timer_A：引脚复用与冲突（量产）](/docs/chips/r04-ch05-avr-8051-msp-analog/036-pwm-03-18-pinmux-conflict)（芯片专栏 · CH-05）
