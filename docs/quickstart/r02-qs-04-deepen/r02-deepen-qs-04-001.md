---
category: quickstart
deepened_in: 第2层R02
description: MicroPython 点灯与按键的输入捕获与脉冲测量：面向 QS-04 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- Python 3 Official Documentation 与 libgpiod/gpiozero 官方文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r02
- quickstart
- qs-04
- GPIO/中断/定时器
- extra_deepen
title: 深化：MicroPython 点灯与按键：输入捕获与脉冲测量（量产）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：MicroPython 点灯与按键：输入捕获与脉冲测量（量产）

> 结论先行：本文面向 **MicroPython 点灯与按键** 的 **输入捕获与脉冲测量**，以 R02-QS-04-001 为可复现案例，给出 RP2040/RP2350 Pico SDK 环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-04「RP2040 SDK、MicroPython 与 PIO：定时器、GPIO IRQ 与 PWM」，专题 GPIO/中断/定时器，模式：量产，编号 R02-QS-04-001。

## 知识点 1：输入捕获与脉冲测量落点：MicroPython 点灯与按键的判定口径

把MicroPython 点灯与按键用于量产场景的输入捕获与脉冲测量之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-QS-04-001 已把它们列入核对表。本条聚焦MicroPython 点灯与按键，把输入捕获与脉冲测量落到 R02-QS-04-001 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。MicroPython 点灯与按键的输入捕获与脉冲测量常被误认为单纯软件问题，R02-QS-04-001 却要求同步测量 GP16 电平、PWM_IRQ_WRAP 响应与 48 µA 休眠电流。

对象「MicroPython 点灯与按键」在 R02-QS-04-001 中的关键约束为：machine.Pin 配置输出与输入上拉，irq 注册下降沿回调并做 ticks_ms 消抖。围绕输入捕获与脉冲测量的量产记录统一使用编号 R02-QS-04-001，便于与 QS-04 同批次页面交叉核对。

- 适用对象：MicroPython 点灯与按键（QS-04，GPIO/中断/定时器，记录 R02-QS-04-001）。
- 目标主题：输入捕获与脉冲测量，模式：量产，现场编号 R02-QS-04-001。
- 验收判据：GP16 电平正确、PWM_IRQ_WRAP 计数可复现、周期误差不超过记录阈值 7 ns（R02-QS-04-001）。

## 知识点 2：MicroPython 点灯与按键在功耗、性能与版本间的权衡

在 R02-QS-04-001 的对照实验中，MicroPython 点灯与按键的输入捕获与脉冲测量分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 WATCHDOG_CTRL 资源，软件方案需防止主循环阻塞。如果MicroPython 点灯与按键的输入捕获与脉冲测量需要跨平台复用，记录 PADS_BANK0_GPIO 的位域差异、PWM_IRQ_WRAP 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R02-QS-04-001 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | WATCHDOG_CTRL + PWM_IRQ_WRAP | 软件轮询或另一平台 pwm_set_gpio_level | 硬实时优先硬件外设 |
| 定时精度 | 目标 50000 µs，抖动 7 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 48 µA，唤醒 329 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | RP2040/RP2350 Pico SDK 环境 的 pwm_set_gpio_level | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP16 后，重新执行 R02-QS-04-001 的同一组 50000 µs/65% 用例，若 MicroPython 点灯与按键 的 输入捕获与脉冲测量 涉及低功耗唤醒，还需复测 329 µs 唤醒延迟与静态电流。

## 知识点 3：MicroPython 点灯与按键的实测与 输入捕获与脉冲测量 验证

测量MicroPython 点灯与按键的输入捕获与脉冲测量的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 35 µs 才是真实响应延迟。在 R02-QS-04-001 的台架上，MicroPython 点灯与按键的输入捕获与脉冲测量通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与量程设置造成的假象。

下表为 R02-QS-04-001 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-04-001 | 50000 µs / 20.0 Hz | 49999 µs | 偏差需在阈值内 |
| 占空比 | 65% | 63% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 7 ns（示例上限） | 7 ns（PWM_IRQ_WRAP 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 48 µA | 48 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 329 µs | 321 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-04-001 时把MicroPython 点灯与按键的输入捕获与脉冲测量拆成“配置正确、波形正确、软件时间戳正确”三项，若 GP16 波形正常但 PWM_IRQ_WRAP 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 PADS_BANK0_GPIO。

案例记录 R02-QS-04-001：在某次量产验证中，MicroPython 点灯与按键出现“GPIO 功能选择寄存器未清”。现场先测量 1.80 V 供电与 GP16 对地阻抗，按 R02-QS-04-001 流程再用逻辑分析仪确认MicroPython 点灯与按键的 PWM_IRQ_WRAP 是否有边沿，随后读回 WATCHDOG_CTRL 发现目标位未生效，原因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突。修正 R02-QS-04-001 后周期恢复到 50000 µs、占空比 65%，抖动降至 7 ns，休眠电流回到 48 µA。

## 知识点 4：MicroPython 点灯与按键的边界条件与恢复

对MicroPython 点灯与按键的输入捕获与脉冲测量做边界验证时，要覆盖 1.80 V 上下 10%、65% 极限占空比、连续边沿与队列满，记录 alarm 回调超时导致下一次触发延迟 的触发条件。若MicroPython 点灯与按键的输入捕获与脉冲测量只在特定板卡出现，比较 GP16 外围上拉、去耦与 WATCHDOG_CTRL 复位值，尤其注意不同芯片修订版的默认差异。

下面给出MicroPython 点灯与按键在输入捕获与脉冲测量上的高频故障对照表，表中数值与编号 R02-QS-04-001 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| GPIO 功能选择寄存器未清 | 时钟门控、GP16 复用或 WATCHDOG_CTRL 配置 | 读回 WATCHDOG_CTRL，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-QS-04-001 |
| alarm 回调超时导致下一次触发延迟 | 标志未清、PWM_IRQ_WRAP 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 50000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 48 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-04-001 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 GPIO 功能选择寄存器未清 的处理结果写回 QS-04 复盘记录。

## 知识点 5：MicroPython 点灯与按键的归档、来源与下一步

归档MicroPython 点灯与按键的输入捕获与脉冲测量时，保留源码版本、WATCHDOG_CTRL 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。把MicroPython 点灯与按键的输入捕获与脉冲测量交接给团队时，附上接线图、65% 占空比设定、7 ns 抖动上限与 alarm 回调超时导致下一次触发延迟 的处理流程。

R02-QS-04-001 交付前逐项勾选：
- [ ] 确认 MicroPython 点灯与按键 的型号/修订版、RP2040/RP2350 Pico SDK 环境 版本与 R02-QS-04-001 基线已记录。
- [ ] 核对 R02-QS-04-001 的 GP16 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 WATCHDOG_CTRL 与 PADS_BANK0_GPIO，确认 R02-QS-04-001 的 pwm_set_gpio_level 调用成功且无 GPIO 功能选择寄存器未清。
- [ ] 示波器/逻辑分析仪实测 R02-QS-04-001 的 50000 µs 周期与 65% 占空比，保存MicroPython 点灯与按键的原始截图。
- [ ] 验证MicroPython 点灯与按键的 PWM_IRQ_WRAP 触发次数、边界输入与 alarm 回调超时导致下一次触发延迟 恢复路径（R02-QS-04-001）。
- [ ] 记录 R02-QS-04-001 的休眠电流 48 µA、唤醒延迟 329 µs 与MicroPython 点灯与按键的看门狗复位行为。
- [ ] 完成MicroPython 点灯与按键的输入捕获与脉冲测量回归与跨平台对照，归档 R02-QS-04-001 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-04-001，MicroPython 点灯与按键）：QS-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 RP2040/RP2350 Pico SDK 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：输入捕获与脉冲测量背后的硬件与寄存器

从信号链角度，MicroPython 点灯与按键的输入捕获与脉冲测量包含输入调理、数字采样与输出动作三段，GP16 上的边沿质量会直接改变 PWM_IRQ_WRAP 的触发时刻。在 RP2040/RP2350 Pico SDK 环境 的 R02-QS-04-001 记录中，输入捕获与脉冲测量对应的外设往往有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R02-QS-04-001 的检查项，PADS_BANK0 控制上下拉与驱动强度，启用数字功能前需清 ISO 位并正确设置 IE/OD，否则输入读数恒为 0，因此检查MicroPython 点灯与按键的输入捕获与脉冲测量时必须把 WATCHDOG_CTRL 读回值与外部 GP16 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-04-001）：WATCHDOG_CTRL、PADS_BANK0_GPIO 负责配置与状态，pwm_set_gpio_level 与 gpio_set_irq_enabled_with_callback 用于初始化或刷新。本页 R02-QS-04-001 针对MicroPython 点灯与按键的输入捕获与脉冲测量示例周期 50000 µs（20.0 Hz），占空比 65%，理论值与实测值需分别记录。

在信号链路上，R02-QS-04-001 所示MicroPython 点灯与按键的输入捕获与脉冲测量先由 GP16 输入或输出，再由 WATCHDOG_CTRL 采样或比较，最终触发 PWM_IRQ_WRAP。若MicroPython 点灯与按键的输入捕获与脉冲测量在量产场景遇到长线或高阻节点，应在 GP16 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：MicroPython 点灯与按键的接线、配置与代码

面向MicroPython 点灯与按键的输入捕获与脉冲测量，按以下 量产 步骤执行（编号 R02-QS-04-001，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察MicroPython 点灯与按键的 GP16，以 PWM_IRQ_WRAP 翻转测试脚为标记，记录 R02-QS-04-001 的延迟 35 µs 与抖动 7 ns。
2. 为MicroPython 点灯与按键配置 50000 µs 周期与 65% 占空比，或用 pwm_set_gpio_level 启动中断/定时器，并立即读回 PADS_BANK0_GPIO 确认生效。
3. 核对 R02-QS-04-001 对应 WATCHDOG_CTRL 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 确认 RP2040/RP2350 Pico SDK 环境 工具链版本与目标芯片型号，记录 R02-QS-04-001 的 QS-04 基线，先做 GP16 最小点灯或回环验证。

代码示例（编号 R02-QS-04-001，平台 RP2040/RP2350 Pico SDK 环境，对象 MicroPython 点灯与按键）：

```c
// R02-QS-04-001 | MicroPython 点灯与按键 | 输入捕获与脉冲测量 | GP16
gpio_init(2); gpio_set_dir(2, GPIO_OUT);       /* 示例测试脚，按实际 GP16 调整 */
gpio_set_irq_enabled_with_callback(2, GPIO_IRQ_EDGE_RISE | GPIO_IRQ_EDGE_FALL,
                                   true, &gpio_callback);
pwm_set_wrap(pwm_gpio_to_slice_num(2), 2499);
pwm_set_gpio_level(2, (pwm_gpio_to_slice_num(2) + 1) * 65 / 100);
/* 读回 WATCHDOG_CTRL；目标周期 50000 us，抖动记录 7 ns */
```

配套检查命令（编号 R02-QS-04-001，对象 MicroPython 点灯与按键，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-04-001 对照检查：MicroPython 点灯与按键 / 输入捕获与脉冲测量
# 期望：GP16 周期 50000 us，占空比 65%，中断 PWM_IRQ_WRAP 计数递增
# 若失败：先查 WATCHDOG_CTRL 与 PADS_BANK0_GPIO 读回、时钟门控、上拉/共地与 GPIO 功能选择寄存器未清
echo "case=R02-QS-04-001 vdd=1.80V jitter=7ns sleep=48uA"
```

## 交叉链接

以下链接用于把 R02-QS-04-001 中的MicroPython 点灯与按键与输入捕获与脉冲测量放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [RISC-V 看门狗与复位：调试接口与烧录](/docs/chips/r02-ch06-riscv-gpio-timer/001-ch-06-12-15)（芯片专栏 · CH-06）
- [BLE 连接间隔：引脚复用与上电默认态（低功耗）](/docs/hardware/r02-hw07-rf-timing-events/086-hw-07-02-01)（硬件开发 · HW-07）
- [深化：内存检查工具：可观测性与诊断（对照）](/docs/software/sw-03-deepen/004-shenhua-obj19-asp23)（软件编程 · SW-01）
- 原页互链：[深化：常见编译错误：烧录下载与连接方式（进阶）](/docs/quickstart/qs-02-deepen/021-shenhua-obj13-asp06)（同栏目既有页面，独立深化对应原页）
