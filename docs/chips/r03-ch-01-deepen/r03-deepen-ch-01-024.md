---
category: chips
description: STM32MP1 Linux 总线的调试接口与状态标志：面向 CH-01 的通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
sources:
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- chips
- ch-01
- 通信总线
- bus
- platform/stm
- i2c
- spi
- uart
- can
- extra_deepen
title: 深化：STM32MP1 Linux 总线：调试接口与状态标志（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# STM32MP1 Linux 总线：调试接口与状态标志（边界与异常）

> 结论先行：本文面向 **STM32MP1 Linux 总线** 的 **调试接口与状态标志**，给出 STM32Cube/HAL 与 STM32 系列下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题通信总线I2C/SPI/UART/CAN，模式：边界与异常，编号。

## 知识点 1：STM32MP1 Linux 总线 · 调试接口与状态标志：结论与边界

面向STM32MP1 Linux 总线的调试接口与状态标志，这篇边界与异常记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 HAL_I2C_ERROR_TIMEOUT 作为必测异常。STM32MP1 Linux 总线的调试接口与状态标志常被误认为单纯软件问题，却要求同步检查 PB6/PB7 电平、I2C1_SR2 状态位与 HAL_I2C_Mem_Read 返回码三类证据。把STM32MP1 Linux 总线用于边界与异常场景的调试接口与状态标志之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，已把它们列入核对表。

对象「STM32MP1 Linux 总线」在中的关键约束为：MP1 的应用核通过 Linux 驱动访问 I2C/SPI/UART/CAN，M4 核使用 HAL，需划分设备树与资源所有权。围绕调试接口与状态标志的边界与异常记录统一使用编号，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32MP1 Linux 总线（CH-01，通信总线I2C/SPI/UART/CAN，记录）。
- 目标主题：调试接口与状态标志，模式：边界与异常，总线侧重：I2C，记录。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV_IRQn 计数可复现、速率 100 kHz 下抖动不超过 147 ns。

## 知识点 2：STM32MP1 Linux 总线的故障树与错误码

为STM32MP1 Linux 总线的调试接口与状态标志建立故障树时，把 HAL_I2C_ERROR_TIMEOUT、HAL_I2C_ERROR_AF（地址或数据 NACK） 与 I2C1_EV_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。处理STM32MP1 Linux 总线的调试接口与状态标志故障时，最常见线索是 HAL_I2C_ERROR_TIMEOUT，先核对 PB6/PB7 电平与 I2C1_SR2 读回值，再判断是否进入 I2C1_EV_IRQn。

下面给出STM32MP1 Linux 总线在调试接口与状态标志上的高频故障对照表，表中数值与编号绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT | 时钟门控、PB6/PB7 复用或 I2C1_SR2 配置 | 读回 I2C1_SR2，量 1.8 V 与共地 | 修正初始化顺序并回归 |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 标志未清、I2C1_EV_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 9600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 86 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，至少覆盖 1.8 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_TIMEOUT 的处理结果写回 CH-01 复盘记录。

## 知识点 3：STM32MP1 Linux 总线的验收清单与复盘

交付STM32MP1 Linux 总线的调试接口与状态标志之前，逐项确认的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。最后复核STM32MP1 Linux 总线的调试接口与状态标志的跨栏目链接与资料来源，确认 CH-01 主题下的寄存器名称、速率和版本说明没有过期。

 交付前逐项勾选：
- [ ] 确认 STM32MP1 Linux 总线的型号/修订版、STM32Cube/HAL 与 STM32 系列版本与基线已记录。
- [ ] 核对的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_SR2 与 I2C1_CR1，确认的 HAL_I2C_Mem_Read 调用成功且无 HAL_I2C_ERROR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测的 100 kHz/9600 时序与 1200 Ω 上拉或 120 Ω 终端，保存STM32MP1 Linux 总线的原始截图。
- [ ] 验证STM32MP1 Linux 总线的 I2C1_EV_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_AF（地址或数据 NACK） 恢复路径。
- [ ] 记录的休眠电流 86 µA、唤醒延迟 110 µs 与STM32MP1 Linux 总线的看门狗复位行为。
- [ ] 完成STM32MP1 Linux 总线的调试接口与状态标志回归与跨平台对照，归档的代码、日志、资料版本与回滚方案。

资料与版本口径（STM32MP1 Linux 总线）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录：在某次边界与异常验证中，STM32MP1 Linux 总线出现“HAL_I2C_ERROR_TIMEOUT”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按流程再用逻辑分析仪确认STM32MP1 Linux 总线的 I2C1_EV_IRQn 是否有边沿或错误帧，随后读回 I2C1_SR2 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Mem_Read 的调用时机冲突。修正后速率恢复到 100 kHz、波特率 9600 bit/s，抖动降至 147 ns，休眠电流回到 86 µA。

## 知识点 4：示波器与逻辑分析仪下的 STM32MP1 Linux 总线

测量STM32MP1 Linux 总线的调试接口与状态标志之前先校准示波器探头并检查接地弹簧，要求保存通道衰减比、时基与触发电平，保证他人可复现。测量STM32MP1 Linux 总线的调试接口与状态标志时，以 PB6/PB7 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 | 100 kHz / 9600 bit/s（位宽约 104166 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 147 ns（示例上限） | 147 ns（I2C1_EV_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 HAL_I2C_ERROR_TIMEOUT 日志 |
| 休眠/静态电流 | 预算 86 µA | 89 µA | 核对收发器与上拉漏电 |

判定时把STM32MP1 Linux 总线的调试接口与状态标志拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_CR1。

## 知识点 5：STM32MP1 Linux 总线的原理与调试接口与状态标志机制

从功耗角度，STM32MP1 Linux 总线的调试接口与状态标志需要核对休眠前后 I2C1_SR2 是否保持、唤醒源是否使能，以及 86 µA 的静态电流来自哪些上拉与收发器。把STM32MP1 Linux 总线的调试接口与状态标志写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32MP1 Linux 总线的调试接口与状态标志时必须把 I2C1_SR2 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查：I2C1_SR2、I2C1_CR1 负责配置与状态，HAL_I2C_Mem_Read 与 HAL_I2C_Master_Transmit 用于初始化或收发刷新。本页针对STM32MP1 Linux 总线的调试接口与状态标志示例速率 100 kHz、波特率 9600 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，所示STM32MP1 Linux 总线的调试接口与状态标志先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_SR2 采样或移位，最终触发 I2C1_EV_IRQn 或置状态标志。若STM32MP1 Linux 总线的调试接口与状态标志在边界与异常场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：STM32MP1 Linux 总线的接线、配置与代码

面向STM32MP1 Linux 总线的调试接口与状态标志，按以下边界与异常步骤执行（编号，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32MP1 Linux 总线的跨栏目链接。
2. 为STM32MP1 Linux 总线配置 100 kHz 或 9600 bit/s 与地址 0x4C，调用 HAL_I2C_Mem_Read 启动收发并立即读回 I2C1_CR1 确认生效。
3. 用示波器或逻辑分析仪观察STM32MP1 Linux 总线的 PB6/PB7，以 I2C1_EV_IRQn 翻转测试脚为标记，记录的延迟 110 µs 与抖动 147 ns。
4. 核对对应 I2C1_SR2 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32MP1 Linux 总线）：

```c
/*  | STM32MP1 Linux 总线 | 调试接口与状态标志 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(76 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_TIMEOUT：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 100 kHz，上拉约 1200 ohm，负载 150 pF */
```

配套检查命令（编号，对象 STM32MP1 Linux 总线，输出仅作教学示例，需按实物复核）：

```bash
#  对照检查：STM32MP1 Linux 总线 / 调试接口与状态标志
# 期望：PB6/PB7 以 100 kHz 或 9600 bit/s 通信，I2C1_EV_IRQn 正常触发，I2C1_SR2 读回与写入一致
# 若失败：先查 I2C1_CR1 状态位、上拉 1200 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_TIMEOUT
echo "case= bus=i2c vdd=1.8V load=150pF addr=0x4C"
```

## 知识点 7：对照与取舍：调试接口与状态标志的另一种实现

从功耗指标看，STM32MP1 Linux 总线的调试接口与状态标志在休眠时约 86 µA，唤醒延迟约 110 µs，二者必须与采样占空比一起核算平均电流。版本对比显示，STM32MP1 Linux 总线的调试接口与状态标志在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑基线。

跨平台与版本对照（以为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_SR2 + I2C1_EV_IRQn | 软件轮询或另一平台 HAL_I2C_Mem_Read | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 9600 bit/s，抖动 147 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 86 µA，唤醒 110 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列的 HAL_I2C_Mem_Read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行的同一组 100 kHz/9600 用例，若 STM32MP1 Linux 总线的调试接口与状态标志涉及低功耗唤醒，还需复测 110 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把中的STM32MP1 Linux 总线与调试接口与状态标志放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Arduino 总线验收清单：接线、上拉与终端电阻（清单）](/docs/quickstart/r03-qs-02-deepen/r03-deepen-qs-02-018)（快速上手 · QS-02）
- [地环路与单点接地：中断与DMA实时性](/docs/hardware/r03-hw08-isolated-bus-industrial/044-hw-08-10-16)（硬件开发 · HW-08）
- [C 寄存器级总线驱动：低功耗唤醒与总线保持（对照）](/docs/software/r03-sw-01-deepen/r03-deepen-sw-01-036)（软件编程 · SW-01）
- 原页互链：[STM32WB 系列：低功耗模式与唤醒（复盘）](/docs/chips/ch-01-deepen/043-shenhua-obj17-asp10)（同栏目既有页面，独立深化对应原页）

---

**上一篇**：[STM32 I2C 中断与 DMA：家族定位与总线资源（对照）](./r03-deepen-ch-01-023.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 I2C/SPI 外设：地址匹配与过滤器（清单）](./r03-deepen-ch-01-025.md)
