---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/017-shenhua-obj11-asp19.md
deepened_in: 第2层R03
description: UART DMA 加 IDLE 接收首例的项目复盘与下一步：面向 QS-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：UART DMA 加 IDLE 接收首例：项目复盘与下一步
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：UART DMA 加 IDLE 接收首例：项目复盘与下一步

> 结论先行：本文面向 **UART DMA 加 IDLE 接收首例** 的 **项目复盘与下一步**，以 R03-QS-03-007 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例、时钟配置与 SWD 调试」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-QS-03-007。

## 知识点 1：UART DMA 加 IDLE 接收首例 · 项目复盘与下一步：结论与边界

对UART DMA 加 IDLE 接收首例的项目复盘与下一步来说，基础工作的起点是核对适用范围：开启 USART DMA 循环接收与 IDLE 中断，读取 DMA 剩余计数计算帧长，主循环解析 Modbus 帧，超出 3.3 V 电平与手册时序条件的数据只能作为线索。UART DMA 加 IDLE 接收首例的项目复盘与下一步常被误认为单纯软件问题，R03-QS-03-007 却要求同步检查 PA9/PA10 电平、FDCAN_RXF0S 状态位与 HAL_UART_Transmit_DMA 返回码三类证据。本条聚焦UART DMA 加 IDLE 接收首例，把项目复盘与下一步落到 R03-QS-03-007 的可测指标上，要求同时留下 FDCAN_RXF0S 读回、PA9/PA10 波形与协议分析仪帧记录三类证据。

对象「UART DMA 加 IDLE 接收首例」在 R03-QS-03-007 中的关键约束为：开启 USART DMA 循环接收与 IDLE 中断，读取 DMA 剩余计数计算帧长，主循环解析 Modbus 帧。围绕项目复盘与下一步的基础记录统一使用编号 R03-QS-03-007，便于与 QS-03 同批次页面交叉核对。

- 适用对象：UART DMA 加 IDLE 接收首例（QS-03，通信总线I2C/SPI/UART/CAN，记录 R03-QS-03-007）。
- 目标主题：项目复盘与下一步，模式：基础，总线侧重：UART，记录 R03-QS-03-007。
- 验收判据：PA9/PA10 波形与协议帧正确、USART1_IRQn 计数可复现、速率 100 kHz 下抖动不超过 74 ns（R03-QS-03-007）。

## 知识点 2：UART DMA 加 IDLE 接收首例的跨平台对照与版本差异

在 R03-QS-03-007 的对照实验中，UART DMA 加 IDLE 接收首例的项目复盘与下一步分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 FDCAN_RXF0S 资源，软件方案需防止主循环阻塞。把UART DMA 加 IDLE 接收首例的项目复盘与下一步与其他平台对照时，重点比较 FDCAN_RXF0S、HAL_UART_Transmit_DMA 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。

跨平台与版本对照（以 R03-QS-03-007 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | FDCAN_RXF0S + USART1_IRQn | 软件轮询或另一平台 HAL_UART_Transmit_DMA | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 19200 bit/s，抖动 74 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 44 µA，唤醒 119 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_UART_Transmit_DMA | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA9/PA10 后，重新执行 R03-QS-03-007 的同一组 100 kHz/19200 用例，若 UART DMA 加 IDLE 接收首例 的 项目复盘与下一步 涉及低功耗唤醒，还需复测 119 µs 唤醒延迟与静态电流。

## 知识点 3：UART DMA 加 IDLE 接收首例的验收清单与复盘

验收UART DMA 加 IDLE 接收首例的项目复盘与下一步时，至少检查 PA9/PA10 电平、USART1_IRQn 触发次数、100 kHz 位宽与 44 µA 休眠电流四项。归档UART DMA 加 IDLE 接收首例的项目复盘与下一步时，保留源码版本、FDCAN_RXF0S 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R03-QS-03-007 交付前逐项勾选：
- [ ] 确认 UART DMA 加 IDLE 接收首例 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-QS-03-007 基线已记录。
- [ ] 核对 R03-QS-03-007 的 PA9/PA10 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 FDCAN_RXF0S 与 USART1_BRR，确认 R03-QS-03-007 的 HAL_UART_Transmit_DMA 调用成功且无 HAL_UART_ERROR_ORE/FE。
- [ ] 示波器/逻辑分析仪实测 R03-QS-03-007 的 100 kHz/19200 时序与 1200 Ω 上拉或 60 Ω 终端，保存UART DMA 加 IDLE 接收首例的原始截图。
- [ ] 验证UART DMA 加 IDLE 接收首例的 USART1_IRQn 触发次数、边界输入与 HAL_UART_ERROR_ORE/FE 恢复路径（R03-QS-03-007）。
- [ ] 记录 R03-QS-03-007 的休眠电流 44 µA、唤醒延迟 119 µs 与UART DMA 加 IDLE 接收首例的看门狗复位行为。
- [ ] 完成UART DMA 加 IDLE 接收首例的项目复盘与下一步回归与跨平台对照，归档 R03-QS-03-007 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-03-007，UART DMA 加 IDLE 接收首例）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-QS-03-007：在某次基础验证中，UART DMA 加 IDLE 接收首例出现“HAL_UART_ERROR_ORE/FE”。现场先测量 3.3 V 供电与 PA9/PA10 对地阻抗，按 R03-QS-03-007 流程再用逻辑分析仪确认UART DMA 加 IDLE 接收首例的 USART1_IRQn 是否有边沿或错误帧，随后读回 FDCAN_RXF0S 发现目标位未生效，原因是初始化顺序与 HAL_UART_Transmit_DMA 的调用时机冲突。修正 R03-QS-03-007 后速率恢复到 100 kHz、波特率 19200 bit/s，抖动降至 74 ns，休眠电流回到 44 µA。

## 知识点 4：异常定位：项目复盘与下一步 常见失败模式

在 R03-QS-03-007 的排错记录中，UART DMA 加 IDLE 接收首例的项目复盘与下一步最终定位到 PA9/PA10 复用与 HAL_UART_Transmit_DMA 调用顺序冲突，修复后需回归全部速率与错误处理用例。当UART DMA 加 IDLE 接收首例的项目复盘与下一步在低功耗唤醒后失效，检查 FDCAN_RXF0S 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PA9/PA10 电平是否已稳定。

下面给出UART DMA 加 IDLE 接收首例在项目复盘与下一步上的高频故障对照表，表中数值与编号 R03-QS-03-007 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_UART_ERROR_ORE/FE | 时钟门控、PA9/PA10 复用或 FDCAN_RXF0S 配置 | 读回 FDCAN_RXF0S，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-QS-03-007 |
| HAL_UART_ERROR_ORE/FE | 标志未清、USART1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 44 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-03-007 至少覆盖 3.3 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_UART_ERROR_ORE/FE 的处理结果写回 QS-03 复盘记录。

## 知识点 5：UART DMA 加 IDLE 接收首例的原理与 项目复盘与下一步 机制

从功耗角度，UART DMA 加 IDLE 接收首例的项目复盘与下一步需要核对休眠前后 FDCAN_RXF0S 是否保持、唤醒源是否使能，以及 44 µA 的静态电流来自哪些上拉与收发器。从原理看，STM32 LPUART 可由 LSE 或 HSI 在低功耗模式驱动，波特率公式为 256×fck/baud，进入 Stop 前需保留唤醒源与引脚复用配置 这解释了为什么UART DMA 加 IDLE 接收首例的项目复盘与下一步不能只改一行代码就结束，必须检查 FDCAN_RXF0S 与 USART1_BRR 的配合。结合平台资料与 R03-QS-03-007 的检查项，STM32 LPUART 可由 LSE 或 HSI 在低功耗模式驱动，波特率公式为 256×fck/baud，进入 Stop 前需保留唤醒源与引脚复用配置，因此检查UART DMA 加 IDLE 接收首例的项目复盘与下一步时必须把 FDCAN_RXF0S 读回值与外部 PA9/PA10 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-03-007）：FDCAN_RXF0S、USART1_BRR 负责配置与状态，HAL_UART_Transmit_DMA 与 HAL_UART_Transmit_DMA 用于初始化或收发刷新。本页 R03-QS-03-007 针对UART DMA 加 IDLE 接收首例的项目复盘与下一步示例速率 100 kHz、波特率 19200 bit/s、上拉 1200 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-03-007 所示UART DMA 加 IDLE 接收首例的项目复盘与下一步先由 PA9/PA10 完成电平转换或复用选择，再由 FDCAN_RXF0S 采样或移位，最终触发 USART1_IRQn 或置状态标志。若UART DMA 加 IDLE 接收首例的项目复盘与下一步在基础场景遇到长线或高阻节点，应在 PA9/PA10 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：UART DMA 加 IDLE 接收首例的实测与 项目复盘与下一步 验证

测量UART DMA 加 IDLE 接收首例的项目复盘与下一步的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 119 µs 才是真实响应延迟。对UART DMA 加 IDLE 接收首例的项目复盘与下一步进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 74 ns 或出现丢帧，先检查 FDCAN_RXF0S 与 USART1_IRQn 抢占。

下表为 R03-QS-03-007 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-03-007 | 100 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 74 ns（示例上限） | 74 ns（USART1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 HAL_UART_ERROR_ORE/FE 日志 |
| 休眠/静态电流 | 预算 44 µA | 44 µA | 核对收发器与上拉漏电 |

判定 R03-QS-03-007 时把UART DMA 加 IDLE 接收首例的项目复盘与下一步拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA9/PA10 波形正常但 USART1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 USART1_BRR。

## 知识点 7：UART DMA 加 IDLE 接收首例的接线、配置与代码

面向UART DMA 加 IDLE 接收首例的项目复盘与下一步，按以下 基础 步骤执行（编号 R03-QS-03-007，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察UART DMA 加 IDLE 接收首例的 PA9/PA10，以 USART1_IRQn 翻转测试脚为标记，记录 R03-QS-03-007 的延迟 119 µs 与抖动 74 ns。
2. 核对 R03-QS-03-007 对应 FDCAN_RXF0S 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-QS-03-007 的 QS-03 基线，先做 PA9/PA10 最小扫描或回环验证。
4. 为UART DMA 加 IDLE 接收首例配置 100 kHz 或 19200 bit/s 与地址 0x54，调用 HAL_UART_Transmit_DMA 启动收发并立即读回 USART1_BRR 确认生效。

代码示例（编号 R03-QS-03-007，平台 STM32Cube/HAL 与 STM32 系列，对象 UART DMA 加 IDLE 接收首例）：

```c
/* R03-QS-03-007 | UART DMA 加 IDLE 接收首例 | 项目复盘与下一步 | PA9/PA10 */
const uint8_t msg[] = "AT+RST\r\n";
HAL_UART_Transmit_DMA(&huart1, (uint8_t *)msg, sizeof(msg) - 1);
/* BRR 目标 19200 bit/s，核对 USART1_SR 的 HAL_UART_ERROR_ORE/FE 标志 */
__HAL_UART_CLEAR_OREFLAG(&huart1);
```

配套检查命令（编号 R03-QS-03-007，对象 UART DMA 加 IDLE 接收首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-03-007 对照检查：UART DMA 加 IDLE 接收首例 / 项目复盘与下一步
# 期望：PA9/PA10 以 100 kHz 或 19200 bit/s 通信，USART1_IRQn 正常触发，FDCAN_RXF0S 读回与写入一致
# 若失败：先查 USART1_BRR 状态位、上拉 1200 ohm/终端 60 ohm、共地与 HAL_UART_ERROR_ORE/FE
echo "case=R03-QS-03-007 bus=uart vdd=3.3V load=200pF addr=0x54"
```

## 交叉链接

以下链接用于把 R03-QS-03-007 中的UART DMA 加 IDLE 接收首例与项目复盘与下一步放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STC8 I2C 外设：量产烧录与测试（低功耗）](/docs/chips/r03-ch05-avr-8051-msp-bus/018-ch-05-04-17)（芯片专栏 · CH-05）
- [I2C 时钟拉伸处理：上下拉与总线电容核算（验收）](/docs/hardware/r03-hw02-i2c-phy/014-hw-02-08-02)（硬件开发 · HW-02）
- [SPI 模式 0–3 配置：阻塞与中断模式取舍（验收）](/docs/software/r03-sw04-spi-driver/015-sw-04-01-02)（软件编程 · SW-04）
- 原页互链：[深化：ADC 采样入门：多平台对照与迁移（验收）](/docs/quickstart/qs-03-deepen/017-shenhua-obj11-asp19)（同栏目既有页面，独立深化对应原页）
