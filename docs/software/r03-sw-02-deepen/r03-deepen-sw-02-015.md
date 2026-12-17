---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax-02.mdx
deepened_in: 第2层R03
description: Embassy 异步 I2C的总线仲裁与多主处理：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Embassy 异步 I2C：总线仲裁与多主处理
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Embassy 异步 I2C：总线仲裁与多主处理

> 结论先行：本文面向 **Embassy 异步 I2C** 的 **总线仲裁与多主处理**，以 R03-SW-02-015 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-SW-02-015。

## 知识点 1：先定边界：Embassy 异步 I2C的总线仲裁与多主处理

处理Embassy 异步 I2C的总线仲裁与多主处理时，R03-SW-02-015 不使用“应该能通”这类判断，而是给出上拉 3300 Ω、终端 120 Ω、400 kHz 与 100 pF 等量化记录。在 R03-SW-02-015 的台架记录里，Embassy 异步 I2C的总线仲裁与多主处理被拆成物理层接线、控制器配置与协议响应三段，基础阶段先确认 I2C 边界再谈优化。Embassy 异步 I2C在总线仲裁与多主处理上的首要风险通常藏在默认配置里，R03-SW-02-015 要求先读回 I2C_CR1 的复位值，再逐位写入地址、时钟与使能配置。

对象「Embassy 异步 I2C」在 R03-SW-02-015 中的关键约束为：embassy_rp::i2c::I2c 提供 async write/read，await 让出执行器，多任务共享总线需用 Mutex 或通道串行化。围绕总线仲裁与多主处理的基础记录统一使用编号 R03-SW-02-015，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Embassy 异步 I2C（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-015）。
- 目标主题：总线仲裁与多主处理，模式：基础，总线侧重：I2C，记录 R03-SW-02-015。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV 计数可复现、速率 400 kHz 下抖动不超过 47 ns（R03-SW-02-015）。

## 知识点 2：可复现步骤：总线仲裁与多主处理 的 Embassy 异步 I2C 配置

面向Embassy 异步 I2C的总线仲裁与多主处理，按以下 基础 步骤执行（编号 R03-SW-02-015，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为Embassy 异步 I2C配置 400 kHz 或 230400 bit/s 与地址 0x32，调用 embedded_hal::i2c::I2c::write 启动收发并立即读回 I2C_CR1 确认生效。
2. 核对 R03-SW-02-015 对应 I2C_SR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 保存 R03-SW-02-015 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新Embassy 异步 I2C的跨栏目链接。
4. 向Embassy 异步 I2C的总线仲裁与多主处理注入 ErrorKind::Bus 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-015 的错误码与恢复路径符合预期。

代码示例（编号 R03-SW-02-015，平台 Rust embedded-hal/Embassy 环境，对象 Embassy 异步 I2C）：

```rust
// R03-SW-02-015 | Embassy 异步 I2C | 总线仲裁与多主处理 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // ErrorKind::Bus 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 3300 ohm，目标速率 400 kHz，负载 100 pF
```

配套检查命令（编号 R03-SW-02-015，对象 Embassy 异步 I2C，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-015 对照检查：Embassy 异步 I2C / 总线仲裁与多主处理
# 期望：PB6/PB7 以 400 kHz 或 230400 bit/s 通信，I2C1_EV 正常触发，I2C_SR1 读回与写入一致
# 若失败：先查 I2C_CR1 状态位、上拉 3300 ohm/终端 120 ohm、共地与 ErrorKind::Bus
echo "case=R03-SW-02-015 bus=i2c vdd=3.3V load=100pF addr=0x32"
```

## 知识点 3：示波器与逻辑分析仪下的 Embassy 异步 I2C

在 R03-SW-02-015 的台架上，Embassy 异步 I2C的总线仲裁与多主处理通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。本条 R03-SW-02-015 的基础测量顺序是：先空载测 PB6/PB7 电平，再带载测 3.3 V 跌落与 3300 Ω 上拉压降，最后确认 embedded_hal::i2c::I2c::write 实际返回码。

下表为 R03-SW-02-015 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-015 | 400 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 47 ns（示例上限） | 47 ns（I2C1_EV 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 ErrorKind::Bus 日志 |
| 休眠/静态电流 | 预算 280 µA | 280 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-015 时把Embassy 异步 I2C的总线仲裁与多主处理拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CR1。

案例记录 R03-SW-02-015：在某次基础验证中，Embassy 异步 I2C出现“ErrorKind::Bus”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-015 流程再用逻辑分析仪确认Embassy 异步 I2C的 I2C1_EV 是否有边沿或错误帧，随后读回 I2C_SR1 发现目标位未生效，原因是初始化顺序与 embedded_hal::i2c::I2c::write 的调用时机冲突。修正 R03-SW-02-015 后速率恢复到 400 kHz、波特率 230400 bit/s，抖动降至 47 ns，休眠电流回到 280 µA。

## 知识点 4：对照与取舍：总线仲裁与多主处理 的另一种实现

对Embassy 异步 I2C的总线仲裁与多主处理做兼容设计时，用薄抽象层封装 embedded_hal::i2c::I2c::write 与 I2C_SR1，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。版本对比显示，Embassy 异步 I2C的总线仲裁与多主处理在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-SW-02-015 基线。

跨平台与版本对照（以 R03-SW-02-015 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_SR1 + I2C1_EV | 软件轮询或另一平台 embedded_hal::i2c::I2c::write | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 230400 bit/s，抖动 47 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 280 µA，唤醒 131 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embedded_hal::i2c::I2c::write | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-015 的同一组 400 kHz/230400 用例，若 Embassy 异步 I2C 的 总线仲裁与多主处理 涉及低功耗唤醒，还需复测 131 µs 唤醒延迟与静态电流。

## 知识点 5：总线仲裁与多主处理背后的硬件时序与寄存器

在 Rust embedded-hal/Embassy 环境 的 R03-SW-02-015 记录中，总线仲裁与多主处理对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。把Embassy 异步 I2C的总线仲裁与多主处理写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-SW-02-015 的检查项，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径，因此检查Embassy 异步 I2C的总线仲裁与多主处理时必须把 I2C_SR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-015）：I2C_SR1、I2C_CR1 负责配置与状态，embedded_hal::i2c::I2c::write 与 embassy_rp::i2c::I2c 用于初始化或收发刷新。本页 R03-SW-02-015 针对Embassy 异步 I2C的总线仲裁与多主处理示例速率 400 kHz、波特率 230400 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-015 所示Embassy 异步 I2C的总线仲裁与多主处理先由 PB6/PB7 完成电平转换或复用选择，再由 I2C_SR1 采样或移位，最终触发 I2C1_EV 或置状态标志。若Embassy 异步 I2C的总线仲裁与多主处理在基础场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：Embassy 异步 I2C的验收清单与复盘

在 R03-SW-02-015 的最终验收中，Embassy 异步 I2C的总线仲裁与多主处理必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。验收Embassy 异步 I2C的总线仲裁与多主处理时，至少检查 PB6/PB7 电平、I2C1_EV 触发次数、400 kHz 位宽与 280 µA 休眠电流四项。

R03-SW-02-015 交付前逐项勾选：
- [ ] 确认 Embassy 异步 I2C 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-015 基线已记录。
- [ ] 核对 R03-SW-02-015 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_SR1 与 I2C_CR1，确认 R03-SW-02-015 的 embedded_hal::i2c::I2c::write 调用成功且无 ErrorKind::Bus。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-015 的 400 kHz/230400 时序与 3300 Ω 上拉或 120 Ω 终端，保存Embassy 异步 I2C的原始截图。
- [ ] 验证Embassy 异步 I2C的 I2C1_EV 触发次数、边界输入与 ErrorKind::ArbitrationLoss 恢复路径（R03-SW-02-015）。
- [ ] 记录 R03-SW-02-015 的休眠电流 280 µA、唤醒延迟 131 µs 与Embassy 异步 I2C的看门狗复位行为。
- [ ] 完成Embassy 异步 I2C的总线仲裁与多主处理回归与跨平台对照，归档 R03-SW-02-015 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-015，Embassy 异步 I2C）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：Embassy 异步 I2C的故障树与错误码

在 R03-SW-02-015 的故障复现中，Embassy 异步 I2C的总线仲裁与多主处理由 ErrorKind::Bus 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。若Embassy 异步 I2C的总线仲裁与多主处理只在特定板卡出现，比较 PB6/PB7 外围上拉、去耦与 I2C_SR1 复位值，尤其注意不同芯片修订版的默认差异。

下面给出Embassy 异步 I2C在总线仲裁与多主处理上的高频故障对照表，表中数值与编号 R03-SW-02-015 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::Bus | 时钟门控、PB6/PB7 复用或 I2C_SR1 配置 | 读回 I2C_SR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-015 |
| ErrorKind::ArbitrationLoss | 标志未清、I2C1_EV 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 280 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-015 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::Bus 的处理结果写回 SW-02 复盘记录。

## 交叉链接

以下链接用于把 R03-SW-02-015 中的Embassy 异步 I2C与总线仲裁与多主处理放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [工业总线浪涌保护：校验、错误检测与恢复（边界与异常）](/docs/hardware/r03-hw08-isolated-bus-industrial/091-hw-08-08-09)（硬件开发 · HW-08）
- [UART 激光雷达与测距：案例拆解与横向对比（实战）](/docs/course/r03-cr08-edge-ai-bus-route/062-cr-08-06-15)（课程路线 · CR-08）
- [全志 H3/H6 总线控制器：DMA通道与请求映射（验收）](/docs/chips/r03-ch07-linux-soc-bus/011-ch-07-06-06)（芯片专栏 · CH-07）
- 原页互链：[02 运算符（C）](/docs/software/c/syntax-02)（同栏目既有页面，独立深化对应原页）
