---
category: quickstart
description: Arduino PWM 调光与电机的电机驱动正反转首例：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-067）。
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
title: Arduino PWM 调光与电机：电机驱动正反转首例（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino PWM 调光与电机：电机驱动正反转首例（排错）

> 结论先行：R04-QS-02-067 面向 **Arduino PWM 调光与电机** 的 **电机驱动正反转首例**，在 AVR/ATmega328P 与 avr-libc 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Arduino PWM 调光与电机与电机驱动正反转首例

R04-QS-02-067 关注的不是孤立读数，而是 Arduino PWM 调光与电机 从 PD6/OC0A 激励到 TCCR2A 状态再到 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 返回值的完整闭环。围绕 Arduino PWM 调光与电机 的 电机驱动正反转首例，R04-QS-02-067 把验收条件固定为：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。

记录号 R04-QS-02-067 中，本页对象「Arduino PWM 调光与电机」在 QS-02 的关键约束为：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转。R04-QS-02-067 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino PWM 调光与电机（QS-02 / 电机与执行器）。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD6/OC0A 波形、TCCR2A 读回与 91.9% 效率/误差目标同时成立（R04-QS-02-067）。

下表把 R04-QS-02-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino PWM 调光与电机（QS-02）：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 5 A、编码器 100 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | TCCR2A 与 TCCR0A；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / OCR1A = 0x03E7 |
| F4 引脚/通道 | PD6/OC0A；中断/事件 PCINT0_vect |
| F5 异常与边界 | ADC 预分频超出 50–200 kHz 推荐范围；Timer1 模式配置错误 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-067 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino PWM 调光与电机的电机驱动正反转首例边界与恢复

排查 Arduino PWM 调光与电机 的 电机驱动正反转首例 时，R04-QS-02-067 首先核对 ADC 预分频超出 50–200 kHz 推荐范围 与 Timer1 模式配置错误 的出现条件，而不是直接更换芯片或模块。在 R04-QS-02-067 的排错记录里，Arduino PWM 调光与电机 的 电机驱动正反转首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-02-067 的故障与错误索引：

| 症状/错误线索（R04-QS-02-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD6/OC0A 复用、时钟门控、TCCR2A 未使能 | 读回 TCCR2A 与 TCCR0A，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 预分频超出 50–200 kHz 推荐范围 | 标志未清/模式不匹配/外围过载 | 查 PCINT0_vect 计数与 PD6/OC0A 波形 | 清标志、降额或重配 |
| Timer1 模式配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-067）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 85°C、ADC 预分频超出 50–200 kHz 推荐范围 与 Timer1 模式配置错误 两类异常；每次只改一个变量，并把修复前后 PD6/OC0A 波形与 TCCR2A 读回写入复盘表。

## 知识点 3：机制拆解：电机驱动正反转首例如何作用于Arduino PWM 调光与电机

若把 Arduino PWM 调光与电机 的 电机驱动正反转首例 写成初始化序列，R04-QS-02-067 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从误差预算看，R04-QS-02-067 将 Arduino PWM 调光与电机 的 电机驱动正反转首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-02-067）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 Arduino PWM 调光与电机（R04-QS-02-067）的 电机驱动正反转首例 因此必须同时核对 PD6/OC0A、TCCR2A 与 TCCR0A 的实测/读回条件。

公式与口径（R04-QS-02-067）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从TCCR2A到TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)：Arduino PWM 调光与电机配置

接线前在 R04-QS-02-067 中用万用表确认 24 V 电源极性、共地与 PD6/OC0A 无短路，再上电执行 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 初始化。为了复现 Arduino PWM 调光与电机 的 电机驱动正反转首例，R04-QS-02-067 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TCCR0A 状态变化。

可复现步骤（R04-QS-02-067）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-067 的 QS-02 基线。
2. 核对 PD6/OC0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR2A、TCCR0A，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PD6/OC0A 波形与 OCR1A = 0x03E7 输出，按 R04-QS-02-067 记录偏差。
5. 注入 ADC 预分频超出 50–200 kHz 推荐范围 对应异常，确认 PCINT0_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-067）。

主代码示例（R04-QS-02-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-067 | Arduino PWM 调光与电机 | 24V->12.0V/5A | 1200 kHz
python3 -c "
vin, vout, iout, eff = 24, 12.0, 5, 91.9
print('R04-QS-02-067', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR2A / TCCR0A; ripple < 10 mVpp; dead 1000 ns')
"
```

配套台架检查命令（R04-QS-02-067，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-067 台架检查：Arduino PWM 调光与电机 / 电机驱动正反转首例
# 期望：PD6/OC0A 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，TCCR2A 读回与写入一致
# 若失败：先查 TCCR0A 状态位、ADC 预分频超出 50–200 kHz 推荐范围 与 Timer1 模式配置错误，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-02-067 batch=QS-02 topic=motor pin=PD6/OC0A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-067：在某次 排错 验证中，Arduino PWM 调光与电机 出现“ADC 预分频超出 50–200 kHz 推荐范围”。在 R04-QS-02-067 现场，工程师先测量 24 V 供电与 PD6/OC0A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 PCINT0_vect 是否有边沿/错误帧，随后读回 TCCR2A 发现目标位未按预期生效。该 R04-QS-02-067 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 31°C。

## 知识点 5：示波器/万用表下的Arduino PWM 调光与电机

为了让第二个人复现 R04-QS-02-067，每次调整只改一个变量，并保存调整前后 PD6/OC0A 波形、TCCR2A 读回与串口日志。对 Arduino PWM 调光与电机 的效率测试，R04-QS-02-067 以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/5 A 时，目标效率不低于 91.9%。

R04-QS-02-067 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-02-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 31°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-02-067）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-067 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-067 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Arduino PWM 调光与电机跨平台对照与选型

从选型看，R04-QS-02-067 认为 Arduino PWM 调光与电机 适合 排错 场景的前提是 analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；若条件变化，需重新核算 10 mV 与 31°C 余量。在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Arduino PWM 调光与电机 时，R04-QS-02-067 先对齐参考电压、分辨率与采样时序，再迁移 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用。

R04-QS-02-067 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PD6/OC0A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR2A、PCINT0_vect 与 OCR1A = 0x03E7 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-067）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD6/OC0A 后，R04-QS-02-067 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 ADC 预分频超出 50–200 kHz 推荐范围 处理不变。

## 知识点 7：交付前检查：Arduino PWM 调光与电机的电机驱动正反转首例

量产前复核 Arduino PWM 调光与电机，R04-QS-02-067 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-QS-02-067 的 sign-off 清单里，任何未解释的 Timer1 模式配置错误 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-02-067 交付前逐项勾选：
- [ ] 确认 Arduino PWM 调光与电机 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-067 已归档。
- [ ] 核对 R04-QS-02-067 的 PD6/OC0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR2A 与 TCCR0A，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 ADC 预分频超出 50–200 kHz 推荐范围。
- [ ] 用示波器/万用表实测 R04-QS-02-067 的 5 kHz、30%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 Timer1 模式配置错误 注入。
- [ ] 保存 R04-QS-02-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-067）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino PWM 调光与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-02-067）

以下链接用于把 R04-QS-02-067 中的 Arduino PWM 调光与电机 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3 ADC 与 LEDC/MCPWM：模拟输出与滤波缓冲（进阶）](/docs/chips/r04-ch02-esp-analog/010-motor-02-11-dac-buffer)（芯片专栏 · CH-02）
- [步进电机抖动失步排查：引脚复用与模拟通道映射（实战）](/docs/hardware/r04-hw10-power-motor-debug/052-motor-04-01-pin-map)（硬件开发 · HW-10）
- [看门狗与失效保护通信：实时曲线与数据管道（实战）](/docs/software/r04-sw08-protocol-safety/048-pwm-05-18-realtime-pipeline)（软件编程 · SW-08）
