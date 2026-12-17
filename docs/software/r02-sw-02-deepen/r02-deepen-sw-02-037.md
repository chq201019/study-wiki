---
category: software
deepened_in: 第2层R02
description: Cortex-M 临界区的可观测性与日志追踪：面向 SW-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Cortex-M 临界区：可观测性与日志追踪（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Cortex-M 临界区：可观测性与日志追踪（边界与异常）

> 结论先行：本文面向 **Cortex-M 临界区** 的 **可观测性与日志追踪**，以 R02-SW-02-037 为可复现案例，给出 Rust/embedded-hal/Embassy 嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust GPIO、中断、定时器与 embedded-hal 入门」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-SW-02-037。

## 知识点 1：Cortex-M 临界区 · 可观测性与日志追踪：结论与边界

在 R02-SW-02-037 的台架记录里，Cortex-M 临界区的可观测性与日志追踪被拆成输入条件、输出响应与失败阈值三段，边界与异常阶段先确认边界再谈优化。Cortex-M 临界区在可观测性与日志追踪上的首要风险通常藏在默认配置里，R02-SW-02-037 要求先读回 embedded_hal::digital::InputPin 的复位值，再逐位写入目标配置。如果只能保留一条关于Cortex-M 临界区的可观测性与日志追踪结论，那就是：先锁定 GPIO17 与 IO_IRQ_BANK0 的对应关系，再验证周期 2000 µs 的时序。

对象「Cortex-M 临界区」在 R02-SW-02-037 中的关键约束为：cortex_m::interrupt::free 关闭中断执行闭包，内部不得调用会再次加锁的代码，临界区尽量短。围绕可观测性与日志追踪的边界与异常记录统一使用编号 R02-SW-02-037，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Cortex-M 临界区（SW-02，GPIO/中断/定时器，记录 R02-SW-02-037）。
- 目标主题：可观测性与日志追踪，模式：边界与异常，现场编号 R02-SW-02-037。
- 验收判据：GPIO17 电平正确、IO_IRQ_BANK0 计数可复现、周期误差不超过记录阈值 36 ns（R02-SW-02-037）。

## 知识点 2：可观测性与日志追踪背后的硬件与寄存器

从信号链角度，Cortex-M 临界区的可观测性与日志追踪包含输入调理、数字采样与输出动作三段，GPIO17 上的边沿质量会直接改变 IO_IRQ_BANK0 的触发时刻。若把Cortex-M 临界区的可观测性与日志追踪移植到另一颗芯片，先对比 embedded_hal::digital::InputPin、ExtiInput::wait_for_rising_edge 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R02-SW-02-037 的检查项，中断与主循环共享状态通常用 cortex_m::interrupt::Mutex 包裹 RefCell，访问时进入临界区，避免运行期借用冲突，因此检查Cortex-M 临界区的可观测性与日志追踪时必须把 embedded_hal::digital::InputPin 读回值与外部 GPIO17 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-02-037）：embedded_hal::digital::InputPin、cortex_m::interrupt::free 负责配置与状态，ExtiInput::wait_for_rising_edge 与 Timer::after_millis 用于初始化或刷新。本页 R02-SW-02-037 针对Cortex-M 临界区的可观测性与日志追踪示例周期 2000 µs（500.0 Hz），占空比 75%，理论值与实测值需分别记录。

在信号链路上，R02-SW-02-037 所示Cortex-M 临界区的可观测性与日志追踪先由 GPIO17 输入或输出，再由 embedded_hal::digital::InputPin 采样或比较，最终触发 IO_IRQ_BANK0。若Cortex-M 临界区的可观测性与日志追踪在边界与异常场景遇到长线或高阻节点，应在 GPIO17 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 3：可复现步骤：可观测性与日志追踪 的 Cortex-M 临界区 配置

面向Cortex-M 临界区的可观测性与日志追踪，按以下 边界与异常 步骤执行（编号 R02-SW-02-037，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向Cortex-M 临界区的可观测性与日志追踪注入 probe-rs: target voltage too low 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-02-037 的错误码与恢复路径符合预期。
2. 确认 Rust/embedded-hal/Embassy 嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-02-037 的 SW-02 基线，先做 GPIO17 最小点灯或回环验证。
3. 用示波器或逻辑分析仪观察Cortex-M 临界区的 GPIO17，以 IO_IRQ_BANK0 翻转测试脚为标记，记录 R02-SW-02-037 的延迟 33 µs 与抖动 36 ns。
4. 核对 R02-SW-02-037 对应 embedded_hal::digital::InputPin 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-SW-02-037，平台 Rust/embedded-hal/Embassy 嵌入式环境，对象 Cortex-M 临界区）：

```rust
// R02-SW-02-037 | Cortex-M 临界区 | 可观测性与日志追踪 | GPIO17
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    cortex_m::asm::delay(2000000); // 目标周期 2000 us 示例
    pin.set_low()?;
    Ok(())
}
// CountDown/Timer trait 需固定时钟源；占空比 75%，检查 embedded_hal::digital::InputPin
```

配套检查命令（编号 R02-SW-02-037，对象 Cortex-M 临界区，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-02-037 对照检查：Cortex-M 临界区 / 可观测性与日志追踪
# 期望：GPIO17 周期 2000 us，占空比 75%，中断 IO_IRQ_BANK0 计数递增
# 若失败：先查 embedded_hal::digital::InputPin 与 cortex_m::interrupt::free 读回、时钟门控、上拉/共地与 probe-rs: target voltage too low
echo "case=R02-SW-02-037 vdd=1.80V jitter=36ns sleep=51uA"
```

案例记录 R02-SW-02-037：在某次边界与异常验证中，Cortex-M 临界区出现“probe-rs: target voltage too low”。现场先测量 1.80 V 供电与 GPIO17 对地阻抗，按 R02-SW-02-037 流程再用逻辑分析仪确认Cortex-M 临界区的 IO_IRQ_BANK0 是否有边沿，随后读回 embedded_hal::digital::InputPin 发现目标位未生效，原因是初始化顺序与 ExtiInput::wait_for_rising_edge 的调用时机冲突。修正 R02-SW-02-037 后周期恢复到 2000 µs、占空比 75%，抖动降至 36 ns，休眠电流回到 51 µA。

## 知识点 4：Cortex-M 临界区的验收清单与复盘

验收Cortex-M 临界区的可观测性与日志追踪时，至少检查 GPIO17 电平、IO_IRQ_BANK0 触发次数、2000 µs 周期与 51 µA 休眠电流四项。如果Cortex-M 临界区的可观测性与日志追踪用于量产，需补充 1.80 V 拉偏、温度循环、GPIO17 短路保护与 IO_IRQ_BANK0 长时间计数测试记录。

R02-SW-02-037 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 的型号/修订版、Rust/embedded-hal/Embassy 嵌入式环境 版本与 R02-SW-02-037 基线已记录。
- [ ] 核对 R02-SW-02-037 的 GPIO17 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 embedded_hal::digital::InputPin 与 cortex_m::interrupt::free，确认 R02-SW-02-037 的 ExtiInput::wait_for_rising_edge 调用成功且无 probe-rs: target voltage too low。
- [ ] 示波器/逻辑分析仪实测 R02-SW-02-037 的 2000 µs 周期与 75% 占空比，保存Cortex-M 临界区的原始截图。
- [ ] 验证Cortex-M 临界区的 IO_IRQ_BANK0 触发次数、边界输入与 E0382 所有权移动后继续使用 恢复路径（R02-SW-02-037）。
- [ ] 记录 R02-SW-02-037 的休眠电流 51 µA、唤醒延迟 337 µs 与Cortex-M 临界区的看门狗复位行为。
- [ ] 完成Cortex-M 临界区的可观测性与日志追踪回归与跨平台对照，归档 R02-SW-02-037 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-02-037，Cortex-M 临界区）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Rust/embedded-hal/Embassy 嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：Cortex-M 临界区的边界条件与恢复

若Cortex-M 临界区的可观测性与日志追踪只在特定板卡出现，比较 GPIO17 外围上拉、去耦与 embedded_hal::digital::InputPin 复位值，尤其注意不同芯片修订版的默认差异。当Cortex-M 临界区的可观测性与日志追踪在低功耗唤醒后失效，检查 embedded_hal::digital::InputPin 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 GPIO17 电平是否已稳定。

下面给出Cortex-M 临界区在可观测性与日志追踪上的高频故障对照表，表中数值与编号 R02-SW-02-037 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| probe-rs: target voltage too low | 时钟门控、GPIO17 复用或 embedded_hal::digital::InputPin 配置 | 读回 embedded_hal::digital::InputPin，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-SW-02-037 |
| E0382 所有权移动后继续使用 | 标志未清、IO_IRQ_BANK0 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 2000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 51 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-02-037 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 probe-rs: target voltage too low 的处理结果写回 SW-02 复盘记录。

## 知识点 6：对照与取舍：可观测性与日志追踪 的另一种实现

对Cortex-M 临界区的可观测性与日志追踪做兼容设计时，用薄抽象层封装 ExtiInput::wait_for_rising_edge 与 embedded_hal::digital::InputPin，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。从量产角度，Cortex-M 临界区的可观测性与日志追踪的 probe-rs: target voltage too low 与 E0382 所有权移动后继续使用 应纳入产测脚本，配合 GPIO17 回环与 IO_IRQ_BANK0 计数判定，避免不良品流入下一工位。

跨平台与版本对照（以 R02-SW-02-037 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | embedded_hal::digital::InputPin + IO_IRQ_BANK0 | 软件轮询或另一平台 ExtiInput::wait_for_rising_edge | 硬实时优先硬件外设 |
| 定时精度 | 目标 2000 µs，抖动 36 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 51 µA，唤醒 337 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust/embedded-hal/Embassy 嵌入式环境 的 ExtiInput::wait_for_rising_edge | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17 后，重新执行 R02-SW-02-037 的同一组 2000 µs/75% 用例，若 Cortex-M 临界区 的 可观测性与日志追踪 涉及低功耗唤醒，还需复测 337 µs 唤醒延迟与静态电流。

## 知识点 7：Cortex-M 临界区的实测与 可观测性与日志追踪 验证

测量Cortex-M 临界区的可观测性与日志追踪之前先校准示波器探头并检查接地弹簧，R02-SW-02-037 要求保存通道衰减比、时基与触发电平，保证他人可复现。为了验证Cortex-M 临界区的可观测性与日志追踪，台架同时接入示波器与串口时间戳：理论周期 2000 µs，实测需记录均值、最大值与 36 ns 级抖动。

下表为 R02-SW-02-037 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-02-037 | 2000 µs / 500.0 Hz | 2000 µs | 偏差需在阈值内 |
| 占空比 | 75% | 75% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 36 ns（示例上限） | 36 ns（IO_IRQ_BANK0 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 51 µA | 51 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 337 µs | 331 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-02-037 时把Cortex-M 临界区的可观测性与日志追踪拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO17 波形正常但 IO_IRQ_BANK0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 cortex_m::interrupt::free。

## 交叉链接

以下链接用于把 R02-SW-02-037 中的Cortex-M 临界区与可观测性与日志追踪放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [输入捕获测频：跨平台HAL对照（面试）](/docs/hardware/r02-hw03-timer-pwm-capture/115-hw-03-05-16)（硬件开发 · HW-03）
- [测试与门禁阶段项目：第一周计划与日程（验收）](/docs/course/r02-cr04-embedded-gpio-roadmap/053-cr-04-07-13)（课程路线 · CR-04）
- [深化：RP2040 时钟与休眠：调试接口与烧录（进阶）](/docs/chips/r02-ch-03-deepen/r02-deepen-ch-03-012)（芯片专栏 · CH-03）
- 原页互链：[深化：Git 提交规范：代码规范与评审（实战）](/docs/software/sw-05-deepen/029-shenhua-obj08-asp20)（同栏目既有页面，独立深化对应原页）
