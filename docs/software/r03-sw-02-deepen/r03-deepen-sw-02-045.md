---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/001-shenhua-obj19-asp25.md
deepened_in: 第2层R03
description: embedded-hal I2c trait的单元测试与mock总线：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：embedded-hal I2c trait：单元测试与mock总线（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal I2c trait：单元测试与mock总线（面试）

> 结论先行：本文面向 **embedded-hal I2c trait** 的 **单元测试与mock总线**，以 R03-SW-02-045 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：面试，编号 R03-SW-02-045。

## 知识点 1：embedded-hal I2c trait · 单元测试与mock总线：结论与边界

R03-SW-02-045 关注的不是孤立现象，而是 embedded-hal I2c trait 在单元测试与mock总线上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。对embedded-hal I2c trait的单元测试与mock总线来说，面试工作的起点是核对适用范围：I2c::write 与 write_read 以 7 位地址访问，返回 ErrorKind 区分 NoAcknowledge/Bus/ArbitrationLoss，驱动泛型化，超出 3.3 V 电平与手册时序条件的数据只能作为线索。把embedded-hal I2c trait用于面试场景的单元测试与mock总线之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-SW-02-045 已把它们列入核对表。

对象「embedded-hal I2c trait」在 R03-SW-02-045 中的关键约束为：I2c::write 与 write_read 以 7 位地址访问，返回 ErrorKind 区分 NoAcknowledge/Bus/ArbitrationLoss，驱动泛型化。围绕单元测试与mock总线的面试记录统一使用编号 R03-SW-02-045，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal I2c trait（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-045）。
- 目标主题：单元测试与mock总线，模式：面试，总线侧重：I2C，记录 R03-SW-02-045。
- 验收判据：PB6/PB7 波形与协议帧正确、TWIM0 计数可复现、速率 3400 kHz 下抖动不超过 142 ns（R03-SW-02-045）。

## 知识点 2：对照与取舍：单元测试与mock总线 的另一种实现

把embedded-hal I2c trait的单元测试与mock总线与其他平台对照时，重点比较 TWIM_TASKS_STARTTX、I2c::write_read 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。把embedded-hal I2c trait的单元测试与mock总线迁移到新平台后，用同一组 3400 kHz 事务与 921600 波特率用例回归，比较 TWIM0 延迟与 TWIM_TASKS_STARTTX 初始化差异。

跨平台与版本对照（以 R03-SW-02-045 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWIM_TASKS_STARTTX + TWIM0 | 软件轮询或另一平台 I2c::write_read | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 921600 bit/s，抖动 142 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 370 µA，唤醒 30 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 I2c::write_read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-02-045 的同一组 3400 kHz/921600 用例，若 embedded-hal I2c trait 的 单元测试与mock总线 涉及低功耗唤醒，还需复测 30 µs 唤醒延迟与静态电流。

## 知识点 3：测量记录：单元测试与mock总线 在 embedded-hal I2c trait 上的表现

对embedded-hal I2c trait的单元测试与mock总线进行拉偏测试时，把 3.3 V 调低 10% 并提高总线电容到 100 pF，观察 TWIM0 是否丢事件以及 PB6/PB7 电平是否满足阈值。测量embedded-hal I2c trait的单元测试与mock总线之前先校准示波器探头并检查接地弹簧，R03-SW-02-045 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-SW-02-045 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-045 | 3400 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 142 ns（示例上限） | 142 ns（TWIM0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 BorrowMutError 日志 |
| 休眠/静态电流 | 预算 370 µA | 372 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-045 时把embedded-hal I2c trait的单元测试与mock总线拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 TWIM0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_SR1。

案例记录 R03-SW-02-045：在某次面试验证中，embedded-hal I2c trait出现“BorrowMutError”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-02-045 流程再用逻辑分析仪确认embedded-hal I2c trait的 TWIM0 是否有边沿或错误帧，随后读回 TWIM_TASKS_STARTTX 发现目标位未生效，原因是初始化顺序与 I2c::write_read 的调用时机冲突。修正 R03-SW-02-045 后速率恢复到 3400 kHz、波特率 921600 bit/s，抖动降至 142 ns，休眠电流回到 370 µA。

## 知识点 4：embedded-hal I2c trait的接线、配置与代码

面向embedded-hal I2c trait的单元测试与mock总线，按以下 面试 步骤执行（编号 R03-SW-02-045，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-045 的 SW-02 基线，先做 PB6/PB7 最小扫描或回环验证。
2. 为embedded-hal I2c trait配置 3400 kHz 或 921600 bit/s 与地址 0x33，调用 I2c::write_read 启动收发并立即读回 I2C_SR1 确认生效。
3. 向embedded-hal I2c trait的单元测试与mock总线注入 BorrowMutError 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-045 的错误码与恢复路径符合预期。
4. 用示波器或逻辑分析仪观察embedded-hal I2c trait的 PB6/PB7，以 TWIM0 翻转测试脚为标记，记录 R03-SW-02-045 的延迟 30 µs 与抖动 142 ns。

代码示例（编号 R03-SW-02-045，平台 Rust embedded-hal/Embassy 环境，对象 embedded-hal I2c trait）：

```rust
// R03-SW-02-045 | embedded-hal I2c trait | 单元测试与mock总线 | PB6/PB7
use embedded_hal::i2c::I2c;
fn read_id<I: I2c>(bus: &mut I, addr: u8) -> Result<[u8; 2], I::Error> {
    let mut buf = [0u8; 2];
    bus.write_read(addr, &[0x00], &mut buf)?; // BorrowMutError 映射到 I::Error
    Ok(buf)
}
// 7 位上拉 1200 ohm，目标速率 3400 kHz，负载 100 pF
```

配套检查命令（编号 R03-SW-02-045，对象 embedded-hal I2c trait，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-045 对照检查：embedded-hal I2c trait / 单元测试与mock总线
# 期望：PB6/PB7 以 3400 kHz 或 921600 bit/s 通信，TWIM0 正常触发，TWIM_TASKS_STARTTX 读回与写入一致
# 若失败：先查 I2C_SR1 状态位、上拉 1200 ohm/终端 120 ohm、共地与 BorrowMutError
echo "case=R03-SW-02-045 bus=i2c vdd=3.3V load=100pF addr=0x33"
```

## 知识点 5：embedded-hal I2c trait的验收清单与复盘

对embedded-hal I2c trait的单元测试与mock总线做复盘，不只记录最终配置，还要保存失败版本、BorrowMutError 现场日志与修改前后 TWIM_TASKS_STARTTX 的差异。对embedded-hal I2c trait的单元测试与mock总线给出放行结论前，确认 I2c::write 与 write_read 以 7 位地址访问，返回 ErrorKind 区分 NoAcknowledge/Bus/ArbitrationLoss，驱动泛型化 已被测试覆盖，且 BorrowMutError 与 ErrorKind::NoAcknowledge 均有可执行的恢复步骤。

R03-SW-02-045 交付前逐项勾选：
- [ ] 确认 embedded-hal I2c trait 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-045 基线已记录。
- [ ] 核对 R03-SW-02-045 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TWIM_TASKS_STARTTX 与 I2C_SR1，确认 R03-SW-02-045 的 I2c::write_read 调用成功且无 BorrowMutError。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-045 的 3400 kHz/921600 时序与 1200 Ω 上拉或 120 Ω 终端，保存embedded-hal I2c trait的原始截图。
- [ ] 验证embedded-hal I2c trait的 TWIM0 触发次数、边界输入与 ErrorKind::NoAcknowledge 恢复路径（R03-SW-02-045）。
- [ ] 记录 R03-SW-02-045 的休眠电流 370 µA、唤醒延迟 30 µs 与embedded-hal I2c trait的看门狗复位行为。
- [ ] 完成embedded-hal I2c trait的单元测试与mock总线回归与跨平台对照，归档 R03-SW-02-045 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-045，embedded-hal I2c trait）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：embedded-hal I2c trait的边界条件与恢复

当embedded-hal I2c trait的单元测试与mock总线表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。在 R03-SW-02-045 的故障复现中，embedded-hal I2c trait的单元测试与mock总线由 BorrowMutError 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出embedded-hal I2c trait在单元测试与mock总线上的高频故障对照表，表中数值与编号 R03-SW-02-045 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| BorrowMutError | 时钟门控、PB6/PB7 复用或 TWIM_TASKS_STARTTX 配置 | 读回 TWIM_TASKS_STARTTX，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-045 |
| ErrorKind::NoAcknowledge | 标志未清、TWIM0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 370 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-045 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 BorrowMutError 的处理结果写回 SW-02 复盘记录。

## 知识点 7：机制拆解：单元测试与mock总线 如何作用于 embedded-hal I2c trait

从功耗角度，embedded-hal I2c trait的单元测试与mock总线需要核对休眠前后 TWIM_TASKS_STARTTX 是否保持、唤醒源是否使能，以及 370 µA 的静态电流来自哪些上拉与收发器。在 Rust embedded-hal/Embassy 环境 上配置embedded-hal I2c trait的单元测试与mock总线，通常先通过 I2c::write_read 完成初始化，再读回 TWIM_TASKS_STARTTX 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-SW-02-045 的检查项，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径，因此检查embedded-hal I2c trait的单元测试与mock总线时必须把 TWIM_TASKS_STARTTX 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-045）：TWIM_TASKS_STARTTX、I2C_SR1 负责配置与状态，I2c::write_read 与 embassy_rp::i2c::I2c 用于初始化或收发刷新。本页 R03-SW-02-045 针对embedded-hal I2c trait的单元测试与mock总线示例速率 3400 kHz、波特率 921600 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-045 所示embedded-hal I2c trait的单元测试与mock总线先由 PB6/PB7 完成电平转换或复用选择，再由 TWIM_TASKS_STARTTX 采样或移位，最终触发 TWIM0 或置状态标志。若embedded-hal I2c trait的单元测试与mock总线在面试场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-SW-02-045 中的embedded-hal I2c trait与单元测试与mock总线放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：差分对布线规则：供电与功耗预算（量产）](/docs/hardware/r03-hw-06-deepen/r03-deepen-hw-06-031)（硬件开发 · HW-06）
- [总线一致性测试计划：工具清单与环境准备（对照）](/docs/course/r03-cr10-bus-cert-interview/037-cr-10-01-16)（课程路线 · CR-10）
- [深化：RP2040 UART0/UART1 外设：低功耗保持与唤醒（验收）](/docs/chips/r03-ch-03-deepen/r03-deepen-ch-03-001)（芯片专栏 · CH-03）
- 原页互链：[深化：嵌入式 Rust 初探：常见错误码与误判（实战）](/docs/software/sw-02-deepen/001-shenhua-obj19-asp25)（同栏目既有页面，独立深化对应原页）
