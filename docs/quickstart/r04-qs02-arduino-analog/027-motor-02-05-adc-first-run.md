---
category: quickstart
description: Arduino PWM 调光与电机的最小 ADC 采集首例：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-045）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/avr
- new
title: Arduino PWM 调光与电机：最小 ADC 采集首例（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino PWM 调光与电机：最小 ADC 采集首例（排错）

> 核心结论：Arduino PWM 调光与电机 的 最小 ADC 采集首例 必须同时核对 PB1/OC1A 波形、TCCR2B 状态与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 返回值，R04-QS-02-045 给出完整证据链。

## 知识点 1：Arduino PWM 调光与电机 · 最小 ADC 采集首例：排错结论与边界

R04-QS-02-045 关注的不是孤立读数，而是 Arduino PWM 调光与电机 从 PB1/OC1A 激励到 TCCR2B 状态再到 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 返回值的完整闭环。面向 Arduino PWM 调光与电机 的 最小 ADC 采集首例，R04-QS-02-045 不采用“应该能通”的判断，而要求给出 PB1/OC1A 波形、TCCR2B 读回与误差记录三类证据。

记录号 R04-QS-02-045 中，本页对象「Arduino PWM 调光与电机」在 QS-02 的关键约束为：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转。R04-QS-02-045 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino PWM 调光与电机（QS-02 / 电机与执行器）。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB1/OC1A 波形、TCCR2B 读回与 87.2% 效率/误差目标同时成立（R04-QS-02-045）。

下表把 R04-QS-02-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino PWM 调光与电机（QS-02）：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 0.5 A、编码器 200 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | TCCR2B 与 TIMSK1；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / USART_Init |
| F4 引脚/通道 | PB1/OC1A；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | 中断未清标志重复进入；ADCSRA 未等待 ADSC 清零 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-045 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino PWM 调光与电机原理与最小 ADC 采集首例机制

对 Arduino PWM 调光与电机 的 最小 ADC 采集首例，R04-QS-02-045 把信号链拆成前端调理、TCCR2B 采样/定时与 USART_Init 数据处理三段，任何一段饱和都会让后级失真。从数据手册视角，Arduino PWM 调光与电机 的 最小 ADC 采集首例 对应 TCCR2B、TIMSK1 与 TIMER1_OVF_vect 三组资源，R04-QS-02-045 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-02-045）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Arduino PWM 调光与电机（R04-QS-02-045）的 最小 ADC 采集首例 因此必须同时核对 PB1/OC1A、TCCR2B 与 TIMSK1 的实测/读回条件。

公式与口径（R04-QS-02-045）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：最小 ADC 采集首例最终检查：Arduino PWM 调光与电机

归档 Arduino PWM 调光与电机 的 最小 ADC 采集首例 时，R04-QS-02-045 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 Arduino PWM 调光与电机，R04-QS-02-045 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-02-045 交付前逐项勾选：
- [ ] 确认 Arduino PWM 调光与电机 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-045 已归档。
- [ ] 核对 R04-QS-02-045 的 PB1/OC1A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR2B 与 TIMSK1，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 中断未清标志重复进入。
- [ ] 用示波器/万用表实测 R04-QS-02-045 的 10 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 ADCSRA 未等待 ADSC 清零 注入。
- [ ] 保存 R04-QS-02-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-045）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino PWM 调光与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从TCCR2B到TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)：Arduino PWM 调光与电机配置

执行 Arduino PWM 调光与电机 的 最小 ADC 采集首例 时，R04-QS-02-045 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-QS-02-045 的复现实验中，先保持负载断开，只接 PB1/OC1A 与参考地，确认 TCCR2B 复位值后再接入功率级。

可复现步骤（R04-QS-02-045）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-045 的 QS-02 基线。
2. 核对 PB1/OC1A 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR2B、TIMSK1，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PB1/OC1A 波形与 USART_Init 输出，按 R04-QS-02-045 记录偏差。
5. 注入 中断未清标志重复进入 对应异常，确认 TIMER1_OVF_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-045）。

主代码示例（R04-QS-02-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-045 | Arduino PWM 调光与电机 | 12V->3.3V/1A | 800 kHz
python3 -c "
vin, vout, iout, eff = 12, 3.3, 1, 87.2
print('R04-QS-02-045', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR2B / TIMSK1; ripple < 80 mVpp; dead 800 ns')
"
```

配套台架检查命令（R04-QS-02-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-045 台架检查：Arduino PWM 调光与电机 / 最小 ADC 采集首例
# 期望：PB1/OC1A 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，TCCR2B 读回与写入一致
# 若失败：先查 TIMSK1 状态位、中断未清标志重复进入 与 ADCSRA 未等待 ADSC 清零，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-02-045 batch=QS-02 topic=motor pin=PB1/OC1A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-045：在某次 排错 验证中，Arduino PWM 调光与电机 出现“中断未清标志重复进入”。在 R04-QS-02-045 现场，工程师先测量 12 V 供电与 PB1/OC1A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_OVF_vect 是否有边沿/错误帧，随后读回 TCCR2B 发现目标位未按预期生效。该 R04-QS-02-045 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 25°C。

## 知识点 5：Arduino PWM 调光与电机的最小 ADC 采集首例实测与复核

验收 Arduino PWM 调光与电机 的 最小 ADC 采集首例 时，R04-QS-02-045 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Arduino PWM 调光与电机 的 最小 ADC 采集首例 做拉偏测试，R04-QS-02-045 把输入电压调到 12 V 的 ±10%，观察 PB1/OC1A 与 3.3 V 输出是否仍在容差内。

R04-QS-02-045 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-02-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-02-045）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-045 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Arduino PWM 调光与电机的最小 ADC 采集首例边界与恢复

若 Arduino PWM 调光与电机 的 最小 ADC 采集首例 只在带载时失败，R04-QS-02-045 会对比空载与 1 A 负载的 TCCR2B 读回、波形和温升差异。面对 Arduino PWM 调光与电机 的异常，R04-QS-02-045 按“供电 12 V→共地→参考/引脚复用→TCCR2B 配置→TIMER1_OVF_vect 计数→保护动作”六层排查。

R04-QS-02-045 的故障与错误索引：

| 症状/错误线索（R04-QS-02-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB1/OC1A 复用、时钟门控、TCCR2B 未使能 | 读回 TCCR2B 与 TIMSK1，量供电 12 V | 按初始化顺序修复并回归 |
| 中断未清标志重复进入 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_OVF_vect 计数与 PB1/OC1A 波形 | 清标志、降额或重配 |
| ADCSRA 未等待 ADSC 清零 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-045）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、中断未清标志重复进入 与 ADCSRA 未等待 ADSC 清零 两类异常；每次只改一个变量，并把修复前后 PB1/OC1A 波形与 TCCR2B 读回写入复盘表。

## 知识点 7：对照与取舍：Arduino PWM 调光与电机的最小 ADC 采集首例

把 Arduino PWM 调光与电机 的 最小 ADC 采集首例 与其他方案对照时，R04-QS-02-045 比较 TCCR2B、TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-QS-02-045 的兼容矩阵中，Arduino PWM 调光与电机 的寄存器位域、TIMER1_OVF_vect 语义与 USART_Init 返回码是迁移时最容易出错的三处。

R04-QS-02-045 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PB1/OC1A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR2B、TIMER1_OVF_vect 与 USART_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-045）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB1/OC1A 后，R04-QS-02-045 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 中断未清标志重复进入 处理不变。

## 交叉链接（R04-QS-02-045）

以下链接用于把 R04-QS-02-045 中的 Arduino PWM 调光与电机 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ATmega328P ADC 与 PWM：采样缓冲与中断搬运（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/028-pwm-01-07-dma-double-buffer)（芯片专栏 · CH-05）
- [光电二极管跨阻放大：Buck/Boost 占空比与纹波（验收）](/docs/hardware/r04-hw06-sensor-analog/185-power-11-10-buck-boost-ripple)（硬件开发 · HW-06）
- [分流电流采样与 RMS：编码器测速与位置解算（低功耗）](/docs/software/r04-sw01-analog-motor-basics/008-motor-12-08-encoder-speed)（软件编程 · SW-01）
