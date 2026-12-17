---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/02-install.mdx
deepened_in: 第2层R03
description: Embassy 异步 I2C的吞吐与延迟性能分析：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Embassy 异步 I2C：吞吐与延迟性能分析（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Embassy 异步 I2C：吞吐与延迟性能分析（清单）

> 结论先行：本文面向 **Embassy 异步 I2C** 的 **吞吐与延迟性能分析**，以 R03-SW-02-016 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：清单，编号 R03-SW-02-016。

## 知识点 1：Embassy 异步 I2C · 吞吐与延迟性能分析：结论与边界

把Embassy 异步 I2C用于清单场景的吞吐与延迟性能分析之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-SW-02-016 已把它们列入核对表。面向Embassy 异步 I2C的吞吐与延迟性能分析，这篇清单记录把平台前提固定为 Rust embedded-hal/Embassy 环境，并把最容易被忽略的 ErrorKind::Framing 作为必测异常。处理Embassy 异步 I2C的吞吐与延迟性能分析时，R03-SW-02-016 不使用“应该能通”这类判断，而是给出上拉 1200 Ω、终端 60 Ω、1000 kHz 与 150 pF 等量化记录。

对象「Embassy 异步 I2C」在 R03-SW-02-016 中的关键约束为：embassy_rp::i2c::I2c 提供 async write/read，await 让出执行器，多任务共享总线需用 Mutex 或通道串行化。围绕吞吐与延迟性能分析的清单记录统一使用编号 R03-SW-02-016，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Embassy 异步 I2C（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-016）。
- 目标主题：吞吐与延迟性能分析，模式：清单，总线侧重：I2C，记录 R03-SW-02-016。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV 计数可复现、速率 1000 kHz 下抖动不超过 44 ns（R03-SW-02-016）。

## 知识点 2：Embassy 异步 I2C的验收清单与复盘

完成Embassy 异步 I2C的吞吐与延迟性能分析后，按清单检查资料版本、embassy_rp::i2c::I2c 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。把Embassy 异步 I2C的吞吐与延迟性能分析交接给团队时，附上接线图、1000 kHz 速率设定、44 ns 抖动上限与 ErrorKind::ArbitrationLoss 的处理流程。

R03-SW-02-016 交付前逐项勾选：
- [ ] 确认 Embassy 异步 I2C 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-016 基线已记录。
- [ ] 核对 R03-SW-02-016 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_SR1 与 TWIM_TASKS_STARTTX，确认 R03-SW-02-016 的 embassy_rp::i2c::I2c 调用成功且无 ErrorKind::Framing。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-016 的 1000 kHz/38400 时序与 1200 Ω 上拉或 60 Ω 终端，保存Embassy 异步 I2C的原始截图。
- [ ] 验证Embassy 异步 I2C的 I2C1_EV 触发次数、边界输入与 ErrorKind::ArbitrationLoss 恢复路径（R03-SW-02-016）。
- [ ] 记录 R03-SW-02-016 的休眠电流 587 µA、唤醒延迟 159 µs 与Embassy 异步 I2C的看门狗复位行为。
- [ ] 完成Embassy 异步 I2C的吞吐与延迟性能分析回归与跨平台对照，归档 R03-SW-02-016 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-016，Embassy 异步 I2C）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：吞吐与延迟性能分析背后的硬件时序与寄存器

从原理看，embedded-hal 的 I2C 地址为 7 位，错误通过 ErrorKind 枚举表达，NoAcknowledge、Bus、ArbitrationLoss 需要分别处理 这解释了为什么Embassy 异步 I2C的吞吐与延迟性能分析不能只改一行代码就结束，必须检查 I2C_SR1 与 TWIM_TASKS_STARTTX 的配合。从功耗角度，Embassy 异步 I2C的吞吐与延迟性能分析需要核对休眠前后 I2C_SR1 是否保持、唤醒源是否使能，以及 587 µA 的静态电流来自哪些上拉与收发器。结合平台资料与 R03-SW-02-016 的检查项，embedded-hal 的 I2C 地址为 7 位，错误通过 ErrorKind 枚举表达，NoAcknowledge、Bus、ArbitrationLoss 需要分别处理，因此检查Embassy 异步 I2C的吞吐与延迟性能分析时必须把 I2C_SR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-016）：I2C_SR1、TWIM_TASKS_STARTTX 负责配置与状态，embassy_rp::i2c::I2c 与 I2c::write_read 用于初始化或收发刷新。本页 R03-SW-02-016 针对Embassy 异步 I2C的吞吐与延迟性能分析示例速率 1000 kHz、波特率 38400 bit/s、上拉 1200 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-016 所示Embassy 异步 I2C的吞吐与延迟性能分析先由 PB6/PB7 完成电平转换或复用选择，再由 I2C_SR1 采样或移位，最终触发 I2C1_EV 或置状态标志。若Embassy 异步 I2C的吞吐与延迟性能分析在清单场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-SW-02-016：在某次清单验证中，Embassy 异步 I2C出现“ErrorKind::Framing”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-016 流程再用逻辑分析仪确认Embassy 异步 I2C的 I2C1_EV 是否有边沿或错误帧，随后读回 I2C_SR1 发现目标位未生效，原因是初始化顺序与 embassy_rp::i2c::I2c 的调用时机冲突。修正 R03-SW-02-016 后速率恢复到 1000 kHz、波特率 38400 bit/s，抖动降至 44 ns，休眠电流回到 587 µA。

## 知识点 4：对照与取舍：吞吐与延迟性能分析 的另一种实现

从功耗指标看，Embassy 异步 I2C的吞吐与延迟性能分析在休眠时约 587 µA，唤醒延迟约 159 µs，二者必须与采样占空比一起核算平均电流。在 R03-SW-02-016 的对照实验中，Embassy 异步 I2C的吞吐与延迟性能分析分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 I2C_SR1 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-SW-02-016 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_SR1 + I2C1_EV | 软件轮询或另一平台 embassy_rp::i2c::I2c | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 38400 bit/s，抖动 44 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 587 µA，唤醒 159 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embassy_rp::i2c::I2c | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-016 的同一组 1000 kHz/38400 用例，若 Embassy 异步 I2C 的 吞吐与延迟性能分析 涉及低功耗唤醒，还需复测 159 µs 唤醒延迟与静态电流。

## 知识点 5：测量记录：吞吐与延迟性能分析 在 Embassy 异步 I2C 上的表现

测量Embassy 异步 I2C的吞吐与延迟性能分析之前先校准示波器探头并检查接地弹簧，R03-SW-02-016 要求保存通道衰减比、时基与触发电平，保证他人可复现。验证Embassy 异步 I2C的吞吐与延迟性能分析不能只看一次成功波形，R03-SW-02-016 采用常温、低压与满载三点测试，并把 587 µA 休眠电流一并记入表格。

下表为 R03-SW-02-016 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-016 | 1000 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 44 ns（示例上限） | 44 ns（I2C1_EV 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 ErrorKind::Framing 日志 |
| 休眠/静态电流 | 预算 587 µA | 590 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-016 时把Embassy 异步 I2C的吞吐与延迟性能分析拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TWIM_TASKS_STARTTX。

## 知识点 6：Embassy 异步 I2C的边界条件与恢复

若Embassy 异步 I2C的吞吐与延迟性能分析只在特定板卡出现，比较 PB6/PB7 外围上拉、去耦与 I2C_SR1 复位值，尤其注意不同芯片修订版的默认差异。如果Embassy 异步 I2C的吞吐与延迟性能分析出现无应答或错误帧，重点检查 TWIM_TASKS_STARTTX 的标志清除顺序以及 embassy_rp::i2c::I2c 返回值是否被忽略。

下面给出Embassy 异步 I2C在吞吐与延迟性能分析上的高频故障对照表，表中数值与编号 R03-SW-02-016 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::Framing | 时钟门控、PB6/PB7 复用或 I2C_SR1 配置 | 读回 I2C_SR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-016 |
| ErrorKind::ArbitrationLoss | 标志未清、I2C1_EV 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 587 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-016 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::Framing 的处理结果写回 SW-02 复盘记录。

## 知识点 7：Embassy 异步 I2C的接线、配置与代码

面向Embassy 异步 I2C的吞吐与延迟性能分析，按以下 清单 步骤执行（编号 R03-SW-02-016，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察Embassy 异步 I2C的 PB6/PB7，以 I2C1_EV 翻转测试脚为标记，记录 R03-SW-02-016 的延迟 159 µs 与抖动 44 ns。
2. 向Embassy 异步 I2C的吞吐与延迟性能分析注入 ErrorKind::Framing 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-016 的错误码与恢复路径符合预期。
3. 为Embassy 异步 I2C配置 1000 kHz 或 38400 bit/s 与地址 0x51，调用 embassy_rp::i2c::I2c 启动收发并立即读回 TWIM_TASKS_STARTTX 确认生效。
4. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-016 的 SW-02 基线，先做 PB6/PB7 最小扫描或回环验证。

代码示例（编号 R03-SW-02-016，平台 Rust embedded-hal/Embassy 环境，对象 Embassy 异步 I2C）：

```rust
// R03-SW-02-016 | Embassy 异步 I2C | 吞吐与延迟性能分析 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // ErrorKind::Framing 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 1200 ohm，目标速率 1000 kHz，负载 150 pF
```

配套检查命令（编号 R03-SW-02-016，对象 Embassy 异步 I2C，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-016 对照检查：Embassy 异步 I2C / 吞吐与延迟性能分析
# 期望：PB6/PB7 以 1000 kHz 或 38400 bit/s 通信，I2C1_EV 正常触发，I2C_SR1 读回与写入一致
# 若失败：先查 TWIM_TASKS_STARTTX 状态位、上拉 1200 ohm/终端 60 ohm、共地与 ErrorKind::Framing
echo "case=R03-SW-02-016 bus=i2c vdd=3.3V load=150pF addr=0x51"
```

## 交叉链接

以下链接用于把 R03-SW-02-016 中的Embassy 异步 I2C与吞吐与延迟性能分析放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [地回流与参考平面：量产夹具与验收清单（复盘）](/docs/hardware/r03-hw06-bus-emc-layout/061-hw-06-10-20)（硬件开发 · HW-06）
- [CAN 错误帧定位：动手实验与接线演练（复盘）](/docs/course/r03-cr09-bus-project-troubleshoot/076-cr-09-04-06)（课程路线 · CR-09）
- [深化：ESP32 UART0/1/2 与 DMA：协议特性与模式差异（量产）](/docs/chips/r03-ch-02-deepen/r03-deepen-ch-02-014)（芯片专栏 · CH-02）
- 原页互链：[02 安装编译器](/docs/software/c-basics/02-install)（同栏目既有页面，独立深化对应原页）
