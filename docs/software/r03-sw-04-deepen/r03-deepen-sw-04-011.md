---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/transition-03.mdx
deepened_in: 第2层R03
description: SPI Flash 读取 JEDEC ID的NACK与错误帧处理：面向 SW-04 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：SPI Flash 读取 JEDEC ID：NACK与错误帧处理（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：SPI Flash 读取 JEDEC ID：NACK与错误帧处理（面试）

> 结论先行：本文面向 **SPI Flash 读取 JEDEC ID** 的 **NACK与错误帧处理**，以 R03-SW-04-011 为可复现案例，给出 C 语言与寄存器/库双写法环境 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-04「SPI 驱动与协议：模式、片选、DMA 与 Flash/屏驱动」，专题 通信总线I2C/SPI/UART/CAN，模式：面试，编号 R03-SW-04-011。

## 知识点 1：SPI Flash 读取 JEDEC ID · NACK与错误帧处理：结论与边界

把SPI Flash 读取 JEDEC ID用于面试场景的NACK与错误帧处理之前，先明确哪些引脚可复用为 SPI、哪些被调试口或启动配置占用，R03-SW-04-011 已把它们列入核对表。R03-SW-04-011 关注的不是孤立现象，而是 SPI Flash 读取 JEDEC ID 在NACK与错误帧处理上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。对SPI Flash 读取 JEDEC ID的NACK与错误帧处理来说，面试工作的起点是核对适用范围：发送 0x9F 后连续读取 3 字节厂商与容量 ID，验证 0xEF/0x40 等常见值，再擦写并轮询 WIP 位，超出 3.3 V 电平与手册时序条件的数据只能作为线索。

对象「SPI Flash 读取 JEDEC ID」在 R03-SW-04-011 中的关键约束为：发送 0x9F 后连续读取 3 字节厂商与容量 ID，验证 0xEF/0x40 等常见值，再擦写并轮询 WIP 位。围绕NACK与错误帧处理的面试记录统一使用编号 R03-SW-04-011，便于与 SW-04 同批次页面交叉核对。

- 适用对象：SPI Flash 读取 JEDEC ID（SW-04，通信总线I2C/SPI/UART/CAN，记录 R03-SW-04-011）。
- 目标主题：NACK与错误帧处理，模式：面试，总线侧重：SPI，记录 R03-SW-04-011。
- 验收判据：MOSI/MISO 波形与协议帧正确、SPI1_IRQHandler 计数可复现、速率 5000 kHz 下抖动不超过 56 ns（R03-SW-04-011）。

## 知识点 2：SPI Flash 读取 JEDEC ID的跨平台对照与版本差异

在 C 语言与寄存器/库双写法环境 的文档口径中，SPI Flash 读取 JEDEC ID的NACK与错误帧处理的 3.3 V、5000 kHz 与 536 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。如果SPI Flash 读取 JEDEC ID的NACK与错误帧处理需要跨平台复用，记录 DR 的位域差异、SPI1_IRQHandler 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-SW-04-011 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | CR1 + SPI1_IRQHandler | 软件轮询或另一平台 spi_xfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 5000 kHz / 115200 bit/s，抖动 56 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 536 µA，唤醒 7 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与寄存器/库双写法环境 的 spi_xfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 MOSI/MISO 后，重新执行 R03-SW-04-011 的同一组 5000 kHz/115200 用例，若 SPI Flash 读取 JEDEC ID 的 NACK与错误帧处理 涉及低功耗唤醒，还需复测 7 µs 唤醒延迟与静态电流。

## 知识点 3：示波器与逻辑分析仪下的 SPI Flash 读取 JEDEC ID

本条 R03-SW-04-011 的面试测量顺序是：先空载测 MOSI/MISO 电平，再带载测 3.3 V 跌落与 1200 Ω 上拉压降，最后确认 spi_xfer 实际返回码。在 R03-SW-04-011 的台架上，SPI Flash 读取 JEDEC ID的NACK与错误帧处理通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-SW-04-011 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-04-011 | 5000 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 56 ns（示例上限） | 56 ns（SPI1_IRQHandler 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 CRC 校验不匹配 日志 |
| 休眠/静态电流 | 预算 536 µA | 539 µA | 核对收发器与上拉漏电 |

判定 R03-SW-04-011 时把SPI Flash 读取 JEDEC ID的NACK与错误帧处理拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 MOSI/MISO 波形正常但 SPI1_IRQHandler 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 DR。

案例记录 R03-SW-04-011：在某次面试验证中，SPI Flash 读取 JEDEC ID出现“CRC 校验不匹配”。现场先测量 3.3 V 供电与 MOSI/MISO 对地阻抗，按 R03-SW-04-011 流程再用逻辑分析仪确认SPI Flash 读取 JEDEC ID的 SPI1_IRQHandler 是否有边沿或错误帧，随后读回 CR1 发现目标位未生效，原因是初始化顺序与 spi_xfer 的调用时机冲突。修正 R03-SW-04-011 后速率恢复到 5000 kHz、波特率 115200 bit/s，抖动降至 56 ns，休眠电流回到 536 µA。

## 知识点 4：SPI Flash 读取 JEDEC ID的验收清单与复盘

对SPI Flash 读取 JEDEC ID的NACK与错误帧处理做复盘，不只记录最终配置，还要保存失败版本、CRC 校验不匹配 现场日志与修改前后 CR1 的差异。对SPI Flash 读取 JEDEC ID的NACK与错误帧处理给出放行结论前，确认 发送 0x9F 后连续读取 3 字节厂商与容量 ID，验证 0xEF/0x40 等常见值，再擦写并轮询 WIP 位 已被测试覆盖，且 CRC 校验不匹配 与 缺少 volatile 被优化 均有可执行的恢复步骤。

R03-SW-04-011 交付前逐项勾选：
- [ ] 确认 SPI Flash 读取 JEDEC ID 的型号/修订版、C 语言与寄存器/库双写法环境 版本与 R03-SW-04-011 基线已记录。
- [ ] 核对 R03-SW-04-011 的 MOSI/MISO 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 CR1 与 DR，确认 R03-SW-04-011 的 spi_xfer 调用成功且无 CRC 校验不匹配。
- [ ] 示波器/逻辑分析仪实测 R03-SW-04-011 的 5000 kHz/115200 时序与 1200 Ω 上拉或 120 Ω 终端，保存SPI Flash 读取 JEDEC ID的原始截图。
- [ ] 验证SPI Flash 读取 JEDEC ID的 SPI1_IRQHandler 触发次数、边界输入与 缺少 volatile 被优化 恢复路径（R03-SW-04-011）。
- [ ] 记录 R03-SW-04-011 的休眠电流 536 µA、唤醒延迟 7 µs 与SPI Flash 读取 JEDEC ID的看门狗复位行为。
- [ ] 完成SPI Flash 读取 JEDEC ID的NACK与错误帧处理回归与跨平台对照，归档 R03-SW-04-011 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-04-011，SPI Flash 读取 JEDEC ID）：SW-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 C 语言与寄存器/库双写法环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：SPI Flash 读取 JEDEC ID的边界条件与恢复

在 R03-SW-04-011 的故障复现中，SPI Flash 读取 JEDEC ID的NACK与错误帧处理由 CRC 校验不匹配 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。处理SPI Flash 读取 JEDEC ID的NACK与错误帧处理故障时，最常见线索是 CRC 校验不匹配，先核对 MOSI/MISO 电平与 CR1 读回值，再判断是否进入 SPI1_IRQHandler。

下面给出SPI Flash 读取 JEDEC ID在NACK与错误帧处理上的高频故障对照表，表中数值与编号 R03-SW-04-011 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| CRC 校验不匹配 | 时钟门控、MOSI/MISO 复用或 CR1 配置 | 读回 CR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-04-011 |
| 缺少 volatile 被优化 | 标志未清、SPI1_IRQHandler 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 5000 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 536 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-04-011 至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 CRC 校验不匹配 的处理结果写回 SW-04 复盘记录。

## 知识点 6：机制拆解：NACK与错误帧处理 如何作用于 SPI Flash 读取 JEDEC ID

从功耗角度，SPI Flash 读取 JEDEC ID的NACK与错误帧处理需要核对休眠前后 CR1 是否保持、唤醒源是否使能，以及 536 µA 的静态电流来自哪些上拉与收发器。面向SPI Flash 读取 JEDEC ID的NACK与错误帧处理，本文用 R03-SW-04-011 的示例值说明：标称 5000 kHz 与实测位宽之间还可能存在 7 µs 的软件延迟与 56 ns 抖动。结合平台资料与 R03-SW-04-011 的检查项，I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报，因此检查SPI Flash 读取 JEDEC ID的NACK与错误帧处理时必须把 CR1 读回值与外部 MOSI/MISO 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-04-011）：CR1、DR 负责配置与状态，spi_xfer 与 spi_xfer 用于初始化或收发刷新。本页 R03-SW-04-011 针对SPI Flash 读取 JEDEC ID的NACK与错误帧处理示例速率 5000 kHz、波特率 115200 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-04-011 所示SPI Flash 读取 JEDEC ID的NACK与错误帧处理先由 MOSI/MISO 完成电平转换或复用选择，再由 CR1 采样或移位，最终触发 SPI1_IRQHandler 或置状态标志。若SPI Flash 读取 JEDEC ID的NACK与错误帧处理在面试场景遇到长线或高阻节点，应在 MOSI/MISO 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：从寄存器到帧：SPI Flash 读取 JEDEC ID

面向SPI Flash 读取 JEDEC ID的NACK与错误帧处理，按以下 面试 步骤执行（编号 R03-SW-04-011，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向SPI Flash 读取 JEDEC ID的NACK与错误帧处理注入 CRC 校验不匹配 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-04-011 的错误码与恢复路径符合预期。
2. 保存 R03-SW-04-011 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新SPI Flash 读取 JEDEC ID的跨栏目链接。
3. 确认 C 语言与寄存器/库双写法环境 工具链版本与目标芯片型号，记录 R03-SW-04-011 的 SW-04 基线，先做 MOSI/MISO 最小扫描或回环验证。
4. 核对 R03-SW-04-011 对应 CR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-SW-04-011，平台 C 语言与寄存器/库双写法环境，对象 SPI Flash 读取 JEDEC ID）：

```c
/* R03-SW-04-011 | SPI Flash 读取 JEDEC ID | NACK与错误帧处理 | MOSI/MISO */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
spi_cs_low();
int st = spi_xfer(tx, rx, 3, 5000);
spi_cs_high();
printf("case=R03-SW-04-011 st=%d id=%02X%02X%02X (CRC 校验不匹配)
", st, rx[0], rx[1], rx[2]);
```

配套检查命令（编号 R03-SW-04-011，对象 SPI Flash 读取 JEDEC ID，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-04-011 对照检查：SPI Flash 读取 JEDEC ID / NACK与错误帧处理
# 期望：MOSI/MISO 以 5000 kHz 或 115200 bit/s 通信，SPI1_IRQHandler 正常触发，CR1 读回与写入一致
# 若失败：先查 DR 状态位、上拉 1200 ohm/终端 120 ohm、共地与 CRC 校验不匹配
echo "case=R03-SW-04-011 bus=spi vdd=3.3V load=50pF addr=0x32"
```

## 交叉链接

以下链接用于把 R03-SW-04-011 中的SPI Flash 读取 JEDEC ID与NACK与错误帧处理放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：QSPI Flash 六线接线：隔离与共地处理（对照）](/docs/hardware/r03-hw-03-deepen/r03-deepen-hw-03-007)（硬件开发 · HW-03）
- [硬件设计自检清单：工具清单与环境准备（排错）](/docs/course/r03-cr10-bus-cert-interview/001-cr-10-06-16)（课程路线 · CR-10）
- [深化：STM32H5/H7 FDCAN 外设：实测基线与验收判据（量产）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-014)（芯片专栏 · CH-01）
- 原页互链：[03 范围 for](/docs/software/cpp/transition-03)（同栏目既有页面，独立深化对应原页）
