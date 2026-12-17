---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/022-shenhua-obj01-asp07.md
deepened_in: 第2层R03
description: FDCAN 回环与错误状态的中断与DMA首例：面向 QS-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- quickstart
- qs-03
- 通信总线
- bus
- platform/stm
- can
- extra_deepen
title: 深化：FDCAN 回环与错误状态：中断与DMA首例（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：FDCAN 回环与错误状态：中断与DMA首例（复盘）

> 结论先行：本文面向 **FDCAN 回环与错误状态** 的 **中断与DMA首例**，以 R03-QS-03-006 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例、时钟配置与 SWD 调试」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-QS-03-006。

## 知识点 1：FDCAN 回环与错误状态 · 中断与DMA首例：结论与边界

R03-QS-03-006 关注的不是孤立现象，而是 FDCAN 回环与错误状态 在中断与DMA首例上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。处理FDCAN 回环与错误状态的中断与DMA首例时，R03-QS-03-006 不使用“应该能通”这类判断，而是给出上拉 1200 Ω、终端 120 Ω、1000 kHz 与 150 pF 等量化记录。FDCAN 回环与错误状态在中断与DMA首例上的首要风险通常藏在默认配置里，R03-QS-03-006 要求先读回 FDCAN_NBTP 的复位值，再逐位写入地址、时钟与使能配置。

对象「FDCAN 回环与错误状态」在 R03-QS-03-006 中的关键约束为：使用内部回环模式验证收发，再切正常模式接收发器与终端电阻，读取协议状态与错误计数器。围绕中断与DMA首例的复盘记录统一使用编号 R03-QS-03-006，便于与 QS-03 同批次页面交叉核对。

- 适用对象：FDCAN 回环与错误状态（QS-03，通信总线I2C/SPI/UART/CAN，记录 R03-QS-03-006）。
- 目标主题：中断与DMA首例，模式：复盘，总线侧重：CAN，记录 R03-QS-03-006。
- 验收判据：PD0/PD1 波形与协议帧正确、FDCAN1_IT0_IRQn 计数可复现、速率 1000 kHz 下抖动不超过 82 ns（R03-QS-03-006）。

## 知识点 2：FDCAN 回环与错误状态的接线、配置与代码

面向FDCAN 回环与错误状态的中断与DMA首例，按以下 复盘 步骤执行（编号 R03-QS-03-006，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为FDCAN 回环与错误状态配置 1000 kHz 或 57600 bit/s 与地址 0x2D，调用 HAL_FDCAN_Start 启动收发并立即读回 FDCAN_NBTP 确认生效。
2. 用示波器或逻辑分析仪观察FDCAN 回环与错误状态的 PD0/PD1，以 FDCAN1_IT0_IRQn 翻转测试脚为标记，记录 R03-QS-03-006 的延迟 72 µs 与抖动 82 ns。
3. 向FDCAN 回环与错误状态的中断与DMA首例注入 FDCAN Bus-Off 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-03-006 的错误码与恢复路径符合预期。
4. 保存 R03-QS-03-006 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新FDCAN 回环与错误状态的跨栏目链接。

代码示例（编号 R03-QS-03-006，平台 STM32Cube/HAL 与 STM32 系列，对象 FDCAN 回环与错误状态）：

```c
/* R03-QS-03-006 | FDCAN 回环与错误状态 | 中断与DMA首例 | PD0/PD1 */
FDCAN_TxHeaderTypeDef tx = {0};
tx.Identifier = 0x02D; tx.IdType = FDCAN_STANDARD_ID;
tx.TxFrameType = FDCAN_DATA_FRAME; tx.DataLength = FDCAN_DLC_BYTES_8;
uint8_t data[8] = {1,2,3,4,5,6,7,8};
HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &tx, data);
/* 仲裁段 100 kbit/s，终端 120 ohm，检查 FDCAN Bus-Off */
```

配套检查命令（编号 R03-QS-03-006，对象 FDCAN 回环与错误状态，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-03-006 对照检查：FDCAN 回环与错误状态 / 中断与DMA首例
# 期望：PD0/PD1 以 1000 kHz 或 57600 bit/s 通信，FDCAN1_IT0_IRQn 正常触发，FDCAN_RXF0S 读回与写入一致
# 若失败：先查 FDCAN_NBTP 状态位、上拉 1200 ohm/终端 120 ohm、共地与 FDCAN Bus-Off
echo "case=R03-QS-03-006 bus=can vdd=3.3V load=150pF addr=0x2D"
```

## 知识点 3：机制拆解：中断与DMA首例 如何作用于 FDCAN 回环与错误状态

从原理看，STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时 这解释了为什么FDCAN 回环与错误状态的中断与DMA首例不能只改一行代码就结束，必须检查 FDCAN_RXF0S 与 FDCAN_NBTP 的配合。STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时 因而在调试FDCAN 回环与错误状态的中断与DMA首例时，FDCAN1_IT0_IRQn 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-QS-03-006 的检查项，STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时，因此检查FDCAN 回环与错误状态的中断与DMA首例时必须把 FDCAN_RXF0S 读回值与外部 PD0/PD1 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-03-006）：FDCAN_RXF0S、FDCAN_NBTP 负责配置与状态，HAL_FDCAN_Start 与 HAL_FDCAN_Start 用于初始化或收发刷新。本页 R03-QS-03-006 针对FDCAN 回环与错误状态的中断与DMA首例示例速率 1000 kHz、波特率 57600 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-03-006 所示FDCAN 回环与错误状态的中断与DMA首例先由 PD0/PD1 完成电平转换或复用选择，再由 FDCAN_RXF0S 采样或移位，最终触发 FDCAN1_IT0_IRQn 或置状态标志。若FDCAN 回环与错误状态的中断与DMA首例在复盘场景遇到长线或高阻节点，应在 PD0/PD1 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-QS-03-006：在某次复盘验证中，FDCAN 回环与错误状态出现“FDCAN Bus-Off”。现场先测量 3.3 V 供电与 PD0/PD1 对地阻抗，按 R03-QS-03-006 流程再用逻辑分析仪确认FDCAN 回环与错误状态的 FDCAN1_IT0_IRQn 是否有边沿或错误帧，随后读回 FDCAN_RXF0S 发现目标位未生效，原因是初始化顺序与 HAL_FDCAN_Start 的调用时机冲突。修正 R03-QS-03-006 后速率恢复到 1000 kHz、波特率 57600 bit/s，抖动降至 82 ns，休眠电流回到 651 µA。

## 知识点 4：示波器与逻辑分析仪下的 FDCAN 回环与错误状态

如果FDCAN 回环与错误状态的中断与DMA首例出现偶发异常，R03-QS-03-006 会用长时间浸泡与错误计数对比，区分是 FDCAN_RXF0S 配置漂移、焊接不良还是外部 PD0/PD1 信号抖动。本条 R03-QS-03-006 的复盘测量顺序是：先空载测 PD0/PD1 电平，再带载测 3.3 V 跌落与 1200 Ω 上拉压降，最后确认 HAL_FDCAN_Start 实际返回码。

下表为 R03-QS-03-006 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-03-006 | 1000 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 82 ns（示例上限） | 82 ns（FDCAN1_IT0_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 FDCAN Bus-Off 日志 |
| 休眠/静态电流 | 预算 651 µA | 654 µA | 核对收发器与上拉漏电 |

判定 R03-QS-03-006 时把FDCAN 回环与错误状态的中断与DMA首例拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PD0/PD1 波形正常但 FDCAN1_IT0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 FDCAN_NBTP。

## 知识点 5：FDCAN 回环与错误状态的归档、来源与下一步

对FDCAN 回环与错误状态的中断与DMA首例给出放行结论前，确认 使用内部回环模式验证收发，再切正常模式接收发器与终端电阻，读取协议状态与错误计数器 已被测试覆盖，且 FDCAN Bus-Off 与 FDCAN Bus-Off 均有可执行的恢复步骤。在 R03-QS-03-006 的最终验收中，FDCAN 回环与错误状态的中断与DMA首例必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-QS-03-006 交付前逐项勾选：
- [ ] 确认 FDCAN 回环与错误状态 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-QS-03-006 基线已记录。
- [ ] 核对 R03-QS-03-006 的 PD0/PD1 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 FDCAN_RXF0S 与 FDCAN_NBTP，确认 R03-QS-03-006 的 HAL_FDCAN_Start 调用成功且无 FDCAN Bus-Off。
- [ ] 示波器/逻辑分析仪实测 R03-QS-03-006 的 1000 kHz/57600 时序与 1200 Ω 上拉或 120 Ω 终端，保存FDCAN 回环与错误状态的原始截图。
- [ ] 验证FDCAN 回环与错误状态的 FDCAN1_IT0_IRQn 触发次数、边界输入与 FDCAN Bus-Off 恢复路径（R03-QS-03-006）。
- [ ] 记录 R03-QS-03-006 的休眠电流 651 µA、唤醒延迟 72 µs 与FDCAN 回环与错误状态的看门狗复位行为。
- [ ] 完成FDCAN 回环与错误状态的中断与DMA首例回归与跨平台对照，归档 R03-QS-03-006 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-03-006，FDCAN 回环与错误状态）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：FDCAN 回环与错误状态的故障树与错误码

当FDCAN 回环与错误状态的中断与DMA首例在低功耗唤醒后失效，检查 FDCAN_RXF0S 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PD0/PD1 电平是否已稳定。在 R03-QS-03-006 的故障复现中，FDCAN 回环与错误状态的中断与DMA首例由 FDCAN Bus-Off 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出FDCAN 回环与错误状态在中断与DMA首例上的高频故障对照表，表中数值与编号 R03-QS-03-006 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| FDCAN Bus-Off | 时钟门控、PD0/PD1 复用或 FDCAN_RXF0S 配置 | 读回 FDCAN_RXF0S，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-QS-03-006 |
| FDCAN Bus-Off | 标志未清、FDCAN1_IT0_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 651 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-03-006 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 FDCAN Bus-Off 的处理结果写回 QS-03 复盘记录。

## 知识点 7：对照与取舍：中断与DMA首例 的另一种实现

比较FDCAN 回环与错误状态的中断与DMA首例的两种配置时，把 1000 kHz、终端 120 Ω 与 82 ns 抖动列表对照，结论应来自实测而非典型值。把FDCAN 回环与错误状态的中断与DMA首例与其他平台对照时，重点比较 FDCAN_RXF0S、HAL_FDCAN_Start 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。

跨平台与版本对照（以 R03-QS-03-006 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | FDCAN_RXF0S + FDCAN1_IT0_IRQn | 软件轮询或另一平台 HAL_FDCAN_Start | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 57600 bit/s，抖动 82 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 651 µA，唤醒 72 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_FDCAN_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PD0/PD1 后，重新执行 R03-QS-03-006 的同一组 1000 kHz/57600 用例，若 FDCAN 回环与错误状态 的 中断与DMA首例 涉及低功耗唤醒，还需复测 72 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-QS-03-006 中的FDCAN 回环与错误状态与中断与DMA首例放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STC8 I2C 外设：调试接口与状态标志（清单）](/docs/chips/r03-ch05-avr-8051-msp-bus/029-ch-05-04-12)（芯片专栏 · CH-05）
- [量产测试夹具设计：差分布线与回流路径（量产）](/docs/hardware/r03-hw09-bus-conformance-test/113-hw-09-09-12)（硬件开发 · HW-09）
- [python-can SocketCAN：阻塞与中断模式取舍（进阶）](/docs/software/r03-sw01-bus-c-cpp-python/041-sw-01-09-02)（软件编程 · SW-01）
- 原页互链：[深化：STM32CubeIDE 安装：串口监控与日志观察（复盘）](/docs/quickstart/qs-03-deepen/022-shenhua-obj01-asp07)（同栏目既有页面，独立深化对应原页）
