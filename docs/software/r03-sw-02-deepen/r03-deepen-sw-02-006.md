---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/08-printf.mdx
deepened_in: 第2层R03
description: embedded-hal-async 事务的单元测试与mock总线：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：embedded-hal-async 事务：单元测试与mock总线（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal-async 事务：单元测试与mock总线（实战）

> 结论先行：本文面向 **embedded-hal-async 事务** 的 **单元测试与mock总线**，以 R03-SW-02-006 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：实战，编号 R03-SW-02-006。

## 知识点 1：先定边界：embedded-hal-async 事务的单元测试与mock总线

如果只能保留一条关于embedded-hal-async 事务的单元测试与mock总线结论，那就是：先锁定 PB6/PB7 与 I2C_SR1 的对应关系，再验证 100 kHz 下的边沿与第 9 拍应答。针对embedded-hal-async 事务的单元测试与mock总线，本文把实战验收标准写成“I2cAsync 与 SpiDeviceAsync 返回 future，取消时需保证总线释放，超时用 embassy_time::with_timeout 包裹”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。embedded-hal-async 事务的单元测试与mock总线常被误认为单纯软件问题，R03-SW-02-006 却要求同步检查 PB6/PB7 电平、I2C_SR1 状态位与 I2c::write_read 返回码三类证据。

对象「embedded-hal-async 事务」在 R03-SW-02-006 中的关键约束为：I2cAsync 与 SpiDeviceAsync 返回 future，取消时需保证总线释放，超时用 embassy_time::with_timeout 包裹。围绕单元测试与mock总线的实战记录统一使用编号 R03-SW-02-006，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal-async 事务（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-006）。
- 目标主题：单元测试与mock总线，模式：实战，总线侧重：I2C，记录 R03-SW-02-006。
- 验收判据：PB6/PB7 波形与协议帧正确、TWIM0 计数可复现、速率 100 kHz 下抖动不超过 82 ns（R03-SW-02-006）。

## 知识点 2：交付前检查：单元测试与mock总线 的证据链

完成embedded-hal-async 事务的单元测试与mock总线后，按清单检查资料版本、I2c::write_read 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。本次embedded-hal-async 事务的单元测试与mock总线的交付物包括配置说明、实测表与排错记录，后续若更换 PB6/PB7 或时钟源应重新执行 R03-SW-02-006 基线。

R03-SW-02-006 交付前逐项勾选：
- [ ] 确认 embedded-hal-async 事务 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-006 基线已记录。
- [ ] 核对 R03-SW-02-006 的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_SR1 与 TWIM_TASKS_STARTTX，确认 R03-SW-02-006 的 I2c::write_read 调用成功且无 ErrorKind::ArbitrationLoss。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-006 的 100 kHz/19200 时序与 1200 Ω 上拉或 120 Ω 终端，保存embedded-hal-async 事务的原始截图。
- [ ] 验证embedded-hal-async 事务的 TWIM0 触发次数、边界输入与 ErrorKind::NoAcknowledge 恢复路径（R03-SW-02-006）。
- [ ] 记录 R03-SW-02-006 的休眠电流 828 µA、唤醒延迟 92 µs 与embedded-hal-async 事务的看门狗复位行为。
- [ ] 完成embedded-hal-async 事务的单元测试与mock总线回归与跨平台对照，归档 R03-SW-02-006 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-006，embedded-hal-async 事务）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：可复现步骤：单元测试与mock总线 的 embedded-hal-async 事务 配置

面向embedded-hal-async 事务的单元测试与mock总线，按以下 实战 步骤执行（编号 R03-SW-02-006，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-SW-02-006 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新embedded-hal-async 事务的跨栏目链接。
2. 用示波器或逻辑分析仪观察embedded-hal-async 事务的 PB6/PB7，以 TWIM0 翻转测试脚为标记，记录 R03-SW-02-006 的延迟 92 µs 与抖动 82 ns。
3. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-006 的 SW-02 基线，先做 PB6/PB7 最小扫描或回环验证。
4. 向embedded-hal-async 事务的单元测试与mock总线注入 ErrorKind::ArbitrationLoss 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-006 的错误码与恢复路径符合预期。

代码示例（编号 R03-SW-02-006，平台 Rust embedded-hal/Embassy 环境，对象 embedded-hal-async 事务）：

```rust
// R03-SW-02-006 | embedded-hal-async 事务 | 单元测试与mock总线 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // ErrorKind::ArbitrationLoss 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 1200 ohm，目标速率 100 kHz，负载 300 pF
```

配套检查命令（编号 R03-SW-02-006，对象 embedded-hal-async 事务，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-006 对照检查：embedded-hal-async 事务 / 单元测试与mock总线
# 期望：PB6/PB7 以 100 kHz 或 19200 bit/s 通信，TWIM0 正常触发，I2C_SR1 读回与写入一致
# 若失败：先查 TWIM_TASKS_STARTTX 状态位、上拉 1200 ohm/终端 120 ohm、共地与 ErrorKind::ArbitrationLoss
echo "case=R03-SW-02-006 bus=i2c vdd=1.8V load=300pF addr=0x44"
```

案例记录 R03-SW-02-006：在某次实战验证中，embedded-hal-async 事务出现“ErrorKind::ArbitrationLoss”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-006 流程再用逻辑分析仪确认embedded-hal-async 事务的 TWIM0 是否有边沿或错误帧，随后读回 I2C_SR1 发现目标位未生效，原因是初始化顺序与 I2c::write_read 的调用时机冲突。修正 R03-SW-02-006 后速率恢复到 100 kHz、波特率 19200 bit/s，抖动降至 82 ns，休眠电流回到 828 µA。

## 知识点 4：embedded-hal-async 事务的跨平台对照与版本差异

从功耗指标看，embedded-hal-async 事务的单元测试与mock总线在休眠时约 828 µA，唤醒延迟约 92 µs，二者必须与采样占空比一起核算平均电流。把embedded-hal-async 事务的单元测试与mock总线迁移到新平台后，用同一组 100 kHz 事务与 19200 波特率用例回归，比较 TWIM0 延迟与 I2C_SR1 初始化差异。

跨平台与版本对照（以 R03-SW-02-006 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_SR1 + TWIM0 | 软件轮询或另一平台 I2c::write_read | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 19200 bit/s，抖动 82 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 828 µA，唤醒 92 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 I2c::write_read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-006 的同一组 100 kHz/19200 用例，若 embedded-hal-async 事务 的 单元测试与mock总线 涉及低功耗唤醒，还需复测 92 µs 唤醒延迟与静态电流。

## 知识点 5：示波器与逻辑分析仪下的 embedded-hal-async 事务

对embedded-hal-async 事务的单元测试与mock总线进行拉偏测试时，把 1.8 V 调低 10% 并提高总线电容到 300 pF，观察 TWIM0 是否丢事件以及 PB6/PB7 电平是否满足阈值。对embedded-hal-async 事务的单元测试与mock总线进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 82 ns 或出现丢帧，先检查 I2C_SR1 与 TWIM0 抢占。

下表为 R03-SW-02-006 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-006 | 100 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 82 ns（示例上限） | 82 ns（TWIM0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 ErrorKind::ArbitrationLoss 日志 |
| 休眠/静态电流 | 预算 828 µA | 831 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-006 时把embedded-hal-async 事务的单元测试与mock总线拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 TWIM0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TWIM_TASKS_STARTTX。

## 知识点 6：机制拆解：单元测试与mock总线 如何作用于 embedded-hal-async 事务

从原理看，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径 这解释了为什么embedded-hal-async 事务的单元测试与mock总线不能只改一行代码就结束，必须检查 I2C_SR1 与 TWIM_TASKS_STARTTX 的配合。把embedded-hal-async 事务的单元测试与mock总线写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-SW-02-006 的检查项，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径，因此检查embedded-hal-async 事务的单元测试与mock总线时必须把 I2C_SR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-006）：I2C_SR1、TWIM_TASKS_STARTTX 负责配置与状态，I2c::write_read 与 embedded_hal::i2c::I2c::write 用于初始化或收发刷新。本页 R03-SW-02-006 针对embedded-hal-async 事务的单元测试与mock总线示例速率 100 kHz、波特率 19200 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-006 所示embedded-hal-async 事务的单元测试与mock总线先由 PB6/PB7 完成电平转换或复用选择，再由 I2C_SR1 采样或移位，最终触发 TWIM0 或置状态标志。若embedded-hal-async 事务的单元测试与mock总线在实战场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：embedded-hal-async 事务的边界条件与恢复

如果embedded-hal-async 事务的单元测试与mock总线出现无应答或错误帧，重点检查 TWIM_TASKS_STARTTX 的标志清除顺序以及 I2c::write_read 返回值是否被忽略。排查embedded-hal-async 事务的单元测试与mock总线时，先确认 TWIM0 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出embedded-hal-async 事务在单元测试与mock总线上的高频故障对照表，表中数值与编号 R03-SW-02-006 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::ArbitrationLoss | 时钟门控、PB6/PB7 复用或 I2C_SR1 配置 | 读回 I2C_SR1，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-SW-02-006 |
| ErrorKind::NoAcknowledge | 标志未清、TWIM0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 828 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-006 至少覆盖 1.8 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::ArbitrationLoss 的处理结果写回 SW-02 复盘记录。

## 交叉链接

以下链接用于把 R03-SW-02-006 中的embedded-hal-async 事务与单元测试与mock总线放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [总线端口 ESD 布局：引脚复用与排针定位（清单）](/docs/hardware/r03-hw06-bus-emc-layout/129-hw-06-01-01)（硬件开发 · HW-06）
- [ADC 与模拟信号](/docs/course/l4-peripherals/adc-dac)（课程路线 · CR-01）
- [STM32 跨系列总线移植：波特率与分频计算（量产）](/docs/chips/r03-ch01-stm32-bus/082-ch-01-13-09)（芯片专栏 · CH-01）
- 原页互链：[08 格式化输出 printf](/docs/software/c-basics/08-printf)（同栏目既有页面，独立深化对应原页）
