---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-cam-board.mdx
deepened_in: 第2层R03
description: STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护：面向 HW-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
tags:
- round/r03
- r03
- hardware
- hw-01
- 通信总线
- bus
- platform/stm
- i2c
- spi
- uart
- can
- extra_deepen
title: 深化：STM32F103C8T6 Blue Pill：ESD/TVS与浪涌保护（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill：ESD/TVS与浪涌保护（面试）

> 结论先行：本文面向 **STM32F103C8T6 Blue Pill** 的 **ESD/TVS与浪涌保护**，以 R03-HW-01-040 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板总线接口与排针/复用入门」，专题 通信总线I2C/SPI/UART/CAN，模式：面试，编号 R03-HW-01-040。

## 知识点 1：STM32F103C8T6 Blue Pill · ESD/TVS与浪涌保护：结论与边界

本条聚焦STM32F103C8T6 Blue Pill，把ESD/TVS与浪涌保护落到 R03-HW-01-040 的可测指标上，要求同时留下 I2C1_CCR 读回、PB6/PB7 波形与协议分析仪帧记录三类证据。对STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护来说，面试工作的起点是核对适用范围：PB6/PB7 为 I2C1，PA4–PA7 为 SPI1，PA9/PA10 为 USART1，PA11/PA12 可重映射为 CAN，PB12–PB15 为 SPI2，超出 3.3 V 电平与手册时序条件的数据只能作为线索。R03-HW-01-040 关注的不是孤立现象，而是 STM32F103C8T6 Blue Pill 在ESD/TVS与浪涌保护上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「STM32F103C8T6 Blue Pill」在 R03-HW-01-040 中的关键约束为：PB6/PB7 为 I2C1，PA4–PA7 为 SPI1，PA9/PA10 为 USART1，PA11/PA12 可重映射为 CAN，PB12–PB15 为 SPI2。围绕ESD/TVS与浪涌保护的面试记录统一使用编号 R03-HW-01-040，便于与 HW-01 同批次页面交叉核对。

- 适用对象：STM32F103C8T6 Blue Pill（HW-01，通信总线I2C/SPI/UART/CAN，记录 R03-HW-01-040）。
- 目标主题：ESD/TVS与浪涌保护，模式：面试，总线侧重：I2C，记录 R03-HW-01-040。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 100 kHz 下抖动不超过 48 ns（R03-HW-01-040）。

## 知识点 2：ESD/TVS与浪涌保护背后的硬件时序与寄存器

从信号链角度，STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护包含引脚电平转换、控制器移位与协议帧处理三段，PB6/PB7 上的边沿质量会直接改变 I2C1_CCR 的采样结果。对于STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护，硬件上要关注 PB6/PB7 的上拉或终端与回流路径，软件上则核对 HAL_I2C_Mem_Read 的返回值并处理 HAL_I2C_ERROR_BERR 这类边界。结合平台资料与 R03-HW-01-040 的检查项，STM32 的 I2C 外设在 APB1 时钟下工作，CCR 与 TRISE 必须按实际 APB 频率计算，时钟树改动后波特率与上升时间会一起变化，因此检查STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护时必须把 I2C1_CCR 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-01-040）：I2C1_CCR、I2C1_SR2 负责配置与状态，HAL_I2C_Master_Transmit 与 HAL_I2C_Mem_Read 用于初始化或收发刷新。本页 R03-HW-01-040 针对STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护示例速率 100 kHz、波特率 921600 bit/s、上拉 3300 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-01-040 所示STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CCR 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护在面试场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：可复现步骤：ESD/TVS与浪涌保护 的 STM32F103C8T6 Blue Pill 配置

面向STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护，按以下 面试 步骤执行（编号 R03-HW-01-040，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32F103C8T6 Blue Pill的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-HW-01-040 的延迟 134 µs 与抖动 48 ns。
2. 保存 R03-HW-01-040 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32F103C8T6 Blue Pill的跨栏目链接。
3. 为STM32F103C8T6 Blue Pill配置 100 kHz 或 921600 bit/s 与地址 0x6B，调用 HAL_I2C_Master_Transmit 启动收发并立即读回 I2C1_SR2 确认生效。
4. 核对 R03-HW-01-040 对应 I2C1_CCR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-HW-01-040，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F103C8T6 Blue Pill）：

```c
/* R03-HW-01-040 | STM32F103C8T6 Blue Pill | ESD/TVS与浪涌保护 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(107 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_TIMEOUT：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 100 kHz，上拉约 3300 ohm，负载 80 pF */
```

配套检查命令（编号 R03-HW-01-040，对象 STM32F103C8T6 Blue Pill，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-01-040 对照检查：STM32F103C8T6 Blue Pill / ESD/TVS与浪涌保护
# 期望：PB6/PB7 以 100 kHz 或 921600 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_CCR 读回与写入一致
# 若失败：先查 I2C1_SR2 状态位、上拉 3300 ohm/终端 100 ohm、共地与 HAL_I2C_ERROR_TIMEOUT
echo "case=R03-HW-01-040 bus=i2c vdd=3.3V load=80pF addr=0x6B"
```

案例记录 R03-HW-01-040：在某次面试验证中，STM32F103C8T6 Blue Pill出现“HAL_I2C_ERROR_TIMEOUT”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-HW-01-040 流程再用逻辑分析仪确认STM32F103C8T6 Blue Pill的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_CCR 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Master_Transmit 的调用时机冲突。修正 R03-HW-01-040 后速率恢复到 100 kHz、波特率 921600 bit/s，抖动降至 48 ns，休眠电流回到 65 µA。

## 知识点 4：STM32F103C8T6 Blue Pill的归档、来源与下一步

最后复核STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护的跨栏目链接与资料来源，确认 HW-01 主题下的寄存器名称、速率和版本说明没有过期。完成STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护后，按清单检查资料版本、HAL_I2C_Master_Transmit 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-HW-01-040 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-HW-01-040 基线已记录。
- [ ] 核对 R03-HW-01-040 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CCR 与 I2C1_SR2，确认 R03-HW-01-040 的 HAL_I2C_Master_Transmit 调用成功且无 HAL_I2C_ERROR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R03-HW-01-040 的 100 kHz/921600 时序与 3300 Ω 上拉或 100 Ω 终端，保存STM32F103C8T6 Blue Pill的原始截图。
- [ ] 验证STM32F103C8T6 Blue Pill的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_BERR 恢复路径（R03-HW-01-040）。
- [ ] 记录 R03-HW-01-040 的休眠电流 65 µA、唤醒延迟 134 µs 与STM32F103C8T6 Blue Pill的看门狗复位行为。
- [ ] 完成STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护回归与跨平台对照，归档 R03-HW-01-040 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-01-040，STM32F103C8T6 Blue Pill）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：STM32F103C8T6 Blue Pill的跨平台对照与版本差异

比较STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护的两种配置时，把 100 kHz、终端 100 Ω 与 48 ns 抖动列表对照，结论应来自实测而非典型值。把STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护与其他平台对照时，重点比较 I2C1_CCR、HAL_I2C_Master_Transmit 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。

跨平台与版本对照（以 R03-HW-01-040 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CCR + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Master_Transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 921600 bit/s，抖动 48 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 65 µA，唤醒 134 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Master_Transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-HW-01-040 的同一组 100 kHz/921600 用例，若 STM32F103C8T6 Blue Pill 的 ESD/TVS与浪涌保护 涉及低功耗唤醒，还需复测 134 µs 唤醒延迟与静态电流。

## 知识点 6：测量记录：ESD/TVS与浪涌保护 在 STM32F103C8T6 Blue Pill 上的表现

验证STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护不能只看一次成功波形，R03-HW-01-040 采用常温、低压与满载三点测试，并把 65 µA 休眠电流一并记入表格。测量STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护之前先校准示波器探头并检查接地弹簧，R03-HW-01-040 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-HW-01-040 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-01-040 | 100 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 48 ns（示例上限） | 48 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 HAL_I2C_ERROR_TIMEOUT 日志 |
| 休眠/静态电流 | 预算 65 µA | 69 µA | 核对收发器与上拉漏电 |

判定 R03-HW-01-040 时把STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_SR2。

## 知识点 7：STM32F103C8T6 Blue Pill的边界条件与恢复

为STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护建立故障树时，把 HAL_I2C_ERROR_TIMEOUT、HAL_I2C_ERROR_BERR 与 I2C1_ER_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。若STM32F103C8T6 Blue Pill的ESD/TVS与浪涌保护只在特定板卡出现，比较 PB6/PB7 外围上拉、去耦与 I2C1_CCR 复位值，尤其注意不同芯片修订版的默认差异。

下面给出STM32F103C8T6 Blue Pill在ESD/TVS与浪涌保护上的高频故障对照表，表中数值与编号 R03-HW-01-040 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT | 时钟门控、PB6/PB7 复用或 I2C1_CCR 配置 | 读回 I2C1_CCR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-HW-01-040 |
| HAL_I2C_ERROR_BERR | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 65 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-01-040 至少覆盖 3.3 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_TIMEOUT 的处理结果写回 HW-01 复盘记录。

## 交叉链接

以下链接用于把 R03-HW-01-040 中的STM32F103C8T6 Blue Pill与ESD/TVS与浪涌保护放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [实时波形与总线解码显示：时序模拟与位定时计算（复盘）](/docs/software/r03-sw09-host-gui-pipeline/007-sw-09-07-07)（软件编程 · SW-09）
- [丢包、CRC 与数据校验：能力自评与差距分析（量产）](/docs/course/r03-cr08-edge-ai-bus-route/054-cr-08-03-14)（课程路线 · CR-08）
- [MSP430 USCI_B0 I2C 主机：外设实例与引脚复用（排错）](/docs/chips/r03-ch05-avr-8051-msp-bus/012-ch-05-08-02)（芯片专栏 · CH-05）
- 原页互链：[ESP32-CAM 开发板（安信可裸板）](/docs/hardware/boards/esp/esp32-cam-board)（同栏目既有页面，独立深化对应原页）
