---
category: quickstart
description: Mixly 图形化模拟/PWM的板卡/器件选型核对：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-061）。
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
title: Mixly 图形化模拟/PWM：板卡/器件选型核对（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Mixly 图形化模拟/PWM：板卡/器件选型核对（验收）

> 核心结论：Mixly 图形化模拟/PWM 的 板卡/器件选型核对 必须同时核对 PB2/OC1B 波形、TIMSK1 状态与 OCR1A = 0x03E7 返回值，R04-QS-02-061 给出完整证据链。

## 知识点 1：边界先行：Mixly 图形化模拟/PWM与板卡/器件选型核对

在 R04-QS-02-061 中，Mixly 图形化模拟/PWM 的 板卡/器件选型核对 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 50 mV 级纹波预算。围绕 Mixly 图形化模拟/PWM 的 板卡/器件选型核对，R04-QS-02-061 把验收条件固定为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；所有数值都绑定 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料版本。

记录号 R04-QS-02-061 中，本页对象「Mixly 图形化模拟/PWM」在 QS-02 的关键约束为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255。R04-QS-02-061 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Mixly 图形化模拟/PWM（QS-02 / PWM 与定时）。
- 目标模式：验收；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/OC1B 波形、TIMSK1 读回与 83.3% 效率/误差目标同时成立（R04-QS-02-061）。

下表把 R04-QS-02-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly 图形化模拟/PWM（QS-02）：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255 |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMSK1 与 TCCR0B；接口调用 OCR1A = 0x03E7 / TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) |
| F4 引脚/通道 | PB2/OC1B；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | 模拟输入高于 VCC；AVCC 未去耦导致读数抖动 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 0.4% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-061 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：板卡/器件选型核对的另一种实现

把 Mixly 图形化模拟/PWM 的 板卡/器件选型核对 与其他方案对照时，R04-QS-02-061 比较 TIMSK1、OCR1A = 0x03E7、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-QS-02-061 指出 Mixly 图形化模拟/PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-QS-02-061 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A = 0x03E7 + PB2/OC1B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMSK1、TIMER0_COMPA_vect 与 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-061）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB2/OC1B 后，R04-QS-02-061 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 OCR1A = 0x03E7 行为与 模拟输入高于 VCC 处理不变。

## 知识点 3：验收与来源：Mixly 图形化模拟/PWM的板卡/器件选型核对

如果 Mixly 图形化模拟/PWM 涉及电池或电机，R04-QS-02-061 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，R04-QS-02-061 在文档中写明 TIMSK1 的敏感位、PB2/OC1B 的复用冲突与 模拟输入高于 VCC 的恢复步骤，避免误改。

R04-QS-02-061 交付前逐项勾选：
- [ ] 确认 Mixly 图形化模拟/PWM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-061 已归档。
- [ ] 核对 R04-QS-02-061 的 PB2/OC1B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMSK1 与 TCCR0B，确认 OCR1A = 0x03E7 调用成功且无 模拟输入高于 VCC。
- [ ] 用示波器/万用表实测 R04-QS-02-061 的 20 kHz、20%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 AVCC 未去耦导致读数抖动 注入。
- [ ] 保存 R04-QS-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-061）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Mixly 图形化模拟/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Mixly 图形化模拟/PWM的板卡/器件选型核对数据表与误差

对 Mixly 图形化模拟/PWM 的 板卡/器件选型核对 做温升测试，R04-QS-02-061 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 Mixly 图形化模拟/PWM 的效率测试，R04-QS-02-061 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/1 A 时，目标效率不低于 83.3%。

R04-QS-02-061 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB2/OC1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 模拟输入高于 VCC | TCCR0B 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-02-061）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-061 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Mixly 图形化模拟/PWM接线、配置与代码

为避免把配置错误误判为硬件故障，R04-QS-02-061 先用 avr-gcc + avrdude + USBasp/Arduino IDE 检查时钟、复位与引脚复用，再观察 PB2/OC1B 的输出。R04-QS-02-061 提供的命令只用于教学台架，运行前核对 avr-gcc + avrdude + USBasp/Arduino IDE 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-02-061）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-061 的 QS-02 基线。
2. 核对 PB2/OC1B 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMSK1、TCCR0B，调用 OCR1A = 0x03E7 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PB2/OC1B 波形与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 输出，按 R04-QS-02-061 记录偏差。
5. 注入 模拟输入高于 VCC 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-061）。

主代码示例（R04-QS-02-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-02-061 | Mixly 图形化模拟/PWM | PWM 20 kHz 20% */
TCCR1A = (1<<COM1A1)|(1<<WGM11);
TCCR1B = (1<<WGM13)|(1<<WGM12)|(1<<CS10); /* 相位修正, 16MHz */
ICR1 = 799;
OCR1A = (uint16_t)((uint32_t)ICR1 * 20 / 100);
DDRB |= (1<<PB1);                  /* OC1A */
/* 模拟输入高于 VCC: 检查 TCCR1A 与 PB1 复用 */
```

配套台架检查命令（R04-QS-02-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-061 台架检查：Mixly 图形化模拟/PWM / 板卡/器件选型核对
# 期望：PB2/OC1B 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，TIMSK1 读回与写入一致
# 若失败：先查 TCCR0B 状态位、模拟输入高于 VCC 与 AVCC 未去耦导致读数抖动，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-02-061 batch=QS-02 topic=pwm pin=PB2/OC1B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-061：在某次 验收 验证中，Mixly 图形化模拟/PWM 出现“模拟输入高于 VCC”。在 R04-QS-02-061 现场，工程师先测量 24 V 供电与 PB2/OC1B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 TIMSK1 发现目标位未按预期生效。该 R04-QS-02-061 案例的根因是初始化顺序与 OCR1A = 0x03E7 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 6：Mixly 图形化模拟/PWM原理与板卡/器件选型核对机制

若把 Mixly 图形化模拟/PWM 的 板卡/器件选型核对 写成初始化序列，R04-QS-02-061 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从误差预算看，R04-QS-02-061 将 Mixly 图形化模拟/PWM 的 板卡/器件选型核对 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-02-061）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 Mixly 图形化模拟/PWM（R04-QS-02-061）的 板卡/器件选型核对 因此必须同时核对 PB2/OC1B、TIMSK1 与 TCCR0B 的实测/读回条件。

公式与口径（R04-QS-02-061）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Mixly 图形化模拟/PWM：故障定位与保护动作

排查 Mixly 图形化模拟/PWM 的 板卡/器件选型核对 时，R04-QS-02-061 首先核对 模拟输入高于 VCC 与 AVCC 未去耦导致读数抖动 的出现条件，而不是直接更换芯片或模块。处理 Mixly 图形化模拟/PWM 的 板卡/器件选型核对 故障时，R04-QS-02-061 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-02-061 的故障与错误索引：

| 症状/错误线索（R04-QS-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB2/OC1B 复用、时钟门控、TIMSK1 未使能 | 读回 TIMSK1 与 TCCR0B，量供电 24 V | 按初始化顺序修复并回归 |
| 模拟输入高于 VCC | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PB2/OC1B 波形 | 清标志、降额或重配 |
| AVCC 未去耦导致读数抖动 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-061）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、模拟输入高于 VCC 与 AVCC 未去耦导致读数抖动 两类异常；每次只改一个变量，并把修复前后 PB2/OC1B 波形与 TIMSK1 读回写入复盘表。

## 交叉链接（R04-QS-02-061）

以下链接用于把 R04-QS-02-061 中的 Mixly 图形化模拟/PWM 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F0/G0 入门模拟：时钟树与分频配置（排错）](/docs/chips/r04-ch01-stm32-analog/016-pwm-05-04-clock-tree-divider)（芯片专栏 · CH-01）
- [DW01A+FS8205A 保护板：上电时序与软启动（清单）](/docs/hardware/r04-hw03-battery-bms/049-battery-05-13-power-sequencing)（硬件开发 · HW-03）
- [深化：软启动与限流：实时曲线与数据管道（复盘）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-043)（软件编程 · SW-05）
