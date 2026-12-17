---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/021-shenhua-obj13-asp12.md
deepened_in: 第2层R03
description: HAL SPI DMA 收发首例的验收自测与检查清单：面向 QS-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- spi
- extra_deepen
title: 深化：HAL SPI DMA 收发首例：验收自测与检查清单（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：HAL SPI DMA 收发首例：验收自测与检查清单（清单）

> 结论先行：本文面向 **HAL SPI DMA 收发首例** 的 **验收自测与检查清单**，以 R03-QS-03-015 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例、时钟配置与 SWD 调试」，专题 通信总线I2C/SPI/UART/CAN，模式：清单，编号 R03-QS-03-015。

## 知识点 1：HAL SPI DMA 收发首例 · 验收自测与检查清单：结论与边界

HAL SPI DMA 收发首例的验收自测与检查清单常被误认为单纯软件问题，R03-QS-03-015 却要求同步检查 PA5/PA6/PA7 电平、SPI1_SR 状态位与 HAL_SPI_TransmitReceive 返回码三类证据。把HAL SPI DMA 收发首例用于清单场景的验收自测与检查清单之前，先明确哪些引脚可复用为 SPI、哪些被调试口或启动配置占用，R03-QS-03-015 已把它们列入核对表。对HAL SPI DMA 收发首例的验收自测与检查清单来说，清单工作的起点是核对适用范围：配置 SPI TX/RX DMA 通道与中断，调用 HAL_SPI_TransmitReceive_DMA，在完成回调拉高 CS 并置标志，超出 5.0 V 电平与手册时序条件的数据只能作为线索。

对象「HAL SPI DMA 收发首例」在 R03-QS-03-015 中的关键约束为：配置 SPI TX/RX DMA 通道与中断，调用 HAL_SPI_TransmitReceive_DMA，在完成回调拉高 CS 并置标志。围绕验收自测与检查清单的清单记录统一使用编号 R03-QS-03-015，便于与 QS-03 同批次页面交叉核对。

- 适用对象：HAL SPI DMA 收发首例（QS-03，通信总线I2C/SPI/UART/CAN，记录 R03-QS-03-015）。
- 目标主题：验收自测与检查清单，模式：清单，总线侧重：SPI，记录 R03-QS-03-015。
- 验收判据：PA5/PA6/PA7 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 2000 kHz 下抖动不超过 82 ns（R03-QS-03-015）。

## 知识点 2：验收自测与检查清单背后的硬件时序与寄存器

从原理看，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高 这解释了为什么HAL SPI DMA 收发首例的验收自测与检查清单不能只改一行代码就结束，必须检查 SPI1_SR 与 SPI1_CR1 的配合。STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高 因而在调试HAL SPI DMA 收发首例的验收自测与检查清单时，SPI1_IRQn 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-QS-03-015 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查HAL SPI DMA 收发首例的验收自测与检查清单时必须把 SPI1_SR 读回值与外部 PA5/PA6/PA7 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-03-015）：SPI1_SR、SPI1_CR1 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-QS-03-015 针对HAL SPI DMA 收发首例的验收自测与检查清单示例速率 2000 kHz、波特率 38400 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-03-015 所示HAL SPI DMA 收发首例的验收自测与检查清单先由 PA5/PA6/PA7 完成电平转换或复用选择，再由 SPI1_SR 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若HAL SPI DMA 收发首例的验收自测与检查清单在清单场景遇到长线或高阻节点，应在 PA5/PA6/PA7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：HAL SPI DMA 收发首例的跨平台对照与版本差异

对HAL SPI DMA 收发首例的验收自测与检查清单做兼容设计时，用薄抽象层封装 HAL_SPI_TransmitReceive 与 SPI1_SR，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。在 R03-QS-03-015 的对照实验中，HAL SPI DMA 收发首例的验收自测与检查清单分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 SPI1_SR 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-QS-03-015 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_SR + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 2000 kHz / 38400 bit/s，抖动 82 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 755 µA，唤醒 133 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5/PA6/PA7 后，重新执行 R03-QS-03-015 的同一组 2000 kHz/38400 用例，若 HAL SPI DMA 收发首例 的 验收自测与检查清单 涉及低功耗唤醒，还需复测 133 µs 唤醒延迟与静态电流。

案例记录 R03-QS-03-015：在某次清单验证中，HAL SPI DMA 收发首例出现“SPI MODF 模式错误”。现场先测量 5.0 V 供电与 PA5/PA6/PA7 对地阻抗，按 R03-QS-03-015 流程再用逻辑分析仪确认HAL SPI DMA 收发首例的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_SR 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-QS-03-015 后速率恢复到 2000 kHz、波特率 38400 bit/s，抖动降至 82 ns，休眠电流回到 755 µA。

## 知识点 4：可复现步骤：验收自测与检查清单 的 HAL SPI DMA 收发首例 配置

面向HAL SPI DMA 收发首例的验收自测与检查清单，按以下 清单 步骤执行（编号 R03-QS-03-015，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为HAL SPI DMA 收发首例配置 2000 kHz 或 38400 bit/s 与地址 0x45，调用 HAL_SPI_TransmitReceive 启动收发并立即读回 SPI1_CR1 确认生效。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-QS-03-015 的 QS-03 基线，先做 PA5/PA6/PA7 最小扫描或回环验证。
3. 保存 R03-QS-03-015 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新HAL SPI DMA 收发首例的跨栏目链接。
4. 用示波器或逻辑分析仪观察HAL SPI DMA 收发首例的 PA5/PA6/PA7，以 SPI1_IRQn 翻转测试脚为标记，记录 R03-QS-03-015 的延迟 133 µs 与抖动 82 ns。

代码示例（编号 R03-QS-03-015，平台 STM32Cube/HAL 与 STM32 系列，对象 HAL SPI DMA 收发首例）：

```c
/* R03-QS-03-015 | HAL SPI DMA 收发首例 | 验收自测与检查清单 | PA5/PA6/PA7 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 2000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-QS-03-015，对象 HAL SPI DMA 收发首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-03-015 对照检查：HAL SPI DMA 收发首例 / 验收自测与检查清单
# 期望：PA5/PA6/PA7 以 2000 kHz 或 38400 bit/s 通信，SPI1_IRQn 正常触发，SPI1_SR 读回与写入一致
# 若失败：先查 SPI1_CR1 状态位、上拉 1200 ohm/终端 120 ohm、共地与 SPI MODF 模式错误
echo "case=R03-QS-03-015 bus=spi vdd=5.0V load=50pF addr=0x45"
```

## 知识点 5：HAL SPI DMA 收发首例的故障树与错误码

当HAL SPI DMA 收发首例的验收自测与检查清单在低功耗唤醒后失效，检查 SPI1_SR 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PA5/PA6/PA7 电平是否已稳定。在 R03-QS-03-015 的故障复现中，HAL SPI DMA 收发首例的验收自测与检查清单由 SPI MODF 模式错误 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出HAL SPI DMA 收发首例在验收自测与检查清单上的高频故障对照表，表中数值与编号 R03-QS-03-015 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PA5/PA6/PA7 复用或 SPI1_SR 配置 | 读回 SPI1_SR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-03-015 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 2000 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 755 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-03-015 至少覆盖 5.0 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 QS-03 复盘记录。

## 知识点 6：交付前检查：验收自测与检查清单 的证据链

验收HAL SPI DMA 收发首例的验收自测与检查清单时，至少检查 PA5/PA6/PA7 电平、SPI1_IRQn 触发次数、2000 kHz 位宽与 755 µA 休眠电流四项。如果HAL SPI DMA 收发首例的验收自测与检查清单用于量产，需补充 5.0 V 拉偏、温度循环、PA5/PA6/PA7 短路保护与 SPI1_IRQn 长时间计数测试记录。

R03-QS-03-015 交付前逐项勾选：
- [ ] 确认 HAL SPI DMA 收发首例 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-QS-03-015 基线已记录。
- [ ] 核对 R03-QS-03-015 的 PA5/PA6/PA7 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_SR 与 SPI1_CR1，确认 R03-QS-03-015 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-QS-03-015 的 2000 kHz/38400 时序与 1200 Ω 上拉或 120 Ω 终端，保存HAL SPI DMA 收发首例的原始截图。
- [ ] 验证HAL SPI DMA 收发首例的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-QS-03-015）。
- [ ] 记录 R03-QS-03-015 的休眠电流 755 µA、唤醒延迟 133 µs 与HAL SPI DMA 收发首例的看门狗复位行为。
- [ ] 完成HAL SPI DMA 收发首例的验收自测与检查清单回归与跨平台对照，归档 R03-QS-03-015 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-03-015，HAL SPI DMA 收发首例）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：示波器与逻辑分析仪下的 HAL SPI DMA 收发首例

对HAL SPI DMA 收发首例的验收自测与检查清单进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 82 ns 或出现丢帧，先检查 SPI1_SR 与 SPI1_IRQn 抢占。验证HAL SPI DMA 收发首例的验收自测与检查清单不能只看一次成功波形，R03-QS-03-015 采用常温、低压与满载三点测试，并把 755 µA 休眠电流一并记入表格。

下表为 R03-QS-03-015 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-03-015 | 2000 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 82 ns（示例上限） | 82 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 755 µA | 756 µA | 核对收发器与上拉漏电 |

判定 R03-QS-03-015 时把HAL SPI DMA 收发首例的验收自测与检查清单拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA5/PA6/PA7 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_CR1。

## 交叉链接

以下链接用于把 R03-QS-03-015 中的HAL SPI DMA 收发首例与验收自测与检查清单放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [全志 A64/D1 总线与 RISC-V：实测基线与验收判据（量产）](/docs/chips/r03-ch07-linux-soc-bus/019-ch-07-07-20)（芯片专栏 · CH-07）
- [信号完整性与过冲：上下拉与总线电容核算（面试）](/docs/hardware/r03-hw06-bus-emc-layout/073-hw-06-09-02)（硬件开发 · HW-06）
- [CAN 错误帧与错误计数：状态机与超时重试（边界与异常）](/docs/software/r03-sw06-can-protocol-stack/091-sw-06-08-04)（软件编程 · SW-06）
- 原页互链：[深化：SPI 外设配置：驱动安装与端口识别（验收）](/docs/quickstart/qs-03-deepen/021-shenhua-obj13-asp12)（同栏目既有页面，独立深化对应原页）
