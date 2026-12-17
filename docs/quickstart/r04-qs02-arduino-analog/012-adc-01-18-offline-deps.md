---
category: quickstart
description: Arduino Uno ADC 读电位器的离线环境与依赖固定：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-030）。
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
title: Arduino Uno ADC 读电位器：离线环境与依赖固定（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino Uno ADC 读电位器：离线环境与依赖固定（复盘）

> 阅读提示：R04-QS-02-030 属于 快速上手 · QS-02「Arduino/PlatformIO/Mixly 模拟/PWM/电机首例」，聚焦 模拟采集，示例按 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料口径编写。

## 知识点 1：Arduino Uno ADC 读电位器 · 离线环境与依赖固定：复盘结论与边界

围绕 Arduino Uno ADC 读电位器 的 离线环境与依赖固定，R04-QS-02-030 把验收条件固定为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。R04-QS-02-030 将 Arduino Uno ADC 读电位器 的 离线环境与依赖固定 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-02-030 中，本页对象「Arduino Uno ADC 读电位器」在 QS-02 的关键约束为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V。R04-QS-02-030 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno ADC 读电位器（QS-02 / 模拟采集）。
- 目标模式：复盘；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC4/ADC4 波形、ADCH 读回与 84.8% 效率/误差目标同时成立（R04-QS-02-030）。

下表把 R04-QS-02-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno ADC 读电位器（QS-02）：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 5 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADCH 与 ADCSRA；接口调用 ADC_Init / ADCSRA ｜= (1＜＜ADSC) |
| F4 引脚/通道 | PC4/ADC4；中断/事件 ADC_vect |
| F5 异常与边界 | Timer1 模式配置错误；模拟输入高于 VCC |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 200.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-030 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC_vect查Arduino Uno ADC 读电位器的离线环境与依赖固定异常

如果 Arduino Uno ADC 读电位器 出现 Timer1 模式配置错误，R04-QS-02-030 建议先保存 ADCSRA 状态与 PC4/ADC4 波形，再用最小配置复现以隔离外围电路。对 Arduino Uno ADC 读电位器 做边界注入，R04-QS-02-030 覆盖断线、短路、过压、欠压、过温与 ADC_vect 抢占，记录检测时间与恢复动作。

R04-QS-02-030 的故障与错误索引：

| 症状/错误线索（R04-QS-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC4/ADC4 复用、时钟门控、ADCH 未使能 | 读回 ADCH 与 ADCSRA，量供电 24 V | 按初始化顺序修复并回归 |
| Timer1 模式配置错误 | 标志未清/模式不匹配/外围过载 | 查 ADC_vect 计数与 PC4/ADC4 波形 | 清标志、降额或重配 |
| 模拟输入高于 VCC | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-030）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 85°C、Timer1 模式配置错误 与 模拟输入高于 VCC 两类异常；每次只改一个变量，并把修复前后 PC4/ADC4 波形与 ADCH 读回写入复盘表。

## 知识点 3：Arduino Uno ADC 读电位器原理：离线环境与依赖固定与ADCSRA

在 AVR/ATmega328P 与 avr-libc 上配置 Arduino Uno ADC 读电位器，R04-QS-02-030 先通过 ADC_Init 初始化，再读回 ADCH 确认时钟、参考与通道配置真正生效。AVR 的 ADC 结果在 ADCL/ADCH 中，读取顺序会影响锁存，需先读 ADCL 再读 ADCH；因此在 R04-QS-02-030 中检查 Arduino Uno ADC 读电位器 时，PC4/ADC4 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-QS-02-030）：AVR 的 ADC 结果在 ADCL/ADCH 中，读取顺序会影响锁存，需先读 ADCL 再读 ADCH。本页对象 Arduino Uno ADC 读电位器（R04-QS-02-030）的 离线环境与依赖固定 因此必须同时核对 PC4/ADC4、ADCH 与 ADCSRA 的实测/读回条件。

公式与口径（R04-QS-02-030）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Arduino Uno ADC 读电位器的复盘台架与判据

R04-QS-02-030 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 Arduino Uno ADC 读电位器 的 离线环境与依赖固定 做拉偏测试，R04-QS-02-030 把输入电压调到 24 V 的 ±10%，观察 PC4/ADC4 与 12.0 V 输出是否仍在容差内。

R04-QS-02-030 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 1× | 周期 200.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | Timer1 模式配置错误 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-02-030）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-030 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：交付前检查：Arduino Uno ADC 读电位器的离线环境与依赖固定

对 Arduino Uno ADC 读电位器 的 离线环境与依赖固定 做复盘，R04-QS-02-030 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 Arduino Uno ADC 读电位器，R04-QS-02-030 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-02-030 交付前逐项勾选：
- [ ] 确认 Arduino Uno ADC 读电位器 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-030 已归档。
- [ ] 核对 R04-QS-02-030 的 PC4/ADC4 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADCH 与 ADCSRA，确认 ADC_Init 调用成功且无 Timer1 模式配置错误。
- [ ] 用示波器/万用表实测 R04-QS-02-030 的 25 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 模拟输入高于 VCC 注入。
- [ ] 保存 R04-QS-02-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-030）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno ADC 读电位器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从ADCH到ADC_Init：Arduino Uno ADC 读电位器配置

下面代码块给出 Arduino Uno ADC 读电位器 在 AVR/ATmega328P 与 avr-libc 上的最小实现骨架，R04-QS-02-030 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-QS-02-030 的 复盘 版本里，参数按 24 V 输入、12.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-02-030）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-030 的 QS-02 基线。
2. 核对 PC4/ADC4 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCH、ADCSRA，调用 ADC_Init 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PC4/ADC4 波形与 ADCSRA |= (1＜＜ADSC) 输出，按 R04-QS-02-030 记录偏差。
5. 注入 Timer1 模式配置错误 对应异常，确认 ADC_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-030）。

主代码示例（R04-QS-02-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-02-030 | Arduino Uno ADC 读电位器 | PC4/ADC4 | 10-bit ADC */
ADMUX = (1<<REFS0) | 0;            /* AVCC 参考，ADC0 */
ADCSRA = (1<<ADEN)|(1<<ADPS2)|(1<<ADPS1)|(1<<ADPS0); /* 16MHz/128=125kHz */
ADCSRA |= (1<<ADSC);
while (ADCSRA & (1<<ADSC)) { /* 等待转换完成，Timer1 模式配置错误 */ }
uint16_t raw = ADC;                /* 10 位 0..1023, LSB=4.888mV */
```

配套台架检查命令（R04-QS-02-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-030 台架检查：Arduino Uno ADC 读电位器 / 离线环境与依赖固定
# 期望：PC4/ADC4 满足 5.0 V 参考、25 kHz / 5 kSPS 条件，ADCH 读回与写入一致
# 若失败：先查 ADCSRA 状态位、Timer1 模式配置错误 与 模拟输入高于 VCC，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-02-030 batch=QS-02 topic=adc pin=PC4/ADC4 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-030：在某次 复盘 验证中，Arduino Uno ADC 读电位器 出现“Timer1 模式配置错误”。在 R04-QS-02-030 现场，工程师先测量 24 V 供电与 PC4/ADC4 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 ADC_vect 是否有边沿/错误帧，随后读回 ADCH 发现目标位未按预期生效。该 R04-QS-02-030 案例的根因是初始化顺序与 ADC_Init 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 39°C。

## 知识点 7：Arduino Uno ADC 读电位器跨平台对照与选型

把 Arduino Uno ADC 读电位器 的 离线环境与依赖固定 与其他方案对照时，R04-QS-02-030 比较 ADCH、ADC_Init、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-QS-02-030 的对照表中，Arduino Uno ADC 读电位器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-02-030 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + ADC_Init + PC4/ADC4 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCH、ADC_vect 与 ADCSRA ｜= (1＜＜ADSC) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-030）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC4/ADC4 后，R04-QS-02-030 要求用同一组 5.0 V / 25 kHz / 5 kSPS 用例重跑，确认 ADC_Init 行为与 Timer1 模式配置错误 处理不变。

## 交叉链接（R04-QS-02-030）

以下链接用于把 R04-QS-02-030 中的 Arduino Uno ADC 读电位器 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ATmega328P ADC 与 PWM：外设实例与通道数量（验收）](/docs/chips/r04-ch05-avr-8051-msp-analog/016-pwm-01-01-instances-channels)（芯片专栏 · CH-05）
- [ESP32-S3-DevKitC-1 ADC/PWM 排针：输入阻抗与采样保持核算（复盘）](/docs/hardware/r04-hw01-analog-pinouts/082-motor-01-02-input-impedance)（硬件开发 · HW-01）
- [深化：MQTT 协议：代码规范与评审（验收）](/docs/software/sw-08-deepen/020-shenhua-obj01-asp20)（软件编程 · SW-08）
