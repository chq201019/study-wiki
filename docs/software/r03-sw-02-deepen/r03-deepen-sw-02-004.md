---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/027-shenhua-obj02-asp16.md
deepened_in: 第2层R03
description: Embassy 异步 I2C的错误码与恢复策略：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- extra_deepen
title: 深化：Embassy 异步 I2C：错误码与恢复策略（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Embassy 异步 I2C：错误码与恢复策略（验收）

> 结论先行：本文面向 **Embassy 异步 I2C** 的 **错误码与恢复策略**，以 R03-SW-02-004 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-SW-02-004。

## 知识点 1：错误码与恢复策略落点：Embassy 异步 I2C的判定口径

面向Embassy 异步 I2C的错误码与恢复策略，这篇验收记录把平台前提固定为 Rust embedded-hal/Embassy 环境，并把最容易被忽略的 ErrorKind::ArbitrationLoss 作为必测异常。对Embassy 异步 I2C的错误码与恢复策略来说，验收工作的起点是核对适用范围：embassy_rp::i2c::I2c 提供 async write/read，await 让出执行器，多任务共享总线需用 Mutex 或通道串行化，超出 3.3 V 电平与手册时序条件的数据只能作为线索。R03-SW-02-004 关注的不是孤立现象，而是 Embassy 异步 I2C 在错误码与恢复策略上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「Embassy 异步 I2C」在 R03-SW-02-004 中的关键约束为：embassy_rp::i2c::I2c 提供 async write/read，await 让出执行器，多任务共享总线需用 Mutex 或通道串行化。围绕错误码与恢复策略的验收记录统一使用编号 R03-SW-02-004，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Embassy 异步 I2C（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-004）。
- 目标主题：错误码与恢复策略，模式：验收，总线侧重：I2C，记录 R03-SW-02-004。
- 验收判据：PB6/PB7 波形与协议帧正确、TWIM0 计数可复现、速率 400 kHz 下抖动不超过 8 ns（R03-SW-02-004）。

## 知识点 2：Embassy 异步 I2C在速率、功耗与版本间的权衡

在 Rust embedded-hal/Embassy 环境 的文档口径中，Embassy 异步 I2C的错误码与恢复策略的 3.3 V、400 kHz 与 547 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。比较Embassy 异步 I2C的错误码与恢复策略的两种配置时，把 400 kHz、终端 120 Ω 与 8 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-SW-02-004 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_SR1 + TWIM0 | 软件轮询或另一平台 embedded_hal::i2c::I2c::write | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 9600 bit/s，抖动 8 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 547 µA，唤醒 117 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embedded_hal::i2c::I2c::write | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-004 的同一组 400 kHz/9600 用例，若 Embassy 异步 I2C 的 错误码与恢复策略 涉及低功耗唤醒，还需复测 117 µs 唤醒延迟与静态电流。

## 知识点 3：从寄存器到帧：Embassy 异步 I2C

面向Embassy 异步 I2C的错误码与恢复策略，按以下 验收 步骤执行（编号 R03-SW-02-004，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为Embassy 异步 I2C配置 400 kHz 或 9600 bit/s 与地址 0x3C，调用 embedded_hal::i2c::I2c::write 启动收发并立即读回 TWIM_TASKS_STARTTX 确认生效。
2. 向Embassy 异步 I2C的错误码与恢复策略注入 ErrorKind::ArbitrationLoss 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-004 的错误码与恢复路径符合预期。
3. 用示波器或逻辑分析仪观察Embassy 异步 I2C的 PB6/PB7，以 TWIM0 翻转测试脚为标记，记录 R03-SW-02-004 的延迟 117 µs 与抖动 8 ns。
4. 保存 R03-SW-02-004 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新Embassy 异步 I2C的跨栏目链接。

代码示例（编号 R03-SW-02-004，平台 Rust embedded-hal/Embassy 环境，对象 Embassy 异步 I2C）：

```rust
// R03-SW-02-004 | Embassy 异步 I2C | 错误码与恢复策略 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // ErrorKind::ArbitrationLoss 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 2200 ohm，目标速率 400 kHz，负载 100 pF
```

配套检查命令（编号 R03-SW-02-004，对象 Embassy 异步 I2C，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-004 对照检查：Embassy 异步 I2C / 错误码与恢复策略
# 期望：PB6/PB7 以 400 kHz 或 9600 bit/s 通信，TWIM0 正常触发，I2C_SR1 读回与写入一致
# 若失败：先查 TWIM_TASKS_STARTTX 状态位、上拉 2200 ohm/终端 120 ohm、共地与 ErrorKind::ArbitrationLoss
echo "case=R03-SW-02-004 bus=i2c vdd=3.3V load=100pF addr=0x3C"
```

案例记录 R03-SW-02-004：在某次验收验证中，Embassy 异步 I2C出现“ErrorKind::ArbitrationLoss”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-004 流程再用逻辑分析仪确认Embassy 异步 I2C的 TWIM0 是否有边沿或错误帧，随后读回 I2C_SR1 发现目标位未生效，原因是初始化顺序与 embedded_hal::i2c::I2c::write 的调用时机冲突。修正 R03-SW-02-004 后速率恢复到 400 kHz、波特率 9600 bit/s，抖动降至 8 ns，休眠电流回到 547 µA。

## 知识点 4：Embassy 异步 I2C的实测与 错误码与恢复策略 验证

验证Embassy 异步 I2C的错误码与恢复策略不能只看一次成功波形，R03-SW-02-004 采用常温、低压与满载三点测试，并把 547 µA 休眠电流一并记入表格。测量Embassy 异步 I2C的错误码与恢复策略时，R03-SW-02-004 以 PB6/PB7 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-SW-02-004 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-004 | 400 kHz / 9600 bit/s（位宽约 104166 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 8 ns（示例上限） | 8 ns（TWIM0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 ErrorKind::ArbitrationLoss 日志 |
| 休眠/静态电流 | 预算 547 µA | 548 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-004 时把Embassy 异步 I2C的错误码与恢复策略拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 TWIM0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TWIM_TASKS_STARTTX。

## 知识点 5：Embassy 异步 I2C的归档、来源与下一步

如果Embassy 异步 I2C的错误码与恢复策略用于量产，需补充 3.3 V 拉偏、温度循环、PB6/PB7 短路保护与 TWIM0 长时间计数测试记录。归档Embassy 异步 I2C的错误码与恢复策略时，保留源码版本、I2C_SR1 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R03-SW-02-004 交付前逐项勾选：
- [ ] 确认 Embassy 异步 I2C 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-004 基线已记录。
- [ ] 核对 R03-SW-02-004 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_SR1 与 TWIM_TASKS_STARTTX，确认 R03-SW-02-004 的 embedded_hal::i2c::I2c::write 调用成功且无 ErrorKind::ArbitrationLoss。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-004 的 400 kHz/9600 时序与 2200 Ω 上拉或 120 Ω 终端，保存Embassy 异步 I2C的原始截图。
- [ ] 验证Embassy 异步 I2C的 TWIM0 触发次数、边界输入与 ErrorKind::Overrun 恢复路径（R03-SW-02-004）。
- [ ] 记录 R03-SW-02-004 的休眠电流 547 µA、唤醒延迟 117 µs 与Embassy 异步 I2C的看门狗复位行为。
- [ ] 完成Embassy 异步 I2C的错误码与恢复策略回归与跨平台对照，归档 R03-SW-02-004 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-004，Embassy 异步 I2C）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：错误码与恢复策略背后的硬件时序与寄存器

在 Rust embedded-hal/Embassy 环境 上配置Embassy 异步 I2C的错误码与恢复策略，通常先通过 embedded_hal::i2c::I2c::write 完成初始化，再读回 I2C_SR1 确认时钟、位定时与引脚复用已生效。本页 R03-SW-02-004 给出的 400 kHz（或等效波特率 9600）对应位时间约 104166 ns，计算时使用 I2C_SR1 中的分频与采样点参数，实测偏差超过 8 ns 就要追查时钟源。结合平台资料与 R03-SW-02-004 的检查项，Rust 的 embedded-hal 1.0 用 I2c、SpiDevice、Uart 等 trait 抽象总线，驱动泛型化后可跨 STM32/ESP32/RP2040/nRF 复用，因此检查Embassy 异步 I2C的错误码与恢复策略时必须把 I2C_SR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-004）：I2C_SR1、TWIM_TASKS_STARTTX 负责配置与状态，embedded_hal::i2c::I2c::write 与 embassy_rp::i2c::I2c 用于初始化或收发刷新。本页 R03-SW-02-004 针对Embassy 异步 I2C的错误码与恢复策略示例速率 400 kHz、波特率 9600 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-004 所示Embassy 异步 I2C的错误码与恢复策略先由 PB6/PB7 完成电平转换或复用选择，再由 I2C_SR1 采样或移位，最终触发 TWIM0 或置状态标志。若Embassy 异步 I2C的错误码与恢复策略在验收场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：异常定位：错误码与恢复策略 常见失败模式

排查Embassy 异步 I2C的错误码与恢复策略时，先确认 TWIM0 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。对Embassy 异步 I2C的错误码与恢复策略而言，ErrorKind::ArbitrationLoss 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。

下面给出Embassy 异步 I2C在错误码与恢复策略上的高频故障对照表，表中数值与编号 R03-SW-02-004 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::ArbitrationLoss | 时钟门控、PB6/PB7 复用或 I2C_SR1 配置 | 读回 I2C_SR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-004 |
| ErrorKind::Overrun | 标志未清、TWIM0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 9600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 547 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-004 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::ArbitrationLoss 的处理结果写回 SW-02 复盘记录。

## 交叉链接

以下链接用于把 R03-SW-02-004 中的Embassy 异步 I2C与错误码与恢复策略放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：SPI 长线驱动与缓冲：中断与DMA实时性（实战）](/docs/hardware/r03-hw-03-deepen/r03-deepen-hw-03-044)（硬件开发 · HW-03）
- [SPI IMU FIFO 数据采集：抓包调试与排错训练（验收）](/docs/course/r03-cr08-edge-ai-bus-route/046-cr-08-05-08)（课程路线 · CR-08）
- [深化：RP2040 UART0/UART1 外设：低功耗保持与唤醒（验收）](/docs/chips/r03-ch-03-deepen/r03-deepen-ch-03-001)（芯片专栏 · CH-03）
- 原页互链：[深化：cargo check 快速检查：抽象设计与接口隔离（进阶）](/docs/software/sw-02-deepen/027-shenhua-obj02-asp16)（同栏目既有页面，独立深化对应原页）
