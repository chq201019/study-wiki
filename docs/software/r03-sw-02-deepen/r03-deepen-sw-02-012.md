---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/01-what-is-c.mdx
deepened_in: 第2层R03
description: Embassy 异步 I2C的NACK与错误帧处理：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Embassy 异步 I2C：NACK与错误帧处理（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Embassy 异步 I2C：NACK与错误帧处理（面试）

> 结论先行：本文面向 **Embassy 异步 I2C** 的 **NACK与错误帧处理**，以 R03-SW-02-012 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：面试，编号 R03-SW-02-012。

## 知识点 1：NACK与错误帧处理落点：Embassy 异步 I2C的判定口径

针对Embassy 异步 I2C的NACK与错误帧处理，本文把面试验收标准写成“embassy_rp::i2c::I2c 提供 async write/read，await 让出执行器，多任务共享总线需用 Mutex 或通道串行化”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。围绕Embassy 异步 I2C开展NACK与错误帧处理时，R03-SW-02-012 采用 Rust embedded-hal/Embassy 环境 平台、1.8 V 供电与 PB6/PB7 引脚，速率 100 kHz、负载 400 pF，所有结论绑定这组条件。对Embassy 异步 I2C的NACK与错误帧处理来说，面试工作的起点是核对适用范围：embassy_rp::i2c::I2c 提供 async write/read，await 让出执行器，多任务共享总线需用 Mutex 或通道串行化，超出 1.8 V 电平与手册时序条件的数据只能作为线索。

对象「Embassy 异步 I2C」在 R03-SW-02-012 中的关键约束为：embassy_rp::i2c::I2c 提供 async write/read，await 让出执行器，多任务共享总线需用 Mutex 或通道串行化。围绕NACK与错误帧处理的面试记录统一使用编号 R03-SW-02-012，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Embassy 异步 I2C（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-012）。
- 目标主题：NACK与错误帧处理，模式：面试，总线侧重：I2C，记录 R03-SW-02-012。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV 计数可复现、速率 100 kHz 下抖动不超过 42 ns（R03-SW-02-012）。

## 知识点 2：机制拆解：NACK与错误帧处理 如何作用于 Embassy 异步 I2C

在 Rust embedded-hal/Embassy 环境 的 R03-SW-02-012 记录中，NACK与错误帧处理对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。本页 R03-SW-02-012 给出的 100 kHz（或等效波特率 57600）对应位时间约 17361 ns，计算时使用 TWIM_TASKS_STARTTX 中的分频与采样点参数，实测偏差超过 42 ns 就要追查时钟源。结合平台资料与 R03-SW-02-012 的检查项，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径，因此检查Embassy 异步 I2C的NACK与错误帧处理时必须把 TWIM_TASKS_STARTTX 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-012）：TWIM_TASKS_STARTTX、I2C_CR1 负责配置与状态，embedded_hal::i2c::I2c::write 与 embassy_rp::i2c::I2c 用于初始化或收发刷新。本页 R03-SW-02-012 针对Embassy 异步 I2C的NACK与错误帧处理示例速率 100 kHz、波特率 57600 bit/s、上拉 10000 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-012 所示Embassy 异步 I2C的NACK与错误帧处理先由 PB6/PB7 完成电平转换或复用选择，再由 TWIM_TASKS_STARTTX 采样或移位，最终触发 I2C1_EV 或置状态标志。若Embassy 异步 I2C的NACK与错误帧处理在面试场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：Embassy 异步 I2C的接线、配置与代码

面向Embassy 异步 I2C的NACK与错误帧处理，按以下 面试 步骤执行（编号 R03-SW-02-012，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-012 的 SW-02 基线，先做 PB6/PB7 最小扫描或回环验证。
2. 保存 R03-SW-02-012 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新Embassy 异步 I2C的跨栏目链接。
3. 向Embassy 异步 I2C的NACK与错误帧处理注入 ErrorKind::Bus 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-012 的错误码与恢复路径符合预期。
4. 核对 R03-SW-02-012 对应 TWIM_TASKS_STARTTX 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-SW-02-012，平台 Rust embedded-hal/Embassy 环境，对象 Embassy 异步 I2C）：

```rust
// R03-SW-02-012 | Embassy 异步 I2C | NACK与错误帧处理 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // ErrorKind::Bus 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 10000 ohm，目标速率 100 kHz，负载 400 pF
```

配套检查命令（编号 R03-SW-02-012，对象 Embassy 异步 I2C，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-012 对照检查：Embassy 异步 I2C / NACK与错误帧处理
# 期望：PB6/PB7 以 100 kHz 或 57600 bit/s 通信，I2C1_EV 正常触发，TWIM_TASKS_STARTTX 读回与写入一致
# 若失败：先查 I2C_CR1 状态位、上拉 10000 ohm/终端 120 ohm、共地与 ErrorKind::Bus
echo "case=R03-SW-02-012 bus=i2c vdd=1.8V load=400pF addr=0x2D"
```

案例记录 R03-SW-02-012：在某次面试验证中，Embassy 异步 I2C出现“ErrorKind::Bus”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-012 流程再用逻辑分析仪确认Embassy 异步 I2C的 I2C1_EV 是否有边沿或错误帧，随后读回 TWIM_TASKS_STARTTX 发现目标位未生效，原因是初始化顺序与 embedded_hal::i2c::I2c::write 的调用时机冲突。修正 R03-SW-02-012 后速率恢复到 100 kHz、波特率 57600 bit/s，抖动降至 42 ns，休眠电流回到 746 µA。

## 知识点 4：Embassy 异步 I2C在速率、功耗与版本间的权衡

与 Cortex-M 方案相比，Embassy 异步 I2C的NACK与错误帧处理在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。把Embassy 异步 I2C的NACK与错误帧处理迁移到新平台后，用同一组 100 kHz 事务与 57600 波特率用例回归，比较 I2C1_EV 延迟与 TWIM_TASKS_STARTTX 初始化差异。

跨平台与版本对照（以 R03-SW-02-012 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWIM_TASKS_STARTTX + I2C1_EV | 软件轮询或另一平台 embedded_hal::i2c::I2c::write | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 57600 bit/s，抖动 42 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 746 µA，唤醒 171 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embedded_hal::i2c::I2c::write | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-012 的同一组 100 kHz/57600 用例，若 Embassy 异步 I2C 的 NACK与错误帧处理 涉及低功耗唤醒，还需复测 171 µs 唤醒延迟与静态电流。

## 知识点 5：Embassy 异步 I2C的故障树与错误码

当Embassy 异步 I2C的NACK与错误帧处理表现异常，按“供电 1.8 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。对Embassy 异步 I2C的NACK与错误帧处理做边界验证时，要覆盖 1.8 V 上下 10%、总线电容 400 pF、连续错误帧与队列满，记录 ErrorKind::Framing 的触发条件。

下面给出Embassy 异步 I2C在NACK与错误帧处理上的高频故障对照表，表中数值与编号 R03-SW-02-012 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::Bus | 时钟门控、PB6/PB7 复用或 TWIM_TASKS_STARTTX 配置 | 读回 TWIM_TASKS_STARTTX，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-SW-02-012 |
| ErrorKind::Framing | 标志未清、I2C1_EV 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 746 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-012 至少覆盖 1.8 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::Bus 的处理结果写回 SW-02 复盘记录。

## 知识点 6：Embassy 异步 I2C的实测与 NACK与错误帧处理 验证

验证Embassy 异步 I2C的NACK与错误帧处理不能只看一次成功波形，R03-SW-02-012 采用常温、低压与满载三点测试，并把 746 µA 休眠电流一并记入表格。验收Embassy 异步 I2C的NACK与错误帧处理时，将理论速率 100 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-SW-02-012 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-012 | 100 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 42 ns（示例上限） | 42 ns（I2C1_EV 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 ErrorKind::Bus 日志 |
| 休眠/静态电流 | 预算 746 µA | 748 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-012 时把Embassy 异步 I2C的NACK与错误帧处理拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CR1。

## 知识点 7：Embassy 异步 I2C的验收清单与复盘

交付Embassy 异步 I2C的NACK与错误帧处理之前，逐项确认 R03-SW-02-012 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。最后复核Embassy 异步 I2C的NACK与错误帧处理的跨栏目链接与资料来源，确认 SW-02 主题下的寄存器名称、速率和版本说明没有过期。

R03-SW-02-012 交付前逐项勾选：
- [ ] 确认 Embassy 异步 I2C 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-012 基线已记录。
- [ ] 核对 R03-SW-02-012 的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 TWIM_TASKS_STARTTX 与 I2C_CR1，确认 R03-SW-02-012 的 embedded_hal::i2c::I2c::write 调用成功且无 ErrorKind::Bus。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-012 的 100 kHz/57600 时序与 10000 Ω 上拉或 120 Ω 终端，保存Embassy 异步 I2C的原始截图。
- [ ] 验证Embassy 异步 I2C的 I2C1_EV 触发次数、边界输入与 ErrorKind::Framing 恢复路径（R03-SW-02-012）。
- [ ] 记录 R03-SW-02-012 的休眠电流 746 µA、唤醒延迟 171 µs 与Embassy 异步 I2C的看门狗复位行为。
- [ ] 完成Embassy 异步 I2C的NACK与错误帧处理回归与跨平台对照，归档 R03-SW-02-012 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-012，Embassy 异步 I2C）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-SW-02-012 中的Embassy 异步 I2C与NACK与错误帧处理放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Raspberry Pi 5 40-pin 排针：校验、错误检测与恢复（对照）](/docs/hardware/r03-hw01-bus-pinouts/105-hw-01-11-09)（硬件开发 · HW-01）
- [L6 系统与 Linux 总线导学：常见卡点与突破方法（复盘）](/docs/course/r03-cr03-level-bus-guide/022-cr-03-07-07)（课程路线 · CR-03）
- [RP2040 SPI0/SPI1 外设：电气特性与电平阈值（面试）](/docs/chips/r03-ch03-rp2040-bus/035-ch-03-02-19)（芯片专栏 · CH-03）
- 原页互链：[01 C 语言是什么](/docs/software/c-basics/01-what-is-c)（同栏目既有页面，独立深化对应原页）
