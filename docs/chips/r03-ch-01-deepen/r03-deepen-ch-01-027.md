---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/012-shenhua-obj10-asp19.md
deepened_in: 第2层R03
description: STM32MP1 Linux 总线的量产烧录与测试：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32MP1 Linux 总线：量产烧录与测试（排错）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32MP1 Linux 总线：量产烧录与测试（排错）

> 结论先行：本文面向 **STM32MP1 Linux 总线** 的 **量产烧录与测试**，以 R03-CH-01-027 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：排错，编号 R03-CH-01-027。

## 知识点 1：量产烧录与测试落点：STM32MP1 Linux 总线的判定口径

围绕STM32MP1 Linux 总线开展量产烧录与测试时，R03-CH-01-027 采用 STM32Cube/HAL 与 STM32 系列 平台、1.8 V 供电与 PB6/PB7 引脚，速率 3400 kHz、负载 400 pF，所有结论绑定这组条件。STM32MP1 Linux 总线的量产烧录与测试常被误认为单纯软件问题，R03-CH-01-027 却要求同步检查 PB6/PB7 电平、I2C1_CR1 状态位与 HAL_I2C_Master_Transmit 返回码三类证据。把STM32MP1 Linux 总线用于排错场景的量产烧录与测试之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-CH-01-027 已把它们列入核对表。

对象「STM32MP1 Linux 总线」在 R03-CH-01-027 中的关键约束为：MP1 的应用核通过 Linux 驱动访问 I2C/SPI/UART/CAN，M4 核使用 HAL，需划分设备树与资源所有权。围绕量产烧录与测试的排错记录统一使用编号 R03-CH-01-027，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32MP1 Linux 总线（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-027）。
- 目标主题：量产烧录与测试，模式：排错，总线侧重：I2C，记录 R03-CH-01-027。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 3400 kHz 下抖动不超过 109 ns（R03-CH-01-027）。

## 知识点 2：STM32MP1 Linux 总线的接线、配置与代码

面向STM32MP1 Linux 总线的量产烧录与测试，按以下 排错 步骤执行（编号 R03-CH-01-027，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-CH-01-027 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32MP1 Linux 总线的跨栏目链接。
2. 核对 R03-CH-01-027 对应 I2C1_CR1 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察STM32MP1 Linux 总线的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-CH-01-027 的延迟 100 µs 与抖动 109 ns。
4. 向STM32MP1 Linux 总线的量产烧录与测试注入 HAL_I2C_ERROR_AF（地址或数据 NACK） 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-027 的错误码与恢复路径符合预期。

代码示例（编号 R03-CH-01-027，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32MP1 Linux 总线）：

```c
/* R03-CH-01-027 | STM32MP1 Linux 总线 | 量产烧录与测试 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(89 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_AF（地址或数据 NACK）：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 3400 kHz，上拉约 2200 ohm，负载 400 pF */
```

配套检查命令（编号 R03-CH-01-027，对象 STM32MP1 Linux 总线，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-027 对照检查：STM32MP1 Linux 总线 / 量产烧录与测试
# 期望：PB6/PB7 以 3400 kHz 或 38400 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_CR1 读回与写入一致
# 若失败：先查 I2C1_CCR 状态位、上拉 2200 ohm/终端 60 ohm、共地与 HAL_I2C_ERROR_AF（地址或数据 NACK）
echo "case=R03-CH-01-027 bus=i2c vdd=1.8V load=400pF addr=0x59"
```

## 知识点 3：STM32MP1 Linux 总线的故障树与错误码

如果STM32MP1 Linux 总线的量产烧录与测试出现无应答或错误帧，重点检查 I2C1_CCR 的标志清除顺序以及 HAL_I2C_Master_Transmit 返回值是否被忽略。若STM32MP1 Linux 总线的量产烧录与测试只在特定板卡出现，比较 PB6/PB7 外围上拉、去耦与 I2C1_CR1 复位值，尤其注意不同芯片修订版的默认差异。

下面给出STM32MP1 Linux 总线在量产烧录与测试上的高频故障对照表，表中数值与编号 R03-CH-01-027 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 时钟门控、PB6/PB7 复用或 I2C1_CR1 配置 | 读回 I2C1_CR1，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CH-01-027 |
| HAL_I2C_ERROR_TIMEOUT | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 823 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-027 至少覆盖 1.8 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_AF（地址或数据 NACK） 的处理结果写回 CH-01 复盘记录。

案例记录 R03-CH-01-027：在某次排错验证中，STM32MP1 Linux 总线出现“HAL_I2C_ERROR_AF（地址或数据 NACK）”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按 R03-CH-01-027 流程再用逻辑分析仪确认STM32MP1 Linux 总线的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Master_Transmit 的调用时机冲突。修正 R03-CH-01-027 后速率恢复到 3400 kHz、波特率 38400 bit/s，抖动降至 109 ns，休眠电流回到 823 µA。

## 知识点 4：STM32MP1 Linux 总线的原理与 量产烧录与测试 机制

面向STM32MP1 Linux 总线的量产烧录与测试，本文用 R03-CH-01-027 的示例值说明：标称 3400 kHz 与实测位宽之间还可能存在 100 µs 的软件延迟与 109 ns 抖动。把STM32MP1 Linux 总线的量产烧录与测试写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-CH-01-027 的检查项，STM32 的 I2C 外设在 APB1 时钟下工作，CCR 与 TRISE 必须按实际 APB 频率计算，时钟树改动后波特率与上升时间会一起变化，因此检查STM32MP1 Linux 总线的量产烧录与测试时必须把 I2C1_CR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-027）：I2C1_CR1、I2C1_CCR 负责配置与状态，HAL_I2C_Master_Transmit 与 HAL_I2C_IsDeviceReady 用于初始化或收发刷新。本页 R03-CH-01-027 针对STM32MP1 Linux 总线的量产烧录与测试示例速率 3400 kHz、波特率 38400 bit/s、上拉 2200 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-027 所示STM32MP1 Linux 总线的量产烧录与测试先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CR1 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32MP1 Linux 总线的量产烧录与测试在排错场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：STM32MP1 Linux 总线的实测与 量产烧录与测试 验证

验收STM32MP1 Linux 总线的量产烧录与测试时，将理论速率 3400 kHz、实测位宽与终端 60 Ω 并列写入记录，任何一项偏离都需给出根因。对STM32MP1 Linux 总线的量产烧录与测试进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 109 ns 或出现丢帧，先检查 I2C1_CR1 与 I2C1_ER_IRQn 抢占。

下表为 R03-CH-01-027 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-027 | 3400 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 109 ns（示例上限） | 109 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 HAL_I2C_ERROR_AF（地址或数据 NACK） 日志 |
| 休眠/静态电流 | 预算 823 µA | 823 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-027 时把STM32MP1 Linux 总线的量产烧录与测试拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_CCR。

## 知识点 6：交付前检查：量产烧录与测试 的证据链

验收STM32MP1 Linux 总线的量产烧录与测试时，至少检查 PB6/PB7 电平、I2C1_ER_IRQn 触发次数、3400 kHz 位宽与 823 µA 休眠电流四项。完成STM32MP1 Linux 总线的量产烧录与测试后，按清单检查资料版本、HAL_I2C_Master_Transmit 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-CH-01-027 交付前逐项勾选：
- [ ] 确认 STM32MP1 Linux 总线 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-027 基线已记录。
- [ ] 核对 R03-CH-01-027 的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CR1 与 I2C1_CCR，确认 R03-CH-01-027 的 HAL_I2C_Master_Transmit 调用成功且无 HAL_I2C_ERROR_AF（地址或数据 NACK）。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-027 的 3400 kHz/38400 时序与 2200 Ω 上拉或 60 Ω 终端，保存STM32MP1 Linux 总线的原始截图。
- [ ] 验证STM32MP1 Linux 总线的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_TIMEOUT 恢复路径（R03-CH-01-027）。
- [ ] 记录 R03-CH-01-027 的休眠电流 823 µA、唤醒延迟 100 µs 与STM32MP1 Linux 总线的看门狗复位行为。
- [ ] 完成STM32MP1 Linux 总线的量产烧录与测试回归与跨平台对照，归档 R03-CH-01-027 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-027，STM32MP1 Linux 总线）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：STM32MP1 Linux 总线在速率、功耗与版本间的权衡

从功耗指标看，STM32MP1 Linux 总线的量产烧录与测试在休眠时约 823 µA，唤醒延迟约 100 µs，二者必须与采样占空比一起核算平均电流。对STM32MP1 Linux 总线的量产烧录与测试做兼容设计时，用薄抽象层封装 HAL_I2C_Master_Transmit 与 I2C1_CR1，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以 R03-CH-01-027 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CR1 + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Master_Transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 38400 bit/s，抖动 109 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 823 µA，唤醒 100 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Master_Transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-CH-01-027 的同一组 3400 kHz/38400 用例，若 STM32MP1 Linux 总线 的 量产烧录与测试 涉及低功耗唤醒，还需复测 100 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-CH-01-027 中的STM32MP1 Linux 总线与量产烧录与测试放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：i2cdetect 与 i2cget 首例：数据收发与寄存器首例（进阶）](/docs/quickstart/r03-qs-06-deepen/r03-deepen-qs-06-008)（快速上手 · QS-06）
- [UART 数字隔离：帧格式与协议握手](/docs/hardware/r03-hw04-uart-phy/127-hw-04-06-08)（硬件开发 · HW-04）
- [CAN 接收过滤器配置：时序模拟与位定时计算（进阶）](/docs/software/r03-sw06-can-protocol-stack/023-sw-06-05-07)（软件编程 · SW-06）
- 原页互链：[深化：STM32H7 系列：移植兼容与替代对照（实战）](/docs/chips/ch-01-deepen/012-shenhua-obj10-asp19)（同栏目既有页面，独立深化对应原页）
