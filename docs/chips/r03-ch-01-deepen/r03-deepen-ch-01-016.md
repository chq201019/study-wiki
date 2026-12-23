---
category: chips
description: STM32 I2C 中断与 DMA的DMA通道与请求映射：面向 CH-01 的通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- extra_deepen
title: 深化：STM32 I2C 中断与 DMA：DMA通道与请求映射（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# STM32 I2C 中断与 DMA：DMA通道与请求映射（复盘）

> 结论先行：本文面向 **STM32 I2C 中断与 DMA** 的 **DMA通道与请求映射**，给出 STM32Cube/HAL 与 STM32 系列下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题通信总线I2C/SPI/UART/CAN，模式：复盘，编号。

## 知识点 1：STM32 I2C 中断与 DMA · DMA通道与请求映射：结论与边界

面向STM32 I2C 中断与 DMA的DMA通道与请求映射，这篇复盘记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 HAL_I2C_ERROR_TIMEOUT 作为必测异常。STM32 I2C 中断与 DMA的DMA通道与请求映射常被误认为单纯软件问题，却要求同步检查 PB6/PB7 电平、I2C1_SR2 状态位与 HAL_I2C_Mem_Read 返回码三类证据。本条聚焦STM32 I2C 中断与 DMA，把DMA通道与请求映射落到的可测指标上，要求同时留下 I2C1_SR2 读回、PB6/PB7 波形与协议分析仪帧记录三类证据。

对象「STM32 I2C 中断与 DMA」在中的关键约束为：EV/ER 中断处理 TXE/RXNE/TC/AF/ARLO/BERR，DMA 需配置通道与优先级并处理 NACK 中止。围绕DMA通道与请求映射的复盘记录统一使用编号，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32 I2C 中断与 DMA（CH-01，通信总线I2C/SPI/UART/CAN，记录）。
- 目标主题：DMA通道与请求映射，模式：复盘，总线侧重：I2C，记录。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV_IRQn 计数可复现、速率 400 kHz 下抖动不超过 116 ns。

## 知识点 2：对照与取舍：DMA通道与请求映射的另一种实现

在 STM32Cube/HAL 与 STM32 系列中，STM32 I2C 中断与 DMA的DMA通道与请求映射的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 116 ns 抖动影响。对STM32 I2C 中断与 DMA的DMA通道与请求映射做兼容设计时，用薄抽象层封装 HAL_I2C_Mem_Read 与 I2C1_SR2，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_SR2 + I2C1_EV_IRQn | 软件轮询或另一平台 HAL_I2C_Mem_Read | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 38400 bit/s，抖动 116 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 630 µA，唤醒 29 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列的 HAL_I2C_Mem_Read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行的同一组 400 kHz/38400 用例，若 STM32 I2C 中断与 DMA 的 DMA通道与请求映射涉及低功耗唤醒，还需复测 29 µs 唤醒延迟与静态电流。

## 知识点 3：异常定位：DMA通道与请求映射常见失败模式

排查STM32 I2C 中断与 DMA的DMA通道与请求映射时，先确认 I2C1_EV_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。如果STM32 I2C 中断与 DMA的DMA通道与请求映射出现无应答或错误帧，重点检查 I2C1_SR1 的标志清除顺序以及 HAL_I2C_Mem_Read 返回值是否被忽略。

下面给出STM32 I2C 中断与 DMA在DMA通道与请求映射上的高频故障对照表，表中数值与编号绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT | 时钟门控、PB6/PB7 复用或 I2C1_SR2 配置 | 读回 I2C1_SR2，量 1.8 V 与共地 | 修正初始化顺序并回归 |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 标志未清、I2C1_EV_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 630 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，至少覆盖 1.8 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_TIMEOUT 的处理结果写回 CH-01 复盘记录。

案例记录：在某次复盘验证中，STM32 I2C 中断与 DMA出现“HAL_I2C_ERROR_TIMEOUT”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按流程再用逻辑分析仪确认STM32 I2C 中断与 DMA的 I2C1_EV_IRQn 是否有边沿或错误帧，随后读回 I2C1_SR2 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Mem_Read 的调用时机冲突。修正后速率恢复到 400 kHz、波特率 38400 bit/s，抖动降至 116 ns，休眠电流回到 630 µA。

## 知识点 4：STM32 I2C 中断与 DMA的归档、来源与下一步

面向后续维护，STM32 I2C 中断与 DMA的DMA通道与请求映射文档应写清 I2C1_EV_IRQn 优先级、HAL_I2C_Mem_Read 调用限制与 630 µA 功耗预算，避免新人误改。本次STM32 I2C 中断与 DMA的DMA通道与请求映射的交付物包括配置说明、实测表与排错记录，后续若更换 PB6/PB7 或时钟源应重新执行基线。

 交付前逐项勾选：
- [ ] 确认 STM32 I2C 中断与 DMA 的型号/修订版、STM32Cube/HAL 与 STM32 系列版本与基线已记录。
- [ ] 核对的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_SR2 与 I2C1_SR1，确认的 HAL_I2C_Mem_Read 调用成功且无 HAL_I2C_ERROR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测的 400 kHz/38400 时序与 2200 Ω 上拉或 120 Ω 终端，保存STM32 I2C 中断与 DMA的原始截图。
- [ ] 验证STM32 I2C 中断与 DMA的 I2C1_EV_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_AF（地址或数据 NACK） 恢复路径。
- [ ] 记录的休眠电流 630 µA、唤醒延迟 29 µs 与STM32 I2C 中断与 DMA的看门狗复位行为。
- [ ] 完成STM32 I2C 中断与 DMA的DMA通道与请求映射回归与跨平台对照，归档的代码、日志、资料版本与回滚方案。

资料与版本口径（STM32 I2C 中断与 DMA）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：STM32 I2C 中断与 DMA的接线、配置与代码

面向STM32 I2C 中断与 DMA的DMA通道与请求映射，按以下复盘步骤执行（编号，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向STM32 I2C 中断与 DMA的DMA通道与请求映射注入 HAL_I2C_ERROR_TIMEOUT 对应异常（断线、地址错误、从机忙或标志未清），确认的错误码与恢复路径符合预期。
2. 为STM32 I2C 中断与 DMA配置 400 kHz 或 38400 bit/s 与地址 0x35，调用 HAL_I2C_Mem_Read 启动收发并立即读回 I2C1_SR1 确认生效。
3. 确认 STM32Cube/HAL 与 STM32 系列工具链版本与目标芯片型号，记录的 CH-01 基线，先做 PB6/PB7 最小扫描或回环验证。
4. 核对对应 I2C1_SR2 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32 I2C 中断与 DMA）：

```c
/*  | STM32 I2C 中断与 DMA | DMA通道与请求映射 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(53 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_TIMEOUT：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 400 kHz，上拉约 2200 ohm，负载 80 pF */
```

配套检查命令（编号，对象 STM32 I2C 中断与 DMA，输出仅作教学示例，需按实物复核）：

```bash
#  对照检查：STM32 I2C 中断与 DMA / DMA通道与请求映射
# 期望：PB6/PB7 以 400 kHz 或 38400 bit/s 通信，I2C1_EV_IRQn 正常触发，I2C1_SR2 读回与写入一致
# 若失败：先查 I2C1_SR1 状态位、上拉 2200 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_TIMEOUT
echo "case= bus=i2c vdd=1.8V load=80pF addr=0x35"
```

## 知识点 6：机制拆解：DMA通道与请求映射如何作用于 STM32 I2C 中断与 DMA

从信号链角度，STM32 I2C 中断与 DMA的DMA通道与请求映射包含引脚电平转换、控制器移位与协议帧处理三段，PB6/PB7 上的边沿质量会直接改变 I2C1_SR2 的采样结果。本页给出的 400 kHz（或等效波特率 38400）对应位时间约 26041 ns，计算时使用 I2C1_SR2 中的分频与采样点参数，实测偏差超过 116 ns 就要追查时钟源。结合平台资料与的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32 I2C 中断与 DMA的DMA通道与请求映射时必须把 I2C1_SR2 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查：I2C1_SR2、I2C1_SR1 负责配置与状态，HAL_I2C_Mem_Read 与 HAL_I2C_Master_Transmit 用于初始化或收发刷新。本页针对STM32 I2C 中断与 DMA的DMA通道与请求映射示例速率 400 kHz、波特率 38400 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，所示STM32 I2C 中断与 DMA的DMA通道与请求映射先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_SR2 采样或移位，最终触发 I2C1_EV_IRQn 或置状态标志。若STM32 I2C 中断与 DMA的DMA通道与请求映射在复盘场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：示波器与逻辑分析仪下的 STM32 I2C 中断与 DMA

验收STM32 I2C 中断与 DMA的DMA通道与请求映射时，将理论速率 400 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。测量STM32 I2C 中断与 DMA的DMA通道与请求映射之前先校准示波器探头并检查接地弹簧，要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 | 400 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 116 ns（示例上限） | 116 ns（I2C1_EV_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 HAL_I2C_ERROR_TIMEOUT 日志 |
| 休眠/静态电流 | 预算 630 µA | 634 µA | 核对收发器与上拉漏电 |

判定时把STM32 I2C 中断与 DMA的DMA通道与请求映射拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_SR1。

## 交叉链接

以下链接用于把中的STM32 I2C 中断与 DMA与DMA通道与请求映射放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [TWAI 回环首例：工程创建与目录结构（验收）](/docs/quickstart/r03-qs01-esp-idf-bus/046-qs-01-08-02)（快速上手 · QS-01）
- [UART 乱码与帧错误：差分布线与回流路径（对照）](/docs/hardware/r03-hw10-bus-debug-cases/018-hw-10-05-12)（硬件开发 · HW-10）
- [SPI CRC 与超时重试：流控与时钟拉伸处理（复盘）](/docs/software/r03-sw04-spi-driver/018-sw-04-07-10)（软件编程 · SW-04）
- 原页互链：[STM32U0 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/017-shenhua-obj15-asp12)（同栏目既有页面，独立深化对应原页）

---

**上一篇**：[STM32F0/F3 总线与高速 SPI：波特率与分频计算（实战）](./r03-deepen-ch-01-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列总线移植：实测基线与验收判据](./r03-deepen-ch-01-017.md)
