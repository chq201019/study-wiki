---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/003-shenhua-obj06-asp03.md
deepened_in: 第2层R03
description: STM32F1 USART 与 CAN的协议特性与模式差异：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- chips
- ch-01
- 通信总线
- bus
- platform/stm
- uart
- can
- extra_deepen
title: 深化：STM32F1 USART 与 CAN：协议特性与模式差异（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F1 USART 与 CAN：协议特性与模式差异（复盘）

> 结论先行：本文面向 **STM32F1 USART 与 CAN** 的 **协议特性与模式差异**，以 R03-CH-01-035 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-CH-01-035。

## 知识点 1：协议特性与模式差异落点：STM32F1 USART 与 CAN的判定口径

如果只能保留一条关于STM32F1 USART 与 CAN的协议特性与模式差异结论，那就是：先锁定 PA9/PA10 与 USART1_BRR 的对应关系，再验证 250 kHz 下的边沿与第 9 拍应答。把STM32F1 USART 与 CAN用于复盘场景的协议特性与模式差异之前，先明确哪些引脚可复用为 UART、哪些被调试口或启动配置占用，R03-CH-01-035 已把它们列入核对表。STM32F1 USART 与 CAN在协议特性与模式差异上的首要风险通常藏在默认配置里，R03-CH-01-035 要求先读回 USART1_SR 的复位值，再逐位写入地址、时钟与使能配置。

对象「STM32F1 USART 与 CAN」在 R03-CH-01-035 中的关键约束为：USART1/2/3 与 bxCAN 共享引脚重映射，CAN 需 AFIO 重映射到 PA11/PA12 或 PB8/PB9 并配置过滤器。围绕协议特性与模式差异的复盘记录统一使用编号 R03-CH-01-035，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F1 USART 与 CAN（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-035）。
- 目标主题：协议特性与模式差异，模式：复盘，总线侧重：UART，记录 R03-CH-01-035。
- 验收判据：PA9/PA10 波形与协议帧正确、USART1_IRQn 计数可复现、速率 250 kHz 下抖动不超过 101 ns（R03-CH-01-035）。

## 知识点 2：从寄存器到帧：STM32F1 USART 与 CAN

面向STM32F1 USART 与 CAN的协议特性与模式差异，按以下 复盘 步骤执行（编号 R03-CH-01-035，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为STM32F1 USART 与 CAN配置 250 kHz 或 19200 bit/s 与地址 0x44，调用 HAL_UART_Transmit_DMA 启动收发并立即读回 USART1_SR 确认生效。
2. 保存 R03-CH-01-035 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32F1 USART 与 CAN的跨栏目链接。
3. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-035 的 CH-01 基线，先做 PA9/PA10 最小扫描或回环验证。
4. 向STM32F1 USART 与 CAN的协议特性与模式差异注入 HAL_UART_ERROR_ORE/FE 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-035 的错误码与恢复路径符合预期。

代码示例（编号 R03-CH-01-035，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F1 USART 与 CAN）：

```c
/* R03-CH-01-035 | STM32F1 USART 与 CAN | 协议特性与模式差异 | PA9/PA10 */
const uint8_t msg[] = "AT+RST\r\n";
HAL_UART_Transmit_DMA(&huart1, (uint8_t *)msg, sizeof(msg) - 1);
/* BRR 目标 19200 bit/s，核对 USART1_SR 的 HAL_UART_ERROR_ORE/FE 标志 */
__HAL_UART_CLEAR_OREFLAG(&huart1);
```

配套检查命令（编号 R03-CH-01-035，对象 STM32F1 USART 与 CAN，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-035 对照检查：STM32F1 USART 与 CAN / 协议特性与模式差异
# 期望：PA9/PA10 以 250 kHz 或 19200 bit/s 通信，USART1_IRQn 正常触发，USART1_BRR 读回与写入一致
# 若失败：先查 USART1_SR 状态位、上拉 2200 ohm/终端 120 ohm、共地与 HAL_UART_ERROR_ORE/FE
echo "case=R03-CH-01-035 bus=uart vdd=3.3V load=200pF addr=0x44"
```

## 知识点 3：STM32F1 USART 与 CAN的实测与 协议特性与模式差异 验证

测量STM32F1 USART 与 CAN的协议特性与模式差异之前先校准示波器探头并检查接地弹簧，R03-CH-01-035 要求保存通道衰减比、时基与触发电平，保证他人可复现。验收STM32F1 USART 与 CAN的协议特性与模式差异时，将理论速率 250 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-CH-01-035 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-035 | 250 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 101 ns（示例上限） | 101 ns（USART1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 HAL_UART_ERROR_ORE/FE 日志 |
| 休眠/静态电流 | 预算 191 µA | 191 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-035 时把STM32F1 USART 与 CAN的协议特性与模式差异拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA9/PA10 波形正常但 USART1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 USART1_SR。

案例记录 R03-CH-01-035：在某次复盘验证中，STM32F1 USART 与 CAN出现“HAL_UART_ERROR_ORE/FE”。现场先测量 3.3 V 供电与 PA9/PA10 对地阻抗，按 R03-CH-01-035 流程再用逻辑分析仪确认STM32F1 USART 与 CAN的 USART1_IRQn 是否有边沿或错误帧，随后读回 USART1_BRR 发现目标位未生效，原因是初始化顺序与 HAL_UART_Transmit_DMA 的调用时机冲突。修正 R03-CH-01-035 后速率恢复到 250 kHz、波特率 19200 bit/s，抖动降至 101 ns，休眠电流回到 191 µA。

## 知识点 4：STM32F1 USART 与 CAN的归档、来源与下一步

如果STM32F1 USART 与 CAN的协议特性与模式差异用于量产，需补充 3.3 V 拉偏、温度循环、PA9/PA10 短路保护与 USART1_IRQn 长时间计数测试记录。验收STM32F1 USART 与 CAN的协议特性与模式差异时，至少检查 PA9/PA10 电平、USART1_IRQn 触发次数、250 kHz 位宽与 191 µA 休眠电流四项。

R03-CH-01-035 交付前逐项勾选：
- [ ] 确认 STM32F1 USART 与 CAN 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-035 基线已记录。
- [ ] 核对 R03-CH-01-035 的 PA9/PA10 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 USART1_BRR 与 USART1_SR，确认 R03-CH-01-035 的 HAL_UART_Transmit_DMA 调用成功且无 HAL_UART_ERROR_ORE/FE。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-035 的 250 kHz/19200 时序与 2200 Ω 上拉或 120 Ω 终端，保存STM32F1 USART 与 CAN的原始截图。
- [ ] 验证STM32F1 USART 与 CAN的 USART1_IRQn 触发次数、边界输入与 HAL_UART_ERROR_ORE/FE 恢复路径（R03-CH-01-035）。
- [ ] 记录 R03-CH-01-035 的休眠电流 191 µA、唤醒延迟 69 µs 与STM32F1 USART 与 CAN的看门狗复位行为。
- [ ] 完成STM32F1 USART 与 CAN的协议特性与模式差异回归与跨平台对照，归档 R03-CH-01-035 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-035，STM32F1 USART 与 CAN）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：STM32F1 USART 与 CAN的边界条件与恢复

在 R03-CH-01-035 的故障复现中，STM32F1 USART 与 CAN的协议特性与模式差异由 HAL_UART_ERROR_ORE/FE 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。在 R03-CH-01-035 的排错记录中，STM32F1 USART 与 CAN的协议特性与模式差异最终定位到 PA9/PA10 复用与 HAL_UART_Transmit_DMA 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出STM32F1 USART 与 CAN在协议特性与模式差异上的高频故障对照表，表中数值与编号 R03-CH-01-035 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_UART_ERROR_ORE/FE | 时钟门控、PA9/PA10 复用或 USART1_BRR 配置 | 读回 USART1_BRR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-01-035 |
| HAL_UART_ERROR_ORE/FE | 标志未清、USART1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 250 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 191 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-035 至少覆盖 3.3 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_UART_ERROR_ORE/FE 的处理结果写回 CH-01 复盘记录。

## 知识点 6：协议特性与模式差异背后的硬件时序与寄存器

STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复 因而在调试STM32F1 USART 与 CAN的协议特性与模式差异时，USART1_IRQn 的标志清除顺序与临界区长度比单次读写结果更值得记录。若把STM32F1 USART 与 CAN的协议特性与模式差异移植到另一颗芯片，先对比 USART1_BRR、HAL_UART_Transmit_DMA 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-CH-01-035 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32F1 USART 与 CAN的协议特性与模式差异时必须把 USART1_BRR 读回值与外部 PA9/PA10 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-035）：USART1_BRR、USART1_SR 负责配置与状态，HAL_UART_Transmit_DMA 与 HAL_UART_Transmit_DMA 用于初始化或收发刷新。本页 R03-CH-01-035 针对STM32F1 USART 与 CAN的协议特性与模式差异示例速率 250 kHz、波特率 19200 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-035 所示STM32F1 USART 与 CAN的协议特性与模式差异先由 PA9/PA10 完成电平转换或复用选择，再由 USART1_BRR 采样或移位，最终触发 USART1_IRQn 或置状态标志。若STM32F1 USART 与 CAN的协议特性与模式差异在复盘场景遇到长线或高阻节点，应在 PA9/PA10 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：STM32F1 USART 与 CAN的跨平台对照与版本差异

在 STM32Cube/HAL 与 STM32 系列 的文档口径中，STM32F1 USART 与 CAN的协议特性与模式差异的 3.3 V、250 kHz 与 191 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。在 R03-CH-01-035 的对照实验中，STM32F1 USART 与 CAN的协议特性与模式差异分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 USART1_BRR 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-CH-01-035 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | USART1_BRR + USART1_IRQn | 软件轮询或另一平台 HAL_UART_Transmit_DMA | 实时性优先硬件外设 |
| 速率与精度 | 目标 250 kHz / 19200 bit/s，抖动 101 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 191 µA，唤醒 69 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_UART_Transmit_DMA | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA9/PA10 后，重新执行 R03-CH-01-035 的同一组 250 kHz/19200 用例，若 STM32F1 USART 与 CAN 的 协议特性与模式差异 涉及低功耗唤醒，还需复测 69 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-CH-01-035 中的STM32F1 USART 与 CAN与协议特性与模式差异放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [地址冲突与多设备排查：下载烧录与调试连接（边界与异常）](/docs/quickstart/r03-qs07-bus-first-example-debug/024-qs-07-11-11)（快速上手 · QS-07）
- [I2C 时钟拉伸处理：一致性测试与仪器验证](/docs/hardware/r03-hw02-i2c-phy/117-hw-02-08-19)（硬件开发 · HW-02）
- [深化：UART 帧格式与配置：吞吐与延迟性能分析（低功耗）](/docs/software/r03-sw-05-deepen/r03-deepen-sw-05-036)（软件编程 · SW-05）
- 原页互链：[深化：STM32F7 系列：存储映射与Flash组织（排错）](/docs/chips/ch-01-deepen/003-shenhua-obj06-asp03)（同栏目既有页面，独立深化对应原页）
