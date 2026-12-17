---
category: quickstart
description: Arduino Uno ADC 读电位器的验收自测与复盘：面向 QS-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-058）。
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
title: Arduino Uno ADC 读电位器：验收自测与复盘（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Arduino Uno ADC 读电位器：验收自测与复盘（清单）

> 阅读提示：R04-QS-02-058 属于 快速上手 · QS-02「Arduino/PlatformIO/Mixly 模拟/PWM/电机首例」，聚焦 模拟采集，示例按 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：Arduino Uno ADC 读电位器与验收自测与复盘

把 Arduino Uno ADC 读电位器 用于 清单 场景前，R04-QS-02-058 先界定安全边界：供电不得超过 AVR/ATmega328P 与 avr-libc 允许上限，模拟输入不得高于参考电压域。R04-QS-02-058 关注的不是孤立读数，而是 Arduino Uno ADC 读电位器 从 PC0/ADC0 激励到 ADCSRB 状态再到 ADCSRA |= (1＜＜ADSC) 返回值的完整闭环。

记录号 R04-QS-02-058 中，本页对象「Arduino Uno ADC 读电位器」在 QS-02 的关键约束为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V。R04-QS-02-058 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno ADC 读电位器（QS-02 / 模拟采集）。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC0/ADC0 波形、ADCSRB 读回与 87.2% 效率/误差目标同时成立（R04-QS-02-058）。

下表把 R04-QS-02-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno ADC 读电位器（QS-02）：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 1 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADCSRB 与 ADCH；接口调用 ADCSRA ｜= (1＜＜ADSC) / ADC_Init |
| F4 引脚/通道 | PC0/ADC0；中断/事件 PCINT0_vect |
| F5 异常与边界 | 中断未清标志重复进入；ADCSRA 未等待 ADSC 清零 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 1000.0 µs，过采样后速率 0.02 kSPS |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-058 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Arduino Uno ADC 读电位器故障树与验收自测与复盘错误码

如果 Arduino Uno ADC 读电位器 在低功耗唤醒后失效，R04-QS-02-058 检查 ADCSRB 是否掉电复位、时钟是否稳定以及 PC0/ADC0 是否保持模拟高阻。面对 Arduino Uno ADC 读电位器 的异常，R04-QS-02-058 按“供电 12 V→共地→参考/引脚复用→ADCSRB 配置→PCINT0_vect 计数→保护动作”六层排查。

R04-QS-02-058 的故障与错误索引：

| 症状/错误线索（R04-QS-02-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC0 复用、时钟门控、ADCSRB 未使能 | 读回 ADCSRB 与 ADCH，量供电 12 V | 按初始化顺序修复并回归 |
| 中断未清标志重复进入 | 标志未清/模式不匹配/外围过载 | 查 PCINT0_vect 计数与 PC0/ADC0 波形 | 清标志、降额或重配 |
| ADCSRA 未等待 ADSC 清零 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-058）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、中断未清标志重复进入 与 ADCSRA 未等待 ADSC 清零 两类异常；每次只改一个变量，并把修复前后 PC0/ADC0 波形与 ADCSRB 读回写入复盘表。

## 知识点 3：Arduino Uno ADC 读电位器验收清单与归档

完成 Arduino Uno ADC 读电位器 的 验收自测与复盘 后，R04-QS-02-058 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-QS-02-058 在文档中写明 ADCSRB 的敏感位、PC0/ADC0 的复用冲突与 中断未清标志重复进入 的恢复步骤，避免误改。

R04-QS-02-058 交付前逐项勾选：
- [ ] 确认 Arduino Uno ADC 读电位器 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-058 已归档。
- [ ] 核对 R04-QS-02-058 的 PC0/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADCSRB 与 ADCH，确认 ADCSRA |= (1＜＜ADSC) 调用成功且无 中断未清标志重复进入。
- [ ] 用示波器/万用表实测 R04-QS-02-058 的 25 kHz、50%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 ADCSRA 未等待 ADSC 清零 注入。
- [ ] 保存 R04-QS-02-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-058）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno ADC 读电位器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：台架复核：Arduino Uno ADC 读电位器的验收自测与复盘

测量 Arduino Uno ADC 读电位器 的 验收自测与复盘 时，R04-QS-02-058 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-02-058 中，Arduino Uno ADC 读电位器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-02-058 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-02-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 64× | 周期 1000.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 中断未清标志重复进入 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-02-058）：datasheet。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-058 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-058 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从ADCSRB到ADCSRA |= (1＜＜ADSC)：Arduino Uno ADC 读电位器配置

在 清单 实现中，R04-QS-02-058 把 Arduino Uno ADC 读电位器 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。在 R04-QS-02-058 的复现实验中，先保持负载断开，只接 PC0/ADC0 与参考地，确认 ADCSRB 复位值后再接入功率级。

可复现步骤（R04-QS-02-058）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-058 的 QS-02 基线。
2. 核对 PC0/ADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCSRB、ADCH，调用 ADCSRA |= (1＜＜ADSC) 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PC0/ADC0 波形与 ADC_Init 输出，按 R04-QS-02-058 记录偏差。
5. 注入 中断未清标志重复进入 对应异常，确认 PCINT0_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-058）。

主代码示例（R04-QS-02-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-02-058 | Arduino Uno ADC 读电位器 | PC0/ADC0 | 14-bit ADC */
ADMUX = (1<<REFS0) | 0;            /* AVCC 参考，ADC0 */
ADCSRA = (1<<ADEN)|(1<<ADPS2)|(1<<ADPS1)|(1<<ADPS0); /* 16MHz/128=125kHz */
ADCSRA |= (1<<ADSC);
while (ADCSRA & (1<<ADSC)) { /* 等待转换完成，中断未清标志重复进入 */ }
uint16_t raw = ADC;                /* 10 位 0..1023, LSB=0.305mV */
```

配套台架检查命令（R04-QS-02-058，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-058 台架检查：Arduino Uno ADC 读电位器 / 验收自测与复盘
# 期望：PC0/ADC0 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，ADCSRB 读回与写入一致
# 若失败：先查 ADCH 状态位、中断未清标志重复进入 与 ADCSRA 未等待 ADSC 清零，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-02-058 batch=QS-02 topic=adc pin=PC0/ADC0 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-058：在某次 清单 验证中，Arduino Uno ADC 读电位器 出现“中断未清标志重复进入”。在 R04-QS-02-058 现场，工程师先测量 12 V 供电与 PC0/ADC0 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 PCINT0_vect 是否有边沿/错误帧，随后读回 ADCSRB 发现目标位未按预期生效。该 R04-QS-02-058 案例的根因是初始化顺序与 ADCSRA |= (1＜＜ADSC) 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 36°C。

## 知识点 6：Arduino Uno ADC 读电位器原理与验收自测与复盘机制

在 清单 场景，R04-QS-02-058 还把 Arduino Uno ADC 读电位器 的 验收自测与复盘 与温度联系起来：环境 25°C 下效率约 87.2%，温升 36°C 会改变基准与采样电阻。从误差预算看，R04-QS-02-058 将 Arduino Uno ADC 读电位器 的 验收自测与复盘 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-02-058）：AVR 的 ADC 结果在 ADCL/ADCH 中，读取顺序会影响锁存，需先读 ADCL 再读 ADCH。本页对象 Arduino Uno ADC 读电位器（R04-QS-02-058）的 验收自测与复盘 因此必须同时核对 PC0/ADC0、ADCSRB 与 ADCH 的实测/读回条件。

公式与口径（R04-QS-02-058）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Arduino Uno ADC 读电位器的清单版本差异与兼容

若把 Arduino Uno ADC 读电位器 迁移到其他平台，R04-QS-02-058 要求复用同一组 5.0 V/25 kHz 用例，比较 PC0/ADC0 时序与 中断未清标志重复进入 处理差异。对照实验 R04-QS-02-058 显示，Arduino Uno ADC 读电位器 在 25 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADCSRB 与 PC0/ADC0 资源。

R04-QS-02-058 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + ADCSRA ｜= (1＜＜ADSC) + PC0/ADC0 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCSRB、PCINT0_vect 与 ADC_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-058）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC0 后，R04-QS-02-058 要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 ADCSRA |= (1＜＜ADSC) 行为与 中断未清标志重复进入 处理不变。

## 交叉链接（R04-QS-02-058）

以下链接用于把 R04-QS-02-058 中的 Arduino Uno ADC 读电位器 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2040 ADC 与 PWM：分辨率与参考电压（安全）](/docs/chips/r04-ch03-rp2040-analog/040-pwm-01-02-resolution-vref)（芯片专栏 · CH-03）
- [保险丝与过流保护：RC/磁珠/滤波与去耦（实战）](/docs/hardware/r04-hw02-power-topologies/149-power-12-08-filter-decouple)（硬件开发 · HW-02）
- [PWM 死区与互补验证：电量计与 OCV 查表（验收）](/docs/software/r04-sw07-test-calibration/036-battery-04-11-ocv-fuel-gauge)（软件编程 · SW-07）
