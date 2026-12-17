---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/023-shenhua-obj19-asp19.md
deepened_in: 第2层R03
description: embedded-hal SpiDevice的时序模拟与位定时计算：面向 SW-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- spi
- extra_deepen
title: 深化：embedded-hal SpiDevice：时序模拟与位定时计算（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal SpiDevice：时序模拟与位定时计算（实战）

> 结论先行：本文面向 **embedded-hal SpiDevice** 的 **时序模拟与位定时计算**，以 R03-SW-02-013 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：实战，编号 R03-SW-02-013。

## 知识点 1：时序模拟与位定时计算落点：embedded-hal SpiDevice的判定口径

对embedded-hal SpiDevice的时序模拟与位定时计算来说，实战工作的起点是核对适用范围：SpiDevice::transaction 内通过 Operations 组合 write/read/transfer_in_place，片选由设备实现自动管理，超出 5.0 V 电平与手册时序条件的数据只能作为线索。R03-SW-02-013 关注的不是孤立现象，而是 embedded-hal SpiDevice 在时序模拟与位定时计算上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。面向embedded-hal SpiDevice的时序模拟与位定时计算，这篇实战记录把平台前提固定为 Rust embedded-hal/Embassy 环境，并把最容易被忽略的 BorrowMutError 作为必测异常。

对象「embedded-hal SpiDevice」在 R03-SW-02-013 中的关键约束为：SpiDevice::transaction 内通过 Operations 组合 write/read/transfer_in_place，片选由设备实现自动管理。围绕时序模拟与位定时计算的实战记录统一使用编号 R03-SW-02-013，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal SpiDevice（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-013）。
- 目标主题：时序模拟与位定时计算，模式：实战，总线侧重：SPI，记录 R03-SW-02-013。
- 验收判据：GP4/GP5 波形与协议帧正确、async executor 计数可复现、速率 1000 kHz 下抖动不超过 128 ns（R03-SW-02-013）。

## 知识点 2：embedded-hal SpiDevice的归档、来源与下一步

交付embedded-hal SpiDevice的时序模拟与位定时计算之前，逐项确认 R03-SW-02-013 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。完成embedded-hal SpiDevice的时序模拟与位定时计算后，按清单检查资料版本、SpiDevice::transfer 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-SW-02-013 交付前逐项勾选：
- [ ] 确认 embedded-hal SpiDevice 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-013 基线已记录。
- [ ] 核对 R03-SW-02-013 的 GP4/GP5 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI_SR 与 SPI_SR，确认 R03-SW-02-013 的 SpiDevice::transfer 调用成功且无 BorrowMutError。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-013 的 1000 kHz/230400 时序与 6800 Ω 上拉或 120 Ω 终端，保存embedded-hal SpiDevice的原始截图。
- [ ] 验证embedded-hal SpiDevice的 async executor 触发次数、边界输入与 ErrorKind::Bus 恢复路径（R03-SW-02-013）。
- [ ] 记录 R03-SW-02-013 的休眠电流 559 µA、唤醒延迟 176 µs 与embedded-hal SpiDevice的看门狗复位行为。
- [ ] 完成embedded-hal SpiDevice的时序模拟与位定时计算回归与跨平台对照，归档 R03-SW-02-013 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-013，embedded-hal SpiDevice）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：embedded-hal SpiDevice的实测与 时序模拟与位定时计算 验证

测量embedded-hal SpiDevice的时序模拟与位定时计算的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 176 µs 才是真实响应延迟。对embedded-hal SpiDevice的时序模拟与位定时计算进行拉偏测试时，把 5.0 V 调低 10% 并提高总线电容到 80 pF，观察 async executor 是否丢事件以及 GP4/GP5 电平是否满足阈值。

下表为 R03-SW-02-013 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-013 | 1000 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 128 ns（示例上限） | 128 ns（async executor 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 BorrowMutError 日志 |
| 休眠/静态电流 | 预算 559 µA | 563 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-013 时把embedded-hal SpiDevice的时序模拟与位定时计算拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GP4/GP5 波形正常但 async executor 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI_SR。

案例记录 R03-SW-02-013：在某次实战验证中，embedded-hal SpiDevice出现“BorrowMutError”。现场先测量 5.0 V 供电与 GP4/GP5 对地阻抗，按 R03-SW-02-013 流程再用逻辑分析仪确认embedded-hal SpiDevice的 async executor 是否有边沿或错误帧，随后读回 SPI_SR 发现目标位未生效，原因是初始化顺序与 SpiDevice::transfer 的调用时机冲突。修正 R03-SW-02-013 后速率恢复到 1000 kHz、波特率 230400 bit/s，抖动降至 128 ns，休眠电流回到 559 µA。

## 知识点 4：embedded-hal SpiDevice的故障树与错误码

当embedded-hal SpiDevice的时序模拟与位定时计算表现异常，按“供电 5.0 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。对embedded-hal SpiDevice的时序模拟与位定时计算而言，BorrowMutError 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。

下面给出embedded-hal SpiDevice在时序模拟与位定时计算上的高频故障对照表，表中数值与编号 R03-SW-02-013 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| BorrowMutError | 时钟门控、GP4/GP5 复用或 SPI_SR 配置 | 读回 SPI_SR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-SW-02-013 |
| ErrorKind::Bus | 标志未清、async executor 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 559 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-013 至少覆盖 5.0 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 BorrowMutError 的处理结果写回 SW-02 复盘记录。

## 知识点 5：embedded-hal SpiDevice的原理与 时序模拟与位定时计算 机制

对于embedded-hal SpiDevice的时序模拟与位定时计算，硬件上要关注 GP4/GP5 的上拉或终端与回流路径，软件上则核对 SpiDevice::transfer 的返回值并处理 ErrorKind::Bus 这类边界。在 Rust embedded-hal/Embassy 环境 上配置embedded-hal SpiDevice的时序模拟与位定时计算，通常先通过 SpiDevice::transfer 完成初始化，再读回 SPI_SR 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-SW-02-013 的检查项，SpiDevice 通过 transaction 与 Operations 管理片选与读写组合，片选时序由实现保证，驱动层无需手动翻转 CS，因此检查embedded-hal SpiDevice的时序模拟与位定时计算时必须把 SPI_SR 读回值与外部 GP4/GP5 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-013）：SPI_SR、SPI_SR 负责配置与状态，SpiDevice::transfer 与 SpiDevice::transfer 用于初始化或收发刷新。本页 R03-SW-02-013 针对embedded-hal SpiDevice的时序模拟与位定时计算示例速率 1000 kHz、波特率 230400 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-013 所示embedded-hal SpiDevice的时序模拟与位定时计算先由 GP4/GP5 完成电平转换或复用选择，再由 SPI_SR 采样或移位，最终触发 async executor 或置状态标志。若embedded-hal SpiDevice的时序模拟与位定时计算在实战场景遇到长线或高阻节点，应在 GP4/GP5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：可复现步骤：时序模拟与位定时计算 的 embedded-hal SpiDevice 配置

面向embedded-hal SpiDevice的时序模拟与位定时计算，按以下 实战 步骤执行（编号 R03-SW-02-013，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-013 的 SW-02 基线，先做 GP4/GP5 最小扫描或回环验证。
2. 核对 R03-SW-02-013 对应 SPI_SR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 向embedded-hal SpiDevice的时序模拟与位定时计算注入 BorrowMutError 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-013 的错误码与恢复路径符合预期。
4. 用示波器或逻辑分析仪观察embedded-hal SpiDevice的 GP4/GP5，以 async executor 翻转测试脚为标记，记录 R03-SW-02-013 的延迟 176 µs 与抖动 128 ns。

代码示例（编号 R03-SW-02-013，平台 Rust embedded-hal/Embassy 环境，对象 embedded-hal SpiDevice）：

```rust
// R03-SW-02-013 | embedded-hal SpiDevice | 时序模拟与位定时计算 | GP4/GP5
use embedded_hal::spi::{SpiDevice, Operation};
fn read_id<D: SpiDevice>(dev: &mut D) -> Result<[u8; 3], D::Error> {
    let mut rx = [0u8; 3];
    dev.transaction(&mut [Operation::TransferInPlace(&mut rx)])?; // 0x9F 读 ID 示例
    Ok(rx)
}
// 模式 0，目标速率 1000 kHz，片选由 SpiDevice 管理，检查 BorrowMutError
```

配套检查命令（编号 R03-SW-02-013，对象 embedded-hal SpiDevice，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-013 对照检查：embedded-hal SpiDevice / 时序模拟与位定时计算
# 期望：GP4/GP5 以 1000 kHz 或 230400 bit/s 通信，async executor 正常触发，SPI_SR 读回与写入一致
# 若失败：先查 SPI_SR 状态位、上拉 6800 ohm/终端 120 ohm、共地与 BorrowMutError
echo "case=R03-SW-02-013 bus=spi vdd=5.0V load=80pF addr=0x4A"
```

## 知识点 7：embedded-hal SpiDevice在速率、功耗与版本间的权衡

把embedded-hal SpiDevice的时序模拟与位定时计算迁移到新平台后，用同一组 1000 kHz 事务与 230400 波特率用例回归，比较 async executor 延迟与 SPI_SR 初始化差异。版本对比显示，embedded-hal SpiDevice的时序模拟与位定时计算在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-SW-02-013 基线。

跨平台与版本对照（以 R03-SW-02-013 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI_SR + async executor | 软件轮询或另一平台 SpiDevice::transfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 230400 bit/s，抖动 128 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 559 µA，唤醒 176 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 SpiDevice::transfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP4/GP5 后，重新执行 R03-SW-02-013 的同一组 1000 kHz/230400 用例，若 embedded-hal SpiDevice 的 时序模拟与位定时计算 涉及低功耗唤醒，还需复测 176 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-SW-02-013 中的embedded-hal SpiDevice与时序模拟与位定时计算放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [CAN 共模电感：跨型号总线复用对照（验收）](/docs/hardware/r03-hw05-can-phy/070-hw-05-04-18)（硬件开发 · HW-05）
- [L5 无线与串口协议导学：第一周计划与日程（量产）](/docs/course/r03-cr03-level-bus-guide/020-cr-03-06-13)（课程路线 · CR-03）
- [8051 串口帧与软件实现：DMA通道与请求映射（低功耗）](/docs/chips/r03-ch05-avr-8051-msp-bus/044-ch-05-07-06)（芯片专栏 · CH-05）
- 原页互链：[深化：嵌入式 Rust 初探：可移植性与平台差异](/docs/software/sw-02-deepen/023-shenhua-obj19-asp19)（同栏目既有页面，独立深化对应原页）
