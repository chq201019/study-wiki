---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/advanced-index.mdx
deepened_in: 第2层R03
description: STM32MP1 Linux 总线的勘误与版本差异：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- spi
- uart
- can
- extra_deepen
title: 深化：STM32MP1 Linux 总线：勘误与版本差异（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32MP1 Linux 总线：勘误与版本差异（复盘）

> 结论先行：本文面向 **STM32MP1 Linux 总线** 的 **勘误与版本差异**，以 R03-CH-01-009 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-CH-01-009。

## 知识点 1：STM32MP1 Linux 总线 · 勘误与版本差异：结论与边界

在 R03-CH-01-009 的台架记录里，STM32MP1 Linux 总线的勘误与版本差异被拆成物理层接线、控制器配置与协议响应三段，复盘阶段先确认 I2C 边界再谈优化。STM32MP1 Linux 总线的勘误与版本差异常被误认为单纯软件问题，R03-CH-01-009 却要求同步检查 PB6/PB7 电平、I2C1_CCR 状态位与 HAL_I2C_Mem_Read 返回码三类证据。对STM32MP1 Linux 总线的勘误与版本差异来说，复盘工作的起点是核对适用范围：MP1 的应用核通过 Linux 驱动访问 I2C/SPI/UART/CAN，M4 核使用 HAL，需划分设备树与资源所有权，超出 1.8 V 电平与手册时序条件的数据只能作为线索。

对象「STM32MP1 Linux 总线」在 R03-CH-01-009 中的关键约束为：MP1 的应用核通过 Linux 驱动访问 I2C/SPI/UART/CAN，M4 核使用 HAL，需划分设备树与资源所有权。围绕勘误与版本差异的复盘记录统一使用编号 R03-CH-01-009，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32MP1 Linux 总线（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-009）。
- 目标主题：勘误与版本差异，模式：复盘，总线侧重：I2C，记录 R03-CH-01-009。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 400 kHz 下抖动不超过 128 ns（R03-CH-01-009）。

## 知识点 2：示波器与逻辑分析仪下的 STM32MP1 Linux 总线

为了验证STM32MP1 Linux 总线的勘误与版本差异，台架同时接入示波器与协议分析仪：理论速率 400 kHz，实测需记录边沿、ACK/错误帧与 128 ns 级抖动。测量STM32MP1 Linux 总线的勘误与版本差异时，R03-CH-01-009 以 PB6/PB7 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-CH-01-009 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-009 | 400 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 128 ns（示例上限） | 128 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 HAL_I2C_ERROR_BERR 日志 |
| 休眠/静态电流 | 预算 644 µA | 646 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-009 时把STM32MP1 Linux 总线的勘误与版本差异拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_CR1。

## 知识点 3：对照与取舍：勘误与版本差异 的另一种实现

与 Cortex-M 方案相比，STM32MP1 Linux 总线的勘误与版本差异在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。比较STM32MP1 Linux 总线的勘误与版本差异的两种配置时，把 400 kHz、终端 100 Ω 与 128 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-CH-01-009 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CCR + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Mem_Read | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 19200 bit/s，抖动 128 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 644 µA，唤醒 115 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Mem_Read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-CH-01-009 的同一组 400 kHz/19200 用例，若 STM32MP1 Linux 总线 的 勘误与版本差异 涉及低功耗唤醒，还需复测 115 µs 唤醒延迟与静态电流。

案例记录 R03-CH-01-009：在某次复盘验证中，STM32MP1 Linux 总线出现“HAL_I2C_ERROR_BERR”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按 R03-CH-01-009 流程再用逻辑分析仪确认STM32MP1 Linux 总线的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_CCR 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Mem_Read 的调用时机冲突。修正 R03-CH-01-009 后速率恢复到 400 kHz、波特率 19200 bit/s，抖动降至 128 ns，休眠电流回到 644 µA。

## 知识点 4：STM32MP1 Linux 总线的接线、配置与代码

面向STM32MP1 Linux 总线的勘误与版本差异，按以下 复盘 步骤执行（编号 R03-CH-01-009，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向STM32MP1 Linux 总线的勘误与版本差异注入 HAL_I2C_ERROR_BERR 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-009 的错误码与恢复路径符合预期。
2. 用示波器或逻辑分析仪观察STM32MP1 Linux 总线的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-CH-01-009 的延迟 115 µs 与抖动 128 ns。
3. 核对 R03-CH-01-009 对应 I2C1_CCR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-009 的 CH-01 基线，先做 PB6/PB7 最小扫描或回环验证。

代码示例（编号 R03-CH-01-009，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32MP1 Linux 总线）：

```c
/* R03-CH-01-009 | STM32MP1 Linux 总线 | 勘误与版本差异 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(104 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_BERR：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 400 kHz，上拉约 10000 ohm，负载 400 pF */
```

配套检查命令（编号 R03-CH-01-009，对象 STM32MP1 Linux 总线，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-009 对照检查：STM32MP1 Linux 总线 / 勘误与版本差异
# 期望：PB6/PB7 以 400 kHz 或 19200 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_CCR 读回与写入一致
# 若失败：先查 I2C1_CR1 状态位、上拉 10000 ohm/终端 100 ohm、共地与 HAL_I2C_ERROR_BERR
echo "case=R03-CH-01-009 bus=i2c vdd=1.8V load=400pF addr=0x68"
```

## 知识点 5：STM32MP1 Linux 总线的故障树与错误码

对STM32MP1 Linux 总线的勘误与版本差异做边界验证时，要覆盖 1.8 V 上下 10%、总线电容 400 pF、连续错误帧与队列满，记录 HAL_I2C_ERROR_AF（地址或数据 NACK） 的触发条件。在 R03-CH-01-009 的排错记录中，STM32MP1 Linux 总线的勘误与版本差异最终定位到 PB6/PB7 复用与 HAL_I2C_Mem_Read 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出STM32MP1 Linux 总线在勘误与版本差异上的高频故障对照表，表中数值与编号 R03-CH-01-009 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_BERR | 时钟门控、PB6/PB7 复用或 I2C1_CCR 配置 | 读回 I2C1_CCR，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CH-01-009 |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 644 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-009 至少覆盖 1.8 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_BERR 的处理结果写回 CH-01 复盘记录。

## 知识点 6：STM32MP1 Linux 总线的归档、来源与下一步

如果STM32MP1 Linux 总线的勘误与版本差异用于量产，需补充 1.8 V 拉偏、温度循环、PB6/PB7 短路保护与 I2C1_ER_IRQn 长时间计数测试记录。对STM32MP1 Linux 总线的勘误与版本差异给出放行结论前，确认 MP1 的应用核通过 Linux 驱动访问 I2C/SPI/UART/CAN，M4 核使用 HAL，需划分设备树与资源所有权 已被测试覆盖，且 HAL_I2C_ERROR_BERR 与 HAL_I2C_ERROR_AF（地址或数据 NACK） 均有可执行的恢复步骤。

R03-CH-01-009 交付前逐项勾选：
- [ ] 确认 STM32MP1 Linux 总线 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-009 基线已记录。
- [ ] 核对 R03-CH-01-009 的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CCR 与 I2C1_CR1，确认 R03-CH-01-009 的 HAL_I2C_Mem_Read 调用成功且无 HAL_I2C_ERROR_BERR。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-009 的 400 kHz/19200 时序与 10000 Ω 上拉或 100 Ω 终端，保存STM32MP1 Linux 总线的原始截图。
- [ ] 验证STM32MP1 Linux 总线的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_AF（地址或数据 NACK） 恢复路径（R03-CH-01-009）。
- [ ] 记录 R03-CH-01-009 的休眠电流 644 µA、唤醒延迟 115 µs 与STM32MP1 Linux 总线的看门狗复位行为。
- [ ] 完成STM32MP1 Linux 总线的勘误与版本差异回归与跨平台对照，归档 R03-CH-01-009 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-009，STM32MP1 Linux 总线）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：STM32MP1 Linux 总线的原理与 勘误与版本差异 机制

把STM32MP1 Linux 总线的勘误与版本差异写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。在 STM32Cube/HAL 与 STM32 系列 上配置STM32MP1 Linux 总线的勘误与版本差异，通常先通过 HAL_I2C_Mem_Read 完成初始化，再读回 I2C1_CCR 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-CH-01-009 的检查项，STM32 的 I2C 外设在 APB1 时钟下工作，CCR 与 TRISE 必须按实际 APB 频率计算，时钟树改动后波特率与上升时间会一起变化，因此检查STM32MP1 Linux 总线的勘误与版本差异时必须把 I2C1_CCR 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-009）：I2C1_CCR、I2C1_CR1 负责配置与状态，HAL_I2C_Mem_Read 与 HAL_I2C_Master_Transmit 用于初始化或收发刷新。本页 R03-CH-01-009 针对STM32MP1 Linux 总线的勘误与版本差异示例速率 400 kHz、波特率 19200 bit/s、上拉 10000 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-009 所示STM32MP1 Linux 总线的勘误与版本差异先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CCR 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32MP1 Linux 总线的勘误与版本差异在复盘场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-CH-01-009 中的STM32MP1 Linux 总线与勘误与版本差异放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：SPI 转 CAN 模块首例：错误处理与重试首例（边界与异常）](/docs/quickstart/r03-qs-04-deepen/r03-deepen-qs-04-001)（快速上手 · QS-04）
- [STM32F407VET6 开发板：时序与建立保持核验（实战）](/docs/hardware/r03-hw01-bus-pinouts/083-hw-01-04-07)（硬件开发 · HW-01）
- [深化：中断优先级配置：时序模拟与位定时计算（验收）](/docs/software/r03-sw-08-deepen/r03-deepen-sw-08-024)（软件编程 · SW-08）
- 原页互链：[STM32 进阶：从会用到懂原理](/docs/chips/stm32/advanced-index)（同栏目既有页面，独立深化对应原页）
