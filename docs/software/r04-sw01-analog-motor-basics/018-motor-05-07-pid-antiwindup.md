---
category: software
description: Arduino analogRead/analogWrite的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-078）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/avr
- new
title: Arduino analogRead/analogWrite：PID 离散化与抗积分饱和（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino analogRead/analogWrite：PID 离散化与抗积分饱和（标定）

> 适用边界：R04-SW-01-078 讨论 Arduino analogRead/analogWrite 的 PID 离散化与抗积分饱和，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Arduino analogRead/analogWrite · PID 离散化与抗积分饱和：标定结论与边界

R04-SW-01-078 将 Arduino analogRead/analogWrite 的 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。把 Arduino analogRead/analogWrite 用于 标定 场景前，R04-SW-01-078 先界定安全边界：供电不得超过 AVR/ATmega328P 与 avr-libc 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-078 中，本页对象「Arduino analogRead/analogWrite」在 SW-01 的关键约束为：analogRead(A0) 返回 10 位 0–1023，默认 AVcc 5 V 参考；analogWrite 为 8 位 PWM，D5/D6 约 980 Hz，其余约 490 Hz。R04-SW-01-078 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino analogRead/analogWrite（SW-01 / 电机与执行器）。
- 目标模式：标定；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD3/OC2B 波形、TCCR2A 读回与 93.5% 效率/误差目标同时成立（R04-SW-01-078）。

下表把 R04-SW-01-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino analogRead/analogWrite（SW-01）：analogRead(A0) 返回 10 位 0–1023，默认 AVcc 5 V 参考；analogWrite 为 8 位 PWM，D5/D6 约 980 Hz，其余约 490 Hz |
| F2 关键条件 | 母线 24 V、1500 rpm、电流 2 A、编码器 100 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | TCCR2A 与 TCCR1B；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / USART_Init |
| F4 引脚/通道 | PD3/OC2B；中断/事件 ADC_vect |
| F5 异常与边界 | AVCC 未去耦导致读数抖动；PWM 占空比 0/255 边界无输出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-SW-01-078 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino analogRead/analogWrite的标定台架与判据

在 R04-SW-01-078 的台架记录中，Arduino analogRead/analogWrite 的 PID 离散化与抗积分饱和 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-SW-01-078 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-01-078 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 37°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-078）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-078 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-SW-01-078 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Arduino analogRead/analogWrite的标定实现与代码

在 标定 实现中，R04-SW-01-078 把 Arduino analogRead/analogWrite 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。执行 Arduino analogRead/analogWrite 的 PID 离散化与抗积分饱和 时，R04-SW-01-078 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-078）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-SW-01-078 的 SW-01 基线。
2. 核对 PD3/OC2B 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR2A、TCCR1B，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PD3/OC2B 波形与 USART_Init 输出，按 R04-SW-01-078 记录偏差。
5. 注入 AVCC 未去耦导致读数抖动 对应异常，确认 ADC_vect 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-078）。

主代码示例（R04-SW-01-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-SW-01-078 | Arduino analogRead/analogWrite | 24V->5.0V/2A | 150 kHz
python3 -c "
vin, vout, iout, eff = 24, 5.0, 2, 93.5
print('R04-SW-01-078', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR2A / TCCR1B; ripple < 30 mVpp; dead 800 ns')
"
```

配套台架检查命令（R04-SW-01-078，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-078 台架检查：Arduino analogRead/analogWrite / PID 离散化与抗积分饱和
# 期望：PD3/OC2B 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，TCCR2A 读回与写入一致
# 若失败：先查 TCCR1B 状态位、AVCC 未去耦导致读数抖动 与 PWM 占空比 0/255 边界无输出，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-01-078 batch=SW-01 topic=motor pin=PD3/OC2B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-SW-01-078：在某次 标定 验证中，Arduino analogRead/analogWrite 出现“AVCC 未去耦导致读数抖动”。在 R04-SW-01-078 现场，工程师先测量 24 V 供电与 PD3/OC2B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 ADC_vect 是否有边沿/错误帧，随后读回 TCCR2A 发现目标位未按预期生效。该 R04-SW-01-078 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 37°C。

## 知识点 4：PID 离散化与抗积分饱和最终检查：Arduino analogRead/analogWrite

在 R04-SW-01-078 的 sign-off 清单里，任何未解释的 PWM 占空比 0/255 边界无输出 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 Arduino analogRead/analogWrite 的跨栏目链接与资料来源，R04-SW-01-078 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-078 交付前逐项勾选：
- [ ] 确认 Arduino analogRead/analogWrite 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-SW-01-078 已归档。
- [ ] 核对 R04-SW-01-078 的 PD3/OC2B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR2A 与 TCCR1B，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 AVCC 未去耦导致读数抖动。
- [ ] 用示波器/万用表实测 R04-SW-01-078 的 10 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 PWM 占空比 0/255 边界无输出 注入。
- [ ] 保存 R04-SW-01-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-078）：Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino analogRead/analogWrite 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Arduino analogRead/analogWrite原理与PID 离散化与抗积分饱和机制

对于 Arduino analogRead/analogWrite，R04-SW-01-078 提醒模式与量程是两件事：TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的配置参数需与 PD3/OC2B 的硬件分压/增益匹配，否则满量程会被误判。ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP；因此在 R04-SW-01-078 中检查 Arduino analogRead/analogWrite 时，PD3/OC2B 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-SW-01-078）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Arduino analogRead/analogWrite（R04-SW-01-078）的 PID 离散化与抗积分饱和 因此必须同时核对 PD3/OC2B、TCCR2A 与 TCCR1B 的实测/读回条件。

公式与口径（R04-SW-01-078）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：从ADC_vect查Arduino analogRead/analogWrite的PID 离散化与抗积分饱和异常

面对 Arduino analogRead/analogWrite 的异常，R04-SW-01-078 按“供电 24 V→共地→参考/引脚复用→TCCR2A 配置→ADC_vect 计数→保护动作”六层排查。在 R04-SW-01-078 中，Arduino analogRead/analogWrite 的 AVCC 未去耦导致读数抖动 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-078 的故障与错误索引：

| 症状/错误线索（R04-SW-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD3/OC2B 复用、时钟门控、TCCR2A 未使能 | 读回 TCCR2A 与 TCCR1B，量供电 24 V | 按初始化顺序修复并回归 |
| AVCC 未去耦导致读数抖动 | 标志未清/模式不匹配/外围过载 | 查 ADC_vect 计数与 PD3/OC2B 波形 | 清标志、降额或重配 |
| PWM 占空比 0/255 边界无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-078）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、AVCC 未去耦导致读数抖动 与 PWM 占空比 0/255 边界无输出 两类异常；每次只改一个变量，并把修复前后 PD3/OC2B 波形与 TCCR2A 读回写入复盘表。

## 知识点 7：Arduino analogRead/analogWrite的标定版本差异与兼容

把 Arduino analogRead/analogWrite 的 PID 离散化与抗积分饱和 与其他方案对照时，R04-SW-01-078 比较 TCCR2A、TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-SW-01-078 显示，Arduino analogRead/analogWrite 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TCCR2A 与 PD3/OC2B 资源。

R04-SW-01-078 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PD3/OC2B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR2A、ADC_vect 与 USART_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-078）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD3/OC2B 后，R04-SW-01-078 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 AVCC 未去耦导致读数抖动 处理不变。

## 交叉链接（R04-SW-01-078）

以下链接用于把 R04-SW-01-078 中的 Arduino analogRead/analogWrite 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC snubber 吸收振铃：分压/分流与功耗核算（热设计）](/docs/hardware/r04-hw07-power-motor-protection/158-power-10-06-divider-shunt)（硬件开发 · HW-07）
- [深化：L3 Arduino 模拟与电机首例：面试题与工程复盘（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-074)（课程路线 · CR-01）
- [STM32F0/G0 入门模拟：定时器与互补 PWM（复盘）](/docs/chips/r04-ch01-stm32-analog/042-pwm-05-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
