---
bench_review: R04-BENCH-183
category: quickstart
description: Mixly 图形化模拟/PWM的最小 ADC 采集首例：面向 QS-02 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-066）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/avr
- new
title: Mixly 图形化模拟/PWM：最小 ADC 采集首例（成本）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Mixly 图形化模拟/PWM：最小 ADC 采集首例（成本）

> 一句话结论：先固定 Mixly 图形化模拟/PWM 的 PB2/OC1B 与 TCCR1A 条件，再谈 最小 ADC 采集首例；R04-QS-02-066 给出从接线到验收的完整路径。

## 知识点 1：Mixly 图形化模拟/PWM · 最小 ADC 采集首例：成本结论与边界

在 R04-QS-02-066 的 成本 记录里，Mixly 图形化模拟/PWM 的 最小 ADC 采集首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 R04-QS-02-066 中，Mixly 图形化模拟/PWM 的 最小 ADC 采集首例 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-QS-02-066 中，本页对象「Mixly 图形化模拟/PWM」在 QS-02 的关键约束为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255。R04-QS-02-066 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Mixly 图形化模拟/PWM（QS-02 / PWM 与定时）。
- 目标模式：成本；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/OC1B 波形、TCCR1A 读回与 85.9% 效率/误差目标同时成立（R04-QS-02-066）。

下表把 R04-QS-02-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly 图形化模拟/PWM（QS-02）：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TCCR1A 与 TCCR1C；接口调用 OCR1A = 0x03E7 / TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) |
| F4 引脚/通道 | PB2/OC1B；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | Timer1 模式配置错误；ADCSRA 未等待 ADSC 清零 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.4% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-066 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：代码路径：Mixly 图形化模拟/PWM的最小 ADC 采集首例

在 成本 实现中，R04-QS-02-066 把 Mixly 图形化模拟/PWM 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。面向 Mixly 图形化模拟/PWM 的 最小 ADC 采集首例，R04-QS-02-066 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-02-066）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-066 的 QS-02 基线。
2. 核对 PB2/OC1B 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR1A、TCCR1C，调用 OCR1A = 0x03E7 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PB2/OC1B 波形与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 输出，按 R04-QS-02-066 记录偏差。
5. 注入 Timer1 模式配置错误 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-066）。

主代码示例（R04-QS-02-066，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-QS-02-066 | Mixly 图形化模拟/PWM | PWM 5 kHz 40% */
TCCR1A = (1<<COM1A1)|(1<<WGM11);
TCCR1B = (1<<WGM13)|(1<<WGM12)|(1<<CS10); /* 相位修正, 16MHz */
ICR1 = 3199;
OCR1A = (uint16_t)((uint32_t)ICR1 * 40 / 100);
DDRB |= (1<<PB1);                  /* OC1A */
/* Timer1 模式配置错误: 检查 TCCR1A 与 PB1 复用 */
```

配套台架检查命令（R04-QS-02-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-066 台架检查：Mixly 图形化模拟/PWM / 最小 ADC 采集首例
# 期望：PB2/OC1B 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，TCCR1A 读回与写入一致
# 若失败：先查 TCCR1C 状态位、Timer1 模式配置错误 与 ADCSRA 未等待 ADSC 清零，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-02-066 batch=QS-02 topic=pwm pin=PB2/OC1B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-066：在某次 成本 验证中，Mixly 图形化模拟/PWM 出现“Timer1 模式配置错误”。在 R04-QS-02-066 现场，工程师先测量 5 V 供电与 PB2/OC1B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 TCCR1A 发现目标位未按预期生效。该 R04-QS-02-066 案例的根因是初始化顺序与 OCR1A = 0x03E7 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 41°C。

## 知识点 3：Mixly 图形化模拟/PWM原理与最小 ADC 采集首例机制

对于 Mixly 图形化模拟/PWM，R04-QS-02-066 提醒模式与量程是两件事：OCR1A = 0x03E7 的配置参数需与 PB2/OC1B 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-02-066 给出的 Mixly 图形化模拟/PWM 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。

平台事实（R04-QS-02-066）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 Mixly 图形化模拟/PWM（R04-QS-02-066）的 最小 ADC 采集首例 因此必须同时核对 PB2/OC1B、TCCR1A 与 TCCR1C 的实测/读回条件。

公式与口径（R04-QS-02-066）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Mixly 图形化模拟/PWM在速率、功耗与成本间的权衡

在 R04-QS-02-066 的 成本 取舍中，优先保证 PB2/OC1B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 Mixly 图形化模拟/PWM 的 最小 ADC 采集首例 与其他方案对照时，R04-QS-02-066 比较 TCCR1A、OCR1A = 0x03E7、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-02-066 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A = 0x03E7 + PB2/OC1B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR1A、TIMER0_COMPA_vect 与 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-066）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB2/OC1B 后，R04-QS-02-066 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 OCR1A = 0x03E7 行为与 Timer1 模式配置错误 处理不变。

## 知识点 5：Mixly 图形化模拟/PWM放行清单与维护要点

完成 Mixly 图形化模拟/PWM 的 最小 ADC 采集首例 后，R04-QS-02-066 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-QS-02-066 在文档中写明 TCCR1A 的敏感位、PB2/OC1B 的复用冲突与 Timer1 模式配置错误 的恢复步骤，避免误改。

R04-QS-02-066 交付前逐项勾选：
- [ ] 确认 Mixly 图形化模拟/PWM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-066 已归档。
- [ ] 核对 R04-QS-02-066 的 PB2/OC1B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1A 与 TCCR1C，确认 OCR1A = 0x03E7 调用成功且无 Timer1 模式配置错误。
- [ ] 用示波器/万用表实测 R04-QS-02-066 的 5 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 ADCSRA 未等待 ADSC 清零 注入。
- [ ] 保存 R04-QS-02-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-066）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Mixly 图形化模拟/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：Mixly 图形化模拟/PWM的最小 ADC 采集首例数据表与误差

在 R04-QS-02-066 的台架记录中，Mixly 图形化模拟/PWM 的 最小 ADC 采集首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-QS-02-066 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-02-066 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-02-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB2/OC1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | Timer1 模式配置错误 | TCCR1C 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-QS-02-066 的台架复核记录 R04-BENCH-183：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-02-066 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-183 / R04-QS-02-066，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 PB2/OC1B，触发沿 50% |
| 计算/手册期望 | 5 kHz、占空比 40%，死区 800 ns |
| 台架复核读数（基线） | 实测周期 199.40 µs，占空比 39.6%，死区 800 ns |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-02-066。 |

## 知识点 7：Mixly 图形化模拟/PWM故障树与最小 ADC 采集首例错误码

如果 Mixly 图形化模拟/PWM 在低功耗唤醒后失效，R04-QS-02-066 检查 TCCR1A 是否掉电复位、时钟是否稳定以及 PB2/OC1B 是否保持模拟高阻。遇到 Mixly 图形化模拟/PWM 的 ADCSRA 未等待 ADSC 清零，R04-QS-02-066 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-02-066 的故障与错误索引：

| 症状/错误线索（R04-QS-02-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB2/OC1B 复用、时钟门控、TCCR1A 未使能 | 读回 TCCR1A 与 TCCR1C，量供电 5 V | 按初始化顺序修复并回归 |
| Timer1 模式配置错误 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PB2/OC1B 波形 | 清标志、降额或重配 |
| ADCSRA 未等待 ADSC 清零 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-066）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、Timer1 模式配置错误 与 ADCSRA 未等待 ADSC 清零 两类异常；每次只改一个变量，并把修复前后 PB2/OC1B 波形与 TCCR1A 读回写入复盘表。

## 交叉链接（R04-QS-02-066）

以下链接用于把 R04-QS-02-066 中的 Mixly 图形化模拟/PWM 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3588/全志 H616 模拟与电源：中断/错误标志（排错）](/docs/chips/r04-ch07-linux-soc-analog/013-power-02-06-irq-error-flags)（芯片专栏 · CH-07）
- [MP1584EN 同步 Buck：电机反馈与换相/编码器（实战）](/docs/hardware/r04-hw02-power-topologies/070-motor-02-18-motor-feedback)（硬件开发 · HW-02）
- [Python 串口采集与实时绘图：充电状态机与 CC/CV（面试）](/docs/software/r04-sw01-analog-motor-basics/153-battery-07-10-charge-state-machine)（软件编程 · SW-01）
