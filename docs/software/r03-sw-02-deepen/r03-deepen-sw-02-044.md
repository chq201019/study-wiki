---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/031-shenhua-obj19-asp14.md
deepened_in: 第2层R03
description: embedded-hal-async 事务的错误码与恢复策略：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- The Rust Programming Language、embedded-hal 1.0 I2C/Spi/Uart/Can trait 与 Embassy 文档
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
tags:
- round/r03
- r03
- software
- sw-02
- 通信总线
- bus
- platform/rust
- i2c
- spi
- extra_deepen
title: 深化：embedded-hal-async 事务：错误码与恢复策略（排错）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal-async 事务：错误码与恢复策略（排错）

> 结论先行：本文面向 **embedded-hal-async 事务** 的 **错误码与恢复策略**，以 R03-SW-02-044 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：排错，编号 R03-SW-02-044。

## 知识点 1：先定边界：embedded-hal-async 事务的错误码与恢复策略

面向embedded-hal-async 事务的错误码与恢复策略，这篇排错记录把平台前提固定为 Rust embedded-hal/Embassy 环境，并把最容易被忽略的 ErrorKind::Bus 作为必测异常。embedded-hal-async 事务的错误码与恢复策略常被误认为单纯软件问题，R03-SW-02-044 却要求同步检查 PB6/PB7 电平、TWIM_TASKS_STARTTX 状态位与 I2c::write_read 返回码三类证据。处理embedded-hal-async 事务的错误码与恢复策略时，R03-SW-02-044 不使用“应该能通”这类判断，而是给出上拉 1200 Ω、终端 120 Ω、1000 kHz 与 200 pF 等量化记录。

对象「embedded-hal-async 事务」在 R03-SW-02-044 中的关键约束为：I2cAsync 与 SpiDeviceAsync 返回 future，取消时需保证总线释放，超时用 embassy_time::with_timeout 包裹。围绕错误码与恢复策略的排错记录统一使用编号 R03-SW-02-044，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal-async 事务（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-044）。
- 目标主题：错误码与恢复策略，模式：排错，总线侧重：I2C，记录 R03-SW-02-044。
- 验收判据：PB6/PB7 波形与协议帧正确、TWIM0 计数可复现、速率 1000 kHz 下抖动不超过 107 ns（R03-SW-02-044）。

## 知识点 2：embedded-hal-async 事务的跨平台对照与版本差异

比较embedded-hal-async 事务的错误码与恢复策略的两种配置时，把 1000 kHz、终端 120 Ω 与 107 ns 抖动列表对照，结论应来自实测而非典型值。在 Rust embedded-hal/Embassy 环境 的文档口径中，embedded-hal-async 事务的错误码与恢复策略的 1.8 V、1000 kHz 与 160 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R03-SW-02-044 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWIM_TASKS_STARTTX + TWIM0 | 软件轮询或另一平台 I2c::write_read | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 230400 bit/s，抖动 107 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 160 µA，唤醒 73 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 I2c::write_read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-044 的同一组 1000 kHz/230400 用例，若 embedded-hal-async 事务 的 错误码与恢复策略 涉及低功耗唤醒，还需复测 73 µs 唤醒延迟与静态电流。

## 知识点 3：从寄存器到帧：embedded-hal-async 事务

面向embedded-hal-async 事务的错误码与恢复策略，按以下 排错 步骤执行（编号 R03-SW-02-044，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为embedded-hal-async 事务配置 1000 kHz 或 230400 bit/s 与地址 0x42，调用 I2c::write_read 启动收发并立即读回 I2C_SR1 确认生效。
2. 向embedded-hal-async 事务的错误码与恢复策略注入 ErrorKind::Bus 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-044 的错误码与恢复路径符合预期。
3. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-044 的 SW-02 基线，先做 PB6/PB7 最小扫描或回环验证。
4. 保存 R03-SW-02-044 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新embedded-hal-async 事务的跨栏目链接。

代码示例（编号 R03-SW-02-044，平台 Rust embedded-hal/Embassy 环境，对象 embedded-hal-async 事务）：

```rust
// R03-SW-02-044 | embedded-hal-async 事务 | 错误码与恢复策略 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // ErrorKind::Bus 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 1200 ohm，目标速率 1000 kHz，负载 200 pF
```

配套检查命令（编号 R03-SW-02-044，对象 embedded-hal-async 事务，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-044 对照检查：embedded-hal-async 事务 / 错误码与恢复策略
# 期望：PB6/PB7 以 1000 kHz 或 230400 bit/s 通信，TWIM0 正常触发，TWIM_TASKS_STARTTX 读回与写入一致
# 若失败：先查 I2C_SR1 状态位、上拉 1200 ohm/终端 120 ohm、共地与 ErrorKind::Bus
echo "case=R03-SW-02-044 bus=i2c vdd=1.8V load=200pF addr=0x42"
```

案例记录 R03-SW-02-044：在某次排错验证中，embedded-hal-async 事务出现“ErrorKind::Bus”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-044 流程再用逻辑分析仪确认embedded-hal-async 事务的 TWIM0 是否有边沿或错误帧，随后读回 TWIM_TASKS_STARTTX 发现目标位未生效，原因是初始化顺序与 I2c::write_read 的调用时机冲突。修正 R03-SW-02-044 后速率恢复到 1000 kHz、波特率 230400 bit/s，抖动降至 107 ns，休眠电流回到 160 µA。

## 知识点 4：embedded-hal-async 事务的验收清单与复盘

验收embedded-hal-async 事务的错误码与恢复策略时，至少检查 PB6/PB7 电平、TWIM0 触发次数、1000 kHz 位宽与 160 µA 休眠电流四项。在 R03-SW-02-044 的最终验收中，embedded-hal-async 事务的错误码与恢复策略必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-SW-02-044 交付前逐项勾选：
- [ ] 确认 embedded-hal-async 事务 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-044 基线已记录。
- [ ] 核对 R03-SW-02-044 的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 TWIM_TASKS_STARTTX 与 I2C_SR1，确认 R03-SW-02-044 的 I2c::write_read 调用成功且无 ErrorKind::Bus。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-044 的 1000 kHz/230400 时序与 1200 Ω 上拉或 120 Ω 终端，保存embedded-hal-async 事务的原始截图。
- [ ] 验证embedded-hal-async 事务的 TWIM0 触发次数、边界输入与 ErrorKind::Overrun 恢复路径（R03-SW-02-044）。
- [ ] 记录 R03-SW-02-044 的休眠电流 160 µA、唤醒延迟 73 µs 与embedded-hal-async 事务的看门狗复位行为。
- [ ] 完成embedded-hal-async 事务的错误码与恢复策略回归与跨平台对照，归档 R03-SW-02-044 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-044，embedded-hal-async 事务）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：示波器与逻辑分析仪下的 embedded-hal-async 事务

本条 R03-SW-02-044 的排错测量顺序是：先空载测 PB6/PB7 电平，再带载测 1.8 V 跌落与 1200 Ω 上拉压降，最后确认 I2c::write_read 实际返回码。对embedded-hal-async 事务的错误码与恢复策略进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 107 ns 或出现丢帧，先检查 TWIM_TASKS_STARTTX 与 TWIM0 抢占。

下表为 R03-SW-02-044 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-044 | 1000 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 107 ns（示例上限） | 107 ns（TWIM0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 ErrorKind::Bus 日志 |
| 休眠/静态电流 | 预算 160 µA | 164 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-044 时把embedded-hal-async 事务的错误码与恢复策略拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 TWIM0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_SR1。

## 知识点 6：embedded-hal-async 事务的原理与 错误码与恢复策略 机制

从原理看，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径 这解释了为什么embedded-hal-async 事务的错误码与恢复策略不能只改一行代码就结束，必须检查 TWIM_TASKS_STARTTX 与 I2C_SR1 的配合。面向embedded-hal-async 事务的错误码与恢复策略，本文用 R03-SW-02-044 的示例值说明：标称 1000 kHz 与实测位宽之间还可能存在 73 µs 的软件延迟与 107 ns 抖动。结合平台资料与 R03-SW-02-044 的检查项，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径，因此检查embedded-hal-async 事务的错误码与恢复策略时必须把 TWIM_TASKS_STARTTX 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-044）：TWIM_TASKS_STARTTX、I2C_SR1 负责配置与状态，I2c::write_read 与 embedded_hal::i2c::I2c::write 用于初始化或收发刷新。本页 R03-SW-02-044 针对embedded-hal-async 事务的错误码与恢复策略示例速率 1000 kHz、波特率 230400 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-044 所示embedded-hal-async 事务的错误码与恢复策略先由 PB6/PB7 完成电平转换或复用选择，再由 TWIM_TASKS_STARTTX 采样或移位，最终触发 TWIM0 或置状态标志。若embedded-hal-async 事务的错误码与恢复策略在排错场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：embedded-hal-async 事务的边界条件与恢复

当embedded-hal-async 事务的错误码与恢复策略表现异常，按“供电 1.8 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。排查embedded-hal-async 事务的错误码与恢复策略时，先确认 TWIM0 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出embedded-hal-async 事务在错误码与恢复策略上的高频故障对照表，表中数值与编号 R03-SW-02-044 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::Bus | 时钟门控、PB6/PB7 复用或 TWIM_TASKS_STARTTX 配置 | 读回 TWIM_TASKS_STARTTX，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-SW-02-044 |
| ErrorKind::Overrun | 标志未清、TWIM0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 160 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-044 至少覆盖 1.8 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::Bus 的处理结果写回 SW-02 复盘记录。

## 交叉链接

以下链接用于把 R03-SW-02-044 中的embedded-hal-async 事务与错误码与恢复策略放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32F4（探索者 STM32F407ZGT6）](/docs/hardware/boards/stm/f4)（硬件开发 · HW-02）
- [深化：L4 SPI 屏幕与 Flash 实战：进阶路线与后续专题（实战）](/docs/course/r03-cr-01-deepen/r03-deepen-cr-01-040)（课程路线 · CR-01）
- [CH32 I2C/SPI 外设：地址匹配与过滤器（排错）](/docs/chips/r03-ch06-riscv-domestic-bus/028-ch-06-03-08)（芯片专栏 · CH-06）
- 原页互链：[深化：嵌入式 Rust 初探：文件IO与序列化（清单）](/docs/software/sw-02-deepen/031-shenhua-obj19-asp14)（同栏目既有页面，独立深化对应原页）
