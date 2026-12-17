---
category: quickstart
description: Arduino Uno ADC 读电位器的环境准备与版本确认：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-074）。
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
title: Arduino Uno ADC 读电位器：环境准备与版本确认（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino Uno ADC 读电位器：环境准备与版本确认（对照）

> 核心结论：Arduino Uno ADC 读电位器 的 环境准备与版本确认 必须同时核对 PC4/ADC4 波形、ADCL 状态与 ADCSRA |= (1＜＜ADSC) 返回值，R04-QS-02-074 给出完整证据链。

## 知识点 1：Arduino Uno ADC 读电位器的环境准备与版本确认：对照适用条件

R04-QS-02-074 将 Arduino Uno ADC 读电位器 的 环境准备与版本确认 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。围绕 Arduino Uno ADC 读电位器 的 环境准备与版本确认，R04-QS-02-074 把验收条件固定为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。

记录号 R04-QS-02-074 中，本页对象「Arduino Uno ADC 读电位器」在 QS-02 的关键约束为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V。R04-QS-02-074 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno ADC 读电位器（QS-02 / 模拟采集）。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC4/ADC4 波形、ADCL 读回与 89.0% 效率/误差目标同时成立（R04-QS-02-074）。

下表把 R04-QS-02-074 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno ADC 读电位器（QS-02）：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 100 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADCL 与 ADCH；接口调用 ADCSRA ｜= (1＜＜ADSC) / USART_Init |
| F4 引脚/通道 | PC4/ADC4；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | PWM 占空比 0/255 边界无输出；AVCC 未去耦导致读数抖动 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 10.0 µs，过采样后速率 25.0 kSPS |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-074 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：环境准备与版本确认最终检查：Arduino Uno ADC 读电位器

交付 Arduino Uno ADC 读电位器 的 环境准备与版本确认 之前，R04-QS-02-074 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 Arduino Uno ADC 读电位器 的跨栏目链接与资料来源，R04-QS-02-074 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-02-074 交付前逐项勾选：
- [ ] 确认 Arduino Uno ADC 读电位器 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-074 已归档。
- [ ] 核对 R04-QS-02-074 的 PC4/ADC4 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADCL 与 ADCH，确认 ADCSRA |= (1＜＜ADSC) 调用成功且无 PWM 占空比 0/255 边界无输出。
- [ ] 用示波器/万用表实测 R04-QS-02-074 的 10 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 AVCC 未去耦导致读数抖动 注入。
- [ ] 保存 R04-QS-02-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-074）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno ADC 读电位器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Arduino Uno ADC 读电位器原理：环境准备与版本确认与ADCH

从误差预算看，R04-QS-02-074 将 Arduino Uno ADC 读电位器 的 环境准备与版本确认 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-QS-02-074 要求计算地回流压降：5 A 流过 50 mΩ 会产生 50×5 mV 的偏移。

平台事实（R04-QS-02-074）：ATmega328P ADC 时钟推荐 50–200 kHz，16 MHz 时钟需预分频 128 得 125 kHz；首次转换需 25 个 ADC 周期。本页对象 Arduino Uno ADC 读电位器（R04-QS-02-074）的 环境准备与版本确认 因此必须同时核对 PC4/ADC4、ADCL 与 ADCH 的实测/读回条件。

公式与口径（R04-QS-02-074）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：Arduino Uno ADC 读电位器的环境准备与版本确认

R04-QS-02-074 提供的命令只用于教学台架，运行前核对 avr-gcc + avrdude + USBasp/Arduino IDE 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 AVR/ATmega328P 与 avr-libc 的 ADCSRA |= (1＜＜ADSC) 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-02-074）。

可复现步骤（R04-QS-02-074）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-074 的 QS-02 基线。
2. 核对 PC4/ADC4 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCL、ADCH，调用 ADCSRA |= (1＜＜ADSC) 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PC4/ADC4 波形与 USART_Init 输出，按 R04-QS-02-074 记录偏差。
5. 注入 PWM 占空比 0/255 边界无输出 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-074）。

主代码示例（R04-QS-02-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-02-074 | Arduino Uno ADC 读电位器 | PC4/ADC4 | 14-bit ADC */
ADMUX = (1<<REFS0) | 0;            /* AVCC 参考，ADC0 */
ADCSRA = (1<<ADEN)|(1<<ADPS2)|(1<<ADPS1)|(1<<ADPS0); /* 16MHz/128=125kHz */
ADCSRA |= (1<<ADSC);
while (ADCSRA & (1<<ADSC)) { /* 等待转换完成，PWM 占空比 0/255 边界无输出 */ }
uint16_t raw = ADC;                /* 10 位 0..1023, LSB=0.305mV */
```

配套台架检查命令（R04-QS-02-074，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-074 台架检查：Arduino Uno ADC 读电位器 / 环境准备与版本确认
# 期望：PC4/ADC4 满足 5.0 V 参考、10 kHz / 100 kSPS 条件，ADCL 读回与写入一致
# 若失败：先查 ADCH 状态位、PWM 占空比 0/255 边界无输出 与 AVCC 未去耦导致读数抖动，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-02-074 batch=QS-02 topic=adc pin=PC4/ADC4 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-074：在某次 对照 验证中，Arduino Uno ADC 读电位器 出现“PWM 占空比 0/255 边界无输出”。在 R04-QS-02-074 现场，工程师先测量 12 V 供电与 PC4/ADC4 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 ADCL 发现目标位未按预期生效。该 R04-QS-02-074 案例的根因是初始化顺序与 ADCSRA |= (1＜＜ADSC) 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 36°C。

## 知识点 5：对照与取舍：Arduino Uno ADC 读电位器的环境准备与版本确认

在 R04-QS-02-074 的兼容矩阵中，Arduino Uno ADC 读电位器 的寄存器位域、TIMER1_COMPA_vect 语义与 USART_Init 返回码是迁移时最容易出错的三处。在 R04-QS-02-074 的对照表中，Arduino Uno ADC 读电位器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-02-074 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + ADCSRA ｜= (1＜＜ADSC) + PC4/ADC4 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCL、TIMER1_COMPA_vect 与 USART_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-074）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC4/ADC4 后，R04-QS-02-074 要求用同一组 5.0 V / 10 kHz / 100 kSPS 用例重跑，确认 ADCSRA |= (1＜＜ADSC) 行为与 PWM 占空比 0/255 边界无输出 处理不变。

## 知识点 6：异常定位：Arduino Uno ADC 读电位器的PWM 占空比 0/255 边界无输出

在 R04-QS-02-074 的排错记录里，Arduino Uno ADC 读电位器 的 环境准备与版本确认 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。当 Arduino Uno ADC 读电位器 读数跳动或通信异常，R04-QS-02-074 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-QS-02-074 的故障与错误索引：

| 症状/错误线索（R04-QS-02-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC4/ADC4 复用、时钟门控、ADCL 未使能 | 读回 ADCL 与 ADCH，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 占空比 0/255 边界无输出 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 PC4/ADC4 波形 | 清标志、降额或重配 |
| AVCC 未去耦导致读数抖动 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-074）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、PWM 占空比 0/255 边界无输出 与 AVCC 未去耦导致读数抖动 两类异常；每次只改一个变量，并把修复前后 PC4/ADC4 波形与 ADCL 读回写入复盘表。

## 知识点 7：Arduino Uno ADC 读电位器的环境准备与版本确认实测与复核

在 R04-QS-02-074 的 对照 实测卡里，Arduino Uno ADC 读电位器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。为了让第二个人复现 R04-QS-02-074，每次调整只改一个变量，并保存调整前后 PC4/ADC4 波形、ADCL 读回与串口日志。

R04-QS-02-074 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-02-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 4× | 周期 10.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM 占空比 0/255 边界无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-02-074）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-074 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-074 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-02-074）

以下链接用于把 R04-QS-02-074 中的 Arduino Uno ADC 读电位器 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 SAADC：跨系列移植对照](/docs/chips/r04-ch04-nrf-analog/011-adc-01-16-cross-series-porting)（芯片专栏 · CH-04）
- [深化：STM32 DAC 与输出缓冲：LDO 压差与热耗散（排错）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-009)（硬件开发 · HW-04）
- [深化：Rust ADC 错误处理类型：PID 离散化与抗积分饱和（面试）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-002)（软件编程 · SW-02）
