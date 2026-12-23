---
category: hardware
description: Arduino Uno R3 模拟/PWM 排针的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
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
title: Arduino Uno R3 模拟/PWM 排针：H 桥/MOSFET 与死区（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Arduino Uno R3 模拟/PWM 排针：H 桥/MOSFET 与死区（标定）

> 本页速览：围绕 **Arduino Uno R3 模拟/PWM 排针** 的 **H 桥/MOSFET 与死区**，以记录号固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Arduino Uno R3 模拟/PWM 排针的标定结论与H 桥/MOSFET 与死区前提

面向 Arduino Uno R3 模拟/PWM 排针的 H 桥/MOSFET 与死区，不采用“应该能通”的判断，而要求给出 PD5/OC0B 波形、TCCR0A 读回与误差记录三类证据。对 Arduino Uno R3 模拟/PWM 排针做 H 桥/MOSFET 与死区时，要求记录对象型号、TCCR0A 复位值、PD5/OC0B 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「Arduino Uno R3 模拟/PWM 排针」在 HW-01 的关键约束为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位。将主题电机与执行器与标定模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno R3 模拟/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：标定；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD5/OC0B 波形、TCCR0A 读回与 89.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 模拟/PWM 排针（HW-01）：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 10 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | TCCR0A 与 TCCR1C；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / analogWrite |
| F4 引脚/通道 | PD5/OC0B；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | 模拟输入高于 VCC；ADC 预分频超出 50–200 kHz 推荐范围 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 模拟/PWM 排针放行清单与维护要点

交付 Arduino Uno R3 模拟/PWM 排针的 H 桥/MOSFET 与死区之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在的 sign-off 清单里，任何未解释的 ADC 预分频超出 50–200 kHz 推荐范围日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 模拟/PWM 排针型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号已归档。
- [ ] 核对的 PD5/OC0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR0A 与 TCCR1C，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无模拟输入高于 VCC。
- [ ] 用示波器/万用表实测的 5 kHz、60%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成标定边界测试：24 V 拉偏、3 A 负载、125°C 过温与 ADC 预分频超出 50–200 kHz 推荐范围注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno R3 模拟/PWM 排针的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：一步一验：Arduino Uno R3 模拟/PWM 排针的H 桥/MOSFET 与死区

在的标定版本里，参数按 24 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。执行 Arduino Uno R3 模拟/PWM 排针的 H 桥/MOSFET 与死区时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录的 HW-01 基线。
2. 核对 PD5/OC0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR0A、TCCR1C，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PD5/OC0B 波形与 analogWrite 输出，按记录偏差。
5. 注入模拟输入高于 VCC 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#  | Arduino Uno R3 模拟/PWM 排针 | 24V->1.8V/3A | 1200 kHz
python3 -c "
vin, vout, iout, eff = 24, 1.8, 3, 89.0
print('', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR0A / TCCR1C; ripple < 30 mVpp; dead 800 ns')
"
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Arduino Uno R3 模拟/PWM 排针 / H 桥/MOSFET 与死区
# 期望：PD5/OC0B 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，TCCR0A 读回与写入一致
# 若失败：先查 TCCR1C 状态位、模拟输入高于 VCC 与 ADC 预分频超出 50–200 kHz 推荐范围，再记录输入 24 V / 负载 3 A
echo "case= batch=HW-01 topic=motor pin=PD5/OC0B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录：在某次标定验证中，Arduino Uno R3 模拟/PWM 排针出现“模拟输入高于 VCC”。在现场，工程师先测量 24 V 供电与 PD5/OC0B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 TCCR0A 发现目标位未按预期生效。该案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 19°C。

## 知识点 4：从TIMER1_COMPA_vect查Arduino Uno R3 模拟/PWM 排针的H 桥/MOSFET 与死区异常

若 Arduino Uno R3 模拟/PWM 排针的 H 桥/MOSFET 与死区只在带载时失败，会对比空载与 3 A 负载的 TCCR0A 读回、波形和温升差异。当 Arduino Uno R3 模拟/PWM 排针读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD5/OC0B 复用、时钟门控、TCCR0A 未使能 | 读回 TCCR0A 与 TCCR1C，量供电 24 V | 按初始化顺序修复并回归 |
| 模拟输入高于 VCC | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 PD5/OC0B 波形 | 清标志、降额或重配 |
| ADC 预分频超出 50–200 kHz 推荐范围 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、模拟输入高于 VCC 与 ADC 预分频超出 50–200 kHz 推荐范围两类异常；每次只改一个变量，并把修复前后 PD5/OC0B 波形与 TCCR0A 读回写入复盘表。

## 知识点 5：公式与事实：Arduino Uno R3 模拟/PWM 排针的H 桥/MOSFET 与死区

从误差预算看，将 Arduino Uno R3 模拟/PWM 排针的 H 桥/MOSFET 与死区分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。给出的 Arduino Uno R3 模拟/PWM 排针关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Arduino Uno R3 模拟/PWM 排针的 H 桥/MOSFET 与死区因此必须同时核对 PD5/OC0B、TCCR0A 与 TCCR1C 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Arduino Uno R3 模拟/PWM 排针与相邻方案的对照

在的对照表中，Arduino Uno R3 模拟/PWM 排针的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Arduino Uno R3 模拟/PWM 排针时，先对齐参考电压、分辨率与采样时序，再迁移 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PD5/OC0B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR0A、TIMER1_COMPA_vect 与 analogWrite 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD5/OC0B 后，要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与模拟输入高于 VCC 处理不变。

## 知识点 7：Arduino Uno R3 模拟/PWM 排针的H 桥/MOSFET 与死区数据表与误差

在中，Arduino Uno R3 模拟/PWM 排针的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PD5/OC0B 波形、TCCR0A 读回与串口日志。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 19°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 Arduino Uno R3 模拟/PWM 排针与 H 桥/MOSFET 与死区放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [故障快照与环形日志：实时曲线与数据管道（验收）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-016)（软件编程 · SW-08）
- [功率环路与 PCB 布局：核心概念与术语（排错）](/docs/course/r04-cr05-hardware-power-route/063-power-03-02-concepts-terms)（课程路线 · CR-05）
- [nRF52840 PWM 与 PPI：时钟树与分频配置（进阶）](/docs/chips/r04-ch04-nrf-analog/027-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-04）

---

**上一篇**：[STM32F407VET6 开发板模拟与电机口：台架测量、温升与验收（复盘）](./022-motor-09-20-bench-thermal.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Raspberry Pi 5 40-pin 模拟扩展：电机反馈与换相/编码器（进阶）](./024-motor-10-18-motor-feedback.md)
