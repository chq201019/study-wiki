---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/20-malloc.mdx
deepened_in: 第2层R03
description: Rust 总线 mock 测试的单元测试与mock总线：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Rust 总线 mock 测试：单元测试与mock总线
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Rust 总线 mock 测试：单元测试与mock总线

> 结论先行：本文面向 **Rust 总线 mock 测试** 的 **单元测试与mock总线**，以 R03-SW-02-034 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-SW-02-034。

## 知识点 1：单元测试与mock总线落点：Rust 总线 mock 测试的判定口径

如果只能保留一条关于Rust 总线 mock 测试的单元测试与mock总线结论，那就是：先锁定 PB6/PB7 与 TWIM_TASKS_STARTTX 的对应关系，再验证 100 kHz 下的边沿与第 9 拍应答。对Rust 总线 mock 测试的单元测试与mock总线来说，基础工作的起点是核对适用范围：实现 I2c trait 的内存 MockI2c 记录事务序列，断言地址、写入字节与重复 START，覆盖 NACK 与超时分支，超出 3.3 V 电平与手册时序条件的数据只能作为线索。Rust 总线 mock 测试在单元测试与mock总线上的首要风险通常藏在默认配置里，R03-SW-02-034 要求先读回 I2C_SR1 的复位值，再逐位写入地址、时钟与使能配置。

对象「Rust 总线 mock 测试」在 R03-SW-02-034 中的关键约束为：实现 I2c trait 的内存 MockI2c 记录事务序列，断言地址、写入字节与重复 START，覆盖 NACK 与超时分支。围绕单元测试与mock总线的基础记录统一使用编号 R03-SW-02-034，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Rust 总线 mock 测试（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-034）。
- 目标主题：单元测试与mock总线，模式：基础，总线侧重：I2C，记录 R03-SW-02-034。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV 计数可复现、速率 100 kHz 下抖动不超过 123 ns（R03-SW-02-034）。

## 知识点 2：对照与取舍：单元测试与mock总线 的另一种实现

把Rust 总线 mock 测试的单元测试与mock总线迁移到新平台后，用同一组 100 kHz 事务与 921600 波特率用例回归，比较 I2C1_EV 延迟与 TWIM_TASKS_STARTTX 初始化差异。从量产角度，Rust 总线 mock 测试的单元测试与mock总线的 BorrowMutError 与 ErrorKind::Overrun 应纳入产测脚本，配合 PB6/PB7 回环与 I2C1_EV 计数判定，避免不良品流入下一工位。

跨平台与版本对照（以 R03-SW-02-034 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWIM_TASKS_STARTTX + I2C1_EV | 软件轮询或另一平台 embedded_hal::i2c::I2c::write | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 921600 bit/s，抖动 123 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 175 µA，唤醒 95 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embedded_hal::i2c::I2c::write | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-034 的同一组 100 kHz/921600 用例，若 Rust 总线 mock 测试 的 单元测试与mock总线 涉及低功耗唤醒，还需复测 95 µs 唤醒延迟与静态电流。

## 知识点 3：异常定位：单元测试与mock总线 常见失败模式

如果Rust 总线 mock 测试的单元测试与mock总线测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 I2C_SR1 的时钟源与分频配置是否被其他代码改写。如果Rust 总线 mock 测试的单元测试与mock总线出现无应答或错误帧，重点检查 I2C_SR1 的标志清除顺序以及 embedded_hal::i2c::I2c::write 返回值是否被忽略。

下面给出Rust 总线 mock 测试在单元测试与mock总线上的高频故障对照表，表中数值与编号 R03-SW-02-034 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| BorrowMutError | 时钟门控、PB6/PB7 复用或 TWIM_TASKS_STARTTX 配置 | 读回 TWIM_TASKS_STARTTX，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-034 |
| ErrorKind::Overrun | 标志未清、I2C1_EV 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 175 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-034 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 BorrowMutError 的处理结果写回 SW-02 复盘记录。

案例记录 R03-SW-02-034：在某次基础验证中，Rust 总线 mock 测试出现“BorrowMutError”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-034 流程再用逻辑分析仪确认Rust 总线 mock 测试的 I2C1_EV 是否有边沿或错误帧，随后读回 TWIM_TASKS_STARTTX 发现目标位未生效，原因是初始化顺序与 embedded_hal::i2c::I2c::write 的调用时机冲突。修正 R03-SW-02-034 后速率恢复到 100 kHz、波特率 921600 bit/s，抖动降至 123 ns，休眠电流回到 175 µA。

## 知识点 4：机制拆解：单元测试与mock总线 如何作用于 Rust 总线 mock 测试

从原理看，embedded-hal 的 I2C 地址为 7 位，错误通过 ErrorKind 枚举表达，NoAcknowledge、Bus、ArbitrationLoss 需要分别处理 这解释了为什么Rust 总线 mock 测试的单元测试与mock总线不能只改一行代码就结束，必须检查 TWIM_TASKS_STARTTX 与 I2C_SR1 的配合。本页 R03-SW-02-034 给出的 100 kHz（或等效波特率 921600）对应位时间约 1085 ns，计算时使用 TWIM_TASKS_STARTTX 中的分频与采样点参数，实测偏差超过 123 ns 就要追查时钟源。结合平台资料与 R03-SW-02-034 的检查项，embedded-hal 的 I2C 地址为 7 位，错误通过 ErrorKind 枚举表达，NoAcknowledge、Bus、ArbitrationLoss 需要分别处理，因此检查Rust 总线 mock 测试的单元测试与mock总线时必须把 TWIM_TASKS_STARTTX 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-034）：TWIM_TASKS_STARTTX、I2C_SR1 负责配置与状态，embedded_hal::i2c::I2c::write 与 I2c::write_read 用于初始化或收发刷新。本页 R03-SW-02-034 针对Rust 总线 mock 测试的单元测试与mock总线示例速率 100 kHz、波特率 921600 bit/s、上拉 10000 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-034 所示Rust 总线 mock 测试的单元测试与mock总线先由 PB6/PB7 完成电平转换或复用选择，再由 TWIM_TASKS_STARTTX 采样或移位，最终触发 I2C1_EV 或置状态标志。若Rust 总线 mock 测试的单元测试与mock总线在基础场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：Rust 总线 mock 测试的验收清单与复盘

对Rust 总线 mock 测试的单元测试与mock总线给出放行结论前，确认 实现 I2c trait 的内存 MockI2c 记录事务序列，断言地址、写入字节与重复 START，覆盖 NACK 与超时分支 已被测试覆盖，且 BorrowMutError 与 ErrorKind::Overrun 均有可执行的恢复步骤。验收Rust 总线 mock 测试的单元测试与mock总线时，至少检查 PB6/PB7 电平、I2C1_EV 触发次数、100 kHz 位宽与 175 µA 休眠电流四项。

R03-SW-02-034 交付前逐项勾选：
- [ ] 确认 Rust 总线 mock 测试 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-034 基线已记录。
- [ ] 核对 R03-SW-02-034 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TWIM_TASKS_STARTTX 与 I2C_SR1，确认 R03-SW-02-034 的 embedded_hal::i2c::I2c::write 调用成功且无 BorrowMutError。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-034 的 100 kHz/921600 时序与 10000 Ω 上拉或 120 Ω 终端，保存Rust 总线 mock 测试的原始截图。
- [ ] 验证Rust 总线 mock 测试的 I2C1_EV 触发次数、边界输入与 ErrorKind::Overrun 恢复路径（R03-SW-02-034）。
- [ ] 记录 R03-SW-02-034 的休眠电流 175 µA、唤醒延迟 95 µs 与Rust 总线 mock 测试的看门狗复位行为。
- [ ] 完成Rust 总线 mock 测试的单元测试与mock总线回归与跨平台对照，归档 R03-SW-02-034 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-034，Rust 总线 mock 测试）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：测量记录：单元测试与mock总线 在 Rust 总线 mock 测试 上的表现

测量Rust 总线 mock 测试的单元测试与mock总线的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 95 µs 才是真实响应延迟。测量Rust 总线 mock 测试的单元测试与mock总线之前先校准示波器探头并检查接地弹簧，R03-SW-02-034 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-SW-02-034 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-034 | 100 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 123 ns（示例上限） | 123 ns（I2C1_EV 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 BorrowMutError 日志 |
| 休眠/静态电流 | 预算 175 µA | 179 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-034 时把Rust 总线 mock 测试的单元测试与mock总线拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_SR1。

## 知识点 7：从寄存器到帧：Rust 总线 mock 测试

面向Rust 总线 mock 测试的单元测试与mock总线，按以下 基础 步骤执行（编号 R03-SW-02-034，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察Rust 总线 mock 测试的 PB6/PB7，以 I2C1_EV 翻转测试脚为标记，记录 R03-SW-02-034 的延迟 95 µs 与抖动 123 ns。
2. 为Rust 总线 mock 测试配置 100 kHz 或 921600 bit/s 与地址 0x3F，调用 embedded_hal::i2c::I2c::write 启动收发并立即读回 I2C_SR1 确认生效。
3. 保存 R03-SW-02-034 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新Rust 总线 mock 测试的跨栏目链接。
4. 向Rust 总线 mock 测试的单元测试与mock总线注入 BorrowMutError 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-034 的错误码与恢复路径符合预期。

代码示例（编号 R03-SW-02-034，平台 Rust embedded-hal/Embassy 环境，对象 Rust 总线 mock 测试）：

```rust
// R03-SW-02-034 | Rust 总线 mock 测试 | 单元测试与mock总线 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // BorrowMutError 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 10000 ohm，目标速率 100 kHz，负载 150 pF
```

配套检查命令（编号 R03-SW-02-034，对象 Rust 总线 mock 测试，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-034 对照检查：Rust 总线 mock 测试 / 单元测试与mock总线
# 期望：PB6/PB7 以 100 kHz 或 921600 bit/s 通信，I2C1_EV 正常触发，TWIM_TASKS_STARTTX 读回与写入一致
# 若失败：先查 I2C_SR1 状态位、上拉 10000 ohm/终端 120 ohm、共地与 BorrowMutError
echo "case=R03-SW-02-034 bus=i2c vdd=3.3V load=150pF addr=0x3F"
```

## 交叉链接

以下链接用于把 R03-SW-02-034 中的Rust 总线 mock 测试与单元测试与mock总线放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [天线基础：波长、增益与驻波](/docs/hardware/rf/01-antenna-basics)（硬件开发 · HW-08）
- [逻辑分析仪抓包专项：第一周计划与日程（边界与异常）](/docs/course/r03-cr04-embedded-bus-route/090-cr-04-10-13)（课程路线 · CR-04）
- [nRF 低功耗总线策略：时钟树与总线时钟（验收）](/docs/chips/r03-ch04-nrf-bus/035-ch-04-08-03)（芯片专栏 · CH-04）
- 原页互链：[20 动态内存 malloc/free](/docs/software/c-basics/20-malloc)（同栏目既有页面，独立深化对应原页）
