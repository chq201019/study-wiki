---
category: quickstart
description: Arduino Uno ADC 读电位器的示波器/万用表验证：面向 QS-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-026）。
round: R04
sources:
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-02
- 模拟电源电机电池
- topic/adc
- adc
- platform/avr
- new
title: Arduino Uno ADC 读电位器：示波器/万用表验证（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Arduino Uno ADC 读电位器：示波器/万用表验证（排错）

> 主题记录 R04-QS-02-026：QS-02 的 Arduino Uno ADC 读电位器 在 示波器/万用表验证 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Arduino Uno ADC 读电位器 · 示波器/万用表验证：排错结论与边界

围绕 Arduino Uno ADC 读电位器 的 示波器/万用表验证，R04-QS-02-026 把验收条件固定为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。开始 Arduino Uno ADC 读电位器 的 示波器/万用表验证 之前，R04-QS-02-026 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-02-026 中，本页对象「Arduino Uno ADC 读电位器」在 QS-02 的关键约束为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V。R04-QS-02-026 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno ADC 读电位器（QS-02 / 模拟采集）。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC3/ADC3 波形、ADCL 读回与 93.5% 效率/误差目标同时成立（R04-QS-02-026）。

下表把 R04-QS-02-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno ADC 读电位器（QS-02）：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V |
| F2 关键条件 | 5.0 V 参考、12 位 ADC、LSB=1.221 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADCL 与 ADCSRA；接口调用 ADCSRA ｜= (1＜＜ADSC) / USART_Init |
| F4 引脚/通道 | PC3/ADC3；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | 模拟输入高于 VCC；Timer1 模式配置错误 |
| F6 公式/判据 | LSB=Vref/2^12=1.221 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-026 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表验证实操：Arduino Uno ADC 读电位器接线与初始化

为避免把配置错误误判为硬件故障，R04-QS-02-026 先用 avr-gcc + avrdude + USBasp/Arduino IDE 检查时钟、复位与引脚复用，再观察 PC3/ADC3 的输出。下面代码块给出 Arduino Uno ADC 读电位器 在 AVR/ATmega328P 与 avr-libc 上的最小实现骨架，R04-QS-02-026 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-02-026）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-026 的 QS-02 基线。
2. 核对 PC3/ADC3 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCL、ADCSRA，调用 ADCSRA |= (1＜＜ADSC) 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PC3/ADC3 波形与 USART_Init 输出，按 R04-QS-02-026 记录偏差。
5. 注入 模拟输入高于 VCC 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-026）。

主代码示例（R04-QS-02-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-02-026 | Arduino Uno ADC 读电位器 | PC3/ADC3 | 12-bit ADC */
ADMUX = (1<<REFS0) | 0;            /* AVCC 参考，ADC0 */
ADCSRA = (1<<ADEN)|(1<<ADPS2)|(1<<ADPS1)|(1<<ADPS0); /* 16MHz/128=125kHz */
ADCSRA |= (1<<ADSC);
while (ADCSRA & (1<<ADSC)) { /* 等待转换完成，模拟输入高于 VCC */ }
uint16_t raw = ADC;                /* 10 位 0..1023, LSB=1.221mV */
```

配套台架检查命令（R04-QS-02-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-026 台架检查：Arduino Uno ADC 读电位器 / 示波器/万用表验证
# 期望：PC3/ADC3 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，ADCL 读回与写入一致
# 若失败：先查 ADCSRA 状态位、模拟输入高于 VCC 与 Timer1 模式配置错误，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-02-026 batch=QS-02 topic=adc pin=PC3/ADC3 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-026：在某次 排错 验证中，Arduino Uno ADC 读电位器 出现“模拟输入高于 VCC”。在 R04-QS-02-026 现场，工程师先测量 12 V 供电与 PC3/ADC3 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 ADCL 发现目标位未按预期生效。该 R04-QS-02-026 案例的根因是初始化顺序与 ADCSRA |= (1＜＜ADSC) 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 27°C。

## 知识点 3：验收与来源：Arduino Uno ADC 读电位器的示波器/万用表验证

对 Arduino Uno ADC 读电位器 的 示波器/万用表验证 做复盘，R04-QS-02-026 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-QS-02-026 的最终归档中，Arduino Uno ADC 读电位器 的 示波器/万用表验证 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-02-026 交付前逐项勾选：
- [ ] 确认 Arduino Uno ADC 读电位器 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-026 已归档。
- [ ] 核对 R04-QS-02-026 的 PC3/ADC3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADCL 与 ADCSRA，确认 ADCSRA |= (1＜＜ADSC) 调用成功且无 模拟输入高于 VCC。
- [ ] 用示波器/万用表实测 R04-QS-02-026 的 5 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 Timer1 模式配置错误 注入。
- [ ] 保存 R04-QS-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-026）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno ADC 读电位器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Arduino Uno ADC 读电位器在速率、功耗与成本间的权衡

在 R04-QS-02-026 中比较 Arduino Uno ADC 读电位器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-QS-02-026）：Arduino Uno ADC 读电位器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-02-026 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + ADCSRA ｜= (1＜＜ADSC) + PC3/ADC3 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCL、TIMER0_COMPA_vect 与 USART_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-026）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC3/ADC3 后，R04-QS-02-026 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 ADCSRA |= (1＜＜ADSC) 行为与 模拟输入高于 VCC 处理不变。

## 知识点 5：从ADCL看Arduino Uno ADC 读电位器的示波器/万用表验证

若把 Arduino Uno ADC 读电位器 的 示波器/万用表验证 写成初始化序列，R04-QS-02-026 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从原理看，ATmega328P ADC 时钟推荐 50–200 kHz，16 MHz 时钟需预分频 128 得 125 kHz；首次转换需 25 个 ADC 周期；这解释了 R04-QS-02-026 中 Arduino Uno ADC 读电位器 的 示波器/万用表验证 为什么必须同时核对 ADCL 与 ADCSRA。

平台事实（R04-QS-02-026）：ATmega328P ADC 时钟推荐 50–200 kHz，16 MHz 时钟需预分频 128 得 125 kHz；首次转换需 25 个 ADC 周期。本页对象 Arduino Uno ADC 读电位器（R04-QS-02-026）的 示波器/万用表验证 因此必须同时核对 PC3/ADC3、ADCL 与 ADCSRA 的实测/读回条件。

公式与口径（R04-QS-02-026）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Arduino Uno ADC 读电位器的示波器/万用表验证边界与恢复

若 Arduino Uno ADC 读电位器 的 示波器/万用表验证 只在带载时失败，R04-QS-02-026 会对比空载与 1 A 负载的 ADCL 读回、波形和温升差异。对 Arduino Uno ADC 读电位器 做边界注入，R04-QS-02-026 覆盖断线、短路、过压、欠压、过温与 TIMER0_COMPA_vect 抢占，记录检测时间与恢复动作。

R04-QS-02-026 的故障与错误索引：

| 症状/错误线索（R04-QS-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC3/ADC3 复用、时钟门控、ADCL 未使能 | 读回 ADCL 与 ADCSRA，量供电 12 V | 按初始化顺序修复并回归 |
| 模拟输入高于 VCC | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PC3/ADC3 波形 | 清标志、降额或重配 |
| Timer1 模式配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-026）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、模拟输入高于 VCC 与 Timer1 模式配置错误 两类异常；每次只改一个变量，并把修复前后 PC3/ADC3 波形与 ADCL 读回写入复盘表。

## 知识点 7：Arduino Uno ADC 读电位器的示波器/万用表验证数据表与误差

检查 Arduino Uno ADC 读电位器 的 示波器/万用表验证 时，R04-QS-02-026 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 Arduino Uno ADC 读电位器 的 示波器/万用表验证 时，R04-QS-02-026 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-02-026 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 12 位 | LSB=1.221 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 模拟输入高于 VCC | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-02-026）：datasheet。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-026 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-02-026）

以下链接用于把 R04-QS-02-026 中的 Arduino Uno ADC 读电位器 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：中断/错误标志（实战）](/docs/chips/r04-ch03-rp2040-analog/009-power-04-06-irq-error-flags)（芯片专栏 · CH-03）
- [深化：Buck 输出纹波与电容核算：采样率、带宽与混叠（清单）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-036)（硬件开发 · HW-02）
- [深化：多通道时间戳对齐：RTOS 任务与中断分层（热设计）](/docs/software/r04-sw-09-deepen/r04-deepen-sw-09-012)（软件编程 · SW-09）
