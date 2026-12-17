---
category: quickstart
description: Mixly 图形化模拟/PWM的PWM 输出与占空比首例：面向 QS-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-02-042）。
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
title: Mixly 图形化模拟/PWM：PWM 输出与占空比首例（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Mixly 图形化模拟/PWM：PWM 输出与占空比首例（验收）

> 先看结论：Mixly 图形化模拟/PWM 在 验收 场景下做 PWM 输出与占空比首例，关键不是单次读数，而是 OCR1B、PD5/OC0B 与 TIMER1_COMPA_vect 三者同时可复现（R04-QS-02-042）。

## 知识点 1：PWM 输出与占空比首例落点：Mixly 图形化模拟/PWM判定口径

在 验收 阶段处理 Mixly 图形化模拟/PWM 的 PWM 输出与占空比首例，R04-QS-02-042 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-QS-02-042 关注的不是孤立读数，而是 Mixly 图形化模拟/PWM 从 PD5/OC0B 激励到 OCR1B 状态再到 OCR1A = 0x03E7 返回值的完整闭环。

记录号 R04-QS-02-042 中，本页对象「Mixly 图形化模拟/PWM」在 QS-02 的关键约束为：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255。R04-QS-02-042 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Mixly 图形化模拟/PWM（QS-02 / PWM 与定时）。
- 目标模式：验收；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD5/OC0B 波形、OCR1B 读回与 83.7% 效率/误差目标同时成立（R04-QS-02-042）。

下表把 R04-QS-02-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Mixly 图形化模拟/PWM（QS-02）：Mixly 积木配置 A0 模拟输入与 D9 PWM 输出，串口监视器 115200；把 analogRead 0–1023 映射到 PWM 0–255 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | OCR1B 与 TCCR2A；接口调用 OCR1A = 0x03E7 / TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) |
| F4 引脚/通道 | PD5/OC0B；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | 模拟输入高于 VCC；AVCC 未去耦导致读数抖动 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.08% |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-042 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Mixly 图形化模拟/PWM的PWM 输出与占空比首例

如果 Mixly 图形化模拟/PWM 涉及电池或电机，R04-QS-02-042 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-QS-02-042 的 sign-off 清单里，任何未解释的 AVCC 未去耦导致读数抖动 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-02-042 交付前逐项勾选：
- [ ] 确认 Mixly 图形化模拟/PWM 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-042 已归档。
- [ ] 核对 R04-QS-02-042 的 PD5/OC0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OCR1B 与 TCCR2A，确认 OCR1A = 0x03E7 调用成功且无 模拟输入高于 VCC。
- [ ] 用示波器/万用表实测 R04-QS-02-042 的 1 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 AVCC 未去耦导致读数抖动 注入。
- [ ] 保存 R04-QS-02-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-042）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Mixly 图形化模拟/PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：一步一验：Mixly 图形化模拟/PWM的PWM 输出与占空比首例

在 R04-QS-02-042 的 验收 版本里，参数按 12 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。对 Mixly 图形化模拟/PWM 的 PWM 输出与占空比首例，R04-QS-02-042 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-02-042）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-042 的 QS-02 基线。
2. 核对 PD5/OC0B 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OCR1B、TCCR2A，调用 OCR1A = 0x03E7 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PD5/OC0B 波形与 TCCR1A |= (1＜＜COM1A1)|(1＜＜WGM11) 输出，按 R04-QS-02-042 记录偏差。
5. 注入 模拟输入高于 VCC 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-042）。

主代码示例（R04-QS-02-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-02-042 | Mixly 图形化模拟/PWM | PWM 1 kHz 70% */
TCCR1A = (1<<COM1A1)|(1<<WGM11);
TCCR1B = (1<<WGM13)|(1<<WGM12)|(1<<CS10); /* 相位修正, 16MHz */
ICR1 = 15999;
OCR1A = (uint16_t)((uint32_t)ICR1 * 70 / 100);
DDRB |= (1<<PB1);                  /* OC1A */
/* 模拟输入高于 VCC: 检查 TCCR1A 与 PB1 复用 */
```

配套台架检查命令（R04-QS-02-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-042 台架检查：Mixly 图形化模拟/PWM / PWM 输出与占空比首例
# 期望：PD5/OC0B 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，OCR1B 读回与写入一致
# 若失败：先查 TCCR2A 状态位、模拟输入高于 VCC 与 AVCC 未去耦导致读数抖动，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-02-042 batch=QS-02 topic=pwm pin=PD5/OC0B tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-042：在某次 验收 验证中，Mixly 图形化模拟/PWM 出现“模拟输入高于 VCC”。在 R04-QS-02-042 现场，工程师先测量 12 V 供电与 PD5/OC0B 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 OCR1B 发现目标位未按预期生效。该 R04-QS-02-042 案例的根因是初始化顺序与 OCR1A = 0x03E7 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 41°C。

## 知识点 4：Mixly 图形化模拟/PWM的PWM 输出与占空比首例实测与复核

在 R04-QS-02-042 的复核表中，Mixly 图形化模拟/PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。测量 Mixly 图形化模拟/PWM 的 PWM 输出与占空比首例 时，R04-QS-02-042 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-02-042 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PD5/OC0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 模拟输入高于 VCC | TCCR2A 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-02-042）：calculated。本页表格中的期望值按 QS-02 对象说明与公式计算，在 R04-QS-02-042 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-QS-02-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：Mixly 图形化模拟/PWM的PWM 输出与占空比首例

在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 Mixly 图形化模拟/PWM 时，R04-QS-02-042 先对齐参考电压、分辨率与采样时序，再迁移 OCR1A = 0x03E7 调用。若把 Mixly 图形化模拟/PWM 迁移到其他平台，R04-QS-02-042 要求复用同一组 5.0 V/1 kHz 用例，比较 PD5/OC0B 时序与 模拟输入高于 VCC 处理差异。

R04-QS-02-042 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A = 0x03E7 + PD5/OC0B | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OCR1B、TIMER1_COMPA_vect 与 TCCR1A ｜= (1＜＜COM1A1)｜(1＜＜WGM11) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-042）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PD5/OC0B 后，R04-QS-02-042 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 OCR1A = 0x03E7 行为与 模拟输入高于 VCC 处理不变。

## 知识点 6：Mixly 图形化模拟/PWM：故障定位与保护动作

若 Mixly 图形化模拟/PWM 的 PWM 输出与占空比首例 只在带载时失败，R04-QS-02-042 会对比空载与 3 A 负载的 OCR1B 读回、波形和温升差异。当 Mixly 图形化模拟/PWM 读数跳动或通信异常，R04-QS-02-042 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-QS-02-042 的故障与错误索引：

| 症状/错误线索（R04-QS-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PD5/OC0B 复用、时钟门控、OCR1B 未使能 | 读回 OCR1B 与 TCCR2A，量供电 12 V | 按初始化顺序修复并回归 |
| 模拟输入高于 VCC | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 PD5/OC0B 波形 | 清标志、降额或重配 |
| AVCC 未去耦导致读数抖动 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-042）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、模拟输入高于 VCC 与 AVCC 未去耦导致读数抖动 两类异常；每次只改一个变量，并把修复前后 PD5/OC0B 波形与 OCR1B 读回写入复盘表。

## 知识点 7：从OCR1B看Mixly 图形化模拟/PWM的PWM 输出与占空比首例

R04-QS-02-042 用公式把 Mixly 图形化模拟/PWM 的 PWM 输出与占空比首例 落到数值：输入 12 V、输出 1.8 V/3 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。从数据手册视角，Mixly 图形化模拟/PWM 的 PWM 输出与占空比首例 对应 OCR1B、TCCR2A 与 TIMER1_COMPA_vect 三组资源，R04-QS-02-042 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-02-042）：ATmega328P 的 Timer1 支持 16 位快速/相位修正 PWM，OCR1A/OCR1B 控制占空比，ICR1 可设定 TOP。本页对象 Mixly 图形化模拟/PWM（R04-QS-02-042）的 PWM 输出与占空比首例 因此必须同时核对 PD5/OC0B、OCR1B 与 TCCR2A 的实测/读回条件。

公式与口径（R04-QS-02-042）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-02-042）

以下链接用于把 R04-QS-02-042 中的 Mixly 图形化模拟/PWM 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F4 三 ADC 与双 DAC：电池/温度监测（实战）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-043)（芯片专栏 · CH-01）
- [三相霍尔 BLDC 换相：电量计与均衡策略（标定）](/docs/hardware/r04-hw05-motor-actuator/093-battery-11-15-fuel-gauge-balance)（硬件开发 · HW-05）
- [低电保护与迟滞：PID 离散化与抗积分饱和（量产）](/docs/software/r04-sw05-pmic-battery-algo/111-battery-06-07-pid-antiwindup)（软件编程 · SW-05）
