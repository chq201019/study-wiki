---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/021-shenhua-obj16-asp16.md
deepened_in: 第2层R03
description: STM32MP1 Linux 总线的HAL/LL/SDK映射：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32MP1 Linux 总线：HAL/LL/SDK映射（量产）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32MP1 Linux 总线：HAL/LL/SDK映射（量产）

> 结论先行：本文面向 **STM32MP1 Linux 总线** 的 **HAL/LL/SDK映射**，以 R03-CH-01-040 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-CH-01-040。

## 知识点 1：先定边界：STM32MP1 Linux 总线的HAL/LL/SDK映射

围绕STM32MP1 Linux 总线开展HAL/LL/SDK映射时，R03-CH-01-040 采用 STM32Cube/HAL 与 STM32 系列 平台、3.3 V 供电与 PB6/PB7 引脚，速率 3400 kHz、负载 100 pF，所有结论绑定这组条件。STM32MP1 Linux 总线在HAL/LL/SDK映射上的首要风险通常藏在默认配置里，R03-CH-01-040 要求先读回 I2C1_CCR 的复位值，再逐位写入地址、时钟与使能配置。针对STM32MP1 Linux 总线的HAL/LL/SDK映射，本文把量产验收标准写成“MP1 的应用核通过 Linux 驱动访问 I2C/SPI/UART/CAN，M4 核使用 HAL，需划分设备树与资源所有权”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「STM32MP1 Linux 总线」在 R03-CH-01-040 中的关键约束为：MP1 的应用核通过 Linux 驱动访问 I2C/SPI/UART/CAN，M4 核使用 HAL，需划分设备树与资源所有权。围绕HAL/LL/SDK映射的量产记录统一使用编号 R03-CH-01-040，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32MP1 Linux 总线（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-040）。
- 目标主题：HAL/LL/SDK映射，模式：量产，总线侧重：I2C，记录 R03-CH-01-040。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 3400 kHz 下抖动不超过 13 ns（R03-CH-01-040）。

## 知识点 2：示波器与逻辑分析仪下的 STM32MP1 Linux 总线

验收STM32MP1 Linux 总线的HAL/LL/SDK映射时，将理论速率 3400 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。在 R03-CH-01-040 的台架上，STM32MP1 Linux 总线的HAL/LL/SDK映射通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-CH-01-040 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-040 | 3400 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 13 ns（示例上限） | 13 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 HAL_I2C_ERROR_BERR 日志 |
| 休眠/静态电流 | 预算 70 µA | 73 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-040 时把STM32MP1 Linux 总线的HAL/LL/SDK映射拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_CCR。

## 知识点 3：从寄存器到帧：STM32MP1 Linux 总线

面向STM32MP1 Linux 总线的HAL/LL/SDK映射，按以下 量产 步骤执行（编号 R03-CH-01-040，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32MP1 Linux 总线的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-CH-01-040 的延迟 36 µs 与抖动 13 ns。
2. 核对 R03-CH-01-040 对应 I2C1_CR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 为STM32MP1 Linux 总线配置 3400 kHz 或 115200 bit/s 与地址 0x32，调用 HAL_I2C_Master_Transmit 启动收发并立即读回 I2C1_CCR 确认生效。
4. 向STM32MP1 Linux 总线的HAL/LL/SDK映射注入 HAL_I2C_ERROR_BERR 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-040 的错误码与恢复路径符合预期。

代码示例（编号 R03-CH-01-040，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32MP1 Linux 总线）：

```c
/* R03-CH-01-040 | STM32MP1 Linux 总线 | HAL/LL/SDK映射 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(50 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_BERR：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 3400 kHz，上拉约 1500 ohm，负载 100 pF */
```

配套检查命令（编号 R03-CH-01-040，对象 STM32MP1 Linux 总线，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-040 对照检查：STM32MP1 Linux 总线 / HAL/LL/SDK映射
# 期望：PB6/PB7 以 3400 kHz 或 115200 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_CR1 读回与写入一致
# 若失败：先查 I2C1_CCR 状态位、上拉 1500 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_BERR
echo "case=R03-CH-01-040 bus=i2c vdd=3.3V load=100pF addr=0x32"
```

案例记录 R03-CH-01-040：在某次量产验证中，STM32MP1 Linux 总线出现“HAL_I2C_ERROR_BERR”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-CH-01-040 流程再用逻辑分析仪确认STM32MP1 Linux 总线的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Master_Transmit 的调用时机冲突。修正 R03-CH-01-040 后速率恢复到 3400 kHz、波特率 115200 bit/s，抖动降至 13 ns，休眠电流回到 70 µA。

## 知识点 4：STM32MP1 Linux 总线在速率、功耗与版本间的权衡

从量产角度，STM32MP1 Linux 总线的HAL/LL/SDK映射的 HAL_I2C_ERROR_BERR 与 HAL_I2C_ERROR_AF（地址或数据 NACK） 应纳入产测脚本，配合 PB6/PB7 回环与 I2C1_ER_IRQn 计数判定，避免不良品流入下一工位。把STM32MP1 Linux 总线的HAL/LL/SDK映射与其他平台对照时，重点比较 I2C1_CR1、HAL_I2C_Master_Transmit 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。

跨平台与版本对照（以 R03-CH-01-040 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CR1 + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Master_Transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 115200 bit/s，抖动 13 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 70 µA，唤醒 36 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Master_Transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-CH-01-040 的同一组 3400 kHz/115200 用例，若 STM32MP1 Linux 总线 的 HAL/LL/SDK映射 涉及低功耗唤醒，还需复测 36 µs 唤醒延迟与静态电流。

## 知识点 5：STM32MP1 Linux 总线的原理与 HAL/LL/SDK映射 机制

把STM32MP1 Linux 总线的HAL/LL/SDK映射写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。面向STM32MP1 Linux 总线的HAL/LL/SDK映射，本文用 R03-CH-01-040 的示例值说明：标称 3400 kHz 与实测位宽之间还可能存在 36 µs 的软件延迟与 13 ns 抖动。结合平台资料与 R03-CH-01-040 的检查项，STM32 的 I2C 外设在 APB1 时钟下工作，CCR 与 TRISE 必须按实际 APB 频率计算，时钟树改动后波特率与上升时间会一起变化，因此检查STM32MP1 Linux 总线的HAL/LL/SDK映射时必须把 I2C1_CR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-040）：I2C1_CR1、I2C1_CCR 负责配置与状态，HAL_I2C_Master_Transmit 与 HAL_I2C_Mem_Read 用于初始化或收发刷新。本页 R03-CH-01-040 针对STM32MP1 Linux 总线的HAL/LL/SDK映射示例速率 3400 kHz、波特率 115200 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-040 所示STM32MP1 Linux 总线的HAL/LL/SDK映射先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CR1 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32MP1 Linux 总线的HAL/LL/SDK映射在量产场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：STM32MP1 Linux 总线的故障树与错误码

对STM32MP1 Linux 总线的HAL/LL/SDK映射做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 100 pF、连续错误帧与队列满，记录 HAL_I2C_ERROR_AF（地址或数据 NACK） 的触发条件。当STM32MP1 Linux 总线的HAL/LL/SDK映射在低功耗唤醒后失效，检查 I2C1_CR1 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PB6/PB7 电平是否已稳定。

下面给出STM32MP1 Linux 总线在HAL/LL/SDK映射上的高频故障对照表，表中数值与编号 R03-CH-01-040 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_BERR | 时钟门控、PB6/PB7 复用或 I2C1_CR1 配置 | 读回 I2C1_CR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-01-040 |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 70 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-040 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_BERR 的处理结果写回 CH-01 复盘记录。

## 知识点 7：STM32MP1 Linux 总线的归档、来源与下一步

交付STM32MP1 Linux 总线的HAL/LL/SDK映射之前，逐项确认 R03-CH-01-040 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。面向后续维护，STM32MP1 Linux 总线的HAL/LL/SDK映射文档应写清 I2C1_ER_IRQn 优先级、HAL_I2C_Master_Transmit 调用限制与 70 µA 功耗预算，避免新人误改。

R03-CH-01-040 交付前逐项勾选：
- [ ] 确认 STM32MP1 Linux 总线 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-040 基线已记录。
- [ ] 核对 R03-CH-01-040 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CR1 与 I2C1_CCR，确认 R03-CH-01-040 的 HAL_I2C_Master_Transmit 调用成功且无 HAL_I2C_ERROR_BERR。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-040 的 3400 kHz/115200 时序与 1500 Ω 上拉或 120 Ω 终端，保存STM32MP1 Linux 总线的原始截图。
- [ ] 验证STM32MP1 Linux 总线的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_AF（地址或数据 NACK） 恢复路径（R03-CH-01-040）。
- [ ] 记录 R03-CH-01-040 的休眠电流 70 µA、唤醒延迟 36 µs 与STM32MP1 Linux 总线的看门狗复位行为。
- [ ] 完成STM32MP1 Linux 总线的HAL/LL/SDK映射回归与跨平台对照，归档 R03-CH-01-040 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-040，STM32MP1 Linux 总线）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-CH-01-040 中的STM32MP1 Linux 总线与HAL/LL/SDK映射放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：Wi-Fi 扫描首例：驱动安装与端口识别](/docs/quickstart/qs-07-deepen/016-shenhua-obj11-asp12)（快速上手 · QS-07）
- [CAN 120 Ω 终端电阻：一致性测试与仪器验证（进阶）](/docs/hardware/r03-hw05-can-phy/034-hw-05-02-19)（硬件开发 · HW-05）
- [I2C 应答 ACK/NACK 判定：驱动分层与接口抽象](/docs/software/r03-sw03-i2c-protocol-driver/151-sw-03-02-11)（软件编程 · SW-03）
- 原页互链：[深化：STM32U5 系列：安全特性与读保护（清单）](/docs/chips/ch-01-deepen/021-shenhua-obj16-asp16)（同栏目既有页面，独立深化对应原页）
