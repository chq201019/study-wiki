---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/001-shenhua-obj02-asp16.md
deepened_in: 第2层R03
description: SPI Flash 读取 JEDEC ID的单元测试与mock总线：面向 SW-04 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：SPI Flash 读取 JEDEC ID：单元测试与mock总线（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：SPI Flash 读取 JEDEC ID：单元测试与mock总线（实战）

> 结论先行：本文面向 **SPI Flash 读取 JEDEC ID** 的 **单元测试与mock总线**，以 R03-SW-04-038 为可复现案例，给出 C 语言与寄存器/库双写法环境 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-04「SPI 驱动与协议：模式、片选、DMA 与 Flash/屏驱动」，专题 通信总线I2C/SPI/UART/CAN，模式：实战，编号 R03-SW-04-038。

## 知识点 1：单元测试与mock总线落点：SPI Flash 读取 JEDEC ID的判定口径

对SPI Flash 读取 JEDEC ID的单元测试与mock总线来说，实战工作的起点是核对适用范围：发送 0x9F 后连续读取 3 字节厂商与容量 ID，验证 0xEF/0x40 等常见值，再擦写并轮询 WIP 位，超出 3.3 V 电平与手册时序条件的数据只能作为线索。如果只能保留一条关于SPI Flash 读取 JEDEC ID的单元测试与mock总线结论，那就是：先锁定 MOSI/MISO 与 RXNE 的对应关系，再验证 2000 kHz 下的边沿与第 9 拍应答。SPI Flash 读取 JEDEC ID在单元测试与mock总线上的首要风险通常藏在默认配置里，R03-SW-04-038 要求先读回 DR 的复位值，再逐位写入地址、时钟与使能配置。

对象「SPI Flash 读取 JEDEC ID」在 R03-SW-04-038 中的关键约束为：发送 0x9F 后连续读取 3 字节厂商与容量 ID，验证 0xEF/0x40 等常见值，再擦写并轮询 WIP 位。围绕单元测试与mock总线的实战记录统一使用编号 R03-SW-04-038，便于与 SW-04 同批次页面交叉核对。

- 适用对象：SPI Flash 读取 JEDEC ID（SW-04，通信总线I2C/SPI/UART/CAN，记录 R03-SW-04-038）。
- 目标主题：单元测试与mock总线，模式：实战，总线侧重：SPI，记录 R03-SW-04-038。
- 验收判据：MOSI/MISO 波形与协议帧正确、SPI1_IRQHandler 计数可复现、速率 2000 kHz 下抖动不超过 132 ns（R03-SW-04-038）。

## 知识点 2：SPI Flash 读取 JEDEC ID的接线、配置与代码

面向SPI Flash 读取 JEDEC ID的单元测试与mock总线，按以下 实战 步骤执行（编号 R03-SW-04-038，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向SPI Flash 读取 JEDEC ID的单元测试与mock总线注入 NULL 指针访问 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-04-038 的错误码与恢复路径符合预期。
2. 用示波器或逻辑分析仪观察SPI Flash 读取 JEDEC ID的 MOSI/MISO，以 SPI1_IRQHandler 翻转测试脚为标记，记录 R03-SW-04-038 的延迟 32 µs 与抖动 132 ns。
3. 核对 R03-SW-04-038 对应 RXNE 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 确认 C 语言与寄存器/库双写法环境 工具链版本与目标芯片型号，记录 R03-SW-04-038 的 SW-04 基线，先做 MOSI/MISO 最小扫描或回环验证。

代码示例（编号 R03-SW-04-038，平台 C 语言与寄存器/库双写法环境，对象 SPI Flash 读取 JEDEC ID）：

```c
/* R03-SW-04-038 | SPI Flash 读取 JEDEC ID | 单元测试与mock总线 | MOSI/MISO */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
spi_cs_low();
int st = spi_xfer(tx, rx, 3, 2000);
spi_cs_high();
printf("case=R03-SW-04-038 st=%d id=%02X%02X%02X (NULL 指针访问)
", st, rx[0], rx[1], rx[2]);
```

配套检查命令（编号 R03-SW-04-038，对象 SPI Flash 读取 JEDEC ID，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-04-038 对照检查：SPI Flash 读取 JEDEC ID / 单元测试与mock总线
# 期望：MOSI/MISO 以 2000 kHz 或 57600 bit/s 通信，SPI1_IRQHandler 正常触发，RXNE 读回与写入一致
# 若失败：先查 DR 状态位、上拉 1500 ohm/终端 120 ohm、共地与 NULL 指针访问
echo "case=R03-SW-04-038 bus=spi vdd=3.3V load=200pF addr=0x21"
```

## 知识点 3：SPI Flash 读取 JEDEC ID的验收清单与复盘

对SPI Flash 读取 JEDEC ID的单元测试与mock总线给出放行结论前，确认 发送 0x9F 后连续读取 3 字节厂商与容量 ID，验证 0xEF/0x40 等常见值，再擦写并轮询 WIP 位 已被测试覆盖，且 NULL 指针访问 与 CRC 校验不匹配 均有可执行的恢复步骤。本次SPI Flash 读取 JEDEC ID的单元测试与mock总线的交付物包括配置说明、实测表与排错记录，后续若更换 MOSI/MISO 或时钟源应重新执行 R03-SW-04-038 基线。

R03-SW-04-038 交付前逐项勾选：
- [ ] 确认 SPI Flash 读取 JEDEC ID 的型号/修订版、C 语言与寄存器/库双写法环境 版本与 R03-SW-04-038 基线已记录。
- [ ] 核对 R03-SW-04-038 的 MOSI/MISO 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 RXNE 与 DR，确认 R03-SW-04-038 的 spi_xfer 调用成功且无 NULL 指针访问。
- [ ] 示波器/逻辑分析仪实测 R03-SW-04-038 的 2000 kHz/57600 时序与 1500 Ω 上拉或 120 Ω 终端，保存SPI Flash 读取 JEDEC ID的原始截图。
- [ ] 验证SPI Flash 读取 JEDEC ID的 SPI1_IRQHandler 触发次数、边界输入与 CRC 校验不匹配 恢复路径（R03-SW-04-038）。
- [ ] 记录 R03-SW-04-038 的休眠电流 419 µA、唤醒延迟 32 µs 与SPI Flash 读取 JEDEC ID的看门狗复位行为。
- [ ] 完成SPI Flash 读取 JEDEC ID的单元测试与mock总线回归与跨平台对照，归档 R03-SW-04-038 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-04-038，SPI Flash 读取 JEDEC ID）：SW-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 C 语言与寄存器/库双写法环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-SW-04-038：在某次实战验证中，SPI Flash 读取 JEDEC ID出现“NULL 指针访问”。现场先测量 3.3 V 供电与 MOSI/MISO 对地阻抗，按 R03-SW-04-038 流程再用逻辑分析仪确认SPI Flash 读取 JEDEC ID的 SPI1_IRQHandler 是否有边沿或错误帧，随后读回 RXNE 发现目标位未生效，原因是初始化顺序与 spi_xfer 的调用时机冲突。修正 R03-SW-04-038 后速率恢复到 2000 kHz、波特率 57600 bit/s，抖动降至 132 ns，休眠电流回到 419 µA。

## 知识点 4：SPI Flash 读取 JEDEC ID的跨平台对照与版本差异

从量产角度，SPI Flash 读取 JEDEC ID的单元测试与mock总线的 NULL 指针访问 与 CRC 校验不匹配 应纳入产测脚本，配合 MOSI/MISO 回环与 SPI1_IRQHandler 计数判定，避免不良品流入下一工位。把SPI Flash 读取 JEDEC ID的单元测试与mock总线迁移到新平台后，用同一组 2000 kHz 事务与 57600 波特率用例回归，比较 SPI1_IRQHandler 延迟与 RXNE 初始化差异。

跨平台与版本对照（以 R03-SW-04-038 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | RXNE + SPI1_IRQHandler | 软件轮询或另一平台 spi_xfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 2000 kHz / 57600 bit/s，抖动 132 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 419 µA，唤醒 32 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | C 语言与寄存器/库双写法环境 的 spi_xfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 MOSI/MISO 后，重新执行 R03-SW-04-038 的同一组 2000 kHz/57600 用例，若 SPI Flash 读取 JEDEC ID 的 单元测试与mock总线 涉及低功耗唤醒，还需复测 32 µs 唤醒延迟与静态电流。

## 知识点 5：测量记录：单元测试与mock总线 在 SPI Flash 读取 JEDEC ID 上的表现

测量SPI Flash 读取 JEDEC ID的单元测试与mock总线之前先校准示波器探头并检查接地弹簧，R03-SW-04-038 要求保存通道衰减比、时基与触发电平，保证他人可复现。验收SPI Flash 读取 JEDEC ID的单元测试与mock总线时，将理论速率 2000 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-SW-04-038 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-04-038 | 2000 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 132 ns（示例上限） | 132 ns（SPI1_IRQHandler 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 NULL 指针访问 日志 |
| 休眠/静态电流 | 预算 419 µA | 421 µA | 核对收发器与上拉漏电 |

判定 R03-SW-04-038 时把SPI Flash 读取 JEDEC ID的单元测试与mock总线拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 MOSI/MISO 波形正常但 SPI1_IRQHandler 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 DR。

## 知识点 6：SPI Flash 读取 JEDEC ID的原理与 单元测试与mock总线 机制

从原理看，I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报 这解释了为什么SPI Flash 读取 JEDEC ID的单元测试与mock总线不能只改一行代码就结束，必须检查 RXNE 与 DR 的配合。面向SPI Flash 读取 JEDEC ID的单元测试与mock总线，本文用 R03-SW-04-038 的示例值说明：标称 2000 kHz 与实测位宽之间还可能存在 32 µs 的软件延迟与 132 ns 抖动。结合平台资料与 R03-SW-04-038 的检查项，I2C/SPI/UART 驱动的错误码应区分无应答、超时、校验错误与溢出，调用方根据错误类型决定重试或上报，因此检查SPI Flash 读取 JEDEC ID的单元测试与mock总线时必须把 RXNE 读回值与外部 MOSI/MISO 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-04-038）：RXNE、DR 负责配置与状态，spi_xfer 与 spi_xfer 用于初始化或收发刷新。本页 R03-SW-04-038 针对SPI Flash 读取 JEDEC ID的单元测试与mock总线示例速率 2000 kHz、波特率 57600 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-04-038 所示SPI Flash 读取 JEDEC ID的单元测试与mock总线先由 MOSI/MISO 完成电平转换或复用选择，再由 RXNE 采样或移位，最终触发 SPI1_IRQHandler 或置状态标志。若SPI Flash 读取 JEDEC ID的单元测试与mock总线在实战场景遇到长线或高阻节点，应在 MOSI/MISO 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：SPI Flash 读取 JEDEC ID的故障树与错误码

为SPI Flash 读取 JEDEC ID的单元测试与mock总线建立故障树时，把 NULL 指针访问、CRC 校验不匹配 与 SPI1_IRQHandler 计数并列观察，能快速区分硬件无信号与软件未清除标志。在 R03-SW-04-038 的故障复现中，SPI Flash 读取 JEDEC ID的单元测试与mock总线由 NULL 指针访问 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出SPI Flash 读取 JEDEC ID在单元测试与mock总线上的高频故障对照表，表中数值与编号 R03-SW-04-038 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| NULL 指针访问 | 时钟门控、MOSI/MISO 复用或 RXNE 配置 | 读回 RXNE，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-04-038 |
| CRC 校验不匹配 | 标志未清、SPI1_IRQHandler 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 2000 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 419 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-04-038 至少覆盖 3.3 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 NULL 指针访问 的处理结果写回 SW-04 复盘记录。

## 交叉链接

以下链接用于把 R03-SW-04-038 中的SPI Flash 读取 JEDEC ID与单元测试与mock总线放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：RK3568 开发板扩展排针：ESD/TVS与浪涌保护](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-048)（硬件开发 · HW-01）
- [深化：L5 无线模块串口 AT 与透传：面试题与工程问答（进阶）](/docs/course/r03-cr-01-deepen/r03-deepen-cr-01-172)（课程路线 · CR-01）
- [深化：STM32WL 系列：内核架构与指令集](/docs/chips/ch-01-deepen/020-shenhua-obj18-asp02)（芯片专栏 · CH-01）
- 原页互链：[深化：线程与 pthread：抽象设计与接口隔离（清单）](/docs/software/sw-04-deepen/001-shenhua-obj02-asp16)（同栏目既有页面，独立深化对应原页）
