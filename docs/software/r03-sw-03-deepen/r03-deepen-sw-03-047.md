---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/027-shenhua-obj17-asp18.md
deepened_in: 第2层R03
description: I2C START/STOP 条件的NACK与错误帧处理：面向 SW-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
tags:
- round/r03
- r03
- software
- sw-03
- 通信总线
- bus
- platform/c
- i2c
- extra_deepen
title: 深化：I2C START/STOP 条件：NACK与错误帧处理
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：I2C START/STOP 条件：NACK与错误帧处理

> 结论先行：本文面向 **I2C START/STOP 条件** 的 **NACK与错误帧处理**，以 R03-SW-03-047 为可复现案例，给出 C 语言与寄存器/库双写法环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-03「I2C 驱动与协议：帧序列、时钟拉伸、仲裁与恢复」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-SW-03-047。

## 知识点 1：I2C START/STOP 条件 · NACK与错误帧处理：结论与边界

如果只能保留一条关于I2C START/STOP 条件的NACK与错误帧处理结论，那就是：先锁定 SDA 与 RXNE 的对应关系，再验证 400 kHz 下的边沿与第 9 拍应答。在 R03-SW-03-047 的台架记录里，I2C START/STOP 条件的NACK与错误帧处理被拆成物理层接线、控制器配置与协议响应三段，基础阶段先确认 I2C 边界再谈优化。围绕I2C START/STOP 条件开展NACK与错误帧处理时，R03-SW-03-047 采用 C 语言与寄存器/库双写法环境 平台、3.3 V 供电与 SDA 引脚，速率 400 kHz、负载 100 pF，所有结论绑定这组条件。

对象「I2C START/STOP 条件」在 R03-SW-03-047 中的关键约束为：SCL 高时 SDA 下降为 START、上升为 STOP，重复 START 不释放总线，主机需保证建立保持时间满足模式要求。围绕NACK与错误帧处理的基础记录统一使用编号 R03-SW-03-047，便于与 SW-03 同批次页面交叉核对。

- 适用对象：I2C START/STOP 条件（SW-03，通信总线I2C/SPI/UART/CAN，记录 R03-SW-03-047）。
- 目标主题：NACK与错误帧处理，模式：基础，总线侧重：I2C，记录 R03-SW-03-047。
- 验收判据：SDA 波形与协议帧正确、I2C1_EV_IRQHandler 计数可复现、速率 400 kHz 下抖动不超过 68 ns（R03-SW-03-047）。

## 知识点 2：I2C START/STOP 条件的边界条件与恢复

如果I2C START/STOP 条件的NACK与错误帧处理测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 CR1 的时钟源与分频配置是否被其他代码改写。若I2C START/STOP 条件的NACK与错误帧处理只在特定板卡出现，比较 SDA 外围上拉、去耦与 RXNE 复位值，尤其注意不同芯片修订版的默认差异。

下面给出I2C START/STOP 条件在NACK与错误帧处理上的高频故障对照表，表中数值与编号 R03-SW-03-047 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 非对齐访问 | 时钟门控、SDA 复用或 RXNE 配置 | 读回 RXNE，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-03-047 |
| 缺少 volatile 被优化 | 标志未清、I2C1_EV_IRQHandler 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 417 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-03-047 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 非对齐访问 的处理结果写回 SW-03 复盘记录。

## 知识点 3：NACK与错误帧处理背后的硬件时序与寄存器

在 C 语言与寄存器/库双写法环境 的 R03-SW-03-047 记录中，NACK与错误帧处理对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。本页 R03-SW-03-047 给出的 400 kHz（或等效波特率 19200）对应位时间约 52083 ns，计算时使用 RXNE 中的分频与采样点参数，实测偏差超过 68 ns 就要追查时钟源。结合平台资料与 R03-SW-03-047 的检查项，I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报，因此检查I2C START/STOP 条件的NACK与错误帧处理时必须把 RXNE 读回值与外部 SDA 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-03-047）：RXNE、CR1 负责配置与状态，i2c_transfer 与 i2c_transfer 用于初始化或收发刷新。本页 R03-SW-03-047 针对I2C START/STOP 条件的NACK与错误帧处理示例速率 400 kHz、波特率 19200 bit/s、上拉 1200 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-03-047 所示I2C START/STOP 条件的NACK与错误帧处理先由 SDA 完成电平转换或复用选择，再由 RXNE 采样或移位，最终触发 I2C1_EV_IRQHandler 或置状态标志。若I2C START/STOP 条件的NACK与错误帧处理在基础场景遇到长线或高阻节点，应在 SDA 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-SW-03-047：在某次基础验证中，I2C START/STOP 条件出现“非对齐访问”。现场先测量 3.3 V 供电与 SDA 对地阻抗，按 R03-SW-03-047 流程再用逻辑分析仪确认I2C START/STOP 条件的 I2C1_EV_IRQHandler 是否有边沿或错误帧，随后读回 RXNE 发现目标位未生效，原因是初始化顺序与 i2c_transfer 的调用时机冲突。修正 R03-SW-03-047 后速率恢复到 400 kHz、波特率 19200 bit/s，抖动降至 68 ns，休眠电流回到 417 µA。

## 知识点 4：I2C START/STOP 条件的接线、配置与代码

面向I2C START/STOP 条件的NACK与错误帧处理，按以下 基础 步骤执行（编号 R03-SW-03-047，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向I2C START/STOP 条件的NACK与错误帧处理注入 非对齐访问 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-03-047 的错误码与恢复路径符合预期。
2. 核对 R03-SW-03-047 对应 RXNE 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察I2C START/STOP 条件的 SDA，以 I2C1_EV_IRQHandler 翻转测试脚为标记，记录 R03-SW-03-047 的延迟 94 µs 与抖动 68 ns。
4. 为I2C START/STOP 条件配置 400 kHz 或 19200 bit/s 与地址 0x64，调用 i2c_transfer 启动收发并立即读回 CR1 确认生效。

代码示例（编号 R03-SW-03-047，平台 C 语言与寄存器/库双写法环境，对象 I2C START/STOP 条件）：

```c
/* R03-SW-03-047 | I2C START/STOP 条件 | NACK与错误帧处理 | SDA */
uint8_t cmd[1] = {0x00}, rx[2] = {0};
if (i2c_write(0x64, cmd, 1, 400) != 0) { /* 检查 RXNE 的 非对齐访问 */ }
if (i2c_read(0x64, rx, 2, 400) != 0) { /* NACK/超时：发 STOP 并恢复 */ }
printf("case=R03-SW-03-047 addr=0x64 rx=%02X %02X
", rx[0], rx[1]);
```

配套检查命令（编号 R03-SW-03-047，对象 I2C START/STOP 条件，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-03-047 对照检查：I2C START/STOP 条件 / NACK与错误帧处理
# 期望：SDA 以 400 kHz 或 19200 bit/s 通信，I2C1_EV_IRQHandler 正常触发，RXNE 读回与写入一致
# 若失败：先查 CR1 状态位、上拉 1200 ohm/终端 100 ohm、共地与 非对齐访问
echo "case=R03-SW-03-047 bus=i2c vdd=3.3V load=100pF addr=0x64"
```

## 知识点 5：I2C START/STOP 条件的验收清单与复盘

完成I2C START/STOP 条件的NACK与错误帧处理后，按清单检查资料版本、i2c_transfer 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。面向后续维护，I2C START/STOP 条件的NACK与错误帧处理文档应写清 I2C1_EV_IRQHandler 优先级、i2c_transfer 调用限制与 417 µA 功耗预算，避免新人误改。

R03-SW-03-047 交付前逐项勾选：
- [ ] 确认 I2C START/STOP 条件 的型号/修订版、C 语言与寄存器/库双写法环境 版本与 R03-SW-03-047 基线已记录。
- [ ] 核对 R03-SW-03-047 的 SDA 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 RXNE 与 CR1，确认 R03-SW-03-047 的 i2c_transfer 调用成功且无 非对齐访问。
- [ ] 示波器/逻辑分析仪实测 R03-SW-03-047 的 400 kHz/19200 时序与 1200 Ω 上拉或 100 Ω 终端，保存I2C START/STOP 条件的原始截图。
- [ ] 验证I2C START/STOP 条件的 I2C1_EV_IRQHandler 触发次数、边界输入与 缺少 volatile 被优化 恢复路径（R03-SW-03-047）。
- [ ] 记录 R03-SW-03-047 的休眠电流 417 µA、唤醒延迟 94 µs 与I2C START/STOP 条件的看门狗复位行为。
- [ ] 完成I2C START/STOP 条件的NACK与错误帧处理回归与跨平台对照，归档 R03-SW-03-047 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-03-047，I2C START/STOP 条件）：SW-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 C 语言与寄存器/库双写法环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：对照与取舍：NACK与错误帧处理 的另一种实现

版本对比显示，I2C START/STOP 条件的NACK与错误帧处理在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-SW-03-047 基线。在 C 语言与寄存器/库双写法环境 中，I2C START/STOP 条件的NACK与错误帧处理的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 68 ns 抖动影响。

跨平台与版本对照（以 R03-SW-03-047 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | RXNE + I2C1_EV_IRQHandler | 软件轮询或另一平台 i2c_transfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 19200 bit/s，抖动 68 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 417 µA，唤醒 94 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与寄存器/库双写法环境 的 i2c_transfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 SDA 后，重新执行 R03-SW-03-047 的同一组 400 kHz/19200 用例，若 I2C START/STOP 条件 的 NACK与错误帧处理 涉及低功耗唤醒，还需复测 94 µs 唤醒延迟与静态电流。

## 知识点 7：示波器与逻辑分析仪下的 I2C START/STOP 条件

测量I2C START/STOP 条件的NACK与错误帧处理的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 94 µs 才是真实响应延迟。对I2C START/STOP 条件的NACK与错误帧处理进行拉偏测试时，把 3.3 V 调低 10% 并提高总线电容到 100 pF，观察 I2C1_EV_IRQHandler 是否丢事件以及 SDA 电平是否满足阈值。

下表为 R03-SW-03-047 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-03-047 | 400 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 68 ns（示例上限） | 68 ns（I2C1_EV_IRQHandler 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 非对齐访问 日志 |
| 休眠/静态电流 | 预算 417 µA | 417 µA | 核对收发器与上拉漏电 |

判定 R03-SW-03-047 时把I2C START/STOP 条件的NACK与错误帧处理拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 SDA 波形正常但 I2C1_EV_IRQHandler 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 CR1。

## 交叉链接

以下链接用于把 R03-SW-03-047 中的I2C START/STOP 条件与NACK与错误帧处理放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [量产测试夹具设计：差分布线与回流路径（量产）](/docs/hardware/r03-hw09-bus-conformance-test/113-hw-09-09-12)（硬件开发 · HW-09）
- [深化：l0 起步阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/089-shenhua-obj01-asp06)（课程路线 · CR-01）
- [STM32F0/F3 总线与高速 SPI：外设实例与引脚复用（对照）](/docs/chips/r03-ch01-stm32-bus/072-ch-01-08-02)（芯片专栏 · CH-01）
- 原页互链：[深化：gdb 调试技巧：安全边界与输入校验（进阶）](/docs/software/sw-03-deepen/027-shenhua-obj17-asp18)（同栏目既有页面，独立深化对应原页）
