---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/010-shenhua-obj02-asp26.md
deepened_in: 第2层R03
description: embedded-hal-async 事务的边界条件与异常注入：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：embedded-hal-async 事务：边界条件与异常注入（进阶）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal-async 事务：边界条件与异常注入（进阶）

> 结论先行：本文面向 **embedded-hal-async 事务** 的 **边界条件与异常注入**，以 R03-SW-02-046 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-SW-02-046。

## 知识点 1：embedded-hal-async 事务 · 边界条件与异常注入：结论与边界

本条聚焦embedded-hal-async 事务，把边界条件与异常注入落到 R03-SW-02-046 的可测指标上，要求同时留下 I2C_CR1 读回、PB6/PB7 波形与协议分析仪帧记录三类证据。embedded-hal-async 事务的边界条件与异常注入常被误认为单纯软件问题，R03-SW-02-046 却要求同步检查 PB6/PB7 电平、I2C_CR1 状态位与 I2c::write_read 返回码三类证据。处理embedded-hal-async 事务的边界条件与异常注入时，R03-SW-02-046 不使用“应该能通”这类判断，而是给出上拉 10000 Ω、终端 100 Ω、400 kHz 与 150 pF 等量化记录。

对象「embedded-hal-async 事务」在 R03-SW-02-046 中的关键约束为：I2cAsync 与 SpiDeviceAsync 返回 future，取消时需保证总线释放，超时用 embassy_time::with_timeout 包裹。围绕边界条件与异常注入的进阶记录统一使用编号 R03-SW-02-046，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal-async 事务（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-046）。
- 目标主题：边界条件与异常注入，模式：进阶，总线侧重：I2C，记录 R03-SW-02-046。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV 计数可复现、速率 400 kHz 下抖动不超过 102 ns（R03-SW-02-046）。

## 知识点 2：embedded-hal-async 事务的实测与 边界条件与异常注入 验证

本条 R03-SW-02-046 的进阶测量顺序是：先空载测 PB6/PB7 电平，再带载测 3.3 V 跌落与 10000 Ω 上拉压降，最后确认 I2c::write_read 实际返回码。测量embedded-hal-async 事务的边界条件与异常注入的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 70 µs 才是真实响应延迟。

下表为 R03-SW-02-046 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-046 | 400 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 102 ns（示例上限） | 102 ns（I2C1_EV 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 ErrorKind::Bus 日志 |
| 休眠/静态电流 | 预算 590 µA | 594 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-046 时把embedded-hal-async 事务的边界条件与异常注入拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_SR1。

## 知识点 3：embedded-hal-async 事务的跨平台对照与版本差异

从功耗指标看，embedded-hal-async 事务的边界条件与异常注入在休眠时约 590 µA，唤醒延迟约 70 µs，二者必须与采样占空比一起核算平均电流。版本对比显示，embedded-hal-async 事务的边界条件与异常注入在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-SW-02-046 基线。

跨平台与版本对照（以 R03-SW-02-046 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CR1 + I2C1_EV | 软件轮询或另一平台 I2c::write_read | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 19200 bit/s，抖动 102 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 590 µA，唤醒 70 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 I2c::write_read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-046 的同一组 400 kHz/19200 用例，若 embedded-hal-async 事务 的 边界条件与异常注入 涉及低功耗唤醒，还需复测 70 µs 唤醒延迟与静态电流。

案例记录 R03-SW-02-046：在某次进阶验证中，embedded-hal-async 事务出现“ErrorKind::Bus”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-046 流程再用逻辑分析仪确认embedded-hal-async 事务的 I2C1_EV 是否有边沿或错误帧，随后读回 I2C_CR1 发现目标位未生效，原因是初始化顺序与 I2c::write_read 的调用时机冲突。修正 R03-SW-02-046 后速率恢复到 400 kHz、波特率 19200 bit/s，抖动降至 102 ns，休眠电流回到 590 µA。

## 知识点 4：embedded-hal-async 事务的归档、来源与下一步

交付embedded-hal-async 事务的边界条件与异常注入之前，逐项确认 R03-SW-02-046 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。把embedded-hal-async 事务的边界条件与异常注入交接给团队时，附上接线图、400 kHz 速率设定、102 ns 抖动上限与 ErrorKind::Overrun 的处理流程。

R03-SW-02-046 交付前逐项勾选：
- [ ] 确认 embedded-hal-async 事务 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-046 基线已记录。
- [ ] 核对 R03-SW-02-046 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CR1 与 I2C_SR1，确认 R03-SW-02-046 的 I2c::write_read 调用成功且无 ErrorKind::Bus。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-046 的 400 kHz/19200 时序与 10000 Ω 上拉或 100 Ω 终端，保存embedded-hal-async 事务的原始截图。
- [ ] 验证embedded-hal-async 事务的 I2C1_EV 触发次数、边界输入与 ErrorKind::Overrun 恢复路径（R03-SW-02-046）。
- [ ] 记录 R03-SW-02-046 的休眠电流 590 µA、唤醒延迟 70 µs 与embedded-hal-async 事务的看门狗复位行为。
- [ ] 完成embedded-hal-async 事务的边界条件与异常注入回归与跨平台对照，归档 R03-SW-02-046 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-046，embedded-hal-async 事务）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：异常定位：边界条件与异常注入 常见失败模式

为embedded-hal-async 事务的边界条件与异常注入建立故障树时，把 ErrorKind::Bus、ErrorKind::Overrun 与 I2C1_EV 计数并列观察，能快速区分硬件无信号与软件未清除标志。在 R03-SW-02-046 的排错记录中，embedded-hal-async 事务的边界条件与异常注入最终定位到 PB6/PB7 复用与 I2c::write_read 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出embedded-hal-async 事务在边界条件与异常注入上的高频故障对照表，表中数值与编号 R03-SW-02-046 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::Bus | 时钟门控、PB6/PB7 复用或 I2C_CR1 配置 | 读回 I2C_CR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-046 |
| ErrorKind::Overrun | 标志未清、I2C1_EV 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 590 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-046 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::Bus 的处理结果写回 SW-02 复盘记录。

## 知识点 6：从寄存器到帧：embedded-hal-async 事务

面向embedded-hal-async 事务的边界条件与异常注入，按以下 进阶 步骤执行（编号 R03-SW-02-046，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为embedded-hal-async 事务配置 400 kHz 或 19200 bit/s 与地址 0x64，调用 I2c::write_read 启动收发并立即读回 I2C_SR1 确认生效。
2. 核对 R03-SW-02-046 对应 I2C_CR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察embedded-hal-async 事务的 PB6/PB7，以 I2C1_EV 翻转测试脚为标记，记录 R03-SW-02-046 的延迟 70 µs 与抖动 102 ns。
4. 保存 R03-SW-02-046 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新embedded-hal-async 事务的跨栏目链接。

代码示例（编号 R03-SW-02-046，平台 Rust embedded-hal/Embassy 环境，对象 embedded-hal-async 事务）：

```rust
// R03-SW-02-046 | embedded-hal-async 事务 | 边界条件与异常注入 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // ErrorKind::Bus 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 10000 ohm，目标速率 400 kHz，负载 150 pF
```

配套检查命令（编号 R03-SW-02-046，对象 embedded-hal-async 事务，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-046 对照检查：embedded-hal-async 事务 / 边界条件与异常注入
# 期望：PB6/PB7 以 400 kHz 或 19200 bit/s 通信，I2C1_EV 正常触发，I2C_CR1 读回与写入一致
# 若失败：先查 I2C_SR1 状态位、上拉 10000 ohm/终端 100 ohm、共地与 ErrorKind::Bus
echo "case=R03-SW-02-046 bus=i2c vdd=3.3V load=150pF addr=0x64"
```

## 知识点 7：机制拆解：边界条件与异常注入 如何作用于 embedded-hal-async 事务

若把embedded-hal-async 事务的边界条件与异常注入移植到另一颗芯片，先对比 I2C_CR1、I2c::write_read 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。理解embedded-hal-async 事务的边界条件与异常注入要把“帧产生”和“帧处理”分开：前者由 PB6/PB7 与 I2C_SR1 的硬件时序决定，后者由 I2C1_EV 的优先级和 ISR 长度决定。结合平台资料与 R03-SW-02-046 的检查项，embedded-hal 的 I2C 地址为 7 位，错误通过 ErrorKind 枚举表达，NoAcknowledge、Bus、ArbitrationLoss 需要分别处理，因此检查embedded-hal-async 事务的边界条件与异常注入时必须把 I2C_CR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-046）：I2C_CR1、I2C_SR1 负责配置与状态，I2c::write_read 与 embassy_rp::i2c::I2c 用于初始化或收发刷新。本页 R03-SW-02-046 针对embedded-hal-async 事务的边界条件与异常注入示例速率 400 kHz、波特率 19200 bit/s、上拉 10000 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-046 所示embedded-hal-async 事务的边界条件与异常注入先由 PB6/PB7 完成电平转换或复用选择，再由 I2C_CR1 采样或移位，最终触发 I2C1_EV 或置状态标志。若embedded-hal-async 事务的边界条件与异常注入在进阶场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-SW-02-046 中的embedded-hal-async 事务与边界条件与异常注入放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：RP2040 Pico：模拟前端与信号链（进阶）](/docs/hardware/hw-01-deepen/026-shenhua-obj08-asp29)（硬件开发 · HW-01）
- [丢包、CRC 与数据校验：作业设计与评分要点（复盘）](/docs/course/r03-cr08-edge-ai-bus-route/004-cr-08-03-10)（课程路线 · CR-08）
- [RP2040 SDK 总线 API：实测基线与验收判据（低功耗）](/docs/chips/r03-ch03-rp2040-bus/026-ch-03-07-20)（芯片专栏 · CH-03）
- 原页互链：[深化：cargo check 快速检查：硬件交互与驱动接口（复盘）](/docs/software/sw-02-deepen/010-shenhua-obj02-asp26)（同栏目既有页面，独立深化对应原页）
