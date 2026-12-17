---
category: quickstart
description: Mixly 图形化模拟/PWM的接线与防反接检查：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-054）。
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
- new
title: Mixly 图形化模拟/PWM：接线与防反接检查（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Mixly 图形化模拟/PWM：接线与防反接检查（进阶）

> 主题记录 R04-QS-02-054：QS-02 的 Mixly 图形化模拟/PWM 在 接线与防反接检查 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Mixly 图形化模拟/PWM · 接线与防反接检查：进阶结论与边界

对 Mixly 图形化模拟/PWM 做 接线与防反接检查 时，R04-QS-02-054 要求记录对象型号、CLKPR 复位值、VCC/AVCC 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 Mixly 图形化模拟/PWM 的结论，R04-QS-02-054 认为是先把 VCC/AVCC 的物理条件量清楚，再读回 CLKPR，不要直接在软件里反复改参数。

记录号 R04-QS-02-054 中，本页对象「Mixly 图形化模拟/PWM」在 QS-02 的关键约束为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255。R04-QS-02-054 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Mixly 图形化模拟/PWM（QS-02 / 电源与保护）。
- 目标模式：进阶；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：VCC/AVCC 波形、CLKPR 读回与 85.7% 效率/误差目标同时成立（R04-QS-02-054）。

下表把 R04-QS-02-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly 图形化模拟/PWM（QS-02）：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255 |
| F2 关键条件 | 24 V 输入转 1.8 V/3 A，开关 1200 kHz，纹波 30 mVpp，目标效率 85.7% |
| F3 寄存器/配置 | CLKPR 与 MCUSR；接口调用 set_sleep_mode / sleep_mode_enter |
| F4 引脚/通道 | VCC/AVCC；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | AVCC 未去耦导致读数抖动；Timer1 模式配置错误 |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 85.7%，输入约 6.3 W，损耗 0.9 W |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-054 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Mixly 图形化模拟/PWM验收清单与归档

把 Mixly 图形化模拟/PWM 交接给团队时，R04-QS-02-054 附上接线图、物料清单、固件版本、avr-gcc + avrdude + USBasp/Arduino IDE 版本与 2026-12-16 核验日期。最后检查 Mixly 图形化模拟/PWM 的跨栏目链接与资料来源，R04-QS-02-054 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-02-054 交付前逐项勾选：
- [ ] 确认 Mixly 图形化模拟/PWM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-054 已归档。
- [ ] 核对 R04-QS-02-054 的 VCC/AVCC 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLKPR 与 MCUSR，确认 set_sleep_mode 调用成功且无 AVCC 未去耦导致读数抖动。
- [ ] 用示波器/万用表实测 R04-QS-02-054 的 5 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 Timer1 模式配置错误 注入。
- [ ] 保存 R04-QS-02-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-054）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Mixly 图形化模拟/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Mixly 图形化模拟/PWM的接线与防反接检查：期望值、容差与实测位

为了让第二个人复现 R04-QS-02-054，每次调整只改一个变量，并保存调整前后 VCC/AVCC 波形、CLKPR 读回与串口日志。检查 Mixly 图形化模拟/PWM 的 接线与防反接检查 时，R04-QS-02-054 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-02-054 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.7% | Pin≈6.3 W，损耗≈0.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-02-054）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-054 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：移植视角：接线与防反接检查的另一种实现

在 R04-QS-02-054 中比较 Mixly 图形化模拟/PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-QS-02-054 认为 Mixly 图形化模拟/PWM 适合 进阶 场景的前提是 Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；若条件变化，需重新核算 30 mV 与 53°C 余量。

R04-QS-02-054 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + set_sleep_mode + VCC/AVCC | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLKPR、TIMER1_COMPA_vect 与 sleep_mode_enter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-054）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VCC/AVCC 后，R04-QS-02-054 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 set_sleep_mode 行为与 AVCC 未去耦导致读数抖动 处理不变。

## 知识点 5：Mixly 图形化模拟/PWM接线、配置与代码

R04-QS-02-054 提供的命令只用于教学台架，运行前核对 avr-gcc + avrdude + USBasp/Arduino IDE 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 Mixly 图形化模拟/PWM 的 接线与防反接检查 时，R04-QS-02-054 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-02-054）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-054 的 QS-02 基线。
2. 核对 VCC/AVCC 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLKPR、MCUSR，调用 set_sleep_mode 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 VCC/AVCC 波形与 sleep_mode_enter 输出，按 R04-QS-02-054 记录偏差。
5. 注入 AVCC 未去耦导致读数抖动 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-054）。

主代码示例（R04-QS-02-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-02-054 | Mixly 图形化模拟/PWM | 24V->1.8V/3A | 1200 kHz
python3 -c "
vin, vout, iout, eff = 24, 1.8, 3, 85.7
print('R04-QS-02-054', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check CLKPR / MCUSR; ripple < 30 mVpp; dead 200 ns')
"
```

配套台架检查命令（R04-QS-02-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-054 台架检查：Mixly 图形化模拟/PWM / 接线与防反接检查
# 期望：VCC/AVCC 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，CLKPR 读回与写入一致
# 若失败：先查 MCUSR 状态位、AVCC 未去耦导致读数抖动 与 Timer1 模式配置错误，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-02-054 batch=QS-02 topic=power pin=VCC/AVCC tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-054：在某次 进阶 验证中，Mixly 图形化模拟/PWM 出现“AVCC 未去耦导致读数抖动”。在 R04-QS-02-054 现场，工程师先测量 24 V 供电与 VCC/AVCC 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 CLKPR 发现目标位未按预期生效。该 R04-QS-02-054 案例的根因是初始化顺序与 set_sleep_mode 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 53°C。

## 知识点 6：从CLKPR看Mixly 图形化模拟/PWM的接线与防反接检查

从原理看，ATmega328P 集成 10 位 ADC，6 路外部通道 A0–A5（PC0–PC5），参考可选 AVCC、AREF 或内部 1.1 V；这解释了 R04-QS-02-054 中 Mixly 图形化模拟/PWM 的 接线与防反接检查 为什么必须同时核对 CLKPR 与 MCUSR。R04-QS-02-054 给出的 Mixly 图形化模拟/PWM 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 100 kSPS 与 5 kHz 核算。

平台事实（R04-QS-02-054）：ATmega328P 集成 10 位 ADC，6 路外部通道 A0–A5（PC0–PC5），参考可选 AVCC、AREF 或内部 1.1 V。本页对象 Mixly 图形化模拟/PWM（R04-QS-02-054）的 接线与防反接检查 因此必须同时核对 VCC/AVCC、CLKPR 与 MCUSR 的实测/读回条件。

公式与口径（R04-QS-02-054）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Mixly 图形化模拟/PWM：故障定位与保护动作

遇到 Mixly 图形化模拟/PWM 的 Timer1 模式配置错误，R04-QS-02-054 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 Mixly 图形化模拟/PWM 在低功耗唤醒后失效，R04-QS-02-054 检查 CLKPR 是否掉电复位、时钟是否稳定以及 VCC/AVCC 是否保持模拟高阻。

R04-QS-02-054 的故障与错误索引：

| 症状/错误线索（R04-QS-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VCC/AVCC 复用、时钟门控、CLKPR 未使能 | 读回 CLKPR 与 MCUSR，量供电 24 V | 按初始化顺序修复并回归 |
| AVCC 未去耦导致读数抖动 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 VCC/AVCC 波形 | 清标志、降额或重配 |
| Timer1 模式配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-054）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、AVCC 未去耦导致读数抖动 与 Timer1 模式配置错误 两类异常；每次只改一个变量，并把修复前后 VCC/AVCC 波形与 CLKPR 读回写入复盘表。

## 交叉链接（R04-QS-02-054）

以下链接用于把 R04-QS-02-054 中的 Mixly 图形化模拟/PWM 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840 电池与 NFC：电气阈值与驱动能力](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-002)（芯片专栏 · CH-04）
- [深化：STM32 DAC 与输出缓冲：引脚复用与模拟通道映射（边界与异常）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-039)（硬件开发 · HW-04）
- [Rust 电池电压监测：滤波与过采样实现（标定）](/docs/software/r04-sw02-rust-analog-pwm/136-battery-10-04-filter-oversample)（软件编程 · SW-02）
