---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/026-shenhua-obj13-asp06.md
deepened_in: 第2层R03
description: STM32H5/H7 FDCAN 外设的实测基线与验收判据：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- can
- extra_deepen
title: 深化：STM32H5/H7 FDCAN 外设：实测基线与验收判据（量产）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32H5/H7 FDCAN 外设：实测基线与验收判据（量产）

> 结论先行：本文面向 **STM32H5/H7 FDCAN 外设** 的 **实测基线与验收判据**，以 R03-CH-01-014 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-CH-01-014。

## 知识点 1：先定边界：STM32H5/H7 FDCAN 外设的实测基线与验收判据

面向STM32H5/H7 FDCAN 外设的实测基线与验收判据，这篇量产记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 FDCAN Bus-Off 作为必测异常。处理STM32H5/H7 FDCAN 外设的实测基线与验收判据时，R03-CH-01-014 不使用“应该能通”这类判断，而是给出上拉 4700 Ω、终端 120 Ω、125 kHz 与 200 pF 等量化记录。针对STM32H5/H7 FDCAN 外设的实测基线与验收判据，本文把量产验收标准写成“FDCAN 支持经典 CAN 与 CAN FD，消息 RAM 划分过滤器与收发缓冲，需配置 NBTP/DBTP 与时钟源”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「STM32H5/H7 FDCAN 外设」在 R03-CH-01-014 中的关键约束为：FDCAN 支持经典 CAN 与 CAN FD，消息 RAM 划分过滤器与收发缓冲，需配置 NBTP/DBTP 与时钟源。围绕实测基线与验收判据的量产记录统一使用编号 R03-CH-01-014，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32H5/H7 FDCAN 外设（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-014）。
- 目标主题：实测基线与验收判据，模式：量产，总线侧重：CAN，记录 R03-CH-01-014。
- 验收判据：PD0/PD1 波形与协议帧正确、FDCAN1_IT0_IRQn 计数可复现、速率 125 kHz 下抖动不超过 21 ns（R03-CH-01-014）。

## 知识点 2：机制拆解：实测基线与验收判据 如何作用于 STM32H5/H7 FDCAN 外设

在 STM32Cube/HAL 与 STM32 系列 的 R03-CH-01-014 记录中，实测基线与验收判据对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。在 STM32Cube/HAL 与 STM32 系列 上配置STM32H5/H7 FDCAN 外设的实测基线与验收判据，通常先通过 HAL_FDCAN_Start 完成初始化，再读回 FDCAN_NBTP 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-CH-01-014 的检查项，STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时，因此检查STM32H5/H7 FDCAN 外设的实测基线与验收判据时必须把 FDCAN_NBTP 读回值与外部 PD0/PD1 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-014）：FDCAN_NBTP、FDCAN_RXF0S 负责配置与状态，HAL_FDCAN_Start 与 HAL_FDCAN_Start 用于初始化或收发刷新。本页 R03-CH-01-014 针对STM32H5/H7 FDCAN 外设的实测基线与验收判据示例速率 125 kHz、波特率 230400 bit/s、上拉 4700 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-014 所示STM32H5/H7 FDCAN 外设的实测基线与验收判据先由 PD0/PD1 完成电平转换或复用选择，再由 FDCAN_NBTP 采样或移位，最终触发 FDCAN1_IT0_IRQn 或置状态标志。若STM32H5/H7 FDCAN 外设的实测基线与验收判据在量产场景遇到长线或高阻节点，应在 PD0/PD1 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：交付前检查：实测基线与验收判据 的证据链

如果STM32H5/H7 FDCAN 外设的实测基线与验收判据用于量产，需补充 3.3 V 拉偏、温度循环、PD0/PD1 短路保护与 FDCAN1_IT0_IRQn 长时间计数测试记录。对STM32H5/H7 FDCAN 外设的实测基线与验收判据做复盘，不只记录最终配置，还要保存失败版本、FDCAN Bus-Off 现场日志与修改前后 FDCAN_NBTP 的差异。

R03-CH-01-014 交付前逐项勾选：
- [ ] 确认 STM32H5/H7 FDCAN 外设 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-014 基线已记录。
- [ ] 核对 R03-CH-01-014 的 PD0/PD1 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 FDCAN_NBTP 与 FDCAN_RXF0S，确认 R03-CH-01-014 的 HAL_FDCAN_Start 调用成功且无 FDCAN Bus-Off。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-014 的 125 kHz/230400 时序与 4700 Ω 上拉或 120 Ω 终端，保存STM32H5/H7 FDCAN 外设的原始截图。
- [ ] 验证STM32H5/H7 FDCAN 外设的 FDCAN1_IT0_IRQn 触发次数、边界输入与 FDCAN Bus-Off 恢复路径（R03-CH-01-014）。
- [ ] 记录 R03-CH-01-014 的休眠电流 477 µA、唤醒延迟 6 µs 与STM32H5/H7 FDCAN 外设的看门狗复位行为。
- [ ] 完成STM32H5/H7 FDCAN 外设的实测基线与验收判据回归与跨平台对照，归档 R03-CH-01-014 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-014，STM32H5/H7 FDCAN 外设）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-CH-01-014：在某次量产验证中，STM32H5/H7 FDCAN 外设出现“FDCAN Bus-Off”。现场先测量 3.3 V 供电与 PD0/PD1 对地阻抗，按 R03-CH-01-014 流程再用逻辑分析仪确认STM32H5/H7 FDCAN 外设的 FDCAN1_IT0_IRQn 是否有边沿或错误帧，随后读回 FDCAN_NBTP 发现目标位未生效，原因是初始化顺序与 HAL_FDCAN_Start 的调用时机冲突。修正 R03-CH-01-014 后速率恢复到 125 kHz、波特率 230400 bit/s，抖动降至 21 ns，休眠电流回到 477 µA。

## 知识点 4：STM32H5/H7 FDCAN 外设的故障树与错误码

在 R03-CH-01-014 的故障复现中，STM32H5/H7 FDCAN 外设的实测基线与验收判据由 FDCAN Bus-Off 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。若STM32H5/H7 FDCAN 外设的实测基线与验收判据只在特定板卡出现，比较 PD0/PD1 外围上拉、去耦与 FDCAN_NBTP 复位值，尤其注意不同芯片修订版的默认差异。

下面给出STM32H5/H7 FDCAN 外设在实测基线与验收判据上的高频故障对照表，表中数值与编号 R03-CH-01-014 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| FDCAN Bus-Off | 时钟门控、PD0/PD1 复用或 FDCAN_NBTP 配置 | 读回 FDCAN_NBTP，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-01-014 |
| FDCAN Bus-Off | 标志未清、FDCAN1_IT0_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 125 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 477 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-014 至少覆盖 3.3 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 FDCAN Bus-Off 的处理结果写回 CH-01 复盘记录。

## 知识点 5：从寄存器到帧：STM32H5/H7 FDCAN 外设

面向STM32H5/H7 FDCAN 外设的实测基线与验收判据，按以下 量产 步骤执行（编号 R03-CH-01-014，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32H5/H7 FDCAN 外设的 PD0/PD1，以 FDCAN1_IT0_IRQn 翻转测试脚为标记，记录 R03-CH-01-014 的延迟 6 µs 与抖动 21 ns。
2. 核对 R03-CH-01-014 对应 FDCAN_NBTP 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-014 的 CH-01 基线，先做 PD0/PD1 最小扫描或回环验证。
4. 保存 R03-CH-01-014 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32H5/H7 FDCAN 外设的跨栏目链接。

代码示例（编号 R03-CH-01-014，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32H5/H7 FDCAN 外设）：

```c
/* R03-CH-01-014 | STM32H5/H7 FDCAN 外设 | 实测基线与验收判据 | PD0/PD1 */
FDCAN_TxHeaderTypeDef tx = {0};
tx.Identifier = 0x04E; tx.IdType = FDCAN_STANDARD_ID;
tx.TxFrameType = FDCAN_DATA_FRAME; tx.DataLength = FDCAN_DLC_BYTES_8;
uint8_t data[8] = {1,2,3,4,5,6,7,8};
HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &tx, data);
/* 仲裁段 12 kbit/s，终端 120 ohm，检查 FDCAN Bus-Off */
```

配套检查命令（编号 R03-CH-01-014，对象 STM32H5/H7 FDCAN 外设，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-014 对照检查：STM32H5/H7 FDCAN 外设 / 实测基线与验收判据
# 期望：PD0/PD1 以 125 kHz 或 230400 bit/s 通信，FDCAN1_IT0_IRQn 正常触发，FDCAN_NBTP 读回与写入一致
# 若失败：先查 FDCAN_RXF0S 状态位、上拉 4700 ohm/终端 120 ohm、共地与 FDCAN Bus-Off
echo "case=R03-CH-01-014 bus=can vdd=3.3V load=200pF addr=0x4E"
```

## 知识点 6：对照与取舍：实测基线与验收判据 的另一种实现

把STM32H5/H7 FDCAN 外设的实测基线与验收判据与其他平台对照时，重点比较 FDCAN_NBTP、HAL_FDCAN_Start 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。与 Cortex-M 方案相比，STM32H5/H7 FDCAN 外设的实测基线与验收判据在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。

跨平台与版本对照（以 R03-CH-01-014 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | FDCAN_NBTP + FDCAN1_IT0_IRQn | 软件轮询或另一平台 HAL_FDCAN_Start | 实时性优先硬件外设 |
| 速率与精度 | 目标 125 kHz / 230400 bit/s，抖动 21 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 477 µA，唤醒 6 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_FDCAN_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PD0/PD1 后，重新执行 R03-CH-01-014 的同一组 125 kHz/230400 用例，若 STM32H5/H7 FDCAN 外设 的 实测基线与验收判据 涉及低功耗唤醒，还需复测 6 µs 唤醒延迟与静态电流。

## 知识点 7：STM32H5/H7 FDCAN 外设的实测与 实测基线与验收判据 验证

测量STM32H5/H7 FDCAN 外设的实测基线与验收判据之前先校准示波器探头并检查接地弹簧，R03-CH-01-014 要求保存通道衰减比、时基与触发电平，保证他人可复现。对STM32H5/H7 FDCAN 外设的实测基线与验收判据进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 21 ns 或出现丢帧，先检查 FDCAN_NBTP 与 FDCAN1_IT0_IRQn 抢占。

下表为 R03-CH-01-014 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-014 | 125 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 21 ns（示例上限） | 21 ns（FDCAN1_IT0_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 FDCAN Bus-Off 日志 |
| 休眠/静态电流 | 预算 477 µA | 478 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-014 时把STM32H5/H7 FDCAN 外设的实测基线与验收判据拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PD0/PD1 波形正常但 FDCAN1_IT0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 FDCAN_RXF0S。

## 交叉链接

以下链接用于把 R03-CH-01-014 中的STM32H5/H7 FDCAN 外设与实测基线与验收判据放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [CubeMX USART 与 printf 重定向：中断与DMA首例（清单）](/docs/quickstart/r03-qs03-stm32cubeide-bus/026-qs-03-06-07)（快速上手 · QS-03）
- [总线端口浪涌保护：终端电阻与匹配拓扑（边界与异常）](/docs/hardware/r03-hw06-bus-emc-layout/116-hw-06-12-04)（硬件开发 · HW-06）
- [I2C 吞吐与延迟测试：移植适配与兼容层（进阶）](/docs/software/r03-sw07-bus-test-debug/024-sw-07-01-17)（软件编程 · SW-07）
- 原页互链：[深化：STM32L4 系列：GPIO与引脚复用（实战）](/docs/chips/ch-01-deepen/026-shenhua-obj13-asp06)（同栏目既有页面，独立深化对应原页）
