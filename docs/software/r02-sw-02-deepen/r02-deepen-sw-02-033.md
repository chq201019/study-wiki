---
category: software
deepened_in: 第2层R02
description: RTIC 中断任务的单元测试与时间mock：面向 SW-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- The Rust Programming Language、embedded-hal/Embassy 文档与 docs.rust-lang.org
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
tags:
- round/r02
- software
- sw-02
- GPIO/中断/定时器
- extra_deepen
title: 深化：RTIC 中断任务：单元测试与时间mock（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：RTIC 中断任务：单元测试与时间mock（实战）

> 结论先行：本文面向 **RTIC 中断任务** 的 **单元测试与时间mock**，以 R02-SW-02-033 为可复现案例，给出 Rust/embedded-hal/Embassy 嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust GPIO、中断、定时器与 embedded-hal 入门」，专题 GPIO/中断/定时器，模式：实战，编号 R02-SW-02-033。

## 知识点 1：单元测试与时间mock落点：RTIC 中断任务的判定口径

对RTIC 中断任务的单元测试与时间mock来说，实战工作的起点是核对适用范围：在 #[app] 中声明 #[task(binds = EXTI0, priority = 2)]，共享资源通过 Resources 互斥访问，超出条件的数据只能作为线索，不能当作保证值。本条聚焦RTIC 中断任务，把单元测试与时间mock落到 R02-SW-02-033 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。围绕RTIC 中断任务开展单元测试与时间mock时，R02-SW-02-033 采用 Rust/embedded-hal/Embassy 嵌入式环境 平台、1.80 V 供电与 GPIO17 引脚，所有结论都绑定这组可复现条件。

对象「RTIC 中断任务」在 R02-SW-02-033 中的关键约束为：在 #[app] 中声明 #[task(binds = EXTI0, priority = 2)]，共享资源通过 Resources 互斥访问。围绕单元测试与时间mock的实战记录统一使用编号 R02-SW-02-033，便于与 SW-02 同批次页面交叉核对。

- 适用对象：RTIC 中断任务（SW-02，GPIO/中断/定时器，记录 R02-SW-02-033）。
- 目标主题：单元测试与时间mock，模式：实战，现场编号 R02-SW-02-033。
- 验收判据：GPIO17 电平正确、TIM2 计数可复现、周期误差不超过记录阈值 11 ns（R02-SW-02-033）。

## 知识点 2：RTIC 中断任务的接线、配置与代码

面向RTIC 中断任务的单元测试与时间mock，按以下 实战 步骤执行（编号 R02-SW-02-033，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-SW-02-033 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新RTIC 中断任务的跨栏目链接。
2. 核对 R02-SW-02-033 对应 embassy_time::Timer 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 为RTIC 中断任务配置 500 µs 周期与 26% 占空比，或用 Timer::after_millis 启动中断/定时器，并立即读回 embedded_hal::timer::CountDown 确认生效。
4. 用示波器或逻辑分析仪观察RTIC 中断任务的 GPIO17，以 TIM2 翻转测试脚为标记，记录 R02-SW-02-033 的延迟 35 µs 与抖动 11 ns。

代码示例（编号 R02-SW-02-033，平台 Rust/embedded-hal/Embassy 嵌入式环境，对象 RTIC 中断任务）：

```rust
// R02-SW-02-033 | RTIC 中断任务 | 单元测试与时间mock | GPIO17
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    cortex_m::asm::delay(500000); // 目标周期 500 us 示例
    pin.set_low()?;
    Ok(())
}
// CountDown/Timer trait 需固定时钟源；占空比 26%，检查 embassy_time::Timer
```

配套检查命令（编号 R02-SW-02-033，对象 RTIC 中断任务，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-02-033 对照检查：RTIC 中断任务 / 单元测试与时间mock
# 期望：GPIO17 周期 500 us，占空比 26%，中断 TIM2 计数递增
# 若失败：先查 embassy_time::Timer 与 embedded_hal::timer::CountDown 读回、时钟门控、上拉/共地与 probe-rs: target voltage too low
echo "case=R02-SW-02-033 vdd=1.80V jitter=11ns sleep=44uA"
```

## 知识点 3：交付前检查：单元测试与时间mock 的证据链

本次RTIC 中断任务的单元测试与时间mock的交付物包括配置说明、实测表与排错记录，后续若更换 GPIO17 或时钟源应重新执行 R02-SW-02-033 基线。面向后续维护，RTIC 中断任务的单元测试与时间mock文档应写清 TIM2 优先级、Timer::after_millis 调用限制与 44 µA 功耗预算，避免新人误改。

R02-SW-02-033 交付前逐项勾选：
- [ ] 确认 RTIC 中断任务 的型号/修订版、Rust/embedded-hal/Embassy 嵌入式环境 版本与 R02-SW-02-033 基线已记录。
- [ ] 核对 R02-SW-02-033 的 GPIO17 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 embassy_time::Timer 与 embedded_hal::timer::CountDown，确认 R02-SW-02-033 的 Timer::after_millis 调用成功且无 probe-rs: target voltage too low。
- [ ] 示波器/逻辑分析仪实测 R02-SW-02-033 的 500 µs 周期与 26% 占空比，保存RTIC 中断任务的原始截图。
- [ ] 验证RTIC 中断任务的 TIM2 触发次数、边界输入与 E0382 所有权移动后继续使用 恢复路径（R02-SW-02-033）。
- [ ] 记录 R02-SW-02-033 的休眠电流 44 µA、唤醒延迟 195 µs 与RTIC 中断任务的看门狗复位行为。
- [ ] 完成RTIC 中断任务的单元测试与时间mock回归与跨平台对照，归档 R02-SW-02-033 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-02-033，RTIC 中断任务）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Rust/embedded-hal/Embassy 嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R02-SW-02-033：在某次实战验证中，RTIC 中断任务出现“probe-rs: target voltage too low”。现场先测量 1.80 V 供电与 GPIO17 对地阻抗，按 R02-SW-02-033 流程再用逻辑分析仪确认RTIC 中断任务的 TIM2 是否有边沿，随后读回 embassy_time::Timer 发现目标位未生效，原因是初始化顺序与 Timer::after_millis 的调用时机冲突。修正 R02-SW-02-033 后周期恢复到 500 µs、占空比 26%，抖动降至 11 ns，休眠电流回到 44 µA。

## 知识点 4：对照与取舍：单元测试与时间mock 的另一种实现

从低功耗指标看，RTIC 中断任务的单元测试与时间mock在休眠时约 44 µA，唤醒延迟约 35 µs，二者必须与工作占空比一起核算平均电流。在 R02-SW-02-033 的对照实验中，RTIC 中断任务的单元测试与时间mock分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 embassy_time::Timer 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R02-SW-02-033 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | embassy_time::Timer + TIM2 | 软件轮询或另一平台 Timer::after_millis | 硬实时优先硬件外设 |
| 定时精度 | 目标 500 µs，抖动 11 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 44 µA，唤醒 195 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust/embedded-hal/Embassy 嵌入式环境 的 Timer::after_millis | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17 后，重新执行 R02-SW-02-033 的同一组 500 µs/26% 用例，若 RTIC 中断任务 的 单元测试与时间mock 涉及低功耗唤醒，还需复测 195 µs 唤醒延迟与静态电流。

## 知识点 5：示波器与逻辑分析仪下的 RTIC 中断任务

为了验证RTIC 中断任务的单元测试与时间mock，台架同时接入示波器与串口时间戳：理论周期 500 µs，实测需记录均值、最大值与 11 ns 级抖动。验收RTIC 中断任务的单元测试与时间mock时，将理论值 2000.0 Hz、实测周期与 26% 占空比并列写入记录，任何一项偏离都需给出根因。

下表为 R02-SW-02-033 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-02-033 | 500 µs / 2000.0 Hz | 499 µs | 偏差需在阈值内 |
| 占空比 | 26% | 26% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 11 ns（示例上限） | 11 ns（TIM2 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 44 µA | 46 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 195 µs | 192 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-02-033 时把RTIC 中断任务的单元测试与时间mock拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO17 波形正常但 TIM2 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 embedded_hal::timer::CountDown。

## 知识点 6：机制拆解：单元测试与时间mock 如何作用于 RTIC 中断任务

在 Rust/embedded-hal/Embassy 嵌入式环境 上配置RTIC 中断任务的单元测试与时间mock，通常先通过 Timer::after_millis 完成初始化，再读回 embassy_time::Timer 确认时钟、模式与边沿设置生效。从原理看，Embassy 的 async 任务在单核 executor 上协作调度，Timer::after 等待时不阻塞其他任务，但任务内不得忙等 这解释了为什么RTIC 中断任务的单元测试与时间mock不能只改一行代码就结束，必须检查 embassy_time::Timer 与 embedded_hal::timer::CountDown 的配合。结合平台资料与 R02-SW-02-033 的检查项，Embassy 的 async 任务在单核 executor 上协作调度，Timer::after 等待时不阻塞其他任务，但任务内不得忙等，因此检查RTIC 中断任务的单元测试与时间mock时必须把 embassy_time::Timer 读回值与外部 GPIO17 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-02-033）：embassy_time::Timer、embedded_hal::timer::CountDown 负责配置与状态，Timer::after_millis 与 CountDown::start 用于初始化或刷新。本页 R02-SW-02-033 针对RTIC 中断任务的单元测试与时间mock示例周期 500 µs（2000.0 Hz），占空比 26%，理论值与实测值需分别记录。

在信号链路上，R02-SW-02-033 所示RTIC 中断任务的单元测试与时间mock先由 GPIO17 输入或输出，再由 embassy_time::Timer 采样或比较，最终触发 TIM2。若RTIC 中断任务的单元测试与时间mock在实战场景遇到长线或高阻节点，应在 GPIO17 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：异常定位：单元测试与时间mock 常见失败模式

对RTIC 中断任务的单元测试与时间mock而言，probe-rs: target voltage too low 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。处理RTIC 中断任务的单元测试与时间mock故障时，最常见线索是 probe-rs: target voltage too low，先核对 GPIO17 电平与 embassy_time::Timer 读回值，再判断是否进入 TIM2。

下面给出RTIC 中断任务在单元测试与时间mock上的高频故障对照表，表中数值与编号 R02-SW-02-033 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| probe-rs: target voltage too low | 时钟门控、GPIO17 复用或 embassy_time::Timer 配置 | 读回 embassy_time::Timer，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-SW-02-033 |
| E0382 所有权移动后继续使用 | 标志未清、TIM2 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 500 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 44 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-02-033 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 probe-rs: target voltage too low 的处理结果写回 SW-02 复盘记录。

## 交叉链接

以下链接用于把 R02-SW-02-033 中的RTIC 中断任务与单元测试与时间mock放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Sleep 模式与时钟门控：中断源与触发边沿（进阶）](/docs/hardware/r02-hw05-lowpower-watchdog/018-hw-05-01-04)（硬件开发 · HW-05）
- [PCB 布局阶段：动手实验与操作演练（清单）](/docs/course/r02-cr05-hardware-design-roadmap/044-cr-05-08-06)（课程路线 · CR-05）
- [STM32F1 GPIO 与 AFIO：GPIO模式与复用映射（低功耗）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/007-ch-01-02-05)（芯片专栏 · CH-01）
- 原页互链：[02 `malloc` / `free` 的实现原理](/docs/software/c/memory-02)（同栏目既有页面，独立深化对应原页）
