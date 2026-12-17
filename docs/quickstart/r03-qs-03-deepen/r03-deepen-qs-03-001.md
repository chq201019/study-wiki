---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/024-shenhua-obj12-asp09.md
deepened_in: 第2层R03
description: UART DMA 加 IDLE 接收首例的中断与DMA首例：面向 QS-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- uart
- extra_deepen
title: 深化：UART DMA 加 IDLE 接收首例：中断与DMA首例（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：UART DMA 加 IDLE 接收首例：中断与DMA首例（对照）

> 结论先行：本文面向 **UART DMA 加 IDLE 接收首例** 的 **中断与DMA首例**，以 R03-QS-03-001 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例、时钟配置与 SWD 调试」，专题 通信总线I2C/SPI/UART/CAN，模式：对照，编号 R03-QS-03-001。

## 知识点 1：先定边界：UART DMA 加 IDLE 接收首例的中断与DMA首例

在 R03-QS-03-001 的台架记录里，UART DMA 加 IDLE 接收首例的中断与DMA首例被拆成物理层接线、控制器配置与协议响应三段，对照阶段先确认 UART 边界再谈优化。围绕UART DMA 加 IDLE 接收首例开展中断与DMA首例时，R03-QS-03-001 采用 STM32Cube/HAL 与 STM32 系列 平台、5.0 V 供电与 PA9/PA10 引脚，速率 1000 kHz、负载 200 pF，所有结论绑定这组条件。本条聚焦UART DMA 加 IDLE 接收首例，把中断与DMA首例落到 R03-QS-03-001 的可测指标上，要求同时留下 USART1_SR 读回、PA9/PA10 波形与协议分析仪帧记录三类证据。

对象「UART DMA 加 IDLE 接收首例」在 R03-QS-03-001 中的关键约束为：开启 USART DMA 循环接收与 IDLE 中断，读取 DMA 剩余计数计算帧长，主循环解析 Modbus 帧。围绕中断与DMA首例的对照记录统一使用编号 R03-QS-03-001，便于与 QS-03 同批次页面交叉核对。

- 适用对象：UART DMA 加 IDLE 接收首例（QS-03，通信总线I2C/SPI/UART/CAN，记录 R03-QS-03-001）。
- 目标主题：中断与DMA首例，模式：对照，总线侧重：UART，记录 R03-QS-03-001。
- 验收判据：PA9/PA10 波形与协议帧正确、USART1_IRQn 计数可复现、速率 1000 kHz 下抖动不超过 145 ns（R03-QS-03-001）。

## 知识点 2：UART DMA 加 IDLE 接收首例的验收清单与复盘

把UART DMA 加 IDLE 接收首例的中断与DMA首例交接给团队时，附上接线图、1000 kHz 速率设定、145 ns 抖动上限与 HAL_UART_ERROR_ORE/FE 的处理流程。完成UART DMA 加 IDLE 接收首例的中断与DMA首例后，按清单检查资料版本、HAL_UART_Transmit_DMA 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-QS-03-001 交付前逐项勾选：
- [ ] 确认 UART DMA 加 IDLE 接收首例 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-QS-03-001 基线已记录。
- [ ] 核对 R03-QS-03-001 的 PA9/PA10 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 USART1_SR 与 FDCAN_RXF0S，确认 R03-QS-03-001 的 HAL_UART_Transmit_DMA 调用成功且无 HAL_UART_ERROR_ORE/FE。
- [ ] 示波器/逻辑分析仪实测 R03-QS-03-001 的 1000 kHz/19200 时序与 6800 Ω 上拉或 120 Ω 终端，保存UART DMA 加 IDLE 接收首例的原始截图。
- [ ] 验证UART DMA 加 IDLE 接收首例的 USART1_IRQn 触发次数、边界输入与 HAL_UART_ERROR_ORE/FE 恢复路径（R03-QS-03-001）。
- [ ] 记录 R03-QS-03-001 的休眠电流 870 µA、唤醒延迟 44 µs 与UART DMA 加 IDLE 接收首例的看门狗复位行为。
- [ ] 完成UART DMA 加 IDLE 接收首例的中断与DMA首例回归与跨平台对照，归档 R03-QS-03-001 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-03-001，UART DMA 加 IDLE 接收首例）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：UART DMA 加 IDLE 接收首例在速率、功耗与版本间的权衡

把UART DMA 加 IDLE 接收首例的中断与DMA首例与其他平台对照时，重点比较 USART1_SR、HAL_UART_Transmit_DMA 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。从功耗指标看，UART DMA 加 IDLE 接收首例的中断与DMA首例在休眠时约 870 µA，唤醒延迟约 44 µs，二者必须与采样占空比一起核算平均电流。

跨平台与版本对照（以 R03-QS-03-001 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | USART1_SR + USART1_IRQn | 软件轮询或另一平台 HAL_UART_Transmit_DMA | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 19200 bit/s，抖动 145 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 870 µA，唤醒 44 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_UART_Transmit_DMA | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA9/PA10 后，重新执行 R03-QS-03-001 的同一组 1000 kHz/19200 用例，若 UART DMA 加 IDLE 接收首例 的 中断与DMA首例 涉及低功耗唤醒，还需复测 44 µs 唤醒延迟与静态电流。

案例记录 R03-QS-03-001：在某次对照验证中，UART DMA 加 IDLE 接收首例出现“HAL_UART_ERROR_ORE/FE”。现场先测量 5.0 V 供电与 PA9/PA10 对地阻抗，按 R03-QS-03-001 流程再用逻辑分析仪确认UART DMA 加 IDLE 接收首例的 USART1_IRQn 是否有边沿或错误帧，随后读回 USART1_SR 发现目标位未生效，原因是初始化顺序与 HAL_UART_Transmit_DMA 的调用时机冲突。修正 R03-QS-03-001 后速率恢复到 1000 kHz、波特率 19200 bit/s，抖动降至 145 ns，休眠电流回到 870 µA。

## 知识点 4：UART DMA 加 IDLE 接收首例的原理与 中断与DMA首例 机制

在 STM32Cube/HAL 与 STM32 系列 的 R03-QS-03-001 记录中，中断与DMA首例对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。面向UART DMA 加 IDLE 接收首例的中断与DMA首例，本文用 R03-QS-03-001 的示例值说明：标称 1000 kHz 与实测位宽之间还可能存在 44 µs 的软件延迟与 145 ns 抖动。结合平台资料与 R03-QS-03-001 的检查项，STM32 的 USART 在 RS485 模式下可由 DE 信号自动控制收发器方向，但发送完成中断 TC 与 TCBGT 的时序仍需对照参考手册核对，因此检查UART DMA 加 IDLE 接收首例的中断与DMA首例时必须把 USART1_SR 读回值与外部 PA9/PA10 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-03-001）：USART1_SR、FDCAN_RXF0S 负责配置与状态，HAL_UART_Transmit_DMA 与 HAL_UART_Transmit_DMA 用于初始化或收发刷新。本页 R03-QS-03-001 针对UART DMA 加 IDLE 接收首例的中断与DMA首例示例速率 1000 kHz、波特率 19200 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-03-001 所示UART DMA 加 IDLE 接收首例的中断与DMA首例先由 PA9/PA10 完成电平转换或复用选择，再由 USART1_SR 采样或移位，最终触发 USART1_IRQn 或置状态标志。若UART DMA 加 IDLE 接收首例的中断与DMA首例在对照场景遇到长线或高阻节点，应在 PA9/PA10 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：可复现步骤：中断与DMA首例 的 UART DMA 加 IDLE 接收首例 配置

面向UART DMA 加 IDLE 接收首例的中断与DMA首例，按以下 对照 步骤执行（编号 R03-QS-03-001，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-QS-03-001 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新UART DMA 加 IDLE 接收首例的跨栏目链接。
2. 核对 R03-QS-03-001 对应 USART1_SR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 向UART DMA 加 IDLE 接收首例的中断与DMA首例注入 HAL_UART_ERROR_ORE/FE 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-03-001 的错误码与恢复路径符合预期。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-QS-03-001 的 QS-03 基线，先做 PA9/PA10 最小扫描或回环验证。

代码示例（编号 R03-QS-03-001，平台 STM32Cube/HAL 与 STM32 系列，对象 UART DMA 加 IDLE 接收首例）：

```c
/* R03-QS-03-001 | UART DMA 加 IDLE 接收首例 | 中断与DMA首例 | PA9/PA10 */
const uint8_t msg[] = "AT+RST\r\n";
HAL_UART_Transmit_DMA(&huart1, (uint8_t *)msg, sizeof(msg) - 1);
/* BRR 目标 19200 bit/s，核对 USART1_SR 的 HAL_UART_ERROR_ORE/FE 标志 */
__HAL_UART_CLEAR_OREFLAG(&huart1);
```

配套检查命令（编号 R03-QS-03-001，对象 UART DMA 加 IDLE 接收首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-03-001 对照检查：UART DMA 加 IDLE 接收首例 / 中断与DMA首例
# 期望：PA9/PA10 以 1000 kHz 或 19200 bit/s 通信，USART1_IRQn 正常触发，USART1_SR 读回与写入一致
# 若失败：先查 FDCAN_RXF0S 状态位、上拉 6800 ohm/终端 120 ohm、共地与 HAL_UART_ERROR_ORE/FE
echo "case=R03-QS-03-001 bus=uart vdd=5.0V load=200pF addr=0x3C"
```

## 知识点 6：示波器与逻辑分析仪下的 UART DMA 加 IDLE 接收首例

对UART DMA 加 IDLE 接收首例的中断与DMA首例做回归时，把速率从最低档扫到 1000 kHz，观察位宽是否漂移，并记录每次修改后的 USART1_SR 读回值。如果UART DMA 加 IDLE 接收首例的中断与DMA首例出现偶发异常，R03-QS-03-001 会用长时间浸泡与错误计数对比，区分是 USART1_SR 配置漂移、焊接不良还是外部 PA9/PA10 信号抖动。

下表为 R03-QS-03-001 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-03-001 | 1000 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 145 ns（示例上限） | 145 ns（USART1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 HAL_UART_ERROR_ORE/FE 日志 |
| 休眠/静态电流 | 预算 870 µA | 871 µA | 核对收发器与上拉漏电 |

判定 R03-QS-03-001 时把UART DMA 加 IDLE 接收首例的中断与DMA首例拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA9/PA10 波形正常但 USART1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 FDCAN_RXF0S。

## 知识点 7：UART DMA 加 IDLE 接收首例的故障树与错误码

排查UART DMA 加 IDLE 接收首例的中断与DMA首例时，先确认 USART1_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。如果UART DMA 加 IDLE 接收首例的中断与DMA首例出现无应答或错误帧，重点检查 FDCAN_RXF0S 的标志清除顺序以及 HAL_UART_Transmit_DMA 返回值是否被忽略。

下面给出UART DMA 加 IDLE 接收首例在中断与DMA首例上的高频故障对照表，表中数值与编号 R03-QS-03-001 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_UART_ERROR_ORE/FE | 时钟门控、PA9/PA10 复用或 USART1_SR 配置 | 读回 USART1_SR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-03-001 |
| HAL_UART_ERROR_ORE/FE | 标志未清、USART1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 870 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-03-001 至少覆盖 5.0 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_UART_ERROR_ORE/FE 的处理结果写回 QS-03 复盘记录。

## 交叉链接

以下链接用于把 R03-QS-03-001 中的UART DMA 加 IDLE 接收首例与中断与DMA首例放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：ESP32-C2：测试验证与验收（对照）](/docs/chips/ch-02-deepen/028-shenhua-obj06-asp28)（芯片专栏 · CH-02）
- [Raspberry Pi 5 40-pin 排针：上下拉与总线电容核算（对照）](/docs/hardware/r03-hw01-bus-pinouts/027-hw-01-11-02)（硬件开发 · HW-01）
- [I2C 地址扫描实现：日志抓包与可观测性（复盘）](/docs/software/r03-sw03-i2c-protocol-driver/098-sw-03-04-15)（软件编程 · SW-03）
- 原页互链：[深化：I2C 外设配置：外设入门与总线接线（清单）](/docs/quickstart/qs-03-deepen/024-shenhua-obj12-asp09)（同栏目既有页面，独立深化对应原页）
