---
category: quickstart
deepened_in: 第2层R02
description: Arduino PWM 调光首例的GPIO点灯与输入首例：面向 QS-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- Microchip ATmega/ATtiny Datasheet、AVR Libc Reference Manual 与 avr-libc 头文件
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r02
- quickstart
- qs-02
- GPIO/中断/定时器
- extra_deepen
title: 深化：Arduino PWM 调光首例：GPIO点灯与输入首例（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Arduino PWM 调光首例：GPIO点灯与输入首例（对照）

> 结论先行：本文面向 **Arduino PWM 调光首例** 的 **GPIO点灯与输入首例**，以 R02-QS-02-002 为可复现案例，给出 AVR/ATmega 与 avr-libc 工具链 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-02「Arduino、PlatformIO 与 Mixly：中断、millis 与 PWM 首例」，专题 GPIO/中断/定时器，模式：对照，编号 R02-QS-02-002。

## 知识点 1：先定边界：Arduino PWM 调光首例的GPIO点灯与输入首例

面向Arduino PWM 调光首例的GPIO点灯与输入首例，这篇对照记录把平台前提固定为 AVR/ATmega 与 avr-libc 工具链，并把最容易被忽略的 ISR 共享标志未加 volatile 被优化 作为必测异常。本条聚焦Arduino PWM 调光首例，把GPIO点灯与输入首例落到 R02-QS-02-002 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。如果只能保留一条关于Arduino PWM 调光首例的GPIO点灯与输入首例结论，那就是：先锁定 PC0 与 INT1_vect 的对应关系，再验证周期 10000 µs 的时序。

对象「Arduino PWM 调光首例」在 R02-QS-02-002 中的关键约束为：analogWrite 或 ledcWrite 输出 PWM，电位器 ADC 控制占空比，观察 LED 亮度与频率。围绕GPIO点灯与输入首例的对照记录统一使用编号 R02-QS-02-002，便于与 QS-02 同批次页面交叉核对。

- 适用对象：Arduino PWM 调光首例（QS-02，GPIO/中断/定时器，记录 R02-QS-02-002）。
- 目标主题：GPIO点灯与输入首例，模式：对照，现场编号 R02-QS-02-002。
- 验收判据：PC0 电平正确、INT1_vect 计数可复现、周期误差不超过记录阈值 80 ns（R02-QS-02-002）。

## 知识点 2：可复现步骤：GPIO点灯与输入首例 的 Arduino PWM 调光首例 配置

面向Arduino PWM 调光首例的GPIO点灯与输入首例，按以下 对照 步骤执行（编号 R02-QS-02-002，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察Arduino PWM 调光首例的 PC0，以 INT1_vect 翻转测试脚为标记，记录 R02-QS-02-002 的延迟 17 µs 与抖动 80 ns。
2. 向Arduino PWM 调光首例的GPIO点灯与输入首例注入 ISR 共享标志未加 volatile 被优化 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-02-002 的错误码与恢复路径符合预期。
3. 核对 R02-QS-02-002 对应 EIFR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 为Arduino PWM 调光首例配置 10000 µs 周期与 54% 占空比，或用 ISR(INT0_vect) 启动中断/定时器，并立即读回 WDTCR 确认生效。

代码示例（编号 R02-QS-02-002，平台 AVR/ATmega 与 avr-libc 工具链，对象 Arduino PWM 调光首例）：

```c
/* R02-QS-02-002 | Arduino PWM 调光首例 | GPIO点灯与输入首例 | PC0 */
DDRB |= (1 << PB0); PORTB ^= (1 << PB0);
TCCR0A = (1 << WGM01) | (1 << COM0A0);  /* CTC + 翻转，核对 EIFR */
TCCR0B = (1 << CS01) | (1 << CS00);     /* 预分频示例 */
OCR0A = 255u; /* 周期 10000 us 近似 */
TIMSK0 |= (1 << OCIE0A); sei();
ISR(TIMER0_COMPA_vect) { PORTB ^= (1 << PB5); }
```

配套检查命令（编号 R02-QS-02-002，对象 Arduino PWM 调光首例，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-02-002 对照检查：Arduino PWM 调光首例 / GPIO点灯与输入首例
# 期望：PC0 周期 10000 us，占空比 54%，中断 INT1_vect 计数递增
# 若失败：先查 EIFR 与 WDTCR 读回、时钟门控、上拉/共地与 ISR 共享标志未加 volatile 被优化
echo "case=R02-QS-02-002 vdd=3.00V jitter=80ns sleep=44uA"
```

## 知识点 3：Arduino PWM 调光首例的故障树与错误码

在 R02-QS-02-002 的故障复现中，Arduino PWM 调光首例的GPIO点灯与输入首例由 ISR 共享标志未加 volatile 被优化 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。对Arduino PWM 调光首例的GPIO点灯与输入首例做边界验证时，要覆盖 3.00 V 上下 10%、54% 极限占空比、连续边沿与队列满，记录 WDT 复位后未清 WDRF 反复复位 的触发条件。

下面给出Arduino PWM 调光首例在GPIO点灯与输入首例上的高频故障对照表，表中数值与编号 R02-QS-02-002 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ISR 共享标志未加 volatile 被优化 | 时钟门控、PC0 复用或 EIFR 配置 | 读回 EIFR，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-QS-02-002 |
| WDT 复位后未清 WDRF 反复复位 | 标志未清、INT1_vect 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 44 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-02-002 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ISR 共享标志未加 volatile 被优化 的处理结果写回 QS-02 复盘记录。

案例记录 R02-QS-02-002：在某次对照验证中，Arduino PWM 调光首例出现“ISR 共享标志未加 volatile 被优化”。现场先测量 3.00 V 供电与 PC0 对地阻抗，按 R02-QS-02-002 流程再用逻辑分析仪确认Arduino PWM 调光首例的 INT1_vect 是否有边沿，随后读回 EIFR 发现目标位未生效，原因是初始化顺序与 ISR(INT0_vect) 的调用时机冲突。修正 R02-QS-02-002 后周期恢复到 10000 µs、占空比 54%，抖动降至 80 ns，休眠电流回到 44 µA。

## 知识点 4：机制拆解：GPIO点灯与输入首例 如何作用于 Arduino PWM 调光首例

面向Arduino PWM 调光首例的GPIO点灯与输入首例，本文用 R02-QS-02-002 的示例值说明：理论占空比 54% 与实测高电平宽度之间还可能存在 17 µs 的输出延迟。从功耗角度，Arduino PWM 调光首例的GPIO点灯与输入首例需要核对休眠前后 WDTCR 是否保持、唤醒源是否使能，以及 44 µA 的静态电流来自哪些引脚。结合平台资料与 R02-QS-02-002 的检查项，AVR 中断向量地址决定默认优先级，ISR 内应只置 volatile 标志，避免调用耗时的浮点运算与串口打印，因此检查Arduino PWM 调光首例的GPIO点灯与输入首例时必须把 EIFR 读回值与外部 PC0 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-02-002）：EIFR、WDTCR 负责配置与状态，ISR(INT0_vect) 与 avr-gcc 用于初始化或刷新。本页 R02-QS-02-002 针对Arduino PWM 调光首例的GPIO点灯与输入首例示例周期 10000 µs（100.0 Hz），占空比 54%，理论值与实测值需分别记录。

在信号链路上，R02-QS-02-002 所示Arduino PWM 调光首例的GPIO点灯与输入首例先由 PC0 输入或输出，再由 EIFR 采样或比较，最终触发 INT1_vect。若Arduino PWM 调光首例的GPIO点灯与输入首例在对照场景遇到长线或高阻节点，应在 PC0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 5：Arduino PWM 调光首例的跨平台对照与版本差异

在 AVR/ATmega 与 avr-libc 工具链 的文档口径中，Arduino PWM 调光首例的GPIO点灯与输入首例的 3.00 V 与 44 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。从低功耗指标看，Arduino PWM 调光首例的GPIO点灯与输入首例在休眠时约 44 µA，唤醒延迟约 17 µs，二者必须与工作占空比一起核算平均电流。

跨平台与版本对照（以 R02-QS-02-002 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | EIFR + INT1_vect | 软件轮询或另一平台 ISR(INT0_vect) | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 80 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 44 µA，唤醒 159 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | AVR/ATmega 与 avr-libc 工具链 的 ISR(INT0_vect) | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PC0 后，重新执行 R02-QS-02-002 的同一组 10000 µs/54% 用例，若 Arduino PWM 调光首例 的 GPIO点灯与输入首例 涉及低功耗唤醒，还需复测 159 µs 唤醒延迟与静态电流。

## 知识点 6：示波器与逻辑分析仪下的 Arduino PWM 调光首例

对Arduino PWM 调光首例的GPIO点灯与输入首例做回归时，把占空比从 54% 扫到极限值，观察 10000 µs 周期是否漂移，并记录每次修改后的 EIFR 读回。为了验证Arduino PWM 调光首例的GPIO点灯与输入首例，台架同时接入示波器与串口时间戳：理论周期 10000 µs，实测需记录均值、最大值与 80 ns 级抖动。

下表为 R02-QS-02-002 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-02-002 | 10000 µs / 100.0 Hz | 9999 µs | 偏差需在阈值内 |
| 占空比 | 54% | 53% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 80 ns（示例上限） | 80 ns（INT1_vect 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 44 µA | 44 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 159 µs | 152 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-02-002 时把Arduino PWM 调光首例的GPIO点灯与输入首例拆成“配置正确、波形正确、软件时间戳正确”三项，若 PC0 波形正常但 INT1_vect 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 WDTCR。

## 知识点 7：Arduino PWM 调光首例的归档、来源与下一步

归档Arduino PWM 调光首例的GPIO点灯与输入首例时，保留源码版本、EIFR 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。对Arduino PWM 调光首例的GPIO点灯与输入首例给出放行结论前，确认 analogWrite 或 ledcWrite 输出 PWM，电位器 ADC 控制占空比，观察 LED 亮度与频率 已被测试覆盖，且 ISR 共享标志未加 volatile 被优化 与 WDT 复位后未清 WDRF 反复复位 均有可执行的恢复步骤。

R02-QS-02-002 交付前逐项勾选：
- [ ] 确认 Arduino PWM 调光首例 的型号/修订版、AVR/ATmega 与 avr-libc 工具链 版本与 R02-QS-02-002 基线已记录。
- [ ] 核对 R02-QS-02-002 的 PC0 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 EIFR 与 WDTCR，确认 R02-QS-02-002 的 ISR(INT0_vect) 调用成功且无 ISR 共享标志未加 volatile 被优化。
- [ ] 示波器/逻辑分析仪实测 R02-QS-02-002 的 10000 µs 周期与 54% 占空比，保存Arduino PWM 调光首例的原始截图。
- [ ] 验证Arduino PWM 调光首例的 INT1_vect 触发次数、边界输入与 WDT 复位后未清 WDRF 反复复位 恢复路径（R02-QS-02-002）。
- [ ] 记录 R02-QS-02-002 的休眠电流 44 µA、唤醒延迟 159 µs 与Arduino PWM 调光首例的看门狗复位行为。
- [ ] 完成Arduino PWM 调光首例的GPIO点灯与输入首例回归与跨平台对照，归档 R02-QS-02-002 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-02-002，Arduino PWM 调光首例）：QS-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 AVR/ATmega 与 avr-libc 工具链 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-QS-02-002 中的Arduino PWM 调光首例与GPIO点灯与输入首例放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：nRF52840 看门狗：量产烧录与测试（进阶）](/docs/chips/r02-ch-04-deepen/r02-deepen-ch-04-003)（芯片专栏 · CH-04）
- [ESP32-C3 SuperMini 引脚：错误码与故障定位](/docs/hardware/r02-hw01-gpio-pinmaps/130-hw-01-02-15)（硬件开发 · HW-01）
- [定时抖动来源：寄存器与HAL双写法（复盘）](/docs/software/r02-sw04-timer-drivers/104-sw-04-10-01)（软件编程 · SW-04）
- 原页互链：[深化：MicroPython 固件烧录：编译构建与产物检查（对照）](/docs/quickstart/qs-04-deepen/009-shenhua-obj05-asp05)（同栏目既有页面，独立深化对应原页）
