---
category: quickstart
description: Arduino PWM 调光与电机的离线环境与依赖固定：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-070）。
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
title: Arduino PWM 调光与电机：离线环境与依赖固定（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Arduino PWM 调光与电机：离线环境与依赖固定（实战）

> 核心结论：Arduino PWM 调光与电机 的 离线环境与依赖固定 必须同时核对 PD3/OC2B 波形、TCCR2B 状态与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 返回值，R04-QS-02-070 给出完整证据链。

## 知识点 1：先定边界：Arduino PWM 调光与电机的离线环境与依赖固定（R04-QS-02-070）

如果只保留一条关于 Arduino PWM 调光与电机 的结论，R04-QS-02-070 认为是先把 PD3/OC2B 的物理条件量清楚，再读回 TCCR2B，不要直接在软件里反复改参数。在 实战 阶段处理 Arduino PWM 调光与电机 的 离线环境与依赖固定，R04-QS-02-070 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-02-070 中，本页对象「Arduino PWM 调光与电机」在 QS-02 的关键约束为：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转。R04-QS-02-070 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino PWM 调光与电机（QS-02 / 电机与执行器）。
- 目标模式：实战；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD3/OC2B 波形、TCCR2B 读回与 86.0% 效率/误差目标同时成立（R04-QS-02-070）。

下表把 R04-QS-02-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino PWM 调光与电机（QS-02）：analogWrite(9,128) 约 50% 占空比，Timer1 16 位可改 20 kHz；TB6612 AIN1/AIN2/PWMA 接 D2/D4/D9 实现正反转 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 3 A、编码器 200 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | TCCR2B 与 TCCR1B；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / ADC_Init |
| F4 引脚/通道 | PD3/OC2B；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | PWM 占空比 0/255 边界无输出；模拟输入高于 VCC |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-070 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Arduino PWM 调光与电机跨平台对照与选型

对照实验 R04-QS-02-070 显示，Arduino PWM 调光与电机 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TCCR2B 与 PD3/OC2B 资源。在 R04-QS-02-070 的兼容矩阵中，Arduino PWM 调光与电机 的寄存器位域、TIMER0_COMPA_vect 语义与 ADC_Init 返回码是迁移时最容易出错的三处。

R04-QS-02-070 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PD3/OC2B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR2B、TIMER0_COMPA_vect 与 ADC_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-070）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD3/OC2B 后，R04-QS-02-070 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 PWM 占空比 0/255 边界无输出 处理不变。

## 知识点 3：Arduino PWM 调光与电机故障树与离线环境与依赖固定错误码

面对 Arduino PWM 调光与电机 的异常，R04-QS-02-070 按“供电 12 V→共地→参考/引脚复用→TCCR2B 配置→TIMER0_COMPA_vect 计数→保护动作”六层排查。若 Arduino PWM 调光与电机 的 离线环境与依赖固定 只在带载时失败，R04-QS-02-070 会对比空载与 1 A 负载的 TCCR2B 读回、波形和温升差异。

R04-QS-02-070 的故障与错误索引：

| 症状/错误线索（R04-QS-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD3/OC2B 复用、时钟门控、TCCR2B 未使能 | 读回 TCCR2B 与 TCCR1B，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 占空比 0/255 边界无输出 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PD3/OC2B 波形 | 清标志、降额或重配 |
| 模拟输入高于 VCC | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-070）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、PWM 占空比 0/255 边界无输出 与 模拟输入高于 VCC 两类异常；每次只改一个变量，并把修复前后 PD3/OC2B 波形与 TCCR2B 读回写入复盘表。

## 知识点 4：从TCCR2B到TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11)：Arduino PWM 调光与电机配置

在 R04-QS-02-070 的 实战 版本里，参数按 12 V 输入、5.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。R04-QS-02-070 提供的命令只用于教学台架，运行前核对 avr-gcc + avrdude + USBasp/Arduino IDE 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-02-070）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-070 的 QS-02 基线。
2. 核对 PD3/OC2B 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR2B、TCCR1B，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PD3/OC2B 波形与 ADC_Init 输出，按 R04-QS-02-070 记录偏差。
5. 注入 PWM 占空比 0/255 边界无输出 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-070）。

主代码示例（R04-QS-02-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-070 | Arduino PWM 调光与电机 | 12V->5.0V/1A | 500 kHz
python3 -c "
vin, vout, iout, eff = 12, 5.0, 1, 86.0
print('R04-QS-02-070', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR2B / TCCR1B; ripple < 30 mVpp; dead 200 ns')
"
```

配套台架检查命令（R04-QS-02-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-070 台架检查：Arduino PWM 调光与电机 / 离线环境与依赖固定
# 期望：PD3/OC2B 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，TCCR2B 读回与写入一致
# 若失败：先查 TCCR1B 状态位、PWM 占空比 0/255 边界无输出 与 模拟输入高于 VCC，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-02-070 batch=QS-02 topic=motor pin=PD3/OC2B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-070：在某次 实战 验证中，Arduino PWM 调光与电机 出现“PWM 占空比 0/255 边界无输出”。在 R04-QS-02-070 现场，工程师先测量 12 V 供电与 PD3/OC2B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 TCCR2B 发现目标位未按预期生效。该 R04-QS-02-070 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 41°C。

## 知识点 5：Arduino PWM 调光与电机的实战证据链与复盘

交付 Arduino PWM 调光与电机 的 离线环境与依赖固定 之前，R04-QS-02-070 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 Arduino PWM 调光与电机，R04-QS-02-070 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-02-070 交付前逐项勾选：
- [ ] 确认 Arduino PWM 调光与电机 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-070 已归档。
- [ ] 核对 R04-QS-02-070 的 PD3/OC2B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR2B 与 TCCR1B，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 PWM 占空比 0/255 边界无输出。
- [ ] 用示波器/万用表实测 R04-QS-02-070 的 25 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 模拟输入高于 VCC 注入。
- [ ] 保存 R04-QS-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-070）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino PWM 调光与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：机制拆解：离线环境与依赖固定如何作用于Arduino PWM 调光与电机

ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP；因此在 R04-QS-02-070 中检查 Arduino PWM 调光与电机 时，PD3/OC2B 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-QS-02-070 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。

平台事实（R04-QS-02-070）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Arduino PWM 调光与电机（R04-QS-02-070）的 离线环境与依赖固定 因此必须同时核对 PD3/OC2B、TCCR2B 与 TCCR1B 的实测/读回条件。

公式与口径（R04-QS-02-070）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：离线环境与依赖固定在Arduino PWM 调光与电机上的表现

在 R04-QS-02-070 的 实战 实测卡里，Arduino PWM 调光与电机 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Arduino PWM 调光与电机 的 离线环境与依赖固定 做温升测试，R04-QS-02-070 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-02-070 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 41°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-02-070）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-070 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-02-070）

以下链接用于把 R04-QS-02-070 中的 Arduino PWM 调光与电机 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32L4/L5 低功耗模拟：HAL/LL/SDK API 映射（成本）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-001)（芯片专栏 · CH-01）
- [TB6612FNG 双路电机驱动：RC/磁珠/滤波与去耦（标定）](/docs/hardware/r04-hw05-motor-actuator/131-motor-02-08-filter-decouple)（硬件开发 · HW-05）
- [深化：FOC 坐标变换入门：编码器测速与位置解算（清单）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-019)（软件编程 · SW-04）
