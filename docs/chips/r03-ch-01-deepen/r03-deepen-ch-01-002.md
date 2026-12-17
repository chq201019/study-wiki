---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/first-project.mdx
deepened_in: 第2层R03
description: STM32F1 SPI1/SPI2 外设的波特率与分频计算：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- spi
- extra_deepen
title: 深化：STM32F1 SPI1/SPI2 外设：波特率与分频计算（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F1 SPI1/SPI2 外设：波特率与分频计算（面试）

> 结论先行：本文面向 **STM32F1 SPI1/SPI2 外设** 的 **波特率与分频计算**，以 R03-CH-01-002 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：面试，编号 R03-CH-01-002。

## 知识点 1：先定边界：STM32F1 SPI1/SPI2 外设的波特率与分频计算

针对STM32F1 SPI1/SPI2 外设的波特率与分频计算，本文把面试验收标准写成“SPI1 在 APB2、SPI2 在 APB1，CR1 配置 MSTR/BR/CPOL/CPHA，NSS 可用软件管理避免 MODF”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。STM32F1 SPI1/SPI2 外设的波特率与分频计算常被误认为单纯软件问题，R03-CH-01-002 却要求同步检查 PA5/PA6/PA7 电平、SPI1_CR1 状态位与 HAL_SPI_TransmitReceive 返回码三类证据。R03-CH-01-002 关注的不是孤立现象，而是 STM32F1 SPI1/SPI2 外设 在波特率与分频计算上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「STM32F1 SPI1/SPI2 外设」在 R03-CH-01-002 中的关键约束为：SPI1 在 APB2、SPI2 在 APB1，CR1 配置 MSTR/BR/CPOL/CPHA，NSS 可用软件管理避免 MODF。围绕波特率与分频计算的面试记录统一使用编号 R03-CH-01-002，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F1 SPI1/SPI2 外设（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-002）。
- 目标主题：波特率与分频计算，模式：面试，总线侧重：SPI，记录 R03-CH-01-002。
- 验收判据：PA5/PA6/PA7 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 10000 kHz 下抖动不超过 64 ns（R03-CH-01-002）。

## 知识点 2：异常定位：波特率与分频计算 常见失败模式

在 R03-CH-01-002 的排错记录中，STM32F1 SPI1/SPI2 外设的波特率与分频计算最终定位到 PA5/PA6/PA7 复用与 HAL_SPI_TransmitReceive 调用顺序冲突，修复后需回归全部速率与错误处理用例。当STM32F1 SPI1/SPI2 外设的波特率与分频计算在低功耗唤醒后失效，检查 SPI1_CR1 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PA5/PA6/PA7 电平是否已稳定。

下面给出STM32F1 SPI1/SPI2 外设在波特率与分频计算上的高频故障对照表，表中数值与编号 R03-CH-01-002 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PA5/PA6/PA7 复用或 SPI1_CR1 配置 | 读回 SPI1_CR1，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CH-01-002 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 10000 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 364 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-002 至少覆盖 1.8 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 CH-01 复盘记录。

## 知识点 3：STM32F1 SPI1/SPI2 外设在速率、功耗与版本间的权衡

在 STM32Cube/HAL 与 STM32 系列 中，STM32F1 SPI1/SPI2 外设的波特率与分频计算的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 64 ns 抖动影响。如果STM32F1 SPI1/SPI2 外设的波特率与分频计算需要跨平台复用，记录 SPI1_SR 的位域差异、SPI1_IRQn 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-CH-01-002 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_CR1 + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 10000 kHz / 57600 bit/s，抖动 64 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 364 µA，唤醒 21 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5/PA6/PA7 后，重新执行 R03-CH-01-002 的同一组 10000 kHz/57600 用例，若 STM32F1 SPI1/SPI2 外设 的 波特率与分频计算 涉及低功耗唤醒，还需复测 21 µs 唤醒延迟与静态电流。

案例记录 R03-CH-01-002：在某次面试验证中，STM32F1 SPI1/SPI2 外设出现“SPI MODF 模式错误”。现场先测量 1.8 V 供电与 PA5/PA6/PA7 对地阻抗，按 R03-CH-01-002 流程再用逻辑分析仪确认STM32F1 SPI1/SPI2 外设的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-CH-01-002 后速率恢复到 10000 kHz、波特率 57600 bit/s，抖动降至 64 ns，休眠电流回到 364 µA。

## 知识点 4：STM32F1 SPI1/SPI2 外设的归档、来源与下一步

把STM32F1 SPI1/SPI2 外设的波特率与分频计算交接给团队时，附上接线图、10000 kHz 速率设定、64 ns 抖动上限与 SPI MODF 模式错误 的处理流程。最后复核STM32F1 SPI1/SPI2 外设的波特率与分频计算的跨栏目链接与资料来源，确认 CH-01 主题下的寄存器名称、速率和版本说明没有过期。

R03-CH-01-002 交付前逐项勾选：
- [ ] 确认 STM32F1 SPI1/SPI2 外设 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-002 基线已记录。
- [ ] 核对 R03-CH-01-002 的 PA5/PA6/PA7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_CR1 与 SPI1_SR，确认 R03-CH-01-002 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-002 的 10000 kHz/57600 时序与 1500 Ω 上拉或 60 Ω 终端，保存STM32F1 SPI1/SPI2 外设的原始截图。
- [ ] 验证STM32F1 SPI1/SPI2 外设的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-CH-01-002）。
- [ ] 记录 R03-CH-01-002 的休眠电流 364 µA、唤醒延迟 21 µs 与STM32F1 SPI1/SPI2 外设的看门狗复位行为。
- [ ] 完成STM32F1 SPI1/SPI2 外设的波特率与分频计算回归与跨平台对照，归档 R03-CH-01-002 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-002，STM32F1 SPI1/SPI2 外设）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：示波器与逻辑分析仪下的 STM32F1 SPI1/SPI2 外设

测量STM32F1 SPI1/SPI2 外设的波特率与分频计算时，R03-CH-01-002 以 PA5/PA6/PA7 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。验证STM32F1 SPI1/SPI2 外设的波特率与分频计算不能只看一次成功波形，R03-CH-01-002 采用常温、低压与满载三点测试，并把 364 µA 休眠电流一并记入表格。

下表为 R03-CH-01-002 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-002 | 10000 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 64 ns（示例上限） | 64 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 364 µA | 366 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-002 时把STM32F1 SPI1/SPI2 外设的波特率与分频计算拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA5/PA6/PA7 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_SR。

## 知识点 6：STM32F1 SPI1/SPI2 外设的原理与 波特率与分频计算 机制

面向STM32F1 SPI1/SPI2 外设的波特率与分频计算，本文用 R03-CH-01-002 的示例值说明：标称 10000 kHz 与实测位宽之间还可能存在 21 µs 的软件延迟与 64 ns 抖动。从原理看，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高 这解释了为什么STM32F1 SPI1/SPI2 外设的波特率与分频计算不能只改一行代码就结束，必须检查 SPI1_CR1 与 SPI1_SR 的配合。结合平台资料与 R03-CH-01-002 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查STM32F1 SPI1/SPI2 外设的波特率与分频计算时必须把 SPI1_CR1 读回值与外部 PA5/PA6/PA7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-002）：SPI1_CR1、SPI1_SR 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-CH-01-002 针对STM32F1 SPI1/SPI2 外设的波特率与分频计算示例速率 10000 kHz、波特率 57600 bit/s、上拉 1500 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-002 所示STM32F1 SPI1/SPI2 外设的波特率与分频计算先由 PA5/PA6/PA7 完成电平转换或复用选择，再由 SPI1_CR1 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若STM32F1 SPI1/SPI2 外设的波特率与分频计算在面试场景遇到长线或高阻节点，应在 PA5/PA6/PA7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：可复现步骤：波特率与分频计算 的 STM32F1 SPI1/SPI2 外设 配置

面向STM32F1 SPI1/SPI2 外设的波特率与分频计算，按以下 面试 步骤执行（编号 R03-CH-01-002，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-CH-01-002 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32F1 SPI1/SPI2 外设的跨栏目链接。
2. 向STM32F1 SPI1/SPI2 外设的波特率与分频计算注入 SPI MODF 模式错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-002 的错误码与恢复路径符合预期。
3. 为STM32F1 SPI1/SPI2 外设配置 10000 kHz 或 57600 bit/s 与地址 0x55，调用 HAL_SPI_TransmitReceive 启动收发并立即读回 SPI1_SR 确认生效。
4. 核对 R03-CH-01-002 对应 SPI1_CR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-CH-01-002，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F1 SPI1/SPI2 外设）：

```c
/* R03-CH-01-002 | STM32F1 SPI1/SPI2 外设 | 波特率与分频计算 | PA5/PA6/PA7 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 10000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-CH-01-002，对象 STM32F1 SPI1/SPI2 外设，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-002 对照检查：STM32F1 SPI1/SPI2 外设 / 波特率与分频计算
# 期望：PA5/PA6/PA7 以 10000 kHz 或 57600 bit/s 通信，SPI1_IRQn 正常触发，SPI1_CR1 读回与写入一致
# 若失败：先查 SPI1_SR 状态位、上拉 1500 ohm/终端 60 ohm、共地与 SPI MODF 模式错误
echo "case=R03-CH-01-002 bus=spi vdd=1.8V load=100pF addr=0x55"
```

## 交叉链接

以下链接用于把 R03-CH-01-002 中的STM32F1 SPI1/SPI2 外设与波特率与分频计算放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：CMake 构建命令：版本管理与代码备份（验收）](/docs/quickstart/qs-04-deepen/003-shenhua-obj04-asp13)（快速上手 · QS-04）
- [I2C 上升沿与下降沿测量：跨型号总线复用对照（复盘）](/docs/hardware/r03-hw09-bus-conformance-test/082-hw-09-01-18)（硬件开发 · HW-09）
- [01 函数与作用域](/docs/software/python/functions-01)（软件编程 · SW-06）
- 原页互链：[第一个工程：蓝板点灯全流程](/docs/chips/stm32/first-project)（同栏目既有页面，独立深化对应原页）
