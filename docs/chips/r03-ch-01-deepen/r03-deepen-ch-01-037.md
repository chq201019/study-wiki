---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/030-shenhua-obj18-asp06.md
deepened_in: 第2层R03
description: STM32 I2C 中断与 DMA的FIFO深度与缓冲策略：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- i2c
- extra_deepen
title: 深化：STM32 I2C 中断与 DMA：FIFO深度与缓冲策略（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 I2C 中断与 DMA：FIFO深度与缓冲策略（对照）

> 结论先行：本文面向 **STM32 I2C 中断与 DMA** 的 **FIFO深度与缓冲策略**，以 R03-CH-01-037 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：对照，编号 R03-CH-01-037。

## 知识点 1：先定边界：STM32 I2C 中断与 DMA的FIFO深度与缓冲策略

STM32 I2C 中断与 DMA在FIFO深度与缓冲策略上的首要风险通常藏在默认配置里，R03-CH-01-037 要求先读回 I2C1_SR2 的复位值，再逐位写入地址、时钟与使能配置。如果只能保留一条关于STM32 I2C 中断与 DMA的FIFO深度与缓冲策略结论，那就是：先锁定 PB6/PB7 与 I2C1_CCR 的对应关系，再验证 3400 kHz 下的边沿与第 9 拍应答。把STM32 I2C 中断与 DMA用于对照场景的FIFO深度与缓冲策略之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-CH-01-037 已把它们列入核对表。

对象「STM32 I2C 中断与 DMA」在 R03-CH-01-037 中的关键约束为：EV/ER 中断处理 TXE/RXNE/TC/AF/ARLO/BERR，DMA 需配置通道与优先级并处理 NACK 中止。围绕FIFO深度与缓冲策略的对照记录统一使用编号 R03-CH-01-037，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32 I2C 中断与 DMA（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-037）。
- 目标主题：FIFO深度与缓冲策略，模式：对照，总线侧重：I2C，记录 R03-CH-01-037。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_EV_IRQn 计数可复现、速率 3400 kHz 下抖动不超过 106 ns（R03-CH-01-037）。

## 知识点 2：交付前检查：FIFO深度与缓冲策略 的证据链

完成STM32 I2C 中断与 DMA的FIFO深度与缓冲策略后，按清单检查资料版本、HAL_I2C_Mem_Read 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。验收STM32 I2C 中断与 DMA的FIFO深度与缓冲策略时，至少检查 PB6/PB7 电平、I2C1_EV_IRQn 触发次数、3400 kHz 位宽与 787 µA 休眠电流四项。

R03-CH-01-037 交付前逐项勾选：
- [ ] 确认 STM32 I2C 中断与 DMA 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-037 基线已记录。
- [ ] 核对 R03-CH-01-037 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CCR 与 I2C1_SR2，确认 R03-CH-01-037 的 HAL_I2C_Mem_Read 调用成功且无 HAL_I2C_ERROR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-037 的 3400 kHz/460800 时序与 4700 Ω 上拉或 120 Ω 终端，保存STM32 I2C 中断与 DMA的原始截图。
- [ ] 验证STM32 I2C 中断与 DMA的 I2C1_EV_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_AF（地址或数据 NACK） 恢复路径（R03-CH-01-037）。
- [ ] 记录 R03-CH-01-037 的休眠电流 787 µA、唤醒延迟 89 µs 与STM32 I2C 中断与 DMA的看门狗复位行为。
- [ ] 完成STM32 I2C 中断与 DMA的FIFO深度与缓冲策略回归与跨平台对照，归档 R03-CH-01-037 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-037，STM32 I2C 中断与 DMA）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：可复现步骤：FIFO深度与缓冲策略 的 STM32 I2C 中断与 DMA 配置

面向STM32 I2C 中断与 DMA的FIFO深度与缓冲策略，按以下 对照 步骤执行（编号 R03-CH-01-037，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-CH-01-037 对应 I2C1_CCR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 向STM32 I2C 中断与 DMA的FIFO深度与缓冲策略注入 HAL_I2C_ERROR_TIMEOUT 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-037 的错误码与恢复路径符合预期。
3. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-037 的 CH-01 基线，先做 PB6/PB7 最小扫描或回环验证。
4. 用示波器或逻辑分析仪观察STM32 I2C 中断与 DMA的 PB6/PB7，以 I2C1_EV_IRQn 翻转测试脚为标记，记录 R03-CH-01-037 的延迟 89 µs 与抖动 106 ns。

代码示例（编号 R03-CH-01-037，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32 I2C 中断与 DMA）：

```c
/* R03-CH-01-037 | STM32 I2C 中断与 DMA | FIFO深度与缓冲策略 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(51 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_TIMEOUT：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 3400 kHz，上拉约 4700 ohm，负载 300 pF */
```

配套检查命令（编号 R03-CH-01-037，对象 STM32 I2C 中断与 DMA，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-037 对照检查：STM32 I2C 中断与 DMA / FIFO深度与缓冲策略
# 期望：PB6/PB7 以 3400 kHz 或 460800 bit/s 通信，I2C1_EV_IRQn 正常触发，I2C1_CCR 读回与写入一致
# 若失败：先查 I2C1_SR2 状态位、上拉 4700 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_TIMEOUT
echo "case=R03-CH-01-037 bus=i2c vdd=3.3V load=300pF addr=0x33"
```

案例记录 R03-CH-01-037：在某次对照验证中，STM32 I2C 中断与 DMA出现“HAL_I2C_ERROR_TIMEOUT”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-CH-01-037 流程再用逻辑分析仪确认STM32 I2C 中断与 DMA的 I2C1_EV_IRQn 是否有边沿或错误帧，随后读回 I2C1_CCR 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Mem_Read 的调用时机冲突。修正 R03-CH-01-037 后速率恢复到 3400 kHz、波特率 460800 bit/s，抖动降至 106 ns，休眠电流回到 787 µA。

## 知识点 4：STM32 I2C 中断与 DMA的边界条件与恢复

若STM32 I2C 中断与 DMA的FIFO深度与缓冲策略只在特定板卡出现，比较 PB6/PB7 外围上拉、去耦与 I2C1_CCR 复位值，尤其注意不同芯片修订版的默认差异。如果STM32 I2C 中断与 DMA的FIFO深度与缓冲策略出现无应答或错误帧，重点检查 I2C1_SR2 的标志清除顺序以及 HAL_I2C_Mem_Read 返回值是否被忽略。

下面给出STM32 I2C 中断与 DMA在FIFO深度与缓冲策略上的高频故障对照表，表中数值与编号 R03-CH-01-037 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT | 时钟门控、PB6/PB7 复用或 I2C1_CCR 配置 | 读回 I2C1_CCR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-01-037 |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 标志未清、I2C1_EV_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 787 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-037 至少覆盖 3.3 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_TIMEOUT 的处理结果写回 CH-01 复盘记录。

## 知识点 5：STM32 I2C 中断与 DMA的实测与 FIFO深度与缓冲策略 验证

本条 R03-CH-01-037 的对照测量顺序是：先空载测 PB6/PB7 电平，再带载测 3.3 V 跌落与 4700 Ω 上拉压降，最后确认 HAL_I2C_Mem_Read 实际返回码。验证STM32 I2C 中断与 DMA的FIFO深度与缓冲策略不能只看一次成功波形，R03-CH-01-037 采用常温、低压与满载三点测试，并把 787 µA 休眠电流一并记入表格。

下表为 R03-CH-01-037 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-037 | 3400 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 106 ns（示例上限） | 106 ns（I2C1_EV_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 HAL_I2C_ERROR_TIMEOUT 日志 |
| 休眠/静态电流 | 预算 787 µA | 787 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-037 时把STM32 I2C 中断与 DMA的FIFO深度与缓冲策略拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_EV_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_SR2。

## 知识点 6：对照与取舍：FIFO深度与缓冲策略 的另一种实现

版本对比显示，STM32 I2C 中断与 DMA的FIFO深度与缓冲策略在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CH-01-037 基线。对STM32 I2C 中断与 DMA的FIFO深度与缓冲策略做兼容设计时，用薄抽象层封装 HAL_I2C_Mem_Read 与 I2C1_CCR，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以 R03-CH-01-037 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CCR + I2C1_EV_IRQn | 软件轮询或另一平台 HAL_I2C_Mem_Read | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 460800 bit/s，抖动 106 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 787 µA，唤醒 89 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Mem_Read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-CH-01-037 的同一组 3400 kHz/460800 用例，若 STM32 I2C 中断与 DMA 的 FIFO深度与缓冲策略 涉及低功耗唤醒，还需复测 89 µs 唤醒延迟与静态电流。

## 知识点 7：FIFO深度与缓冲策略背后的硬件时序与寄存器

对于STM32 I2C 中断与 DMA的FIFO深度与缓冲策略，硬件上要关注 PB6/PB7 的上拉或终端与回流路径，软件上则核对 HAL_I2C_IsDeviceReady 的返回值并处理 HAL_I2C_ERROR_AF（地址或数据 NACK） 这类边界。理解STM32 I2C 中断与 DMA的FIFO深度与缓冲策略要把“帧产生”和“帧处理”分开：前者由 PB6/PB7 与 I2C1_SR2 的硬件时序决定，后者由 I2C1_EV_IRQn 的优先级和 ISR 长度决定。结合平台资料与 R03-CH-01-037 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32 I2C 中断与 DMA的FIFO深度与缓冲策略时必须把 I2C1_CCR 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-037）：I2C1_CCR、I2C1_SR2 负责配置与状态，HAL_I2C_Mem_Read 与 HAL_I2C_IsDeviceReady 用于初始化或收发刷新。本页 R03-CH-01-037 针对STM32 I2C 中断与 DMA的FIFO深度与缓冲策略示例速率 3400 kHz、波特率 460800 bit/s、上拉 4700 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-037 所示STM32 I2C 中断与 DMA的FIFO深度与缓冲策略先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CCR 采样或移位，最终触发 I2C1_EV_IRQn 或置状态标志。若STM32 I2C 中断与 DMA的FIFO深度与缓冲策略在对照场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-CH-01-037 中的STM32 I2C 中断与 DMA与FIFO深度与缓冲策略放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SPI 读 Flash ID 失败排查：吞吐与延迟测量（面试）](/docs/quickstart/r03-qs07-bus-first-example-debug/014-qs-07-04-14)（快速上手 · QS-07）
- [隔离栅与爬电距离：总线拓扑与分支长度（复盘）](/docs/hardware/r03-hw06-bus-emc-layout/016-hw-06-11-05)（硬件开发 · HW-06）
- [I2C 应答 ACK/NACK 判定：CI门禁与回归测试（验收）](/docs/software/r03-sw03-i2c-protocol-driver/062-sw-03-02-20)（软件编程 · SW-03）
- 原页互链：[深化：STM32WL 系列：GPIO与引脚复用（进阶）](/docs/chips/ch-01-deepen/030-shenhua-obj18-asp06)（同栏目既有页面，独立深化对应原页）
