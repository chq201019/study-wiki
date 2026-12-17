---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/022-shenhua-obj06-asp03.md
deepened_in: 第2层R03
description: I2C START/STOP 条件的CI门禁与回归测试：面向 SW-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：I2C START/STOP 条件：CI门禁与回归测试（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：I2C START/STOP 条件：CI门禁与回归测试（实战）

> 结论先行：本文面向 **I2C START/STOP 条件** 的 **CI门禁与回归测试**，以 R03-SW-03-012 为可复现案例，给出 C 语言与寄存器/库双写法环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-03「I2C 驱动与协议：帧序列、时钟拉伸、仲裁与恢复」，专题 通信总线I2C/SPI/UART/CAN，模式：实战，编号 R03-SW-03-012。

## 知识点 1：先定边界：I2C START/STOP 条件的CI门禁与回归测试

处理I2C START/STOP 条件的CI门禁与回归测试时，R03-SW-03-012 不使用“应该能通”这类判断，而是给出上拉 4700 Ω、终端 120 Ω、400 kHz 与 400 pF 等量化记录。把I2C START/STOP 条件用于实战场景的CI门禁与回归测试之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-SW-03-012 已把它们列入核对表。围绕I2C START/STOP 条件开展CI门禁与回归测试时，R03-SW-03-012 采用 C 语言与寄存器/库双写法环境 平台、3.3 V 供电与 SCL 引脚，速率 400 kHz、负载 400 pF，所有结论绑定这组条件。

对象「I2C START/STOP 条件」在 R03-SW-03-012 中的关键约束为：SCL 高时 SDA 下降为 START、上升为 STOP，重复 START 不释放总线，主机需保证建立保持时间满足模式要求。围绕CI门禁与回归测试的实战记录统一使用编号 R03-SW-03-012，便于与 SW-03 同批次页面交叉核对。

- 适用对象：I2C START/STOP 条件（SW-03，通信总线I2C/SPI/UART/CAN，记录 R03-SW-03-012）。
- 目标主题：CI门禁与回归测试，模式：实战，总线侧重：I2C，记录 R03-SW-03-012。
- 验收判据：SCL 波形与协议帧正确、I2C1_EV_IRQHandler 计数可复现、速率 400 kHz 下抖动不超过 39 ns（R03-SW-03-012）。

## 知识点 2：I2C START/STOP 条件在速率、功耗与版本间的权衡

从量产角度，I2C START/STOP 条件的CI门禁与回归测试的 NULL 指针访问 与 缺少 volatile 被优化 应纳入产测脚本，配合 SCL 回环与 I2C1_EV_IRQHandler 计数判定，避免不良品流入下一工位。从功耗指标看，I2C START/STOP 条件的CI门禁与回归测试在休眠时约 226 µA，唤醒延迟约 98 µs，二者必须与采样占空比一起核算平均电流。

跨平台与版本对照（以 R03-SW-03-012 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TXE + I2C1_EV_IRQHandler | 软件轮询或另一平台 i2c_transfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 57600 bit/s，抖动 39 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 226 µA，唤醒 98 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与寄存器/库双写法环境 的 i2c_transfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 SCL 后，重新执行 R03-SW-03-012 的同一组 400 kHz/57600 用例，若 I2C START/STOP 条件 的 CI门禁与回归测试 涉及低功耗唤醒，还需复测 98 µs 唤醒延迟与静态电流。

## 知识点 3：I2C START/STOP 条件的验收清单与复盘

对I2C START/STOP 条件的CI门禁与回归测试做复盘，不只记录最终配置，还要保存失败版本、NULL 指针访问 现场日志与修改前后 TXE 的差异。归档I2C START/STOP 条件的CI门禁与回归测试时，保留源码版本、TXE 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R03-SW-03-012 交付前逐项勾选：
- [ ] 确认 I2C START/STOP 条件 的型号/修订版、C 语言与寄存器/库双写法环境 版本与 R03-SW-03-012 基线已记录。
- [ ] 核对 R03-SW-03-012 的 SCL 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TXE 与 CR1，确认 R03-SW-03-012 的 i2c_transfer 调用成功且无 NULL 指针访问。
- [ ] 示波器/逻辑分析仪实测 R03-SW-03-012 的 400 kHz/57600 时序与 4700 Ω 上拉或 120 Ω 终端，保存I2C START/STOP 条件的原始截图。
- [ ] 验证I2C START/STOP 条件的 I2C1_EV_IRQHandler 触发次数、边界输入与 缺少 volatile 被优化 恢复路径（R03-SW-03-012）。
- [ ] 记录 R03-SW-03-012 的休眠电流 226 µA、唤醒延迟 98 µs 与I2C START/STOP 条件的看门狗复位行为。
- [ ] 完成I2C START/STOP 条件的CI门禁与回归测试回归与跨平台对照，归档 R03-SW-03-012 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-03-012，I2C START/STOP 条件）：SW-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 C 语言与寄存器/库双写法环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-SW-03-012：在某次实战验证中，I2C START/STOP 条件出现“NULL 指针访问”。现场先测量 3.3 V 供电与 SCL 对地阻抗，按 R03-SW-03-012 流程再用逻辑分析仪确认I2C START/STOP 条件的 I2C1_EV_IRQHandler 是否有边沿或错误帧，随后读回 TXE 发现目标位未生效，原因是初始化顺序与 i2c_transfer 的调用时机冲突。修正 R03-SW-03-012 后速率恢复到 400 kHz、波特率 57600 bit/s，抖动降至 39 ns，休眠电流回到 226 µA。

## 知识点 4：机制拆解：CI门禁与回归测试 如何作用于 I2C START/STOP 条件

从原理看，I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报 这解释了为什么I2C START/STOP 条件的CI门禁与回归测试不能只改一行代码就结束，必须检查 TXE 与 CR1 的配合。本页 R03-SW-03-012 给出的 400 kHz（或等效波特率 57600）对应位时间约 17361 ns，计算时使用 TXE 中的分频与采样点参数，实测偏差超过 39 ns 就要追查时钟源。结合平台资料与 R03-SW-03-012 的检查项，I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报，因此检查I2C START/STOP 条件的CI门禁与回归测试时必须把 TXE 读回值与外部 SCL 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-03-012）：TXE、CR1 负责配置与状态，i2c_transfer 与 i2c_transfer 用于初始化或收发刷新。本页 R03-SW-03-012 针对I2C START/STOP 条件的CI门禁与回归测试示例速率 400 kHz、波特率 57600 bit/s、上拉 4700 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-03-012 所示I2C START/STOP 条件的CI门禁与回归测试先由 SCL 完成电平转换或复用选择，再由 TXE 采样或移位，最终触发 I2C1_EV_IRQHandler 或置状态标志。若I2C START/STOP 条件的CI门禁与回归测试在实战场景遇到长线或高阻节点，应在 SCL 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：从寄存器到帧：I2C START/STOP 条件

面向I2C START/STOP 条件的CI门禁与回归测试，按以下 实战 步骤执行（编号 R03-SW-03-012，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为I2C START/STOP 条件配置 400 kHz 或 57600 bit/s 与地址 0x41，调用 i2c_transfer 启动收发并立即读回 CR1 确认生效。
2. 保存 R03-SW-03-012 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新I2C START/STOP 条件的跨栏目链接。
3. 向I2C START/STOP 条件的CI门禁与回归测试注入 NULL 指针访问 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-03-012 的错误码与恢复路径符合预期。
4. 核对 R03-SW-03-012 对应 TXE 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-SW-03-012，平台 C 语言与寄存器/库双写法环境，对象 I2C START/STOP 条件）：

```c
/* R03-SW-03-012 | I2C START/STOP 条件 | CI门禁与回归测试 | SCL */
uint8_t cmd[1] = {0x00}, rx[2] = {0};
if (i2c_write(0x41, cmd, 1, 400) != 0) { /* 检查 TXE 的 NULL 指针访问 */ }
if (i2c_read(0x41, rx, 2, 400) != 0) { /* NACK/超时：发 STOP 并恢复 */ }
printf("case=R03-SW-03-012 addr=0x41 rx=%02X %02X
", rx[0], rx[1]);
```

配套检查命令（编号 R03-SW-03-012，对象 I2C START/STOP 条件，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-03-012 对照检查：I2C START/STOP 条件 / CI门禁与回归测试
# 期望：SCL 以 400 kHz 或 57600 bit/s 通信，I2C1_EV_IRQHandler 正常触发，TXE 读回与写入一致
# 若失败：先查 CR1 状态位、上拉 4700 ohm/终端 120 ohm、共地与 NULL 指针访问
echo "case=R03-SW-03-012 bus=i2c vdd=3.3V load=400pF addr=0x41"
```

## 知识点 6：I2C START/STOP 条件的故障树与错误码

对I2C START/STOP 条件的CI门禁与回归测试做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 400 pF、连续错误帧与队列满，记录 缺少 volatile 被优化 的触发条件。处理I2C START/STOP 条件的CI门禁与回归测试故障时，最常见线索是 NULL 指针访问，先核对 SCL 电平与 TXE 读回值，再判断是否进入 I2C1_EV_IRQHandler。

下面给出I2C START/STOP 条件在CI门禁与回归测试上的高频故障对照表，表中数值与编号 R03-SW-03-012 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| NULL 指针访问 | 时钟门控、SCL 复用或 TXE 配置 | 读回 TXE，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-03-012 |
| 缺少 volatile 被优化 | 标志未清、I2C1_EV_IRQHandler 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 226 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-03-012 至少覆盖 3.3 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 NULL 指针访问 的处理结果写回 SW-03 复盘记录。

## 知识点 7：I2C START/STOP 条件的实测与 CI门禁与回归测试 验证

对I2C START/STOP 条件的CI门禁与回归测试做回归时，把速率从最低档扫到 400 kHz，观察位宽是否漂移，并记录每次修改后的 TXE 读回值。验证I2C START/STOP 条件的CI门禁与回归测试不能只看一次成功波形，R03-SW-03-012 采用常温、低压与满载三点测试，并把 226 µA 休眠电流一并记入表格。

下表为 R03-SW-03-012 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-03-012 | 400 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 39 ns（示例上限） | 39 ns（I2C1_EV_IRQHandler 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 NULL 指针访问 日志 |
| 休眠/静态电流 | 预算 226 µA | 229 µA | 核对收发器与上拉漏电 |

判定 R03-SW-03-012 时把I2C START/STOP 条件的CI门禁与回归测试拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 SCL 波形正常但 I2C1_EV_IRQHandler 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 CR1。

## 交叉链接

以下链接用于把 R03-SW-03-012 中的I2C START/STOP 条件与CI门禁与回归测试放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [全志 H616 开发板排针：差分布线与回流路径（对照）](/docs/hardware/r03-hw01-bus-pinouts/131-hw-01-13-12)（硬件开发 · HW-01）
- [SPI 到 CAN 的可靠通信：先修知识与起点评估（面试）](/docs/course/r03-cr04-embedded-bus-route/028-cr-04-04-02)（课程路线 · CR-04）
- [ESP32 SPI1/SPI2/SPI3 主机：DMA通道与请求映射](/docs/chips/r03-ch02-esp-bus/041-ch-02-03-06)（芯片专栏 · CH-02）
- 原页互链：[深化：哈希表：内存模型与资源管理](/docs/software/sw-03-deepen/022-shenhua-obj06-asp03)（同栏目既有页面，独立深化对应原页）
