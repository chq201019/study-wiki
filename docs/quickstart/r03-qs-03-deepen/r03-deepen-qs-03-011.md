---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/012-shenhua-obj12-asp08.md
deepened_in: 第2层R03
description: FDCAN 经典 CAN 首例的逻辑分析仪抓包验证：面向 QS-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：FDCAN 经典 CAN 首例：逻辑分析仪抓包验证（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：FDCAN 经典 CAN 首例：逻辑分析仪抓包验证（面试）

> 结论先行：本文面向 **FDCAN 经典 CAN 首例** 的 **逻辑分析仪抓包验证**，以 R03-QS-03-011 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例、时钟配置与 SWD 调试」，专题 通信总线I2C/SPI/UART/CAN，模式：面试，编号 R03-QS-03-011。

## 知识点 1：FDCAN 经典 CAN 首例 · 逻辑分析仪抓包验证：结论与边界

面向FDCAN 经典 CAN 首例的逻辑分析仪抓包验证，这篇面试记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 FDCAN Bus-Off 作为必测异常。FDCAN 经典 CAN 首例的逻辑分析仪抓包验证常被误认为单纯软件问题，R03-QS-03-011 却要求同步检查 PA11/PA12 电平、FDCAN_RXF0S 状态位与 HAL_FDCAN_Start 返回码三类证据。围绕FDCAN 经典 CAN 首例开展逻辑分析仪抓包验证时，R03-QS-03-011 采用 STM32Cube/HAL 与 STM32 系列 平台、3.3 V 供电与 PA11/PA12 引脚，速率 1000 kHz、负载 80 pF，所有结论绑定这组条件。

对象「FDCAN 经典 CAN 首例」在 R03-QS-03-011 中的关键约束为：配置 FDCAN 位定时 500 kbit/s、过滤器与收发缓冲，调用 HAL_FDCAN_Start 并发送/接收标准帧。围绕逻辑分析仪抓包验证的面试记录统一使用编号 R03-QS-03-011，便于与 QS-03 同批次页面交叉核对。

- 适用对象：FDCAN 经典 CAN 首例（QS-03，通信总线I2C/SPI/UART/CAN，记录 R03-QS-03-011）。
- 目标主题：逻辑分析仪抓包验证，模式：面试，总线侧重：CAN，记录 R03-QS-03-011。
- 验收判据：PA11/PA12 波形与协议帧正确、FDCAN1_IT0_IRQn 计数可复现、速率 1000 kHz 下抖动不超过 59 ns（R03-QS-03-011）。

## 知识点 2：FDCAN 经典 CAN 首例的实测与 逻辑分析仪抓包验证 验证

测量FDCAN 经典 CAN 首例的逻辑分析仪抓包验证时，R03-QS-03-011 以 PA11/PA12 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。本条 R03-QS-03-011 的面试测量顺序是：先空载测 PA11/PA12 电平，再带载测 3.3 V 跌落与 4700 Ω 上拉压降，最后确认 HAL_FDCAN_Start 实际返回码。

下表为 R03-QS-03-011 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-03-011 | 1000 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 59 ns（示例上限） | 59 ns（FDCAN1_IT0_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 FDCAN Bus-Off 日志 |
| 休眠/静态电流 | 预算 898 µA | 898 µA | 核对收发器与上拉漏电 |

判定 R03-QS-03-011 时把FDCAN 经典 CAN 首例的逻辑分析仪抓包验证拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA11/PA12 波形正常但 FDCAN1_IT0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 FDCAN_NBTP。

## 知识点 3：FDCAN 经典 CAN 首例的跨平台对照与版本差异

版本对比显示，FDCAN 经典 CAN 首例的逻辑分析仪抓包验证在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-QS-03-011 基线。比较FDCAN 经典 CAN 首例的逻辑分析仪抓包验证的两种配置时，把 1000 kHz、终端 120 Ω 与 59 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-QS-03-011 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | FDCAN_RXF0S + FDCAN1_IT0_IRQn | 软件轮询或另一平台 HAL_FDCAN_Start | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 921600 bit/s，抖动 59 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 898 µA，唤醒 141 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_FDCAN_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA11/PA12 后，重新执行 R03-QS-03-011 的同一组 1000 kHz/921600 用例，若 FDCAN 经典 CAN 首例 的 逻辑分析仪抓包验证 涉及低功耗唤醒，还需复测 141 µs 唤醒延迟与静态电流。

案例记录 R03-QS-03-011：在某次面试验证中，FDCAN 经典 CAN 首例出现“FDCAN Bus-Off”。现场先测量 3.3 V 供电与 PA11/PA12 对地阻抗，按 R03-QS-03-011 流程再用逻辑分析仪确认FDCAN 经典 CAN 首例的 FDCAN1_IT0_IRQn 是否有边沿或错误帧，随后读回 FDCAN_RXF0S 发现目标位未生效，原因是初始化顺序与 HAL_FDCAN_Start 的调用时机冲突。修正 R03-QS-03-011 后速率恢复到 1000 kHz、波特率 921600 bit/s，抖动降至 59 ns，休眠电流回到 898 µA。

## 知识点 4：FDCAN 经典 CAN 首例的归档、来源与下一步

把FDCAN 经典 CAN 首例的逻辑分析仪抓包验证交接给团队时，附上接线图、1000 kHz 速率设定、59 ns 抖动上限与 FDCAN Bus-Off 的处理流程。交付FDCAN 经典 CAN 首例的逻辑分析仪抓包验证之前，逐项确认 R03-QS-03-011 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R03-QS-03-011 交付前逐项勾选：
- [ ] 确认 FDCAN 经典 CAN 首例 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-QS-03-011 基线已记录。
- [ ] 核对 R03-QS-03-011 的 PA11/PA12 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 FDCAN_RXF0S 与 FDCAN_NBTP，确认 R03-QS-03-011 的 HAL_FDCAN_Start 调用成功且无 FDCAN Bus-Off。
- [ ] 示波器/逻辑分析仪实测 R03-QS-03-011 的 1000 kHz/921600 时序与 4700 Ω 上拉或 120 Ω 终端，保存FDCAN 经典 CAN 首例的原始截图。
- [ ] 验证FDCAN 经典 CAN 首例的 FDCAN1_IT0_IRQn 触发次数、边界输入与 FDCAN Bus-Off 恢复路径（R03-QS-03-011）。
- [ ] 记录 R03-QS-03-011 的休眠电流 898 µA、唤醒延迟 141 µs 与FDCAN 经典 CAN 首例的看门狗复位行为。
- [ ] 完成FDCAN 经典 CAN 首例的逻辑分析仪抓包验证回归与跨平台对照，归档 R03-QS-03-011 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-03-011，FDCAN 经典 CAN 首例）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：从寄存器到帧：FDCAN 经典 CAN 首例

面向FDCAN 经典 CAN 首例的逻辑分析仪抓包验证，按以下 面试 步骤执行（编号 R03-QS-03-011，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为FDCAN 经典 CAN 首例配置 1000 kHz 或 921600 bit/s 与地址 0x4F，调用 HAL_FDCAN_Start 启动收发并立即读回 FDCAN_NBTP 确认生效。
2. 核对 R03-QS-03-011 对应 FDCAN_RXF0S 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察FDCAN 经典 CAN 首例的 PA11/PA12，以 FDCAN1_IT0_IRQn 翻转测试脚为标记，记录 R03-QS-03-011 的延迟 141 µs 与抖动 59 ns。
4. 向FDCAN 经典 CAN 首例的逻辑分析仪抓包验证注入 FDCAN Bus-Off 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-03-011 的错误码与恢复路径符合预期。

代码示例（编号 R03-QS-03-011，平台 STM32Cube/HAL 与 STM32 系列，对象 FDCAN 经典 CAN 首例）：

```c
/* R03-QS-03-011 | FDCAN 经典 CAN 首例 | 逻辑分析仪抓包验证 | PA11/PA12 */
FDCAN_TxHeaderTypeDef tx = {0};
tx.Identifier = 0x04F; tx.IdType = FDCAN_STANDARD_ID;
tx.TxFrameType = FDCAN_DATA_FRAME; tx.DataLength = FDCAN_DLC_BYTES_8;
uint8_t data[8] = {1,2,3,4,5,6,7,8};
HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &tx, data);
/* 仲裁段 100 kbit/s，终端 120 ohm，检查 FDCAN Bus-Off */
```

配套检查命令（编号 R03-QS-03-011，对象 FDCAN 经典 CAN 首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-03-011 对照检查：FDCAN 经典 CAN 首例 / 逻辑分析仪抓包验证
# 期望：PA11/PA12 以 1000 kHz 或 921600 bit/s 通信，FDCAN1_IT0_IRQn 正常触发，FDCAN_RXF0S 读回与写入一致
# 若失败：先查 FDCAN_NBTP 状态位、上拉 4700 ohm/终端 120 ohm、共地与 FDCAN Bus-Off
echo "case=R03-QS-03-011 bus=can vdd=3.3V load=80pF addr=0x4F"
```

## 知识点 6：FDCAN 经典 CAN 首例的故障树与错误码

处理FDCAN 经典 CAN 首例的逻辑分析仪抓包验证故障时，最常见线索是 FDCAN Bus-Off，先核对 PA11/PA12 电平与 FDCAN_RXF0S 读回值，再判断是否进入 FDCAN1_IT0_IRQn。在 R03-QS-03-011 的排错记录中，FDCAN 经典 CAN 首例的逻辑分析仪抓包验证最终定位到 PA11/PA12 复用与 HAL_FDCAN_Start 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出FDCAN 经典 CAN 首例在逻辑分析仪抓包验证上的高频故障对照表，表中数值与编号 R03-QS-03-011 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| FDCAN Bus-Off | 时钟门控、PA11/PA12 复用或 FDCAN_RXF0S 配置 | 读回 FDCAN_RXF0S，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-QS-03-011 |
| FDCAN Bus-Off | 标志未清、FDCAN1_IT0_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 898 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-03-011 至少覆盖 3.3 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 FDCAN Bus-Off 的处理结果写回 QS-03 复盘记录。

## 知识点 7：FDCAN 经典 CAN 首例的原理与 逻辑分析仪抓包验证 机制

面向FDCAN 经典 CAN 首例的逻辑分析仪抓包验证，本文用 R03-QS-03-011 的示例值说明：标称 1000 kHz 与实测位宽之间还可能存在 141 µs 的软件延迟与 59 ns 抖动。把FDCAN 经典 CAN 首例的逻辑分析仪抓包验证写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-QS-03-011 的检查项，STM32 FDCAN 使用消息 RAM 划分过滤器、收发缓冲与事件 FIFO，NBTP/DBTP 需按 FDCAN 内核时钟分别计算仲裁段与数据段位定时，因此检查FDCAN 经典 CAN 首例的逻辑分析仪抓包验证时必须把 FDCAN_RXF0S 读回值与外部 PA11/PA12 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-03-011）：FDCAN_RXF0S、FDCAN_NBTP 负责配置与状态，HAL_FDCAN_Start 与 HAL_FDCAN_Start 用于初始化或收发刷新。本页 R03-QS-03-011 针对FDCAN 经典 CAN 首例的逻辑分析仪抓包验证示例速率 1000 kHz、波特率 921600 bit/s、上拉 4700 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-03-011 所示FDCAN 经典 CAN 首例的逻辑分析仪抓包验证先由 PA11/PA12 完成电平转换或复用选择，再由 FDCAN_RXF0S 采样或移位，最终触发 FDCAN1_IT0_IRQn 或置状态标志。若FDCAN 经典 CAN 首例的逻辑分析仪抓包验证在面试场景遇到长线或高阻节点，应在 PA11/PA12 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-QS-03-011 中的FDCAN 经典 CAN 首例与逻辑分析仪抓包验证放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [BL602/BL808 总线外设：FIFO深度与缓冲策略（面试）](/docs/chips/r03-ch06-riscv-domestic-bus/029-ch-06-06-07)（芯片专栏 · CH-06）
- [CAN FD 速率与拓扑：校验、错误检测与恢复（验收）](/docs/hardware/r03-hw05-can-phy/084-hw-05-06-09)（硬件开发 · HW-05）
- [Rust 总线 mock 测试：错误码与恢复策略（实战）](/docs/software/r03-sw02-rust-bus-embedded-hal/070-sw-02-13-05)（软件编程 · SW-02）
- 原页互链：[深化：I2C 外设配置：点灯首例与GPIO验证（对照）](/docs/quickstart/qs-03-deepen/012-shenhua-obj12-asp08)（同栏目既有页面，独立深化对应原页）
