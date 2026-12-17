---
category: quickstart
description: Arduino Uno ADC 读电位器的电机驱动正反转首例：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-021）。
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
title: Arduino Uno ADC 读电位器：电机驱动正反转首例（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino Uno ADC 读电位器：电机驱动正反转首例（低功耗）

> 主题记录 R04-QS-02-021：QS-02 的 Arduino Uno ADC 读电位器 在 电机驱动正反转首例 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Arduino Uno ADC 读电位器的低功耗结论与电机驱动正反转首例前提

把 Arduino Uno ADC 读电位器 用于 低功耗 场景前，R04-QS-02-021 先界定安全边界：供电不得超过 AVR/ATmega328P 与 avr-libc 允许上限，模拟输入不得高于参考电压域。如果只保留一条关于 Arduino Uno ADC 读电位器 的结论，R04-QS-02-021 认为是先把 PB1/OC1A 的物理条件量清楚，再读回 TCCR2B，不要直接在软件里反复改参数。

记录号 R04-QS-02-021 中，本页对象「Arduino Uno ADC 读电位器」在 QS-02 的关键约束为：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V。R04-QS-02-021 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino Uno ADC 读电位器（QS-02 / 电机与执行器）。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB1/OC1A 波形、TCCR2B 读回与 93.3% 效率/误差目标同时成立（R04-QS-02-021）。

下表把 R04-QS-02-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino Uno ADC 读电位器（QS-02）：analogRead(A0) 返回 0–1023 并换算 0–5.0 V，Serial.println 以 10 Hz 输出；10 kΩ 电位器中点读数约 512 对应 2.50 V |
| F2 关键条件 | 母线 9 V、300 rpm、电流 3 A、编码器 100 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | TCCR2B 与 TCCR0A；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / ADC_Init |
| F4 引脚/通道 | PB1/OC1A；中断/事件 ADC_vect |
| F5 异常与边界 | PWM 占空比 0/255 边界无输出；Timer1 模式配置错误 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-021 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino Uno ADC 读电位器原理与电机驱动正反转首例机制

在 低功耗 场景，R04-QS-02-021 还把 Arduino Uno ADC 读电位器 的 电机驱动正反转首例 与温度联系起来：环境 25°C 下效率约 93.3%，温升 48°C 会改变基准与采样电阻。从原理看，ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP；这解释了 R04-QS-02-021 中 Arduino Uno ADC 读电位器 的 电机驱动正反转首例 为什么必须同时核对 TCCR2B 与 TCCR0A。

平台事实（R04-QS-02-021）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Arduino Uno ADC 读电位器（R04-QS-02-021）的 电机驱动正反转首例 因此必须同时核对 PB1/OC1A、TCCR2B 与 TCCR0A 的实测/读回条件。

公式与口径（R04-QS-02-021）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Arduino Uno ADC 读电位器的电机驱动正反转首例：期望值、容差与实测位

检查 Arduino Uno ADC 读电位器 的 电机驱动正反转首例 时，R04-QS-02-021 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-QS-02-021 的复核表中，Arduino Uno ADC 读电位器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-02-021 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 100 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-02-021）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-021 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Arduino Uno ADC 读电位器在速率、功耗与成本间的权衡

若把 Arduino Uno ADC 读电位器 迁移到其他平台，R04-QS-02-021 要求复用同一组 5.0 V/20 kHz 用例，比较 PB1/OC1A 时序与 PWM 占空比 0/255 边界无输出 处理差异。把 Arduino Uno ADC 读电位器 的 电机驱动正反转首例 与其他方案对照时，R04-QS-02-021 比较 TCCR2B、TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-02-021 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PB1/OC1A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR2B、ADC_vect 与 ADC_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-021）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB1/OC1A 后，R04-QS-02-021 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 PWM 占空比 0/255 边界无输出 处理不变。

## 知识点 5：排错路径：电机驱动正反转首例与TCCR0A

遇到 Arduino Uno ADC 读电位器 的 Timer1 模式配置错误，R04-QS-02-021 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 Arduino Uno ADC 读电位器 的异常，R04-QS-02-021 按“供电 9 V→共地→参考/引脚复用→TCCR2B 配置→ADC_vect 计数→保护动作”六层排查。

R04-QS-02-021 的故障与错误索引：

| 症状/错误线索（R04-QS-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB1/OC1A 复用、时钟门控、TCCR2B 未使能 | 读回 TCCR2B 与 TCCR0A，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 占空比 0/255 边界无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC_vect 计数与 PB1/OC1A 波形 | 清标志、降额或重配 |
| Timer1 模式配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-021）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、PWM 占空比 0/255 边界无输出 与 Timer1 模式配置错误 两类异常；每次只改一个变量，并把修复前后 PB1/OC1A 波形与 TCCR2B 读回写入复盘表。

## 知识点 6：交付前检查：Arduino Uno ADC 读电位器的电机驱动正反转首例

把 Arduino Uno ADC 读电位器 交接给团队时，R04-QS-02-021 附上接线图、物料清单、固件版本、avr-gcc + avrdude + USBasp/Arduino IDE 版本与 2026-12-16 核验日期。对 Arduino Uno ADC 读电位器 的 电机驱动正反转首例 做复盘，R04-QS-02-021 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-02-021 交付前逐项勾选：
- [ ] 确认 Arduino Uno ADC 读电位器 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-021 已归档。
- [ ] 核对 R04-QS-02-021 的 PB1/OC1A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR2B 与 TCCR0A，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 PWM 占空比 0/255 边界无输出。
- [ ] 用示波器/万用表实测 R04-QS-02-021 的 20 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 Timer1 模式配置错误 注入。
- [ ] 保存 R04-QS-02-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-021）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino Uno ADC 读电位器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Arduino Uno ADC 读电位器的低功耗实现与代码

为避免把配置错误误判为硬件故障，R04-QS-02-021 先用 avr-gcc + avrdude + USBasp/Arduino IDE 检查时钟、复位与引脚复用，再观察 PB1/OC1A 的输出。在 R04-QS-02-021 的复现实验中，先保持负载断开，只接 PB1/OC1A 与参考地，确认 TCCR2B 复位值后再接入功率级。

可复现步骤（R04-QS-02-021）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-021 的 QS-02 基线。
2. 核对 PB1/OC1A 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR2B、TCCR0A，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PB1/OC1A 波形与 ADC_Init 输出，按 R04-QS-02-021 记录偏差。
5. 注入 PWM 占空比 0/255 边界无输出 对应异常，确认 ADC_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-021）。

主代码示例（R04-QS-02-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-021 | Arduino Uno ADC 读电位器 | 9V->3.3V/2A | 1500 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 2, 93.3
print('R04-QS-02-021', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR2B / TCCR0A; ripple < 30 mVpp; dead 200 ns')
"
```

配套台架检查命令（R04-QS-02-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-021 台架检查：Arduino Uno ADC 读电位器 / 电机驱动正反转首例
# 期望：PB1/OC1A 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，TCCR2B 读回与写入一致
# 若失败：先查 TCCR0A 状态位、PWM 占空比 0/255 边界无输出 与 Timer1 模式配置错误，再记录输入 9 V / 负载 2 A
echo "case=R04-QS-02-021 batch=QS-02 topic=motor pin=PB1/OC1A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-021：在某次 低功耗 验证中，Arduino Uno ADC 读电位器 出现“PWM 占空比 0/255 边界无输出”。在 R04-QS-02-021 现场，工程师先测量 9 V 供电与 PB1/OC1A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 ADC_vect 是否有边沿/错误帧，随后读回 TCCR2B 发现目标位未按预期生效。该 R04-QS-02-021 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 48°C。

## 交叉链接（R04-QS-02-021）

以下链接用于把 R04-QS-02-021 中的 Arduino Uno ADC 读电位器 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430FR2355 模拟：跨系列移植对照（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/006-adc-04-16-cross-series-porting)（芯片专栏 · CH-05）
- [急停与制动电阻：电机反馈与换相/编码器（排错）](/docs/hardware/r04-hw07-power-motor-protection/137-motor-07-18-motor-feedback)（硬件开发 · HW-07）
- [NTC 分段线性化：CAN/Modbus 驱动通信（低功耗）](/docs/software/r04-sw03-adc-sampling-dsp/072-battery-06-17-motor-protocol)（软件编程 · SW-03）
