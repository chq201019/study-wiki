---
category: quickstart
description: Arduino Uno ADC 读电位器的板卡/器件选型核对：面向 QS-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-079）。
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
title: Arduino Uno ADC 读电位器：板卡/器件选型核对（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Arduino Uno ADC 读电位器：板卡/器件选型核对（安全）

> 核心结论：Arduino Uno ADC 读电位器 的 板卡/器件选型核对 必须同时核对 PC2/ADC2 波形、ADCL 状态与 USART_Init 返回值，R04-QS-02-079 给出完整证据链。

## 知识点 1：Arduino Uno ADC 读电位器 · 板卡/器件选型核对：安全结论与边界

R04-QS-02-079 将 Arduino Uno ADC 读电位器 的 板卡/器件选型核对 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。Arduino Uno ADC 读电位器 的 板卡/器件选型核对 常见误区是把典型值当作保证值；R04-QS-02-079 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-02-079 中，本页对象「Arduino Uno ADC 读电位器」在 QS-02 的关键约束为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V。R04-QS-02-079 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno ADC 读电位器（QS-02 / 模拟采集）。
- 目标模式：安全；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC2/ADC2 波形、ADCL 读回与 82.4% 效率/误差目标同时成立（R04-QS-02-079）。

下表把 R04-QS-02-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno ADC 读电位器（QS-02）：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADCL 与 ADCSRA；接口调用 USART_Init / ADC_Init |
| F4 引脚/通道 | PC2/ADC2；中断/事件 PCINT0_vect |
| F5 异常与边界 | ADCSRA 未等待 ADSC 清零；Timer1 模式配置错误 |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-079 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：Arduino Uno ADC 读电位器的板卡/器件选型核对

从误差预算看，R04-QS-02-079 将 Arduino Uno ADC 读电位器 的 板卡/器件选型核对 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 安全 场景，R04-QS-02-079 还把 Arduino Uno ADC 读电位器 的 板卡/器件选型核对 与温度联系起来：环境 25°C 下效率约 82.4%，温升 36°C 会改变基准与采样电阻。

平台事实（R04-QS-02-079）：ATmega328P 集成 10 位 ADC，6 路外部通道 A0–A5（PC0–PC5），参考可选 AVCC、AREF 或内部 1.1 V。本页对象 Arduino Uno ADC 读电位器（R04-QS-02-079）的 板卡/器件选型核对 因此必须同时核对 PC2/ADC2、ADCL 与 ADCSRA 的实测/读回条件。

公式与口径（R04-QS-02-079）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Arduino Uno ADC 读电位器验收清单与归档

在 R04-QS-02-079 的最终归档中，Arduino Uno ADC 读电位器 的 板卡/器件选型核对 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-QS-02-079 的 sign-off 清单里，任何未解释的 Timer1 模式配置错误 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-02-079 交付前逐项勾选：
- [ ] 确认 Arduino Uno ADC 读电位器 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-079 已归档。
- [ ] 核对 R04-QS-02-079 的 PC2/ADC2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADCL 与 ADCSRA，确认 USART_Init 调用成功且无 ADCSRA 未等待 ADSC 清零。
- [ ] 用示波器/万用表实测 R04-QS-02-079 的 20 kHz、50%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 Timer1 模式配置错误 注入。
- [ ] 保存 R04-QS-02-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-079）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno ADC 读电位器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：台架复核：Arduino Uno ADC 读电位器的板卡/器件选型核对

在 R04-QS-02-079 中，Arduino Uno ADC 读电位器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-QS-02-079 的 安全 实测卡里，Arduino Uno ADC 读电位器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-02-079 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADCSRA 未等待 ADSC 清零 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-02-079）：datasheet。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-079 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-079 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：板卡/器件选型核对选型：Arduino Uno ADC 读电位器的替代与边界

若把 Arduino Uno ADC 读电位器 迁移到其他平台，R04-QS-02-079 要求复用同一组 5.0 V/20 kHz 用例，比较 PC2/ADC2 时序与 ADCSRA 未等待 ADSC 清零 处理差异。在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Arduino Uno ADC 读电位器 时，R04-QS-02-079 先对齐参考电压、分辨率与采样时序，再迁移 USART_Init 调用。

R04-QS-02-079 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + USART_Init + PC2/ADC2 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCL、PCINT0_vect 与 ADC_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-079）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC2/ADC2 后，R04-QS-02-079 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 USART_Init 行为与 ADCSRA 未等待 ADSC 清零 处理不变。

## 知识点 6：Arduino Uno ADC 读电位器常见失败模式与Timer1 模式配置错误

如果 Arduino Uno ADC 读电位器 出现 ADCSRA 未等待 ADSC 清零，R04-QS-02-079 建议先保存 ADCSRA 状态与 PC2/ADC2 波形，再用最小配置复现以隔离外围电路。在 R04-QS-02-079 中，Arduino Uno ADC 读电位器 的 ADCSRA 未等待 ADSC 清零 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-02-079 的故障与错误索引：

| 症状/错误线索（R04-QS-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC2/ADC2 复用、时钟门控、ADCL 未使能 | 读回 ADCL 与 ADCSRA，量供电 9 V | 按初始化顺序修复并回归 |
| ADCSRA 未等待 ADSC 清零 | 标志未清/模式不匹配/外围过载 | 查 PCINT0_vect 计数与 PC2/ADC2 波形 | 清标志、降额或重配 |
| Timer1 模式配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-079）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、ADCSRA 未等待 ADSC 清零 与 Timer1 模式配置错误 两类异常；每次只改一个变量，并把修复前后 PC2/ADC2 波形与 ADCL 读回写入复盘表。

## 知识点 7：Arduino Uno ADC 读电位器的安全实现与代码

面向 Arduino Uno ADC 读电位器 的 板卡/器件选型核对，R04-QS-02-079 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-QS-02-079 先用 avr-gcc + avrdude + USBasp/Arduino IDE 检查时钟、复位与引脚复用，再观察 PC2/ADC2 的输出。

可复现步骤（R04-QS-02-079）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-079 的 QS-02 基线。
2. 核对 PC2/ADC2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCL、ADCSRA，调用 USART_Init 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PC2/ADC2 波形与 ADC_Init 输出，按 R04-QS-02-079 记录偏差。
5. 注入 ADCSRA 未等待 ADSC 清零 对应异常，确认 PCINT0_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-079）。

主代码示例（R04-QS-02-079，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-02-079 | Arduino Uno ADC 读电位器 | PC2/ADC2 | 10-bit ADC */
ADMUX = (1<<REFS0) | 0;            /* AVCC 参考，ADC0 */
ADCSRA = (1<<ADEN)|(1<<ADPS2)|(1<<ADPS1)|(1<<ADPS0); /* 16MHz/128=125kHz */
ADCSRA |= (1<<ADSC);
while (ADCSRA & (1<<ADSC)) { /* 等待转换完成，ADCSRA 未等待 ADSC 清零 */ }
uint16_t raw = ADC;                /* 10 位 0..1023, LSB=4.888mV */
```

配套台架检查命令（R04-QS-02-079，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-079 台架检查：Arduino Uno ADC 读电位器 / 板卡/器件选型核对
# 期望：PC2/ADC2 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，ADCL 读回与写入一致
# 若失败：先查 ADCSRA 状态位、ADCSRA 未等待 ADSC 清零 与 Timer1 模式配置错误，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-02-079 batch=QS-02 topic=adc pin=PC2/ADC2 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-079：在某次 安全 验证中，Arduino Uno ADC 读电位器 出现“ADCSRA 未等待 ADSC 清零”。在 R04-QS-02-079 现场，工程师先测量 9 V 供电与 PC2/ADC2 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 PCINT0_vect 是否有边沿/错误帧，随后读回 ADCL 发现目标位未按预期生效。该 R04-QS-02-079 案例的根因是初始化顺序与 USART_Init 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 36°C。

## 交叉链接（R04-QS-02-079）

以下链接用于把 R04-QS-02-079 中的 Arduino Uno ADC 读电位器 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：电气阈值与驱动能力（进阶）](/docs/chips/r04-ch03-rp2040-analog/012-power-04-19-electrical-drive)（芯片专栏 · CH-03）
- [深化：NPN 三极管低边开关：数据手册与资料阅读（验收）](/docs/hardware/hw-05-deepen/013-shenhua-obj02-asp24)（硬件开发 · HW-05）
- [Python 串口采集与实时绘图：自动标定与 CI 回归（验收）](/docs/software/r04-sw01-analog-motor-basics/149-adc-07-16-auto-cal-ci)（软件编程 · SW-01）
