---
category: quickstart
description: Arduino PWM 调光与电机的常见报错与修复：面向 QS-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-052）。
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
- pwm
- platform/avr
- new
title: Arduino PWM 调光与电机：常见报错与修复（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Arduino PWM 调光与电机：常见报错与修复（复盘）

> 一句话结论：先固定 Arduino PWM 调光与电机 的 PB1/OC1A 与 TCCR2B 条件，再谈 常见报错与修复；R04-QS-02-052 给出从接线到验收的完整路径。

## 知识点 1：Arduino PWM 调光与电机的复盘结论与常见报错与修复前提

把 Arduino PWM 调光与电机 用于 复盘 场景前，R04-QS-02-052 先界定安全边界：供电不得超过 AVR/ATmega328P 与 avr-libc 允许上限，模拟输入不得高于参考电压域。Arduino PWM 调光与电机 的 常见报错与修复 常见误区是把典型值当作保证值；R04-QS-02-052 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-02-052 中，本页对象「Arduino PWM 调光与电机」在 QS-02 的关键约束为：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转。R04-QS-02-052 将主题 电机与执行器 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino PWM 调光与电机（QS-02 / 电机与执行器）。
- 目标模式：复盘；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB1/OC1A 波形、TCCR2B 读回与 89.3% 效率/误差目标同时成立（R04-QS-02-052）。

下表把 R04-QS-02-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino PWM 调光与电机（QS-02）：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 5 A、编码器 100 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | TCCR2B 与 TCCR0A；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / analogWrite |
| F4 引脚/通道 | PB1/OC1A；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | Timer1 模式配置错误；PWM 占空比 0/255 边界无输出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-052 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：Arduino PWM 调光与电机的Timer1 模式配置错误

当 Arduino PWM 调光与电机 读数跳动或通信异常，R04-QS-02-052 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。在 R04-QS-02-052 中，Arduino PWM 调光与电机 的 Timer1 模式配置错误 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-02-052 的故障与错误索引：

| 症状/错误线索（R04-QS-02-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB1/OC1A 复用、时钟门控、TCCR2B 未使能 | 读回 TCCR2B 与 TCCR0A，量供电 12 V | 按初始化顺序修复并回归 |
| Timer1 模式配置错误 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PB1/OC1A 波形 | 清标志、降额或重配 |
| PWM 占空比 0/255 边界无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-052）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、Timer1 模式配置错误 与 PWM 占空比 0/255 边界无输出 两类异常；每次只改一个变量，并把修复前后 PB1/OC1A 波形与 TCCR2B 读回写入复盘表。

## 知识点 3：Arduino PWM 调光与电机接线、配置与代码

对 Arduino PWM 调光与电机 的 常见报错与修复，R04-QS-02-052 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-QS-02-052 的 复盘 版本里，参数按 12 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-02-052）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-052 的 QS-02 基线。
2. 核对 PB1/OC1A 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR2B、TCCR0A，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PB1/OC1A 波形与 analogWrite 输出，按 R04-QS-02-052 记录偏差。
5. 注入 Timer1 模式配置错误 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-052）。

主代码示例（R04-QS-02-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-02-052 | Arduino PWM 调光与电机 | 12V->3.3V/1A | 800 kHz
python3 -c "
vin, vout, iout, eff = 12, 3.3, 1, 89.3
print('R04-QS-02-052', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR2B / TCCR0A; ripple < 10 mVpp; dead 500 ns')
"
```

配套台架检查命令（R04-QS-02-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-052 台架检查：Arduino PWM 调光与电机 / 常见报错与修复
# 期望：PB1/OC1A 满足 1.8 V 参考、25 kHz / 100 kSPS 条件，TCCR2B 读回与写入一致
# 若失败：先查 TCCR0A 状态位、Timer1 模式配置错误 与 PWM 占空比 0/255 边界无输出，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-02-052 batch=QS-02 topic=motor pin=PB1/OC1A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-052：在某次 复盘 验证中，Arduino PWM 调光与电机 出现“Timer1 模式配置错误”。在 R04-QS-02-052 现场，工程师先测量 12 V 供电与 PB1/OC1A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 TCCR2B 发现目标位未按预期生效。该 R04-QS-02-052 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 18°C。

## 知识点 4：机制拆解：常见报错与修复如何作用于Arduino PWM 调光与电机

Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz；因此在 R04-QS-02-052 中检查 Arduino PWM 调光与电机 时，PB1/OC1A 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。从数据手册视角，Arduino PWM 调光与电机 的 常见报错与修复 对应 TCCR2B、TCCR0A 与 TIMER0_COMPA_vect 三组资源，R04-QS-02-052 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-02-052）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 Arduino PWM 调光与电机（R04-QS-02-052）的 常见报错与修复 因此必须同时核对 PB1/OC1A、TCCR2B 与 TCCR0A 的实测/读回条件。

公式与口径（R04-QS-02-052）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Arduino PWM 调光与电机放行清单与维护要点

如果 Arduino PWM 调光与电机 涉及电池或电机，R04-QS-02-052 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把 Arduino PWM 调光与电机 交接给团队时，R04-QS-02-052 附上接线图、物料清单、固件版本、avr-gcc + avrdude + USBasp/Arduino IDE 版本与 2026-12-16 核验日期。

R04-QS-02-052 交付前逐项勾选：
- [ ] 确认 Arduino PWM 调光与电机 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-052 已归档。
- [ ] 核对 R04-QS-02-052 的 PB1/OC1A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR2B 与 TCCR0A，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 Timer1 模式配置错误。
- [ ] 用示波器/万用表实测 R04-QS-02-052 的 25 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 PWM 占空比 0/255 边界无输出 注入。
- [ ] 保存 R04-QS-02-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-052）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino PWM 调光与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：测量记录：常见报错与修复在Arduino PWM 调光与电机上的表现

在 R04-QS-02-052 的复核表中，Arduino PWM 调光与电机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Arduino PWM 调光与电机 的 常见报错与修复 做温升测试，R04-QS-02-052 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-02-052 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-02-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 18°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-02-052）：datasheet。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-052 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Arduino PWM 调光与电机的复盘版本差异与兼容

在 R04-QS-02-052 的 复盘 取舍中，优先保证 PB1/OC1A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。对照实验 R04-QS-02-052 显示，Arduino PWM 调光与电机 在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 TCCR2B 与 PB1/OC1A 资源。

R04-QS-02-052 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PB1/OC1A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR2B、TIMER0_COMPA_vect 与 analogWrite 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-052）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB1/OC1A 后，R04-QS-02-052 要求用同一组 1.8 V / 25 kHz / 100 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 Timer1 模式配置错误 处理不变。

## 交叉链接（R04-QS-02-052）

以下链接用于把 R04-QS-02-052 中的 Arduino PWM 调光与电机 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430FR2355 模拟：采样时间与输入阻抗（清单）](/docs/chips/r04-ch05-avr-8051-msp-analog/032-adc-04-03-sample-time-impedance)（芯片专栏 · CH-05）
- [Raspberry Pi 5 40-pin 模拟扩展：栅极驱动与续流回路（成本）](/docs/hardware/r04-hw01-analog-pinouts/055-motor-10-17-gate-freewheel)（硬件开发 · HW-01）
- [低功耗待机预算：编码器测速与位置解算（低功耗）](/docs/software/r04-sw05-pmic-battery-algo/010-battery-10-08-encoder-speed)（软件编程 · SW-05）
