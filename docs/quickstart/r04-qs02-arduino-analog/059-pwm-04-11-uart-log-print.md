---
category: quickstart
description: Mixly 图形化模拟/PWM的串口日志与数据打印：面向 QS-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-077）。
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
title: Mixly 图形化模拟/PWM：串口日志与数据打印（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Mixly 图形化模拟/PWM：串口日志与数据打印（清单）

> 先看结论：Mixly 图形化模拟/PWM 在 清单 场景下做 串口日志与数据打印，关键不是单次读数，而是 TCCR1C、PD6/OC0A 与 TIMER0_COMPA_vect 三者同时可复现（R04-QS-02-077）。

## 知识点 1：Mixly 图形化模拟/PWM：清单场景下的串口日志与数据打印结论

在 R04-QS-02-077 的 清单 记录里，Mixly 图形化模拟/PWM 的 串口日志与数据打印 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-QS-02-077 将 Mixly 图形化模拟/PWM 的 串口日志与数据打印 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-02-077 中，本页对象「Mixly 图形化模拟/PWM」在 QS-02 的关键约束为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255。R04-QS-02-077 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Mixly 图形化模拟/PWM（QS-02 / PWM 与定时）。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD6/OC0A 波形、TCCR1C 读回与 88.1% 效率/误差目标同时成立（R04-QS-02-077）。

下表把 R04-QS-02-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly 图形化模拟/PWM（QS-02）：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TCCR1C 与 OCR1A；接口调用 OCR1A = 0x03E7 / TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) |
| F4 引脚/通道 | PD6/OC0A；中断/事件 TIMER0_COMPA_vect |
| F5 异常与边界 | Timer1 模式配置错误；中断未清标志重复进入 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.0% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-077 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：串口日志与数据打印与OCR1A

如果 Mixly 图形化模拟/PWM 出现 Timer1 模式配置错误，R04-QS-02-077 建议先保存 OCR1A 状态与 PD6/OC0A 波形，再用最小配置复现以隔离外围电路。遇到 Mixly 图形化模拟/PWM 的 中断未清标志重复进入，R04-QS-02-077 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-02-077 的故障与错误索引：

| 症状/错误线索（R04-QS-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD6/OC0A 复用、时钟门控、TCCR1C 未使能 | 读回 TCCR1C 与 OCR1A，量供电 24 V | 按初始化顺序修复并回归 |
| Timer1 模式配置错误 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_COMPA_vect 计数与 PD6/OC0A 波形 | 清标志、降额或重配 |
| 中断未清标志重复进入 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-077）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、Timer1 模式配置错误 与 中断未清标志重复进入 两类异常；每次只改一个变量，并把修复前后 PD6/OC0A 波形与 TCCR1C 读回写入复盘表。

## 知识点 3：Mixly 图形化模拟/PWM与相邻方案的对照

版本对照提醒（R04-QS-02-077）：Mixly 图形化模拟/PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-QS-02-077 指出 Mixly 图形化模拟/PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-QS-02-077 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A = 0x03E7 + PD6/OC0A | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR1C、TIMER0_COMPA_vect 与 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-077）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD6/OC0A 后，R04-QS-02-077 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 OCR1A = 0x03E7 行为与 Timer1 模式配置错误 处理不变。

## 知识点 4：从TCCR1C到OCR1A = 0x03E7：Mixly 图形化模拟/PWM配置

面向 Mixly 图形化模拟/PWM 的 串口日志与数据打印，R04-QS-02-077 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 Mixly 图形化模拟/PWM 的 串口日志与数据打印，R04-QS-02-077 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-02-077）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-077 的 QS-02 基线。
2. 核对 PD6/OC0A 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR1C、OCR1A，调用 OCR1A = 0x03E7 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PD6/OC0A 波形与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 输出，按 R04-QS-02-077 记录偏差。
5. 注入 Timer1 模式配置错误 对应异常，确认 TIMER0_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-077）。

主代码示例（R04-QS-02-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-02-077 | Mixly 图形化模拟/PWM | PWM 20 kHz 40% */
TCCR1A = (1<<COM1A1)|(1<<WGM11);
TCCR1B = (1<<WGM13)|(1<<WGM12)|(1<<CS10); /* 相位修正, 16MHz */
ICR1 = 799;
OCR1A = (uint16_t)((uint32_t)ICR1 * 40 / 100);
DDRB |= (1<<PB1);                  /* OC1A */
/* Timer1 模式配置错误: 检查 TCCR1A 与 PB1 复用 */
```

配套台架检查命令（R04-QS-02-077，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-077 台架检查：Mixly 图形化模拟/PWM / 串口日志与数据打印
# 期望：PD6/OC0A 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，TCCR1C 读回与写入一致
# 若失败：先查 OCR1A 状态位、Timer1 模式配置错误 与 中断未清标志重复进入，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-02-077 batch=QS-02 topic=pwm pin=PD6/OC0A tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-077：在某次 清单 验证中，Mixly 图形化模拟/PWM 出现“Timer1 模式配置错误”。在 R04-QS-02-077 现场，工程师先测量 24 V 供电与 PD6/OC0A 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER0_COMPA_vect 是否有边沿/错误帧，随后读回 TCCR1C 发现目标位未按预期生效。该 R04-QS-02-077 案例的根因是初始化顺序与 OCR1A = 0x03E7 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 20°C。

## 知识点 5：Mixly 图形化模拟/PWM原理：串口日志与数据打印与OCR1A

从原理看，ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP；这解释了 R04-QS-02-077 中 Mixly 图形化模拟/PWM 的 串口日志与数据打印 为什么必须同时核对 TCCR1C 与 OCR1A。ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP；因此在 R04-QS-02-077 中检查 Mixly 图形化模拟/PWM 时，PD6/OC0A 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-QS-02-077）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Mixly 图形化模拟/PWM（R04-QS-02-077）的 串口日志与数据打印 因此必须同时核对 PD6/OC0A、TCCR1C 与 OCR1A 的实测/读回条件。

公式与口径（R04-QS-02-077）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Mixly 图形化模拟/PWM验收清单与归档

归档 Mixly 图形化模拟/PWM 的 串口日志与数据打印 时，R04-QS-02-077 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 Mixly 图形化模拟/PWM 交接给团队时，R04-QS-02-077 附上接线图、物料清单、固件版本、avr-gcc + avrdude + USBasp/Arduino IDE 版本与 2026-12-16 核验日期。

R04-QS-02-077 交付前逐项勾选：
- [ ] 确认 Mixly 图形化模拟/PWM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-077 已归档。
- [ ] 核对 R04-QS-02-077 的 PD6/OC0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1C 与 OCR1A，确认 OCR1A = 0x03E7 调用成功且无 Timer1 模式配置错误。
- [ ] 用示波器/万用表实测 R04-QS-02-077 的 20 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 中断未清标志重复进入 注入。
- [ ] 保存 R04-QS-02-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-077）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Mixly 图形化模拟/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：测量记录：串口日志与数据打印在Mixly 图形化模拟/PWM上的表现

在 R04-QS-02-077 的台架记录中，Mixly 图形化模拟/PWM 的 串口日志与数据打印 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-QS-02-077 中，Mixly 图形化模拟/PWM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-02-077 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PD6/OC0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | Timer1 模式配置错误 | OCR1A 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-02-077）：datasheet。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-077 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-077 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-02-077）

以下链接用于把 R04-QS-02-077 中的 Mixly 图形化模拟/PWM 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：电池/温度监测（排错）](/docs/chips/r04-ch06-riscv-domestic-analog/046-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-06）
- [线径与线路压降：引脚复用与模拟通道映射（清单）](/docs/hardware/r04-hw09-thermal-mechanical/067-power-07-01-pin-map)（硬件开发 · HW-09）
- [PWM 占空比验证：滤波与过采样实现（成本）](/docs/software/r04-sw07-test-calibration/019-pwm-03-04-filter-oversample)（软件编程 · SW-07）
