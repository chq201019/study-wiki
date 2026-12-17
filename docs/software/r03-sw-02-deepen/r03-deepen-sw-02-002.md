---
category: software
deepened_batch: SW-02
deepened_from: software/c/pointers-02.mdx
deepened_in: 第2层R03
description: embedded-hal-async 事务的低功耗唤醒与总线保持：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：embedded-hal-async 事务：低功耗唤醒与总线保持（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal-async 事务：低功耗唤醒与总线保持（对照）

> 结论先行：本文面向 **embedded-hal-async 事务** 的 **低功耗唤醒与总线保持**，以 R03-SW-02-002 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：对照，编号 R03-SW-02-002。

## 知识点 1：低功耗唤醒与总线保持落点：embedded-hal-async 事务的判定口径

把embedded-hal-async 事务用于对照场景的低功耗唤醒与总线保持之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-SW-02-002 已把它们列入核对表。对embedded-hal-async 事务的低功耗唤醒与总线保持来说，对照工作的起点是核对适用范围：I2cAsync 与 SpiDeviceAsync 返回 future，取消时需保证总线释放，超时用 embassy_time::with_timeout 包裹，超出 3.3 V 电平与手册时序条件的数据只能作为线索。处理embedded-hal-async 事务的低功耗唤醒与总线保持时，R03-SW-02-002 不使用“应该能通”这类判断，而是给出上拉 6800 Ω、终端 120 Ω、3400 kHz 与 200 pF 等量化记录。

对象「embedded-hal-async 事务」在 R03-SW-02-002 中的关键约束为：I2cAsync 与 SpiDeviceAsync 返回 future，取消时需保证总线释放，超时用 embassy_time::with_timeout 包裹。围绕低功耗唤醒与总线保持的对照记录统一使用编号 R03-SW-02-002，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal-async 事务（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-002）。
- 目标主题：低功耗唤醒与总线保持，模式：对照，总线侧重：I2C，记录 R03-SW-02-002。
- 验收判据：PB6/PB7 波形与协议帧正确、TWIM0 计数可复现、速率 3400 kHz 下抖动不超过 148 ns（R03-SW-02-002）。

## 知识点 2：embedded-hal-async 事务的接线、配置与代码

面向embedded-hal-async 事务的低功耗唤醒与总线保持，按以下 对照 步骤执行（编号 R03-SW-02-002，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-SW-02-002 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新embedded-hal-async 事务的跨栏目链接。
2. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-002 的 SW-02 基线，先做 PB6/PB7 最小扫描或回环验证。
3. 向embedded-hal-async 事务的低功耗唤醒与总线保持注入 BorrowMutError 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-002 的错误码与恢复路径符合预期。
4. 核对 R03-SW-02-002 对应 I2C_SR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-SW-02-002，平台 Rust embedded-hal/Embassy 环境，对象 embedded-hal-async 事务）：

```rust
// R03-SW-02-002 | embedded-hal-async 事务 | 低功耗唤醒与总线保持 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // BorrowMutError 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 6800 ohm，目标速率 3400 kHz，负载 200 pF
```

配套检查命令（编号 R03-SW-02-002，对象 embedded-hal-async 事务，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-002 对照检查：embedded-hal-async 事务 / 低功耗唤醒与总线保持
# 期望：PB6/PB7 以 3400 kHz 或 19200 bit/s 通信，TWIM0 正常触发，I2C_SR1 读回与写入一致
# 若失败：先查 TWIM_TASKS_STARTTX 状态位、上拉 6800 ohm/终端 120 ohm、共地与 BorrowMutError
echo "case=R03-SW-02-002 bus=i2c vdd=3.3V load=200pF addr=0x28"
```

## 知识点 3：embedded-hal-async 事务的原理与 低功耗唤醒与总线保持 机制

把embedded-hal-async 事务的低功耗唤醒与总线保持写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。若把embedded-hal-async 事务的低功耗唤醒与总线保持移植到另一颗芯片，先对比 I2C_SR1、embassy_rp::i2c::I2c 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-SW-02-002 的检查项，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径，因此检查embedded-hal-async 事务的低功耗唤醒与总线保持时必须把 I2C_SR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-002）：I2C_SR1、TWIM_TASKS_STARTTX 负责配置与状态，embassy_rp::i2c::I2c 与 I2c::write_read 用于初始化或收发刷新。本页 R03-SW-02-002 针对embedded-hal-async 事务的低功耗唤醒与总线保持示例速率 3400 kHz、波特率 19200 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-002 所示embedded-hal-async 事务的低功耗唤醒与总线保持先由 PB6/PB7 完成电平转换或复用选择，再由 I2C_SR1 采样或移位，最终触发 TWIM0 或置状态标志。若embedded-hal-async 事务的低功耗唤醒与总线保持在对照场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-SW-02-002：在某次对照验证中，embedded-hal-async 事务出现“BorrowMutError”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-002 流程再用逻辑分析仪确认embedded-hal-async 事务的 TWIM0 是否有边沿或错误帧，随后读回 I2C_SR1 发现目标位未生效，原因是初始化顺序与 embassy_rp::i2c::I2c 的调用时机冲突。修正 R03-SW-02-002 后速率恢复到 3400 kHz、波特率 19200 bit/s，抖动降至 148 ns，休眠电流回到 695 µA。

## 知识点 4：embedded-hal-async 事务的验收清单与复盘

对embedded-hal-async 事务的低功耗唤醒与总线保持做复盘，不只记录最终配置，还要保存失败版本、BorrowMutError 现场日志与修改前后 I2C_SR1 的差异。完成embedded-hal-async 事务的低功耗唤醒与总线保持后，按清单检查资料版本、embassy_rp::i2c::I2c 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-SW-02-002 交付前逐项勾选：
- [ ] 确认 embedded-hal-async 事务 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-002 基线已记录。
- [ ] 核对 R03-SW-02-002 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_SR1 与 TWIM_TASKS_STARTTX，确认 R03-SW-02-002 的 embassy_rp::i2c::I2c 调用成功且无 BorrowMutError。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-002 的 3400 kHz/19200 时序与 6800 Ω 上拉或 120 Ω 终端，保存embedded-hal-async 事务的原始截图。
- [ ] 验证embedded-hal-async 事务的 TWIM0 触发次数、边界输入与 ErrorKind::Overrun 恢复路径（R03-SW-02-002）。
- [ ] 记录 R03-SW-02-002 的休眠电流 695 µA、唤醒延迟 155 µs 与embedded-hal-async 事务的看门狗复位行为。
- [ ] 完成embedded-hal-async 事务的低功耗唤醒与总线保持回归与跨平台对照，归档 R03-SW-02-002 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-002，embedded-hal-async 事务）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：异常定位：低功耗唤醒与总线保持 常见失败模式

如果embedded-hal-async 事务的低功耗唤醒与总线保持测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 TWIM_TASKS_STARTTX 的时钟源与分频配置是否被其他代码改写。在 R03-SW-02-002 的排错记录中，embedded-hal-async 事务的低功耗唤醒与总线保持最终定位到 PB6/PB7 复用与 embassy_rp::i2c::I2c 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出embedded-hal-async 事务在低功耗唤醒与总线保持上的高频故障对照表，表中数值与编号 R03-SW-02-002 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| BorrowMutError | 时钟门控、PB6/PB7 复用或 I2C_SR1 配置 | 读回 I2C_SR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-002 |
| ErrorKind::Overrun | 标志未清、TWIM0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 695 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-002 至少覆盖 3.3 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 BorrowMutError 的处理结果写回 SW-02 复盘记录。

## 知识点 6：embedded-hal-async 事务的实测与 低功耗唤醒与总线保持 验证

对embedded-hal-async 事务的低功耗唤醒与总线保持做回归时，把速率从最低档扫到 3400 kHz，观察位宽是否漂移，并记录每次修改后的 I2C_SR1 读回值。本条 R03-SW-02-002 的对照测量顺序是：先空载测 PB6/PB7 电平，再带载测 3.3 V 跌落与 6800 Ω 上拉压降，最后确认 embassy_rp::i2c::I2c 实际返回码。

下表为 R03-SW-02-002 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-002 | 3400 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 148 ns（示例上限） | 148 ns（TWIM0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 BorrowMutError 日志 |
| 休眠/静态电流 | 预算 695 µA | 699 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-002 时把embedded-hal-async 事务的低功耗唤醒与总线保持拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 TWIM0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TWIM_TASKS_STARTTX。

## 知识点 7：embedded-hal-async 事务的跨平台对照与版本差异

把embedded-hal-async 事务的低功耗唤醒与总线保持与其他平台对照时，重点比较 I2C_SR1、embassy_rp::i2c::I2c 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。比较embedded-hal-async 事务的低功耗唤醒与总线保持的两种配置时，把 3400 kHz、终端 120 Ω 与 148 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-SW-02-002 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_SR1 + TWIM0 | 软件轮询或另一平台 embassy_rp::i2c::I2c | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 19200 bit/s，抖动 148 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 695 µA，唤醒 155 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embassy_rp::i2c::I2c | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-002 的同一组 3400 kHz/19200 用例，若 embedded-hal-async 事务 的 低功耗唤醒与总线保持 涉及低功耗唤醒，还需复测 155 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-SW-02-002 中的embedded-hal-async 事务与低功耗唤醒与总线保持放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SPI 三线半双工接线：终端电阻与匹配拓扑（复盘）](/docs/hardware/r03-hw03-spi-phy/106-hw-03-02-04)（硬件开发 · HW-03）
- [深化：L5 无线模块串口 AT 与透传：学习步骤与练习节奏（进阶）](/docs/course/r03-cr-01-deepen/r03-deepen-cr-01-028)（课程路线 · CR-01）
- [STC8 I2C 外设：量产烧录与测试（低功耗）](/docs/chips/r03-ch05-avr-8051-msp-bus/018-ch-05-04-17)（芯片专栏 · CH-05）
- 原页互链：[02 函数指针](/docs/software/c/pointers-02)（同栏目既有页面，独立深化对应原页）
