---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax-03.mdx
deepened_in: 第2层R03
description: embedded-can Frame trait的单元测试与mock总线：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- can
- extra_deepen
title: 深化：embedded-can Frame trait：单元测试与mock总线（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-can Frame trait：单元测试与mock总线（对照）

> 结论先行：本文面向 **embedded-can Frame trait** 的 **单元测试与mock总线**，以 R03-SW-02-028 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：对照，编号 R03-SW-02-028。

## 知识点 1：embedded-can Frame trait · 单元测试与mock总线：结论与边界

在 R03-SW-02-028 的台架记录里，embedded-can Frame trait的单元测试与mock总线被拆成物理层接线、控制器配置与协议响应三段，对照阶段先确认 CAN 边界再谈优化。R03-SW-02-028 关注的不是孤立现象，而是 embedded-can Frame trait 在单元测试与mock总线上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。embedded-can Frame trait在单元测试与mock总线上的首要风险通常藏在默认配置里，R03-SW-02-028 要求先读回 SR 的复位值，再逐位写入地址、时钟与使能配置。

对象「embedded-can Frame trait」在 R03-SW-02-028 中的关键约束为：embedded_can::Frame 定义标准/扩展 ID 与数据长度，驱动层实现 Can 收发，错误状态用 BusOff/Passive 枚举。围绕单元测试与mock总线的对照记录统一使用编号 R03-SW-02-028，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-can Frame trait（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-028）。
- 目标主题：单元测试与mock总线，模式：对照，总线侧重：CAN，记录 R03-SW-02-028。
- 验收判据：GP16/GP17 波形与协议帧正确、DMA1_CH4 计数可复现、速率 1000 kHz 下抖动不超过 39 ns（R03-SW-02-028）。

## 知识点 2：单元测试与mock总线背后的硬件时序与寄存器

本页 R03-SW-02-028 给出的 1000 kHz（或等效波特率 460800）对应位时间约 2170 ns，计算时使用 USART_BRR 中的分频与采样点参数，实测偏差超过 39 ns 就要追查时钟源。从功耗角度，embedded-can Frame trait的单元测试与mock总线需要核对休眠前后 USART_BRR 是否保持、唤醒源是否使能，以及 881 µA 的静态电流来自哪些上拉与收发器。结合平台资料与 R03-SW-02-028 的检查项，Rust 的 embedded-hal 1.0 用 I2c、SpiDevice、Uart 等 trait 抽象总线，驱动泛型化后可跨 STM32/ESP32/RP2040/nRF 复用，因此检查embedded-can Frame trait的单元测试与mock总线时必须把 USART_BRR 读回值与外部 GP16/GP17 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-028）：USART_BRR、SR 负责配置与状态，embedded_can::Frame 与 embedded_can::Frame 用于初始化或收发刷新。本页 R03-SW-02-028 针对embedded-can Frame trait的单元测试与mock总线示例速率 1000 kHz、波特率 460800 bit/s、上拉 4700 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-028 所示embedded-can Frame trait的单元测试与mock总线先由 GP16/GP17 完成电平转换或复用选择，再由 USART_BRR 采样或移位，最终触发 DMA1_CH4 或置状态标志。若embedded-can Frame trait的单元测试与mock总线在对照场景遇到长线或高阻节点，应在 GP16/GP17 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：embedded-can Frame trait的归档、来源与下一步

完成embedded-can Frame trait的单元测试与mock总线后，按清单检查资料版本、embedded_can::Frame 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。在 R03-SW-02-028 的最终验收中，embedded-can Frame trait的单元测试与mock总线必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-SW-02-028 交付前逐项勾选：
- [ ] 确认 embedded-can Frame trait 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-028 基线已记录。
- [ ] 核对 R03-SW-02-028 的 GP16/GP17 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 USART_BRR 与 SR，确认 R03-SW-02-028 的 embedded_can::Frame 调用成功且无 ErrorKind::NoAcknowledge。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-028 的 1000 kHz/460800 时序与 4700 Ω 上拉或 100 Ω 终端，保存embedded-can Frame trait的原始截图。
- [ ] 验证embedded-can Frame trait的 DMA1_CH4 触发次数、边界输入与 ErrorKind::Overrun 恢复路径（R03-SW-02-028）。
- [ ] 记录 R03-SW-02-028 的休眠电流 881 µA、唤醒延迟 159 µs 与embedded-can Frame trait的看门狗复位行为。
- [ ] 完成embedded-can Frame trait的单元测试与mock总线回归与跨平台对照，归档 R03-SW-02-028 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-028，embedded-can Frame trait）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-SW-02-028：在某次对照验证中，embedded-can Frame trait出现“ErrorKind::NoAcknowledge”。现场先测量 1.8 V 供电与 GP16/GP17 对地阻抗，按 R03-SW-02-028 流程再用逻辑分析仪确认embedded-can Frame trait的 DMA1_CH4 是否有边沿或错误帧，随后读回 USART_BRR 发现目标位未生效，原因是初始化顺序与 embedded_can::Frame 的调用时机冲突。修正 R03-SW-02-028 后速率恢复到 1000 kHz、波特率 460800 bit/s，抖动降至 39 ns，休眠电流回到 881 µA。

## 知识点 4：示波器与逻辑分析仪下的 embedded-can Frame trait

对embedded-can Frame trait的单元测试与mock总线进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 39 ns 或出现丢帧，先检查 USART_BRR 与 DMA1_CH4 抢占。对embedded-can Frame trait的单元测试与mock总线做回归时，把速率从最低档扫到 1000 kHz，观察位宽是否漂移，并记录每次修改后的 USART_BRR 读回值。

下表为 R03-SW-02-028 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-028 | 1000 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 39 ns（示例上限） | 39 ns（DMA1_CH4 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 ErrorKind::NoAcknowledge 日志 |
| 休眠/静态电流 | 预算 881 µA | 884 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-028 时把embedded-can Frame trait的单元测试与mock总线拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GP16/GP17 波形正常但 DMA1_CH4 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SR。

## 知识点 5：异常定位：单元测试与mock总线 常见失败模式

在 R03-SW-02-028 的故障复现中，embedded-can Frame trait的单元测试与mock总线由 ErrorKind::NoAcknowledge 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。为embedded-can Frame trait的单元测试与mock总线建立故障树时，把 ErrorKind::NoAcknowledge、ErrorKind::Overrun 与 DMA1_CH4 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出embedded-can Frame trait在单元测试与mock总线上的高频故障对照表，表中数值与编号 R03-SW-02-028 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ErrorKind::NoAcknowledge | 时钟门控、GP16/GP17 复用或 USART_BRR 配置 | 读回 USART_BRR，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-SW-02-028 |
| ErrorKind::Overrun | 标志未清、DMA1_CH4 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 881 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-028 至少覆盖 1.8 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ErrorKind::NoAcknowledge 的处理结果写回 SW-02 复盘记录。

## 知识点 6：可复现步骤：单元测试与mock总线 的 embedded-can Frame trait 配置

面向embedded-can Frame trait的单元测试与mock总线，按以下 对照 步骤执行（编号 R03-SW-02-028，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察embedded-can Frame trait的 GP16/GP17，以 DMA1_CH4 翻转测试脚为标记，记录 R03-SW-02-028 的延迟 159 µs 与抖动 39 ns。
2. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-028 的 SW-02 基线，先做 GP16/GP17 最小扫描或回环验证。
3. 为embedded-can Frame trait配置 1000 kHz 或 460800 bit/s 与地址 0x63，调用 embedded_can::Frame 启动收发并立即读回 SR 确认生效。
4. 向embedded-can Frame trait的单元测试与mock总线注入 ErrorKind::NoAcknowledge 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-028 的错误码与恢复路径符合预期。

代码示例（编号 R03-SW-02-028，平台 Rust embedded-hal/Embassy 环境，对象 embedded-can Frame trait）：

```rust
// R03-SW-02-028 | embedded-can Frame trait | 单元测试与mock总线 | GP16/GP17
use embedded_can::{Can, Frame, StandardId};
fn send_heartbeat<C: Can>(can: &mut C, id: u16, data: &[u8]) -> Result<(), C::Error> {
    let frame = Frame::new(StandardId::new(id).unwrap(), data).unwrap();
    can.transmit(&frame) // 标准帧 0x063，检查 BusOff 与 ErrorKind::NoAcknowledge
}
// 终端 100 ohm，目标速率 1000 kbit/s，接收侧配置过滤器
```

配套检查命令（编号 R03-SW-02-028，对象 embedded-can Frame trait，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-028 对照检查：embedded-can Frame trait / 单元测试与mock总线
# 期望：GP16/GP17 以 1000 kHz 或 460800 bit/s 通信，DMA1_CH4 正常触发，USART_BRR 读回与写入一致
# 若失败：先查 SR 状态位、上拉 4700 ohm/终端 100 ohm、共地与 ErrorKind::NoAcknowledge
echo "case=R03-SW-02-028 bus=can vdd=1.8V load=100pF addr=0x63"
```

## 知识点 7：embedded-can Frame trait的跨平台对照与版本差异

如果embedded-can Frame trait的单元测试与mock总线需要跨平台复用，记录 SR 的位域差异、DMA1_CH4 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。在 Rust embedded-hal/Embassy 环境 中，embedded-can Frame trait的单元测试与mock总线的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 39 ns 抖动影响。

跨平台与版本对照（以 R03-SW-02-028 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | USART_BRR + DMA1_CH4 | 软件轮询或另一平台 embedded_can::Frame | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 460800 bit/s，抖动 39 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 881 µA，唤醒 159 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embedded_can::Frame | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP16/GP17 后，重新执行 R03-SW-02-028 的同一组 1000 kHz/460800 用例，若 embedded-can Frame trait 的 单元测试与mock总线 涉及低功耗唤醒，还需复测 159 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-SW-02-028 中的embedded-can Frame trait与单元测试与mock总线放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：STC89C52 最小系统板：跨型号总线复用对照（清单）](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-023)（硬件开发 · HW-01）
- [embedded-hal UART 收发：动手实验与接线演练（对照）](/docs/course/r03-cr06-rust-bus-route/036-cr-06-05-06)（课程路线 · CR-06）
- [深化：ESP32-C5：勘误与版本差异（对照）](/docs/chips/ch-02-deepen/008-shenhua-obj07-asp17)（芯片专栏 · CH-02）
- 原页互链：[03 `_Static_assert`：编译期断言](/docs/software/c/syntax-03)（同栏目既有页面，独立深化对应原页）
