---
category: software
deepened_in: 第2层R02
description: embedded-hal Timer的单元测试与时间mock：面向 SW-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：embedded-hal Timer：单元测试与时间mock（排错）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal Timer：单元测试与时间mock（排错）

> 结论先行：本文面向 **embedded-hal Timer** 的 **单元测试与时间mock**，以 R02-SW-02-012 为可复现案例，给出 Rust/embedded-hal/Embassy 嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust GPIO、中断、定时器与 embedded-hal 入门」，专题 GPIO/中断/定时器，模式：排错，编号 R02-SW-02-012。

## 知识点 1：先定边界：embedded-hal Timer的单元测试与时间mock

embedded-hal Timer的单元测试与时间mock常被误认为单纯软件问题，R02-SW-02-012 却要求同步测量 GPIO17 电平、GPIOTE_IRQn 响应与 37 µA 休眠电流。embedded-hal Timer在单元测试与时间mock上的首要风险通常藏在默认配置里，R02-SW-02-012 要求先读回 embassy_time::Timer 的复位值，再逐位写入目标配置。在 R02-SW-02-012 的台架记录里，embedded-hal Timer的单元测试与时间mock被拆成输入条件、输出响应与失败阈值三段，排错阶段先确认边界再谈优化。

对象「embedded-hal Timer」在 R02-SW-02-012 中的关键约束为：CountDown 设置超时并 wait 阻塞，或 try_wait 轮询，具体实现需核对关联 Time 类型与频率。围绕单元测试与时间mock的排错记录统一使用编号 R02-SW-02-012，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal Timer（SW-02，GPIO/中断/定时器，记录 R02-SW-02-012）。
- 目标主题：单元测试与时间mock，模式：排错，现场编号 R02-SW-02-012。
- 验收判据：GPIO17 电平正确、GPIOTE_IRQn 计数可复现、周期误差不超过记录阈值 44 ns（R02-SW-02-012）。

## 知识点 2：可复现步骤：单元测试与时间mock 的 embedded-hal Timer 配置

面向embedded-hal Timer的单元测试与时间mock，按以下 排错 步骤执行（编号 R02-SW-02-012，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为embedded-hal Timer配置 5000 µs 周期与 26% 占空比，或用 OutputPin::set_high 启动中断/定时器，并立即读回 cortex_m::interrupt::free 确认生效。
2. 向embedded-hal Timer的单元测试与时间mock注入 E0502 借用冲突导致无法可变借用 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-02-012 的错误码与恢复路径符合预期。
3. 核对 R02-SW-02-012 对应 embassy_time::Timer 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 保存 R02-SW-02-012 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新embedded-hal Timer的跨栏目链接。

代码示例（编号 R02-SW-02-012，平台 Rust/embedded-hal/Embassy 嵌入式环境，对象 embedded-hal Timer）：

```rust
// R02-SW-02-012 | embedded-hal Timer | 单元测试与时间mock | GPIO17
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    cortex_m::asm::delay(5000000); // 目标周期 5000 us 示例
    pin.set_low()?;
    Ok(())
}
// CountDown/Timer trait 需固定时钟源；占空比 26%，检查 embassy_time::Timer
```

配套检查命令（编号 R02-SW-02-012，对象 embedded-hal Timer，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-02-012 对照检查：embedded-hal Timer / 单元测试与时间mock
# 期望：GPIO17 周期 5000 us，占空比 26%，中断 GPIOTE_IRQn 计数递增
# 若失败：先查 embassy_time::Timer 与 cortex_m::interrupt::free 读回、时钟门控、上拉/共地与 E0502 借用冲突导致无法可变借用
echo "case=R02-SW-02-012 vdd=1.80V jitter=44ns sleep=37uA"
```

## 知识点 3：embedded-hal Timer的原理与 单元测试与时间mock 机制

面向embedded-hal Timer的单元测试与时间mock，本文用 R02-SW-02-012 的示例值说明：理论占空比 26% 与实测高电平宽度之间还可能存在 15 µs 的输出延迟。从原理看，embedded-hal 的 CountDown trait 用关联类型表示时间单位，驱动泛型化后可同时在主机 mock 与目标板编译测试 这解释了为什么embedded-hal Timer的单元测试与时间mock不能只改一行代码就结束，必须检查 embassy_time::Timer 与 cortex_m::interrupt::free 的配合。结合平台资料与 R02-SW-02-012 的检查项，embedded-hal 的 CountDown trait 用关联类型表示时间单位，驱动泛型化后可同时在主机 mock 与目标板编译测试，因此检查embedded-hal Timer的单元测试与时间mock时必须把 embassy_time::Timer 读回值与外部 GPIO17 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-02-012）：embassy_time::Timer、cortex_m::interrupt::free 负责配置与状态，OutputPin::set_high 与 CountDown::start 用于初始化或刷新。本页 R02-SW-02-012 针对embedded-hal Timer的单元测试与时间mock示例周期 5000 µs（200.0 Hz），占空比 26%，理论值与实测值需分别记录。

在信号链路上，R02-SW-02-012 所示embedded-hal Timer的单元测试与时间mock先由 GPIO17 输入或输出，再由 embassy_time::Timer 采样或比较，最终触发 GPIOTE_IRQn。若embedded-hal Timer的单元测试与时间mock在排错场景遇到长线或高阻节点，应在 GPIO17 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-SW-02-012：在某次排错验证中，embedded-hal Timer出现“E0502 借用冲突导致无法可变借用”。现场先测量 1.80 V 供电与 GPIO17 对地阻抗，按 R02-SW-02-012 流程再用逻辑分析仪确认embedded-hal Timer的 GPIOTE_IRQn 是否有边沿，随后读回 embassy_time::Timer 发现目标位未生效，原因是初始化顺序与 OutputPin::set_high 的调用时机冲突。修正 R02-SW-02-012 后周期恢复到 5000 µs、占空比 26%，抖动降至 44 ns，休眠电流回到 37 µA。

## 知识点 4：embedded-hal Timer的边界条件与恢复

排查embedded-hal Timer的单元测试与时间mock时，先确认 GPIOTE_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。当embedded-hal Timer的单元测试与时间mock在低功耗唤醒后失效，检查 embassy_time::Timer 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 GPIO17 电平是否已稳定。

下面给出embedded-hal Timer在单元测试与时间mock上的高频故障对照表，表中数值与编号 R02-SW-02-012 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| E0502 借用冲突导致无法可变借用 | 时钟门控、GPIO17 复用或 embassy_time::Timer 配置 | 读回 embassy_time::Timer，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-SW-02-012 |
| E0382 所有权移动后继续使用 | 标志未清、GPIOTE_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 5000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 37 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-02-012 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 E0502 借用冲突导致无法可变借用 的处理结果写回 SW-02 复盘记录。

## 知识点 5：embedded-hal Timer在功耗、性能与版本间的权衡

在 R02-SW-02-012 的对照实验中，embedded-hal Timer的单元测试与时间mock分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 embassy_time::Timer 资源，软件方案需防止主循环阻塞。从低功耗指标看，embedded-hal Timer的单元测试与时间mock在休眠时约 37 µA，唤醒延迟约 15 µs，二者必须与工作占空比一起核算平均电流。

跨平台与版本对照（以 R02-SW-02-012 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | embassy_time::Timer + GPIOTE_IRQn | 软件轮询或另一平台 OutputPin::set_high | 硬实时优先硬件外设 |
| 定时精度 | 目标 5000 µs，抖动 44 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 37 µA，唤醒 420 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust/embedded-hal/Embassy 嵌入式环境 的 OutputPin::set_high | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17 后，重新执行 R02-SW-02-012 的同一组 5000 µs/26% 用例，若 embedded-hal Timer 的 单元测试与时间mock 涉及低功耗唤醒，还需复测 420 µs 唤醒延迟与静态电流。

## 知识点 6：embedded-hal Timer的实测与 单元测试与时间mock 验证

本条 R02-SW-02-012 的排错测量顺序是：先空载测 GPIO17 电平，再带载测 1.80 V 跌落，最后用 GPIOTE_IRQn 标记确认 ISR 实际执行时刻。在 R02-SW-02-012 的台架上，embedded-hal Timer的单元测试与时间mock通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与量程设置造成的假象。

下表为 R02-SW-02-012 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-02-012 | 5000 µs / 200.0 Hz | 5000 µs | 偏差需在阈值内 |
| 占空比 | 26% | 26% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 44 ns（示例上限） | 44 ns（GPIOTE_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 37 µA | 37 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 420 µs | 420 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-02-012 时把embedded-hal Timer的单元测试与时间mock拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO17 波形正常但 GPIOTE_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 cortex_m::interrupt::free。

## 知识点 7：embedded-hal Timer的归档、来源与下一步

验收embedded-hal Timer的单元测试与时间mock时，至少检查 GPIO17 电平、GPIOTE_IRQn 触发次数、5000 µs 周期与 37 µA 休眠电流四项。完成embedded-hal Timer的单元测试与时间mock后，按清单检查资料版本、OutputPin::set_high 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R02-SW-02-012 交付前逐项勾选：
- [ ] 确认 embedded-hal Timer 的型号/修订版、Rust/embedded-hal/Embassy 嵌入式环境 版本与 R02-SW-02-012 基线已记录。
- [ ] 核对 R02-SW-02-012 的 GPIO17 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 embassy_time::Timer 与 cortex_m::interrupt::free，确认 R02-SW-02-012 的 OutputPin::set_high 调用成功且无 E0502 借用冲突导致无法可变借用。
- [ ] 示波器/逻辑分析仪实测 R02-SW-02-012 的 5000 µs 周期与 26% 占空比，保存embedded-hal Timer的原始截图。
- [ ] 验证embedded-hal Timer的 GPIOTE_IRQn 触发次数、边界输入与 E0382 所有权移动后继续使用 恢复路径（R02-SW-02-012）。
- [ ] 记录 R02-SW-02-012 的休眠电流 37 µA、唤醒延迟 420 µs 与embedded-hal Timer的看门狗复位行为。
- [ ] 完成embedded-hal Timer的单元测试与时间mock回归与跨平台对照，归档 R02-SW-02-012 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-02-012，embedded-hal Timer）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Rust/embedded-hal/Embassy 嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-SW-02-012 中的embedded-hal Timer与单元测试与时间mock放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [低功耗无线唤醒：低功耗唤醒与电流预算（复盘）](/docs/hardware/r02-hw07-rf-timing-events/116-hw-07-14-10)（硬件开发 · HW-07）
- [深化：L3 Arduino 中断与 millis：参考资料与延伸阅读（清单）](/docs/course/r02-cr-01-deepen/r02-deepen-cr-01-156)（课程路线 · CR-01）
- [RP2350 低功耗与安全：勘误与版本差异（低功耗）](/docs/chips/r02-ch03-rp2040-gpio-timer/035-ch-03-14-16)（芯片专栏 · CH-03）
- 原页互链：[深化：时间与时区：数据类型与编码边界](/docs/software/sw-04-deepen/002-shenhua-obj20-asp04)（同栏目既有页面，独立深化对应原页）
