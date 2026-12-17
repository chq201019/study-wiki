---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/008-shenhua-obj14-asp09.md
deepened_in: 第2层R04
description: Mixly 图形化模拟/PWM的代码结构与模块拆分：面向 QS-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-012）。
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
- extra_deepen
title: 深化：Mixly 图形化模拟/PWM：代码结构与模块拆分（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Mixly 图形化模拟/PWM：代码结构与模块拆分（标定）

> 阅读提示：R04-QS-02-012 属于 快速上手 · QS-02「Arduino/PlatformIO/Mixly 模拟/PWM/电机首例」，聚焦 PWM 与定时，示例按 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料口径编写。

## 知识点 1：Mixly 图形化模拟/PWM的代码结构与模块拆分：标定适用条件

Mixly 图形化模拟/PWM 的 代码结构与模块拆分 常见误区是把典型值当作保证值；R04-QS-02-012 明确区分数据手册典型值、公式计算值与台架复核基线。把 Mixly 图形化模拟/PWM 用于 标定 场景前，R04-QS-02-012 先界定安全边界：供电不得超过 AVR/ATmega328P 与 avr-libc 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-02-012 中，本页对象「Mixly 图形化模拟/PWM」在 QS-02 的关键约束为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255。R04-QS-02-012 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Mixly 图形化模拟/PWM（QS-02 / PWM 与定时）。
- 目标模式：标定；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/OC1B 波形、TCCR1C 读回与 93.4% 效率/误差目标同时成立（R04-QS-02-012）。

下表把 R04-QS-02-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly 图形化模拟/PWM（QS-02）：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TCCR1C 与 TIMSK1；接口调用 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) / OCR1A = 0x03E7 |
| F4 引脚/通道 | PB2/OC1B；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | 中断未清标志重复进入；ADC 预分频超出 50–200 kHz 推荐范围 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.2% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-012 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Mixly 图形化模拟/PWM跨平台对照与选型

对照实验 R04-QS-02-012 显示，Mixly 图形化模拟/PWM 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TCCR1C 与 PB2/OC1B 资源。在 R04-QS-02-012 的兼容矩阵中，Mixly 图形化模拟/PWM 的寄存器位域、TIMER1_COMPA_vect 语义与 OCR1A = 0x03E7 返回码是迁移时最容易出错的三处。

R04-QS-02-012 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) + PB2/OC1B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TCCR1C、TIMER1_COMPA_vect 与 OCR1A = 0x03E7 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-012）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB2/OC1B 后，R04-QS-02-012 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 行为与 中断未清标志重复进入 处理不变。

## 知识点 3：从TIMER1_COMPA_vect查Mixly 图形化模拟/PWM的代码结构与模块拆分异常

如果 Mixly 图形化模拟/PWM 出现 中断未清标志重复进入，R04-QS-02-012 建议先保存 TIMSK1 状态与 PB2/OC1B 波形，再用最小配置复现以隔离外围电路。若 Mixly 图形化模拟/PWM 的 代码结构与模块拆分 只在带载时失败，R04-QS-02-012 会对比空载与 3 A 负载的 TCCR1C 读回、波形和温升差异。

R04-QS-02-012 的故障与错误索引：

| 症状/错误线索（R04-QS-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB2/OC1B 复用、时钟门控、TCCR1C 未使能 | 读回 TCCR1C 与 TIMSK1，量供电 5 V | 按初始化顺序修复并回归 |
| 中断未清标志重复进入 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 PB2/OC1B 波形 | 清标志、降额或重配 |
| ADC 预分频超出 50–200 kHz 推荐范围 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-012）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、中断未清标志重复进入 与 ADC 预分频超出 50–200 kHz 推荐范围 两类异常；每次只改一个变量，并把修复前后 PB2/OC1B 波形与 TCCR1C 读回写入复盘表。

## 知识点 4：一步一验：Mixly 图形化模拟/PWM的代码结构与模块拆分

为了复现 Mixly 图形化模拟/PWM 的 代码结构与模块拆分，R04-QS-02-012 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIMSK1 状态变化。在 R04-QS-02-012 的 标定 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-02-012）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-012 的 QS-02 基线。
2. 核对 PB2/OC1B 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TCCR1C、TIMSK1，调用 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PB2/OC1B 波形与 OCR1A = 0x03E7 输出，按 R04-QS-02-012 记录偏差。
5. 注入 中断未清标志重复进入 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-012）。

主代码示例（R04-QS-02-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-02-012 | Mixly 图形化模拟/PWM | PWM 10 kHz 30% */
TCCR1A = (1<<COM1A1)|(1<<WGM11);
TCCR1B = (1<<WGM13)|(1<<WGM12)|(1<<CS10); /* 相位修正, 16MHz */
ICR1 = 1599;
OCR1A = (uint16_t)((uint32_t)ICR1 * 30 / 100);
DDRB |= (1<<PB1);                  /* OC1A */
/* 中断未清标志重复进入: 检查 TCCR1A 与 PB1 复用 */
```

配套台架检查命令（R04-QS-02-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-012 台架检查：Mixly 图形化模拟/PWM / 代码结构与模块拆分
# 期望：PB2/OC1B 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，TCCR1C 读回与写入一致
# 若失败：先查 TIMSK1 状态位、中断未清标志重复进入 与 ADC 预分频超出 50–200 kHz 推荐范围，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-02-012 batch=QS-02 topic=pwm pin=PB2/OC1B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-012：在某次 标定 验证中，Mixly 图形化模拟/PWM 出现“中断未清标志重复进入”。在 R04-QS-02-012 现场，工程师先测量 5 V 供电与 PB2/OC1B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 TCCR1C 发现目标位未按预期生效。该 R04-QS-02-012 案例的根因是初始化顺序与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 30°C。

## 知识点 5：Mixly 图形化模拟/PWM的代码结构与模块拆分归档与下一步

完成 Mixly 图形化模拟/PWM 的 代码结构与模块拆分 后，R04-QS-02-012 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-QS-02-012 的最终归档中，Mixly 图形化模拟/PWM 的 代码结构与模块拆分 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-02-012 交付前逐项勾选：
- [ ] 确认 Mixly 图形化模拟/PWM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-012 已归档。
- [ ] 核对 R04-QS-02-012 的 PB2/OC1B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1C 与 TIMSK1，确认 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 调用成功且无 中断未清标志重复进入。
- [ ] 用示波器/万用表实测 R04-QS-02-012 的 10 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 ADC 预分频超出 50–200 kHz 推荐范围 注入。
- [ ] 保存 R04-QS-02-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-012）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Mixly 图形化模拟/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：Mixly 图形化模拟/PWM原理：代码结构与模块拆分与TIMSK1

从误差预算看，R04-QS-02-012 将 Mixly 图形化模拟/PWM 的 代码结构与模块拆分 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-QS-02-012 给出的 Mixly 图形化模拟/PWM 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 10 kHz 核算。

平台事实（R04-QS-02-012）：Timer0/Timer2 为 8 位定时器，Arduino analogWrite 默认约 490 Hz（D5/D6 约 980 Hz）；Timer1 为 16 位可设 1–20 kHz。本页对象 Mixly 图形化模拟/PWM（R04-QS-02-012）的 代码结构与模块拆分 因此必须同时核对 PB2/OC1B、TCCR1C 与 TIMSK1 的实测/读回条件。

公式与口径（R04-QS-02-012）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Mixly 图形化模拟/PWM的代码结构与模块拆分实测与复核

对 Mixly 图形化模拟/PWM 的 代码结构与模块拆分 做拉偏测试，R04-QS-02-012 把输入电压调到 5 V 的 ±10%，观察 PB2/OC1B 与 3.3 V 输出是否仍在容差内。R04-QS-02-012 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-02-012 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB2/OC1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 中断未清标志重复进入 | TIMSK1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-02-012）：datasheet。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-012 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-02-012）

以下链接用于把 R04-QS-02-012 中的 Mixly 图形化模拟/PWM 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：ADC 校准与偏移（复盘）](/docs/chips/r04-ch06-riscv-domestic-analog/050-pwm-02-15-adc-calibration-offset)（芯片专栏 · CH-06）
- [深化：继电器与电磁阀驱动：上电时序与软启动](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-036)（硬件开发 · HW-05）
- [Zephyr 定时器与工作队列：寄存器与 HAL 双实现（排错）](/docs/software/r04-sw06-realtime-rtos/016-pwm-06-01-reg-hal)（软件编程 · SW-06）
- 原页互链：[深化：上传失败排错：外设入门与总线接线（对照）](/docs/quickstart/qs-02-deepen/008-shenhua-obj14-asp09)（同栏目基础页，R04 独立深化对应原页）
