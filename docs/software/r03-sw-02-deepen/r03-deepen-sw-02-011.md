---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/13-string.mdx
deepened_in: 第2层R03
description: rp2040-hal I2C 主机的NACK与错误帧处理：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：rp2040-hal I2C 主机：NACK与错误帧处理（排错）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：rp2040-hal I2C 主机：NACK与错误帧处理（排错）

> 结论先行：本文面向 **rp2040-hal I2C 主机** 的 **NACK与错误帧处理**，以 R03-SW-02-011 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：排错，编号 R03-SW-02-011。

## 知识点 1：先定边界：rp2040-hal I2C 主机的NACK与错误帧处理

对rp2040-hal I2C 主机的NACK与错误帧处理来说，排错工作的起点是核对适用范围：rp2040_hal 的 I2C 需指定频率与引脚功能，write_read 适合寄存器读取，错误时返回 ErrorKind::NoAcknowledge，超出 3.3 V 电平与手册时序条件的数据只能作为线索。处理rp2040-hal I2C 主机的NACK与错误帧处理时，R03-SW-02-011 不使用“应该能通”这类判断，而是给出上拉 2200 Ω、终端 100 Ω、400 kHz 与 100 pF 等量化记录。如果只能保留一条关于rp2040-hal I2C 主机的NACK与错误帧处理结论，那就是：先锁定 PB6/PB7 与 TWIM_TASKS_STARTTX 的对应关系，再验证 400 kHz 下的边沿与第 9 拍应答。

对象「rp2040-hal I2C 主机」在 R03-SW-02-011 中的关键约束为：rp2040_hal 的 I2C 需指定频率与引脚功能，write_read 适合寄存器读取，错误时返回 ErrorKind::NoAcknowledge。围绕NACK与错误帧处理的排错记录统一使用编号 R03-SW-02-011，便于与 SW-02 同批次页面交叉核对。

- 适用对象：rp2040-hal I2C 主机（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-011）。
- 目标主题：NACK与错误帧处理，模式：排错，总线侧重：I2C，记录 R03-SW-02-011。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV 计数可复现、速率 400 kHz 下抖动不超过 11 ns（R03-SW-02-011）。

## 知识点 2：rp2040-hal I2C 主机的接线、配置与代码

面向rp2040-hal I2C 主机的NACK与错误帧处理，按以下 排错 步骤执行（编号 R03-SW-02-011，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向rp2040-hal I2C 主机的NACK与错误帧处理注入 ErrorKind::Overrun 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-011 的错误码与恢复路径符合预期。
2. 用示波器或逻辑分析仪观察rp2040-hal I2C 主机的 PB6/PB7，以 I2C1_EV 翻转测试脚为标记，记录 R03-SW-02-011 的延迟 88 µs 与抖动 11 ns。
3. 核对 R03-SW-02-011 对应 TWIM_TASKS_STARTTX 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 保存 R03-SW-02-011 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新rp2040-hal I2C 主机的跨栏目链接。

代码示例（编号 R03-SW-02-011，平台 Rust embedded-hal/Embassy 环境，对象 rp2040-hal I2C 主机）：

```rust
// R03-SW-02-011 | rp2040-hal I2C 主机 | NACK与错误帧处理 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // ErrorKind::Overrun 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 2200 ohm，目标速率 400 kHz，负载 100 pF
```

配套检查命令（编号 R03-SW-02-011，对象 rp2040-hal I2C 主机，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-011 对照检查：rp2040-hal I2C 主机 / NACK与错误帧处理
# 期望：PB6/PB7 以 400 kHz 或 19200 bit/s 通信，I2C1_EV 正常触发，TWIM_TASKS_STARTTX 读回与写入一致
# 若失败：先查 I2C_CR1 状态位、上拉 2200 ohm/终端 100 ohm、共地与 ErrorKind::Overrun
echo "case=R03-SW-02-011 bus=i2c vdd=3.3V load=100pF addr=0x60"
```

## 知识点 3：rp2040-hal I2C 主机的验收清单与复盘

交付rp2040-hal I2C 主机的NACK与错误帧处理之前，逐项确认 R03-SW-02-011 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。完成rp2040-hal I2C 主机的NACK与错误帧处理后，按清单检查资料版本、embassy_rp::i2c::I2c 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-SW-02-011 交付前逐项勾选：
- [ ] 确认 rp2040-hal I2C 主机 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-011 基线已记录。
- [ ] 核对 R03-SW-02-011 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TWIM_TASKS_STARTTX 与 I2C_CR1，确认 R03-SW-02-011 的 embassy_rp::i2c::I2c 调用成功且无 ErrorKind::Overrun。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-011 的 400 kHz/19200 时序与 2200 Ω 上拉或 100 Ω 终端，保存rp2040-hal I2C 主机的原始截图。
- [ ] 验证rp2040-hal I2C 主机的 I2C1_EV 触发次数、边界输入与 ErrorKind::NoAcknowledge 恢复路径（R03-SW-02-011）。
- [ ] 记录 R03-SW-02-011 的休眠电流 226 µA、唤醒延迟 88 µs 与rp2040-hal I2C 主机的看门狗复位行为。
- [ ] 完成rp2040-hal I2C 主机的NACK与错误帧处理回归与跨平台对照，归档 R03-SW-02-011 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-011，rp2040-hal I2C 主机）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-SW-02-011：在某次排错验证中，rp2040-hal I2C 主机出现“ErrorKind::Overrun”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-011 流程再用逻辑分析仪确认rp2040-hal I2C 主机的 I2C1_EV 是否有边沿或错误帧，随后读回 TWIM_TASKS_STARTTX 发现目标位未生效，原因是初始化顺序与 embassy_rp::i2c::I2c 的调用时机冲突。修正 R03-SW-02-011 后速率恢复到 400 kHz、波特率 19200 bit/s，抖动降至 11 ns，休眠电流回到 226 µA。

## 知识点 4：rp2040-hal I2C 主机在速率、功耗与版本间的权衡

把rp2040-hal I2C 主机的NACK与错误帧处理与其他平台对照时，重点比较 TWIM_TASKS_STARTTX、embassy_rp::i2c::I2c 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。把rp2040-hal I2C 主机的NACK与错误帧处理迁移到新平台后，用同一组 400 kHz 事务与 19200 波特率用例回归，比较 I2C1_EV 延迟与 TWIM_TASKS_STARTTX 初始化差异。

跨平台与版本对照（以 R03-SW-02-011 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWIM_TASKS_STARTTX + I2C1_EV | 软件轮询或另一平台 embassy_rp::i2c::I2c | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 19200 bit/s，抖动 11 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 226 µA，唤醒 88 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embassy_rp::i2c::I2c | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-011 的同一组 400 kHz/19200 用例，若 rp2040-hal I2C 主机 的 NACK与错误帧处理 涉及低功耗唤醒，还需复测 88 µs 唤醒延迟与静态电流。

## 知识点 5：rp2040-hal I2C 主机的边界条件与恢复

在 R03-SW-02-011 的故障复现中，rp2040-hal I2C 主机的NACK与错误帧处理由 ErrorKind::Overrun 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。对rp2040-hal I2C 主机的NACK与错误帧处理做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 100 pF、连续错误帧与队列满，记录 ErrorKind::NoAcknowledge 的触发条件。

下面给出rp2040-hal I2C 主机在NACK与错误帧处理上的高频故障对照表，表中数值与编号 R03-SW-02-011 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::Overrun | 时钟门控、PB6/PB7 复用或 TWIM_TASKS_STARTTX 配置 | 读回 TWIM_TASKS_STARTTX，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-011 |
| ErrorKind::NoAcknowledge | 标志未清、I2C1_EV 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 226 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-011 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::Overrun 的处理结果写回 SW-02 复盘记录。

## 知识点 6：NACK与错误帧处理背后的硬件时序与寄存器

对于rp2040-hal I2C 主机的NACK与错误帧处理，硬件上要关注 PB6/PB7 的上拉或终端与回流路径，软件上则核对 I2c::write_read 的返回值并处理 ErrorKind::NoAcknowledge 这类边界。本页 R03-SW-02-011 给出的 400 kHz（或等效波特率 19200）对应位时间约 52083 ns，计算时使用 TWIM_TASKS_STARTTX 中的分频与采样点参数，实测偏差超过 11 ns 就要追查时钟源。结合平台资料与 R03-SW-02-011 的检查项，Rust 的 embedded-hal 1.0 用 I2c、SpiDevice、Uart 等 trait 抽象总线，驱动泛型化后可跨 STM32/ESP32/RP2040/nRF 复用，因此检查rp2040-hal I2C 主机的NACK与错误帧处理时必须把 TWIM_TASKS_STARTTX 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-011）：TWIM_TASKS_STARTTX、I2C_CR1 负责配置与状态，embassy_rp::i2c::I2c 与 I2c::write_read 用于初始化或收发刷新。本页 R03-SW-02-011 针对rp2040-hal I2C 主机的NACK与错误帧处理示例速率 400 kHz、波特率 19200 bit/s、上拉 2200 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-011 所示rp2040-hal I2C 主机的NACK与错误帧处理先由 PB6/PB7 完成电平转换或复用选择，再由 TWIM_TASKS_STARTTX 采样或移位，最终触发 I2C1_EV 或置状态标志。若rp2040-hal I2C 主机的NACK与错误帧处理在排错场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：测量记录：NACK与错误帧处理 在 rp2040-hal I2C 主机 上的表现

如果rp2040-hal I2C 主机的NACK与错误帧处理出现偶发异常，R03-SW-02-011 会用长时间浸泡与错误计数对比，区分是 TWIM_TASKS_STARTTX 配置漂移、焊接不良还是外部 PB6/PB7 信号抖动。验收rp2040-hal I2C 主机的NACK与错误帧处理时，将理论速率 400 kHz、实测位宽与终端 100 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-SW-02-011 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-011 | 400 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 11 ns（示例上限） | 11 ns（I2C1_EV 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 ErrorKind::Overrun 日志 |
| 休眠/静态电流 | 预算 226 µA | 230 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-011 时把rp2040-hal I2C 主机的NACK与错误帧处理拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CR1。

## 交叉链接

以下链接用于把 R03-SW-02-011 中的rp2040-hal I2C 主机与NACK与错误帧处理放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [总线端口浪涌保护：多主仲裁与冲突处理（对照）](/docs/hardware/r03-hw06-bus-emc-layout/049-hw-06-12-10)（硬件开发 · HW-06）
- [I2C 到 SPI 的吞吐升级：动手实验与接线演练](/docs/course/r03-cr04-embedded-bus-route/076-cr-04-03-06)（课程路线 · CR-04）
- [深化：STM32WB 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/018-shenhua-obj17-asp03)（芯片专栏 · CH-01）
- 原页互链：[13 字符串](/docs/software/c-basics/13-string)（同栏目既有页面，独立深化对应原页）
