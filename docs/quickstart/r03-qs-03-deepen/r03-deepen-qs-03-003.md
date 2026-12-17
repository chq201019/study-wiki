---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/005-shenhua-obj03-asp18.md
deepened_in: 第2层R03
description: FDCAN 经典 CAN 首例的吞吐与延迟测量：面向 QS-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：FDCAN 经典 CAN 首例：吞吐与延迟测量（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：FDCAN 经典 CAN 首例：吞吐与延迟测量（验收）

> 结论先行：本文面向 **FDCAN 经典 CAN 首例** 的 **吞吐与延迟测量**，以 R03-QS-03-003 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例、时钟配置与 SWD 调试」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-QS-03-003。

## 知识点 1：吞吐与延迟测量落点：FDCAN 经典 CAN 首例的判定口径

围绕FDCAN 经典 CAN 首例开展吞吐与延迟测量时，R03-QS-03-003 采用 STM32Cube/HAL 与 STM32 系列 平台、5.0 V 供电与 PA11/PA12 引脚，速率 1000 kHz、负载 80 pF，所有结论绑定这组条件。FDCAN 经典 CAN 首例在吞吐与延迟测量上的首要风险通常藏在默认配置里，R03-QS-03-003 要求先读回 FDCAN_NBTP 的复位值，再逐位写入地址、时钟与使能配置。处理FDCAN 经典 CAN 首例的吞吐与延迟测量时，R03-QS-03-003 不使用“应该能通”这类判断，而是给出上拉 3300 Ω、终端 120 Ω、1000 kHz 与 80 pF 等量化记录。

对象「FDCAN 经典 CAN 首例」在 R03-QS-03-003 中的关键约束为：配置 FDCAN 位定时 500 kbit/s、过滤器与收发缓冲，调用 HAL_FDCAN_Start 并发送/接收标准帧。围绕吞吐与延迟测量的验收记录统一使用编号 R03-QS-03-003，便于与 QS-03 同批次页面交叉核对。

- 适用对象：FDCAN 经典 CAN 首例（QS-03，通信总线I2C/SPI/UART/CAN，记录 R03-QS-03-003）。
- 目标主题：吞吐与延迟测量，模式：验收，总线侧重：CAN，记录 R03-QS-03-003。
- 验收判据：PA11/PA12 波形与协议帧正确、FDCAN1_IT0_IRQn 计数可复现、速率 1000 kHz 下抖动不超过 12 ns（R03-QS-03-003）。

## 知识点 2：异常定位：吞吐与延迟测量 常见失败模式

如果FDCAN 经典 CAN 首例的吞吐与延迟测量测量值漂移，先排除探头地线与 5.0 V 纹波，再检查 FDCAN_NBTP 的时钟源与分频配置是否被其他代码改写。当FDCAN 经典 CAN 首例的吞吐与延迟测量在低功耗唤醒后失效，检查 FDCAN_RXF0S 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PA11/PA12 电平是否已稳定。

下面给出FDCAN 经典 CAN 首例在吞吐与延迟测量上的高频故障对照表，表中数值与编号 R03-QS-03-003 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| FDCAN Bus-Off | 时钟门控、PA11/PA12 复用或 FDCAN_RXF0S 配置 | 读回 FDCAN_RXF0S，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-03-003 |
| FDCAN Bus-Off | 标志未清、FDCAN1_IT0_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 791 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-03-003 至少覆盖 5.0 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 FDCAN Bus-Off 的处理结果写回 QS-03 复盘记录。

## 知识点 3：FDCAN 经典 CAN 首例的归档、来源与下一步

对FDCAN 经典 CAN 首例的吞吐与延迟测量给出放行结论前，确认 配置 FDCAN 位定时 500 kbit/s、过滤器与收发缓冲，调用 HAL_FDCAN_Start 并发送/接收标准帧 已被测试覆盖，且 FDCAN Bus-Off 与 FDCAN Bus-Off 均有可执行的恢复步骤。归档FDCAN 经典 CAN 首例的吞吐与延迟测量时，保留源码版本、FDCAN_RXF0S 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R03-QS-03-003 交付前逐项勾选：
- [ ] 确认 FDCAN 经典 CAN 首例 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-QS-03-003 基线已记录。
- [ ] 核对 R03-QS-03-003 的 PA11/PA12 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 FDCAN_RXF0S 与 FDCAN_NBTP，确认 R03-QS-03-003 的 HAL_FDCAN_Start 调用成功且无 FDCAN Bus-Off。
- [ ] 示波器/逻辑分析仪实测 R03-QS-03-003 的 1000 kHz/115200 时序与 3300 Ω 上拉或 120 Ω 终端，保存FDCAN 经典 CAN 首例的原始截图。
- [ ] 验证FDCAN 经典 CAN 首例的 FDCAN1_IT0_IRQn 触发次数、边界输入与 FDCAN Bus-Off 恢复路径（R03-QS-03-003）。
- [ ] 记录 R03-QS-03-003 的休眠电流 791 µA、唤醒延迟 71 µs 与FDCAN 经典 CAN 首例的看门狗复位行为。
- [ ] 完成FDCAN 经典 CAN 首例的吞吐与延迟测量回归与跨平台对照，归档 R03-QS-03-003 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-03-003，FDCAN 经典 CAN 首例）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-QS-03-003：在某次验收验证中，FDCAN 经典 CAN 首例出现“FDCAN Bus-Off”。现场先测量 5.0 V 供电与 PA11/PA12 对地阻抗，按 R03-QS-03-003 流程再用逻辑分析仪确认FDCAN 经典 CAN 首例的 FDCAN1_IT0_IRQn 是否有边沿或错误帧，随后读回 FDCAN_RXF0S 发现目标位未生效，原因是初始化顺序与 HAL_FDCAN_Start 的调用时机冲突。修正 R03-QS-03-003 后速率恢复到 1000 kHz、波特率 115200 bit/s，抖动降至 12 ns，休眠电流回到 791 µA。

## 知识点 4：测量记录：吞吐与延迟测量 在 FDCAN 经典 CAN 首例 上的表现

对FDCAN 经典 CAN 首例的吞吐与延迟测量进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 12 ns 或出现丢帧，先检查 FDCAN_RXF0S 与 FDCAN1_IT0_IRQn 抢占。测量FDCAN 经典 CAN 首例的吞吐与延迟测量之前先校准示波器探头并检查接地弹簧，R03-QS-03-003 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-QS-03-003 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-03-003 | 1000 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 12 ns（示例上限） | 12 ns（FDCAN1_IT0_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 FDCAN Bus-Off 日志 |
| 休眠/静态电流 | 预算 791 µA | 795 µA | 核对收发器与上拉漏电 |

判定 R03-QS-03-003 时把FDCAN 经典 CAN 首例的吞吐与延迟测量拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA11/PA12 波形正常但 FDCAN1_IT0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 FDCAN_NBTP。

## 知识点 5：FDCAN 经典 CAN 首例的跨平台对照与版本差异

把FDCAN 经典 CAN 首例的吞吐与延迟测量与其他平台对照时，重点比较 FDCAN_RXF0S、HAL_FDCAN_Start 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。比较FDCAN 经典 CAN 首例的吞吐与延迟测量的两种配置时，把 1000 kHz、终端 120 Ω 与 12 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-QS-03-003 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | FDCAN_RXF0S + FDCAN1_IT0_IRQn | 软件轮询或另一平台 HAL_FDCAN_Start | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 115200 bit/s，抖动 12 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 791 µA，唤醒 71 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_FDCAN_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA11/PA12 后，重新执行 R03-QS-03-003 的同一组 1000 kHz/115200 用例，若 FDCAN 经典 CAN 首例 的 吞吐与延迟测量 涉及低功耗唤醒，还需复测 71 µs 唤醒延迟与静态电流。

## 知识点 6：FDCAN 经典 CAN 首例的原理与 吞吐与延迟测量 机制

STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时 因而在调试FDCAN 经典 CAN 首例的吞吐与延迟测量时，FDCAN1_IT0_IRQn 的标志清除顺序与临界区长度比单次读写结果更值得记录。在 STM32Cube/HAL 与 STM32 系列 的 R03-QS-03-003 记录中，吞吐与延迟测量对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R03-QS-03-003 的检查项，STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时，因此检查FDCAN 经典 CAN 首例的吞吐与延迟测量时必须把 FDCAN_RXF0S 读回值与外部 PA11/PA12 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-03-003）：FDCAN_RXF0S、FDCAN_NBTP 负责配置与状态，HAL_FDCAN_Start 与 HAL_FDCAN_Start 用于初始化或收发刷新。本页 R03-QS-03-003 针对FDCAN 经典 CAN 首例的吞吐与延迟测量示例速率 1000 kHz、波特率 115200 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-03-003 所示FDCAN 经典 CAN 首例的吞吐与延迟测量先由 PA11/PA12 完成电平转换或复用选择，再由 FDCAN_RXF0S 采样或移位，最终触发 FDCAN1_IT0_IRQn 或置状态标志。若FDCAN 经典 CAN 首例的吞吐与延迟测量在验收场景遇到长线或高阻节点，应在 PA11/PA12 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：FDCAN 经典 CAN 首例的接线、配置与代码

面向FDCAN 经典 CAN 首例的吞吐与延迟测量，按以下 验收 步骤执行（编号 R03-QS-03-003，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-QS-03-003 的 QS-03 基线，先做 PA11/PA12 最小扫描或回环验证。
2. 保存 R03-QS-03-003 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新FDCAN 经典 CAN 首例的跨栏目链接。
3. 向FDCAN 经典 CAN 首例的吞吐与延迟测量注入 FDCAN Bus-Off 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-03-003 的错误码与恢复路径符合预期。
4. 核对 R03-QS-03-003 对应 FDCAN_RXF0S 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-QS-03-003，平台 STM32Cube/HAL 与 STM32 系列，对象 FDCAN 经典 CAN 首例）：

```c
/* R03-QS-03-003 | FDCAN 经典 CAN 首例 | 吞吐与延迟测量 | PA11/PA12 */
FDCAN_TxHeaderTypeDef tx = {0};
tx.Identifier = 0x026; tx.IdType = FDCAN_STANDARD_ID;
tx.TxFrameType = FDCAN_DATA_FRAME; tx.DataLength = FDCAN_DLC_BYTES_8;
uint8_t data[8] = {1,2,3,4,5,6,7,8};
HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &tx, data);
/* 仲裁段 100 kbit/s，终端 120 ohm，检查 FDCAN Bus-Off */
```

配套检查命令（编号 R03-QS-03-003，对象 FDCAN 经典 CAN 首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-03-003 对照检查：FDCAN 经典 CAN 首例 / 吞吐与延迟测量
# 期望：PA11/PA12 以 1000 kHz 或 115200 bit/s 通信，FDCAN1_IT0_IRQn 正常触发，FDCAN_RXF0S 读回与写入一致
# 若失败：先查 FDCAN_NBTP 状态位、上拉 3300 ohm/终端 120 ohm、共地与 FDCAN Bus-Off
echo "case=R03-QS-03-003 bus=can vdd=5.0V load=80pF addr=0x26"
```

## 交叉链接

以下链接用于把 R03-QS-03-003 中的FDCAN 经典 CAN 首例与吞吐与延迟测量放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32F1 USART 与 CAN：寄存器位域与初始化顺序（面试）](/docs/chips/r03-ch01-stm32-bus/037-ch-01-03-04)（芯片专栏 · CH-01）
- [UART GPS 模块接线：ESD/TVS与浪涌保护（量产）](/docs/hardware/r03-hw07-bus-module-wiring/022-hw-07-05-11)（硬件开发 · HW-07）
- [RTIC 资源仲裁：总线仲裁与多主处理（量产）](/docs/software/r03-sw02-rust-bus-embedded-hal/036-sw-02-07-09)（软件编程 · SW-02）
- 原页互链：[深化：时钟树配置：进阶路线与下一步（对照）](/docs/quickstart/qs-03-deepen/005-shenhua-obj03-asp18)（同栏目既有页面，独立深化对应原页）
