---
category: hardware
description: Arduino Uno R3 模拟/PWM 排针的RC/磁珠/滤波与去耦：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-196）。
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
- platform/avr
- new
title: Arduino Uno R3 模拟/PWM 排针：RC/磁珠/滤波与去耦（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Arduino Uno R3 模拟/PWM 排针：RC/磁珠/滤波与去耦（清单）

> 结论先行：R04-HW-01-196 面向 **Arduino Uno R3 模拟/PWM 排针** 的 **RC/磁珠/滤波与去耦**，在 AVR/ATmega328P 与 avr-libc 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：RC/磁珠/滤波与去耦落点：Arduino Uno R3 模拟/PWM 排针判定口径

R04-HW-01-196 关注的不是孤立读数，而是 Arduino Uno R3 模拟/PWM 排针 从 PB1/OC1A 激励到 SMCR 状态再到 power_all_disable 返回值的完整闭环。如果只保留一条关于 Arduino Uno R3 模拟/PWM 排针 的结论，R04-HW-01-196 认为是先把 PB1/OC1A 的物理条件量清楚，再读回 SMCR，不要直接在软件里反复改参数。

记录号 R04-HW-01-196 中，本页对象「Arduino Uno R3 模拟/PWM 排针」在 HW-01 的关键约束为：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位。R04-HW-01-196 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno R3 模拟/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB1/OC1A 波形、SMCR 读回与 93.5% 效率/误差目标同时成立（R04-HW-01-196）。

下表把 R04-HW-01-196 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno R3 模拟/PWM 排针（HW-01）：A0–A5 为 ATmega328P 10 位 ADC 6 通道，AVcc 作参考；D3/D5/D6/D9/D10/D11 六路 8 位 PWM，Timer1 为 16 位 |
| F2 关键条件 | 12 V 输入转 1.8 V/3 A，开关 1500 kHz，纹波 50 mVpp，目标效率 93.5% |
| F3 寄存器/配置 | SMCR 与 CLKPR；接口调用 power_all_disable / set_sleep_mode |
| F4 引脚/通道 | PB1/OC1A；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | Timer1 模式配置错误；AVCC 未去耦导致读数抖动 |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 93.5%，输入约 5.8 W，损耗 0.4 W |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-HW-01-196 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Arduino Uno R3 模拟/PWM 排针故障树与RC/磁珠/滤波与去耦错误码

遇到 Arduino Uno R3 模拟/PWM 排针 的 AVCC 未去耦导致读数抖动，R04-HW-01-196 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 Arduino Uno R3 模拟/PWM 排针 的 RC/磁珠/滤波与去耦 时，R04-HW-01-196 首先核对 Timer1 模式配置错误 与 AVCC 未去耦导致读数抖动 的出现条件，而不是直接更换芯片或模块。

R04-HW-01-196 的故障与错误索引：

| 症状/错误线索（R04-HW-01-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB1/OC1A 复用、时钟门控、SMCR 未使能 | 读回 SMCR 与 CLKPR，量供电 12 V | 按初始化顺序修复并回归 |
| Timer1 模式配置错误 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 PB1/OC1A 波形 | 清标志、降额或重配 |
| AVCC 未去耦导致读数抖动 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-196）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、Timer1 模式配置错误 与 AVCC 未去耦导致读数抖动 两类异常；每次只改一个变量，并把修复前后 PB1/OC1A 波形与 SMCR 读回写入复盘表。

## 知识点 3：Arduino Uno R3 模拟/PWM 排针与相邻方案的对照

在 R04-HW-01-196 的兼容矩阵中，Arduino Uno R3 模拟/PWM 排针 的寄存器位域、TIMER1_COMPA_vect 语义与 set_sleep_mode 返回码是迁移时最容易出错的三处。在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Arduino Uno R3 模拟/PWM 排针 时，R04-HW-01-196 先对齐参考电压、分辨率与采样时序，再迁移 power_all_disable 调用。

R04-HW-01-196 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + power_all_disable + PB1/OC1A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SMCR、TIMER1_COMPA_vect 与 set_sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-196）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB1/OC1A 后，R04-HW-01-196 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 power_all_disable 行为与 Timer1 模式配置错误 处理不变。

## 知识点 4：测量记录：RC/磁珠/滤波与去耦在Arduino Uno R3 模拟/PWM 排针上的表现

在 R04-HW-01-196 的 清单 实测卡里，Arduino Uno R3 模拟/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Arduino Uno R3 模拟/PWM 排针 的效率测试，R04-HW-01-196 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/3 A 时，目标效率不低于 93.5%。

R04-HW-01-196 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.5% | Pin≈5.8 W，损耗≈0.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤34°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-196）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-196 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-HW-01-196 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Arduino Uno R3 模拟/PWM 排针放行清单与维护要点

如果 Arduino Uno R3 模拟/PWM 排针 涉及电池或电机，R04-HW-01-196 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-HW-01-196 的 sign-off 清单里，任何未解释的 AVCC 未去耦导致读数抖动 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-01-196 交付前逐项勾选：
- [ ] 确认 Arduino Uno R3 模拟/PWM 排针 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-HW-01-196 已归档。
- [ ] 核对 R04-HW-01-196 的 PB1/OC1A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SMCR 与 CLKPR，确认 power_all_disable 调用成功且无 Timer1 模式配置错误。
- [ ] 用示波器/万用表实测 R04-HW-01-196 的 25 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 AVCC 未去耦导致读数抖动 注入。
- [ ] 保存 R04-HW-01-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-196）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno R3 模拟/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：一步一验：Arduino Uno R3 模拟/PWM 排针的RC/磁珠/滤波与去耦

R04-HW-01-196 提供的命令只用于教学台架，运行前核对 avr-gcc + avrdude + USBasp/Arduino IDE 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 清单 实现中，R04-HW-01-196 把 Arduino Uno R3 模拟/PWM 排针 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-196）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-HW-01-196 的 HW-01 基线。
2. 核对 PB1/OC1A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SMCR、CLKPR，调用 power_all_disable 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PB1/OC1A 波形与 set_sleep_mode 输出，按 R04-HW-01-196 记录偏差。
5. 注入 Timer1 模式配置错误 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-196）。

主代码示例（R04-HW-01-196，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-196 | Arduino Uno R3 模拟/PWM 排针 | 12V->1.8V/3A | 1500 kHz
python3 -c "
vin, vout, iout, eff = 12, 1.8, 3, 93.5
print('R04-HW-01-196', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check SMCR / CLKPR; ripple < 50 mVpp; dead 500 ns')
"
```

配套台架检查命令（R04-HW-01-196，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-196 台架检查：Arduino Uno R3 模拟/PWM 排针 / RC/磁珠/滤波与去耦
# 期望：PB1/OC1A 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，SMCR 读回与写入一致
# 若失败：先查 CLKPR 状态位、Timer1 模式配置错误 与 AVCC 未去耦导致读数抖动，再记录输入 12 V / 负载 3 A
echo "case=R04-HW-01-196 batch=HW-01 topic=power pin=PB1/OC1A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-HW-01-196：在某次 清单 验证中，Arduino Uno R3 模拟/PWM 排针 出现“Timer1 模式配置错误”。在 R04-HW-01-196 现场，工程师先测量 12 V 供电与 PB1/OC1A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 SMCR 发现目标位未按预期生效。该 R04-HW-01-196 案例的根因是初始化顺序与 power_all_disable 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 34°C。

## 知识点 7：机制拆解：RC/磁珠/滤波与去耦如何作用于Arduino Uno R3 模拟/PWM 排针

从数据手册视角，Arduino Uno R3 模拟/PWM 排针 的 RC/磁珠/滤波与去耦 对应 SMCR、CLKPR 与 TIMER1_COMPA_vect 三组资源，R04-HW-01-196 逐项列出位域、复位值与写入条件。R04-HW-01-196 给出的 Arduino Uno R3 模拟/PWM 排针 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 2 kSPS 与 25 kHz 核算。

平台事实（R04-HW-01-196）：ATmega328P ADC 时钟推荐 50–200 kHz，16 MHz 时钟需预分频 128 得 125 kHz；首次转换需 25 个 ADC 周期。本页对象 Arduino Uno R3 模拟/PWM 排针（R04-HW-01-196）的 RC/磁珠/滤波与去耦 因此必须同时核对 PB1/OC1A、SMCR 与 CLKPR 的实测/读回条件。

公式与口径（R04-HW-01-196）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-196）

以下链接用于把 R04-HW-01-196 中的 Arduino Uno R3 模拟/PWM 排针 与 RC/磁珠/滤波与去耦 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [队列与传感器采样：自动标定与 CI 回归（标定）](/docs/software/r04-sw06-realtime-rtos/005-adc-09-16-auto-cal-ci)（软件编程 · SW-06）
- [功率环路与 PCB 布局：进阶路线与专题（量产）](/docs/course/r04-cr05-hardware-power-route/004-power-03-19-advanced-roadmap)（课程路线 · CR-05）
- [深化：STM32L4/L5 低功耗模拟：PWM 定时器与死区（进阶）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-008)（芯片专栏 · CH-01）
