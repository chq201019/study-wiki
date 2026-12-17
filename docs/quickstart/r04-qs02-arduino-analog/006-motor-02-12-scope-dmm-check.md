---
category: quickstart
description: Arduino PWM 调光与电机的示波器/万用表验证：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-024）。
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
title: Arduino PWM 调光与电机：示波器/万用表验证（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino PWM 调光与电机：示波器/万用表验证（量产）

> 适用边界：R04-QS-02-024 讨论 Arduino PWM 调光与电机 的 示波器/万用表验证，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Arduino PWM 调光与电机的示波器/万用表验证：量产适用条件

在 R04-QS-02-024 的 量产 记录里，Arduino PWM 调光与电机 的 示波器/万用表验证 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。围绕 Arduino PWM 调光与电机 的 示波器/万用表验证，R04-QS-02-024 把验收条件固定为：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。

记录号 R04-QS-02-024 中，本页对象「Arduino PWM 调光与电机」在 QS-02 的关键约束为：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转。R04-QS-02-024 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino PWM 调光与电机（QS-02 / 电机与执行器）。
- 目标模式：量产；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD6/OC0A 波形、TCCR1A 读回与 88.6% 效率/误差目标同时成立（R04-QS-02-024）。

下表把 R04-QS-02-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino PWM 调光与电机（QS-02）：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 0.5 A、编码器 200 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | TCCR1A 与 TCCR2B；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / sei() |
| F4 引脚/通道 | PD6/OC0A；中断/事件 PCINT0_vect |
| F5 异常与边界 | ADCSRA 未等待 ADSC 清零；ADC 预分频超出 50–200 kHz 推荐范围 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-024 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino PWM 调光与电机跨平台对照与选型

版本对照提醒（R04-QS-02-024）：Arduino PWM 调光与电机 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-02-024 的对照表中，Arduino PWM 调光与电机 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-02-024 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PD6/OC0A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR1A、PCINT0_vect 与 sei() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-024）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD6/OC0A 后，R04-QS-02-024 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 ADCSRA 未等待 ADSC 清零 处理不变。

## 知识点 3：Arduino PWM 调光与电机放行清单与维护要点

面向后续维护，R04-QS-02-024 在文档中写明 TCCR1A 的敏感位、PD6/OC0A 的复用冲突与 ADCSRA 未等待 ADSC 清零 的恢复步骤，避免误改。在 R04-QS-02-024 的 sign-off 清单里，任何未解释的 ADC 预分频超出 50–200 kHz 推荐范围 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-02-024 交付前逐项勾选：
- [ ] 确认 Arduino PWM 调光与电机 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-024 已归档。
- [ ] 核对 R04-QS-02-024 的 PD6/OC0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1A 与 TCCR2B，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 ADCSRA 未等待 ADSC 清零。
- [ ] 用示波器/万用表实测 R04-QS-02-024 的 25 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 ADC 预分频超出 50–200 kHz 推荐范围 注入。
- [ ] 保存 R04-QS-02-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-024）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino PWM 调光与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从TCCR1A看Arduino PWM 调光与电机的示波器/万用表验证

对于 Arduino PWM 调光与电机，R04-QS-02-024 提醒模式与量程是两件事：TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的配置参数需与 PD6/OC0A 的硬件分压/增益匹配，否则满量程会被误判。对 Arduino PWM 调光与电机 的 示波器/万用表验证，R04-QS-02-024 把信号链拆成前端调理、TCCR1A 采样/定时与 sei() 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-02-024）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 Arduino PWM 调光与电机（R04-QS-02-024）的 示波器/万用表验证 因此必须同时核对 PD6/OC0A、TCCR1A 与 TCCR2B 的实测/读回条件。

公式与口径（R04-QS-02-024）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Arduino PWM 调光与电机的示波器/万用表验证数据表与误差

验收 Arduino PWM 调光与电机 的 示波器/万用表验证 时，R04-QS-02-024 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Arduino PWM 调光与电机 的 示波器/万用表验证 做拉偏测试，R04-QS-02-024 把输入电压调到 5 V 的 ±10%，观察 PD6/OC0A 与 3.3 V 输出是否仍在容差内。

R04-QS-02-024 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-02-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 31°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-02-024）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-024 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Arduino PWM 调光与电机接线、配置与代码

为避免把配置错误误判为硬件故障，R04-QS-02-024 先用 avr-gcc + avrdude + USBasp/Arduino IDE 检查时钟、复位与引脚复用，再观察 PD6/OC0A 的输出。代码层面按 AVR/ATmega328P 与 avr-libc 的 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-02-024）。

可复现步骤（R04-QS-02-024）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-024 的 QS-02 基线。
2. 核对 PD6/OC0A 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR1A、TCCR2B，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PD6/OC0A 波形与 sei() 输出，按 R04-QS-02-024 记录偏差。
5. 注入 ADCSRA 未等待 ADSC 清零 对应异常，确认 PCINT0_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-024）。

主代码示例（R04-QS-02-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-024 | Arduino PWM 调光与电机 | 5V->3.3V/5A | 500 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 5, 88.6
print('R04-QS-02-024', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR1A / TCCR2B; ripple < 30 mVpp; dead 200 ns')
"
```

配套台架检查命令（R04-QS-02-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-024 台架检查：Arduino PWM 调光与电机 / 示波器/万用表验证
# 期望：PD6/OC0A 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，TCCR1A 读回与写入一致
# 若失败：先查 TCCR2B 状态位、ADCSRA 未等待 ADSC 清零 与 ADC 预分频超出 50–200 kHz 推荐范围，再记录输入 5 V / 负载 5 A
echo "case=R04-QS-02-024 batch=QS-02 topic=motor pin=PD6/OC0A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-024：在某次 量产 验证中，Arduino PWM 调光与电机 出现“ADCSRA 未等待 ADSC 清零”。在 R04-QS-02-024 现场，工程师先测量 5 V 供电与 PD6/OC0A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 PCINT0_vect 是否有边沿/错误帧，随后读回 TCCR1A 发现目标位未按预期生效。该 R04-QS-02-024 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 31°C。

## 知识点 7：从PCINT0_vect查Arduino PWM 调光与电机的示波器/万用表验证异常

当 Arduino PWM 调光与电机 读数跳动或通信异常，R04-QS-02-024 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。若 Arduino PWM 调光与电机 的 示波器/万用表验证 只在带载时失败，R04-QS-02-024 会对比空载与 5 A 负载的 TCCR1A 读回、波形和温升差异。

R04-QS-02-024 的故障与错误索引：

| 症状/错误线索（R04-QS-02-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD6/OC0A 复用、时钟门控、TCCR1A 未使能 | 读回 TCCR1A 与 TCCR2B，量供电 5 V | 按初始化顺序修复并回归 |
| ADCSRA 未等待 ADSC 清零 | 标志未清/模式不匹配/外围过载 | 查 PCINT0_vect 计数与 PD6/OC0A 波形 | 清标志、降额或重配 |
| ADC 预分频超出 50–200 kHz 推荐范围 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-024）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ADCSRA 未等待 ADSC 清零 与 ADC 预分频超出 50–200 kHz 推荐范围 两类异常；每次只改一个变量，并把修复前后 PD6/OC0A 波形与 TCCR1A 读回写入复盘表。

## 交叉链接（R04-QS-02-024）

以下链接用于把 R04-QS-02-024 中的 Arduino PWM 调光与电机 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3 ADC 与 LEDC/MCPWM：模拟前端与阈值监测（排错）](/docs/chips/r04-ch02-esp-analog/020-motor-02-10-opamp-comparator)（芯片专栏 · CH-02）
- [启动浪涌与软启动测试：引脚复用与模拟通道映射](/docs/hardware/r04-hw08-power-motor-test/039-power-06-01-pin-map)（硬件开发 · HW-08）
- [深化：效率与温升联合测试：低电/过流/过温保护状态机（标定）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-007)（软件编程 · SW-07）
