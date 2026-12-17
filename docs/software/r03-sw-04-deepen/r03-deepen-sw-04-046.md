---
category: software
deepened_batch: SW-04
deepened_from: software/cpp-basics/02-first-program.mdx
deepened_in: 第2层R03
description: SPI Flash 读取 JEDEC ID的CI门禁与回归测试：面向 SW-04 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- sw-04
- 通信总线
- bus
- platform/c
- spi
- extra_deepen
title: 深化：SPI Flash 读取 JEDEC ID：CI门禁与回归测试（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：SPI Flash 读取 JEDEC ID：CI门禁与回归测试（对照）

> 结论先行：本文面向 **SPI Flash 读取 JEDEC ID** 的 **CI门禁与回归测试**，以 R03-SW-04-046 为可复现案例，给出 C 语言与寄存器/库双写法环境 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-04「SPI 驱动与协议：模式、片选、DMA 与 Flash/屏驱动」，专题 通信总线I2C/SPI/UART/CAN，模式：对照，编号 R03-SW-04-046。

## 知识点 1：先定边界：SPI Flash 读取 JEDEC ID的CI门禁与回归测试

在 R03-SW-04-046 的台架记录里，SPI Flash 读取 JEDEC ID的CI门禁与回归测试被拆成物理层接线、控制器配置与协议响应三段，对照阶段先确认 SPI 边界再谈优化。处理SPI Flash 读取 JEDEC ID的CI门禁与回归测试时，R03-SW-04-046 不使用“应该能通”这类判断，而是给出上拉 1500 Ω、终端 120 Ω、2000 kHz 与 100 pF 等量化记录。SPI Flash 读取 JEDEC ID的CI门禁与回归测试常被误认为单纯软件问题，R03-SW-04-046 却要求同步检查 MOSI/MISO 电平、CR2 状态位与 spi_xfer 返回码三类证据。

对象「SPI Flash 读取 JEDEC ID」在 R03-SW-04-046 中的关键约束为：发送 0x9F 后连续读取 3 字节厂商与容量 ID，验证 0xEF/0x40 等常见值，再擦写并轮询 WIP 位。围绕CI门禁与回归测试的对照记录统一使用编号 R03-SW-04-046，便于与 SW-04 同批次页面交叉核对。

- 适用对象：SPI Flash 读取 JEDEC ID（SW-04，通信总线I2C/SPI/UART/CAN，记录 R03-SW-04-046）。
- 目标主题：CI门禁与回归测试，模式：对照，总线侧重：SPI，记录 R03-SW-04-046。
- 验收判据：MOSI/MISO 波形与协议帧正确、SPI1_IRQHandler 计数可复现、速率 2000 kHz 下抖动不超过 105 ns（R03-SW-04-046）。

## 知识点 2：对照与取舍：CI门禁与回归测试 的另一种实现

从量产角度，SPI Flash 读取 JEDEC ID的CI门禁与回归测试的 CRC 校验不匹配 与 超时计数未递减 应纳入产测脚本，配合 MOSI/MISO 回环与 SPI1_IRQHandler 计数判定，避免不良品流入下一工位。如果SPI Flash 读取 JEDEC ID的CI门禁与回归测试需要跨平台复用，记录 CR1 的位域差异、SPI1_IRQHandler 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-SW-04-046 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | CR2 + SPI1_IRQHandler | 软件轮询或另一平台 spi_xfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 2000 kHz / 19200 bit/s，抖动 105 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 432 µA，唤醒 105 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与寄存器/库双写法环境 的 spi_xfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 MOSI/MISO 后，重新执行 R03-SW-04-046 的同一组 2000 kHz/19200 用例，若 SPI Flash 读取 JEDEC ID 的 CI门禁与回归测试 涉及低功耗唤醒，还需复测 105 µs 唤醒延迟与静态电流。

## 知识点 3：SPI Flash 读取 JEDEC ID的边界条件与恢复

如果SPI Flash 读取 JEDEC ID的CI门禁与回归测试出现无应答或错误帧，重点检查 CR1 的标志清除顺序以及 spi_xfer 返回值是否被忽略。排查SPI Flash 读取 JEDEC ID的CI门禁与回归测试时，先确认 SPI1_IRQHandler 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出SPI Flash 读取 JEDEC ID在CI门禁与回归测试上的高频故障对照表，表中数值与编号 R03-SW-04-046 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| CRC 校验不匹配 | 时钟门控、MOSI/MISO 复用或 CR2 配置 | 读回 CR2，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-SW-04-046 |
| 超时计数未递减 | 标志未清、SPI1_IRQHandler 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 2000 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 432 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-04-046 至少覆盖 1.8 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 CRC 校验不匹配 的处理结果写回 SW-04 复盘记录。

案例记录 R03-SW-04-046：在某次对照验证中，SPI Flash 读取 JEDEC ID出现“CRC 校验不匹配”。现场先测量 1.8 V 供电与 MOSI/MISO 对地阻抗，按 R03-SW-04-046 流程再用逻辑分析仪确认SPI Flash 读取 JEDEC ID的 SPI1_IRQHandler 是否有边沿或错误帧，随后读回 CR2 发现目标位未生效，原因是初始化顺序与 spi_xfer 的调用时机冲突。修正 R03-SW-04-046 后速率恢复到 2000 kHz、波特率 19200 bit/s，抖动降至 105 ns，休眠电流回到 432 µA。

## 知识点 4：交付前检查：CI门禁与回归测试 的证据链

交付SPI Flash 读取 JEDEC ID的CI门禁与回归测试之前，逐项确认 R03-SW-04-046 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。归档SPI Flash 读取 JEDEC ID的CI门禁与回归测试时，保留源码版本、CR2 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R03-SW-04-046 交付前逐项勾选：
- [ ] 确认 SPI Flash 读取 JEDEC ID 的型号/修订版、C 语言与寄存器/库双写法环境 版本与 R03-SW-04-046 基线已记录。
- [ ] 核对 R03-SW-04-046 的 MOSI/MISO 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 CR2 与 CR1，确认 R03-SW-04-046 的 spi_xfer 调用成功且无 CRC 校验不匹配。
- [ ] 示波器/逻辑分析仪实测 R03-SW-04-046 的 2000 kHz/19200 时序与 1500 Ω 上拉或 120 Ω 终端，保存SPI Flash 读取 JEDEC ID的原始截图。
- [ ] 验证SPI Flash 读取 JEDEC ID的 SPI1_IRQHandler 触发次数、边界输入与 超时计数未递减 恢复路径（R03-SW-04-046）。
- [ ] 记录 R03-SW-04-046 的休眠电流 432 µA、唤醒延迟 105 µs 与SPI Flash 读取 JEDEC ID的看门狗复位行为。
- [ ] 完成SPI Flash 读取 JEDEC ID的CI门禁与回归测试回归与跨平台对照，归档 R03-SW-04-046 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-04-046，SPI Flash 读取 JEDEC ID）：SW-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 C 语言与寄存器/库双写法环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：SPI Flash 读取 JEDEC ID的原理与 CI门禁与回归测试 机制

在 C 语言与寄存器/库双写法环境 的 R03-SW-04-046 记录中，CI门禁与回归测试对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。对于SPI Flash 读取 JEDEC ID的CI门禁与回归测试，硬件上要关注 MOSI/MISO 的上拉或终端与回流路径，软件上则核对 spi_xfer 的返回值并处理 超时计数未递减 这类边界。结合平台资料与 R03-SW-04-046 的检查项，I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报，因此检查SPI Flash 读取 JEDEC ID的CI门禁与回归测试时必须把 CR2 读回值与外部 MOSI/MISO 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-04-046）：CR2、CR1 负责配置与状态，spi_xfer 与 spi_xfer 用于初始化或收发刷新。本页 R03-SW-04-046 针对SPI Flash 读取 JEDEC ID的CI门禁与回归测试示例速率 2000 kHz、波特率 19200 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-04-046 所示SPI Flash 读取 JEDEC ID的CI门禁与回归测试先由 MOSI/MISO 完成电平转换或复用选择，再由 CR2 采样或移位，最终触发 SPI1_IRQHandler 或置状态标志。若SPI Flash 读取 JEDEC ID的CI门禁与回归测试在对照场景遇到长线或高阻节点，应在 MOSI/MISO 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：从寄存器到帧：SPI Flash 读取 JEDEC ID

面向SPI Flash 读取 JEDEC ID的CI门禁与回归测试，按以下 对照 步骤执行（编号 R03-SW-04-046，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向SPI Flash 读取 JEDEC ID的CI门禁与回归测试注入 CRC 校验不匹配 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-04-046 的错误码与恢复路径符合预期。
2. 为SPI Flash 读取 JEDEC ID配置 2000 kHz 或 19200 bit/s 与地址 0x48，调用 spi_xfer 启动收发并立即读回 CR1 确认生效。
3. 保存 R03-SW-04-046 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新SPI Flash 读取 JEDEC ID的跨栏目链接。
4. 核对 R03-SW-04-046 对应 CR2 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-SW-04-046，平台 C 语言与寄存器/库双写法环境，对象 SPI Flash 读取 JEDEC ID）：

```c
/* R03-SW-04-046 | SPI Flash 读取 JEDEC ID | CI门禁与回归测试 | MOSI/MISO */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
spi_cs_low();
int st = spi_xfer(tx, rx, 3, 2000);
spi_cs_high();
printf("case=R03-SW-04-046 st=%d id=%02X%02X%02X (CRC 校验不匹配)
", st, rx[0], rx[1], rx[2]);
```

配套检查命令（编号 R03-SW-04-046，对象 SPI Flash 读取 JEDEC ID，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-04-046 对照检查：SPI Flash 读取 JEDEC ID / CI门禁与回归测试
# 期望：MOSI/MISO 以 2000 kHz 或 19200 bit/s 通信，SPI1_IRQHandler 正常触发，CR2 读回与写入一致
# 若失败：先查 CR1 状态位、上拉 1500 ohm/终端 120 ohm、共地与 CRC 校验不匹配
echo "case=R03-SW-04-046 bus=spi vdd=1.8V load=100pF addr=0x48"
```

## 知识点 7：测量记录：CI门禁与回归测试 在 SPI Flash 读取 JEDEC ID 上的表现

验证SPI Flash 读取 JEDEC ID的CI门禁与回归测试不能只看一次成功波形，R03-SW-04-046 采用常温、低压与满载三点测试，并把 432 µA 休眠电流一并记入表格。对SPI Flash 读取 JEDEC ID的CI门禁与回归测试进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 105 ns 或出现丢帧，先检查 CR2 与 SPI1_IRQHandler 抢占。

下表为 R03-SW-04-046 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-04-046 | 2000 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 105 ns（示例上限） | 105 ns（SPI1_IRQHandler 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 CRC 校验不匹配 日志 |
| 休眠/静态电流 | 预算 432 µA | 433 µA | 核对收发器与上拉漏电 |

判定 R03-SW-04-046 时把SPI Flash 读取 JEDEC ID的CI门禁与回归测试拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 MOSI/MISO 波形正常但 SPI1_IRQHandler 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 CR1。

## 交叉链接

以下链接用于把 R03-SW-04-046 中的SPI Flash 读取 JEDEC ID与CI门禁与回归测试放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [CAN 共模电感：总线拓扑与分支长度（实战）](/docs/hardware/r03-hw05-can-phy/105-hw-05-04-05)（硬件开发 · HW-05）
- [深化：总线项目里程碑：案例拆解与横向对比（边界与异常）](/docs/course/r03-cr-02-deepen/r03-deepen-cr-02-003)（课程路线 · CR-02）
- [深化：SPI 外扩 CAN 控制器：地址匹配与过滤器（低功耗）](/docs/chips/r03-ch-03-deepen/r03-deepen-ch-03-014)（芯片专栏 · CH-03）
- 原页互链：[02 第一个 C++ 程序](/docs/software/cpp-basics/02-first-program)（同栏目既有页面，独立深化对应原页）
