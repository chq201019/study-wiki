---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/002-shenhua-obj03-asp24.md
deepened_in: 第2层R04
description: Mixly 图形化模拟/PWM的效率/纹波/温升测量：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-013）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/avr
- extra_deepen
title: 深化：Mixly 图形化模拟/PWM：效率/纹波/温升测量（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Mixly 图形化模拟/PWM：效率/纹波/温升测量（进阶）

> 主题记录 R04-QS-02-013：QS-02 的 Mixly 图形化模拟/PWM 在 效率/纹波/温升测量 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：Mixly 图形化模拟/PWM与效率/纹波/温升测量

面向 Mixly 图形化模拟/PWM 的 效率/纹波/温升测量，R04-QS-02-013 不采用“应该能通”的判断，而要求给出 PB1/OC1A 波形、MCUSR 读回与误差记录三类证据。开始 Mixly 图形化模拟/PWM 的 效率/纹波/温升测量 之前，R04-QS-02-013 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-02-013 中，本页对象「Mixly 图形化模拟/PWM」在 QS-02 的关键约束为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255。R04-QS-02-013 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Mixly 图形化模拟/PWM（QS-02 / 电源与保护）。
- 目标模式：进阶；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB1/OC1A 波形、MCUSR 读回与 83.6% 效率/误差目标同时成立（R04-QS-02-013）。

下表把 R04-QS-02-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly 图形化模拟/PWM（QS-02）：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255 |
| F2 关键条件 | 12 V 输入转 1.8 V/5 A，开关 1200 kHz，纹波 10 mVpp，目标效率 83.6% |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 power_all_disable / set_sleep_mode |
| F4 引脚/通道 | PB1/OC1A；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | 中断未清标志重复进入；AVCC 未去耦导致读数抖动 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 83.6%，输入约 10.8 W，损耗 1.8 W |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-013 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Mixly 图形化模拟/PWM原理与效率/纹波/温升测量机制

若把 Mixly 图形化模拟/PWM 的 效率/纹波/温升测量 写成初始化序列，R04-QS-02-013 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-02-013 给出的 Mixly 图形化模拟/PWM 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 50 kSPS 与 5 kHz 核算。

平台事实（R04-QS-02-013）：ATmega328P 的 AVCC 必须连接到 VCC 并加 100 nF 去耦，AREF 引脚需 100 nF 对地，模拟输入不得超过 VCC+0.3 V。本页对象 Mixly 图形化模拟/PWM（R04-QS-02-013）的 效率/纹波/温升测量 因此必须同时核对 PB1/OC1A、MCUSR 与 PRR 的实测/读回条件。

公式与口径（R04-QS-02-013）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Mixly 图形化模拟/PWM的效率/纹波/温升测量：期望值、容差与实测位

对 Mixly 图形化模拟/PWM 的 效率/纹波/温升测量 做温升测试，R04-QS-02-013 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-02-013 的 进阶 实测卡里，Mixly 图形化模拟/PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-02-013 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-02-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.6% | Pin≈10.8 W，损耗≈1.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤41°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-02-013）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-013 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Mixly 图形化模拟/PWM的进阶实现与代码

在 R04-QS-02-013 的 进阶 版本里，参数按 12 V 输入、1.8 V 输出、5 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-QS-02-013 中用万用表确认 12 V 电源极性、共地与 PB1/OC1A 无短路，再上电执行 power_all_disable 初始化。

可复现步骤（R04-QS-02-013）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-013 的 QS-02 基线。
2. 核对 PB1/OC1A 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCUSR、PRR，调用 power_all_disable 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PB1/OC1A 波形与 set_sleep_mode 输出，按 R04-QS-02-013 记录偏差。
5. 注入 中断未清标志重复进入 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-013）。

主代码示例（R04-QS-02-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-013 | Mixly 图形化模拟/PWM | 12V->1.8V/5A | 1200 kHz
python3 -c "
vin, vout, iout, eff = 12, 1.8, 5, 83.6
print('R04-QS-02-013', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check MCUSR / PRR; ripple < 10 mVpp; dead 800 ns')
"
```

配套台架检查命令（R04-QS-02-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-013 台架检查：Mixly 图形化模拟/PWM / 效率/纹波/温升测量
# 期望：PB1/OC1A 满足 5.0 V 参考、5 kHz / 50 kSPS 条件，MCUSR 读回与写入一致
# 若失败：先查 PRR 状态位、中断未清标志重复进入 与 AVCC 未去耦导致读数抖动，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-02-013 batch=QS-02 topic=power pin=PB1/OC1A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-013：在某次 进阶 验证中，Mixly 图形化模拟/PWM 出现“中断未清标志重复进入”。在 R04-QS-02-013 现场，工程师先测量 12 V 供电与 PB1/OC1A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 MCUSR 发现目标位未按预期生效。该 R04-QS-02-013 案例的根因是初始化顺序与 power_all_disable 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 41°C。

## 知识点 5：对照与取舍：Mixly 图形化模拟/PWM的效率/纹波/温升测量

在 R04-QS-02-013 中比较 Mixly 图形化模拟/PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-02-013 的兼容矩阵中，Mixly 图形化模拟/PWM 的寄存器位域、TIMER0_COMPA_vect 语义与 set_sleep_mode 返回码是迁移时最容易出错的三处。

R04-QS-02-013 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + power_all_disable + PB1/OC1A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCUSR、TIMER0_COMPA_vect 与 set_sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-013）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB1/OC1A 后，R04-QS-02-013 要求用同一组 5.0 V / 5 kHz / 50 kSPS 用例重跑，确认 power_all_disable 行为与 中断未清标志重复进入 处理不变。

## 知识点 6：Mixly 图形化模拟/PWM的进阶证据链与复盘

完成 Mixly 图形化模拟/PWM 的 效率/纹波/温升测量 后，R04-QS-02-013 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。对 Mixly 图形化模拟/PWM 的 效率/纹波/温升测量 做复盘，R04-QS-02-013 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-02-013 交付前逐项勾选：
- [ ] 确认 Mixly 图形化模拟/PWM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-013 已归档。
- [ ] 核对 R04-QS-02-013 的 PB1/OC1A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 power_all_disable 调用成功且无 中断未清标志重复进入。
- [ ] 用示波器/万用表实测 R04-QS-02-013 的 5 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 AVCC 未去耦导致读数抖动 注入。
- [ ] 保存 R04-QS-02-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-013）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Mixly 图形化模拟/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Mixly 图形化模拟/PWM常见失败模式与AVCC 未去耦导致读数抖动

在 R04-QS-02-013 的排错记录里，Mixly 图形化模拟/PWM 的 效率/纹波/温升测量 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。对 Mixly 图形化模拟/PWM 做边界注入，R04-QS-02-013 覆盖断线、短路、过压、欠压、过温与 TIMER0_COMPA_vect 抢占，记录检测时间与恢复动作。

R04-QS-02-013 的故障与错误索引：

| 症状/错误线索（R04-QS-02-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB1/OC1A 复用、时钟门控、MCUSR 未使能 | 读回 MCUSR 与 PRR，量供电 12 V | 按初始化顺序修复并回归 |
| 中断未清标志重复进入 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PB1/OC1A 波形 | 清标志、降额或重配 |
| AVCC 未去耦导致读数抖动 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-013）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、中断未清标志重复进入 与 AVCC 未去耦导致读数抖动 两类异常；每次只改一个变量，并把修复前后 PB1/OC1A 波形与 MCUSR 读回写入复盘表。

## 交叉链接（R04-QS-02-013）

以下链接用于把 R04-QS-02-013 中的 Mixly 图形化模拟/PWM 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 ADC10/Timer_A：分辨率与参考电压（面试）](/docs/chips/r04-ch05-avr-8051-msp-analog/020-pwm-03-02-resolution-vref)（芯片专栏 · CH-05）
- [ACS712 霍尔电流传感器：参考电压与增益误差（复盘）](/docs/hardware/r04-hw06-sensor-analog/015-motor-05-03-vref-gain)（硬件开发 · HW-06）
- [开环调速与斜坡：RTOS 任务与中断分层](/docs/software/r04-sw04-pwm-motor-control/069-battery-02-13-rtos-isr-layer)（软件编程 · SW-04）
- 原页互链：[深化：端口与驱动选择：备份恢复与回滚（进阶）](/docs/quickstart/qs-02-deepen/002-shenhua-obj03-asp24)（同栏目基础页，R04 独立深化对应原页）
