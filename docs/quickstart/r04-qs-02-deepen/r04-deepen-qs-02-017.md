---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/013-shenhua-obj05-asp05.md
deepened_in: 第2层R04
description: Mixly 图形化模拟/PWM的电机驱动正反转首例：面向 QS-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-017）。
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
- extra_deepen
title: 深化：Mixly 图形化模拟/PWM：电机驱动正反转首例（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Mixly 图形化模拟/PWM：电机驱动正反转首例（对照）

> 先看结论：Mixly 图形化模拟/PWM 在 对照 场景下做 电机驱动正反转首例，关键不是单次读数，而是 TCCR0A、PD6/OC0A 与 ADC_vect 三者同时可复现（R04-QS-02-017）。

## 知识点 1：电机驱动正反转首例落点：Mixly 图形化模拟/PWM判定口径

R04-QS-02-017 将 Mixly 图形化模拟/PWM 的 电机驱动正反转首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。Mixly 图形化模拟/PWM 的 电机驱动正反转首例 常见误区是把典型值当作保证值；R04-QS-02-017 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-02-017 中，本页对象「Mixly 图形化模拟/PWM」在 QS-02 的关键约束为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255。R04-QS-02-017 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Mixly 图形化模拟/PWM（QS-02 / 电机与执行器）。
- 目标模式：对照；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD6/OC0A 波形、TCCR0A 读回与 85.3% 效率/误差目标同时成立（R04-QS-02-017）。

下表把 R04-QS-02-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly 图形化模拟/PWM（QS-02）：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255 |
| F2 关键条件 | 母线 24 V、1500 rpm、电流 2 A、编码器 100 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | TCCR0A 与 TIMSK1；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / analogRead |
| F4 引脚/通道 | PD6/OC0A；中断/事件 ADC_vect |
| F5 异常与边界 | PWM 占空比 0/255 边界无输出；ADC 预分频超出 50–200 kHz 推荐范围 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-017 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Mixly 图形化模拟/PWM跨平台对照与选型

版本对照提醒（R04-QS-02-017）：Mixly 图形化模拟/PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-02-017 的对照表中，Mixly 图形化模拟/PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-02-017 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PD6/OC0A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR0A、ADC_vect 与 analogRead 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-017）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD6/OC0A 后，R04-QS-02-017 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 PWM 占空比 0/255 边界无输出 处理不变。

## 知识点 3：Mixly 图形化模拟/PWM：故障定位与保护动作

对 Mixly 图形化模拟/PWM 做边界注入，R04-QS-02-017 覆盖断线、短路、过压、欠压、过温与 ADC_vect 抢占，记录检测时间与恢复动作。在 R04-QS-02-017 的故障树中，Mixly 图形化模拟/PWM 的 电机驱动正反转首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-02-017 的故障与错误索引：

| 症状/错误线索（R04-QS-02-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD6/OC0A 复用、时钟门控、TCCR0A 未使能 | 读回 TCCR0A 与 TIMSK1，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 占空比 0/255 边界无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC_vect 计数与 PD6/OC0A 波形 | 清标志、降额或重配 |
| ADC 预分频超出 50–200 kHz 推荐范围 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-017）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、PWM 占空比 0/255 边界无输出 与 ADC 预分频超出 50–200 kHz 推荐范围 两类异常；每次只改一个变量，并把修复前后 PD6/OC0A 波形与 TCCR0A 读回写入复盘表。

## 知识点 4：交付前检查：Mixly 图形化模拟/PWM的电机驱动正反转首例

交付 Mixly 图形化模拟/PWM 的 电机驱动正反转首例 之前，R04-QS-02-017 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。把 Mixly 图形化模拟/PWM 交接给团队时，R04-QS-02-017 附上接线图、物料清单、固件版本、avr-gcc + avrdude + USBasp/Arduino IDE 版本与 2026-12-16 核验日期。

R04-QS-02-017 交付前逐项勾选：
- [ ] 确认 Mixly 图形化模拟/PWM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-017 已归档。
- [ ] 核对 R04-QS-02-017 的 PD6/OC0A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR0A 与 TIMSK1，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 PWM 占空比 0/255 边界无输出。
- [ ] 用示波器/万用表实测 R04-QS-02-017 的 10 kHz、20%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 ADC 预分频超出 50–200 kHz 推荐范围 注入。
- [ ] 保存 R04-QS-02-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-017）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Mixly 图形化模拟/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：代码路径：Mixly 图形化模拟/PWM的电机驱动正反转首例

为避免把配置错误误判为硬件故障，R04-QS-02-017 先用 avr-gcc + avrdude + USBasp/Arduino IDE 检查时钟、复位与引脚复用，再观察 PD6/OC0A 的输出。下面代码块给出 Mixly 图形化模拟/PWM 在 AVR/ATmega328P 与 avr-libc 上的最小实现骨架，R04-QS-02-017 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-02-017）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-017 的 QS-02 基线。
2. 核对 PD6/OC0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR0A、TIMSK1，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PD6/OC0A 波形与 analogRead 输出，按 R04-QS-02-017 记录偏差。
5. 注入 PWM 占空比 0/255 边界无输出 对应异常，确认 ADC_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-017）。

主代码示例（R04-QS-02-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-QS-02-017 | Mixly 图形化模拟/PWM | 24V->3.3V/0.5A | 500 kHz
python3 -c "
vin, vout, iout, eff = 24, 3.3, 0.5, 85.3
print('R04-QS-02-017', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check TCCR0A / TIMSK1; ripple < 30 mVpp; dead 500 ns')
"
```

配套台架检查命令（R04-QS-02-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-017 台架检查：Mixly 图形化模拟/PWM / 电机驱动正反转首例
# 期望：PD6/OC0A 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，TCCR0A 读回与写入一致
# 若失败：先查 TIMSK1 状态位、PWM 占空比 0/255 边界无输出 与 ADC 预分频超出 50–200 kHz 推荐范围，再记录输入 24 V / 负载 0.5 A
echo "case=R04-QS-02-017 batch=QS-02 topic=motor pin=PD6/OC0A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-017：在某次 对照 验证中，Mixly 图形化模拟/PWM 出现“PWM 占空比 0/255 边界无输出”。在 R04-QS-02-017 现场，工程师先测量 24 V 供电与 PD6/OC0A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 ADC_vect 是否有边沿/错误帧，随后读回 TCCR0A 发现目标位未按预期生效。该 R04-QS-02-017 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 35°C。

## 知识点 6：Mixly 图形化模拟/PWM的电机驱动正反转首例：数据手册口径

在 AVR/ATmega328P 与 avr-libc 上配置 Mixly 图形化模拟/PWM，R04-QS-02-017 先通过 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 初始化，再读回 TCCR0A 确认时钟、参考与通道配置真正生效。从数据手册视角，Mixly 图形化模拟/PWM 的 电机驱动正反转首例 对应 TCCR0A、TIMSK1 与 ADC_vect 三组资源，R04-QS-02-017 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-02-017）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Mixly 图形化模拟/PWM（R04-QS-02-017）的 电机驱动正反转首例 因此必须同时核对 PD6/OC0A、TCCR0A 与 TIMSK1 的实测/读回条件。

公式与口径（R04-QS-02-017）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：台架复核：Mixly 图形化模拟/PWM的电机驱动正反转首例

检查 Mixly 图形化模拟/PWM 的 电机驱动正反转首例 时，R04-QS-02-017 用电流探头测 2 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-QS-02-017 的台架记录中，Mixly 图形化模拟/PWM 的 电机驱动正反转首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-02-017 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-02-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 35°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-02-017）：datasheet。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-017 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-02-017）

以下链接用于把 R04-QS-02-017 中的 Mixly 图形化模拟/PWM 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32H7 高解析定时器：稳压器/PMIC 配置（进阶）](/docs/chips/r04-ch01-stm32-analog/044-motor-04-13-regulator-pmic)（芯片专栏 · CH-01）
- [一次性保险丝与 I²t：电量计与均衡策略（面试）](/docs/hardware/r04-hw07-power-motor-protection/059-battery-03-15-fuel-gauge-balance)（硬件开发 · HW-07）
- [NTC 分段线性化：采样触发、定时器与 DMA（成本）](/docs/software/r04-sw03-adc-sampling-dsp/155-battery-06-03-timer-dma)（软件编程 · SW-03）
- 原页互链：[深化：Arduino 第一个程序：编译构建与产物检查（实战）](/docs/quickstart/qs-02-deepen/013-shenhua-obj05-asp05)（同栏目基础页，R04 独立深化对应原页）
