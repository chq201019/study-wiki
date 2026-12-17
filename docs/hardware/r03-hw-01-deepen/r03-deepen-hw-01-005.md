---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/002-shenhua-obj08-asp04.md
deepened_in: 第2层R03
description: STM32F103C8T6 Blue Pill的时序与建立保持核验：面向 HW-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32F103C8T6 Blue Pill：时序与建立保持核验（低功耗）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill：时序与建立保持核验（低功耗）

> 结论先行：本文面向 **STM32F103C8T6 Blue Pill** 的 **时序与建立保持核验**，以 R03-HW-01-005 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板总线接口与排针/复用入门」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-HW-01-005。

## 知识点 1：时序与建立保持核验落点：STM32F103C8T6 Blue Pill的判定口径

本条聚焦STM32F103C8T6 Blue Pill，把时序与建立保持核验落到 R03-HW-01-005 的可测指标上，要求同时留下 I2C1_CCR 读回、PB6/PB7 波形与协议分析仪帧记录三类证据。针对STM32F103C8T6 Blue Pill的时序与建立保持核验，本文把低功耗验收标准写成“PB6/PB7 为 I2C1，PA4–PA7 为 SPI1，PA9/PA10 为 USART1，PA11/PA12 可重映射为 CAN，PB12–PB15 为 SPI2”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。围绕STM32F103C8T6 Blue Pill开展时序与建立保持核验时，R03-HW-01-005 采用 STM32Cube/HAL 与 STM32 系列 平台、3.3 V 供电与 PB6/PB7 引脚，速率 1000 kHz、负载 300 pF，所有结论绑定这组条件。

对象「STM32F103C8T6 Blue Pill」在 R03-HW-01-005 中的关键约束为：PB6/PB7 为 I2C1，PA4–PA7 为 SPI1，PA9/PA10 为 USART1，PA11/PA12 可重映射为 CAN，PB12–PB15 为 SPI2。围绕时序与建立保持核验的低功耗记录统一使用编号 R03-HW-01-005，便于与 HW-01 同批次页面交叉核对。

- 适用对象：STM32F103C8T6 Blue Pill（HW-01，通信总线I2C/SPI/UART/CAN，记录 R03-HW-01-005）。
- 目标主题：时序与建立保持核验，模式：低功耗，总线侧重：I2C，记录 R03-HW-01-005。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 1000 kHz 下抖动不超过 5 ns（R03-HW-01-005）。

## 知识点 2：STM32F103C8T6 Blue Pill的故障树与错误码

对STM32F103C8T6 Blue Pill的时序与建立保持核验而言，HAL_I2C_ERROR_TIMEOUT 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。如果STM32F103C8T6 Blue Pill的时序与建立保持核验测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 I2C1_SR1 的时钟源与分频配置是否被其他代码改写。

下面给出STM32F103C8T6 Blue Pill在时序与建立保持核验上的高频故障对照表，表中数值与编号 R03-HW-01-005 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT | 时钟门控、PB6/PB7 复用或 I2C1_CCR 配置 | 读回 I2C1_CCR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-HW-01-005 |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 630 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-01-005 至少覆盖 3.3 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_TIMEOUT 的处理结果写回 HW-01 复盘记录。

## 知识点 3：时序与建立保持核验背后的硬件时序与寄存器

面向STM32F103C8T6 Blue Pill的时序与建立保持核验，本文用 R03-HW-01-005 的示例值说明：标称 1000 kHz 与实测位宽之间还可能存在 85 µs 的软件延迟与 5 ns 抖动。若把STM32F103C8T6 Blue Pill的时序与建立保持核验移植到另一颗芯片，先对比 I2C1_CCR、HAL_I2C_Mem_Read 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-HW-01-005 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32F103C8T6 Blue Pill的时序与建立保持核验时必须把 I2C1_CCR 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-01-005）：I2C1_CCR、I2C1_SR1 负责配置与状态，HAL_I2C_Mem_Read 与 HAL_I2C_IsDeviceReady 用于初始化或收发刷新。本页 R03-HW-01-005 针对STM32F103C8T6 Blue Pill的时序与建立保持核验示例速率 1000 kHz、波特率 19200 bit/s、上拉 10000 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-01-005 所示STM32F103C8T6 Blue Pill的时序与建立保持核验先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CCR 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32F103C8T6 Blue Pill的时序与建立保持核验在低功耗场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-HW-01-005：在某次低功耗验证中，STM32F103C8T6 Blue Pill出现“HAL_I2C_ERROR_TIMEOUT”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-HW-01-005 流程再用逻辑分析仪确认STM32F103C8T6 Blue Pill的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_CCR 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Mem_Read 的调用时机冲突。修正 R03-HW-01-005 后速率恢复到 1000 kHz、波特率 19200 bit/s，抖动降至 5 ns，休眠电流回到 630 µA。

## 知识点 4：STM32F103C8T6 Blue Pill的验收清单与复盘

对STM32F103C8T6 Blue Pill的时序与建立保持核验给出放行结论前，确认 PB6/PB7 为 I2C1，PA4–PA7 为 SPI1，PA9/PA10 为 USART1，PA11/PA12 可重映射为 CAN，PB12–PB15 为 SPI2 已被测试覆盖，且 HAL_I2C_ERROR_TIMEOUT 与 HAL_I2C_ERROR_AF（地址或数据 NACK） 均有可执行的恢复步骤。把STM32F103C8T6 Blue Pill的时序与建立保持核验交接给团队时，附上接线图、1000 kHz 速率设定、5 ns 抖动上限与 HAL_I2C_ERROR_AF（地址或数据 NACK） 的处理流程。

R03-HW-01-005 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-HW-01-005 基线已记录。
- [ ] 核对 R03-HW-01-005 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CCR 与 I2C1_SR1，确认 R03-HW-01-005 的 HAL_I2C_Mem_Read 调用成功且无 HAL_I2C_ERROR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R03-HW-01-005 的 1000 kHz/19200 时序与 10000 Ω 上拉或 60 Ω 终端，保存STM32F103C8T6 Blue Pill的原始截图。
- [ ] 验证STM32F103C8T6 Blue Pill的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_AF（地址或数据 NACK） 恢复路径（R03-HW-01-005）。
- [ ] 记录 R03-HW-01-005 的休眠电流 630 µA、唤醒延迟 85 µs 与STM32F103C8T6 Blue Pill的看门狗复位行为。
- [ ] 完成STM32F103C8T6 Blue Pill的时序与建立保持核验回归与跨平台对照，归档 R03-HW-01-005 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-01-005，STM32F103C8T6 Blue Pill）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：从寄存器到帧：STM32F103C8T6 Blue Pill

面向STM32F103C8T6 Blue Pill的时序与建立保持核验，按以下 低功耗 步骤执行（编号 R03-HW-01-005，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为STM32F103C8T6 Blue Pill配置 1000 kHz 或 19200 bit/s 与地址 0x50，调用 HAL_I2C_Mem_Read 启动收发并立即读回 I2C1_SR1 确认生效。
2. 用示波器或逻辑分析仪观察STM32F103C8T6 Blue Pill的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-HW-01-005 的延迟 85 µs 与抖动 5 ns。
3. 向STM32F103C8T6 Blue Pill的时序与建立保持核验注入 HAL_I2C_ERROR_TIMEOUT 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-HW-01-005 的错误码与恢复路径符合预期。
4. 保存 R03-HW-01-005 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32F103C8T6 Blue Pill的跨栏目链接。

代码示例（编号 R03-HW-01-005，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F103C8T6 Blue Pill）：

```c
/* R03-HW-01-005 | STM32F103C8T6 Blue Pill | 时序与建立保持核验 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(80 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_TIMEOUT：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 1000 kHz，上拉约 10000 ohm，负载 300 pF */
```

配套检查命令（编号 R03-HW-01-005，对象 STM32F103C8T6 Blue Pill，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-01-005 对照检查：STM32F103C8T6 Blue Pill / 时序与建立保持核验
# 期望：PB6/PB7 以 1000 kHz 或 19200 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_CCR 读回与写入一致
# 若失败：先查 I2C1_SR1 状态位、上拉 10000 ohm/终端 60 ohm、共地与 HAL_I2C_ERROR_TIMEOUT
echo "case=R03-HW-01-005 bus=i2c vdd=3.3V load=300pF addr=0x50"
```

## 知识点 6：测量记录：时序与建立保持核验 在 STM32F103C8T6 Blue Pill 上的表现

对STM32F103C8T6 Blue Pill的时序与建立保持核验进行拉偏测试时，把 3.3 V 调低 10% 并提高总线电容到 300 pF，观察 I2C1_ER_IRQn 是否丢事件以及 PB6/PB7 电平是否满足阈值。在 R03-HW-01-005 的台架上，STM32F103C8T6 Blue Pill的时序与建立保持核验通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-HW-01-005 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-01-005 | 1000 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 5 ns（示例上限） | 5 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 HAL_I2C_ERROR_TIMEOUT 日志 |
| 休眠/静态电流 | 预算 630 µA | 630 µA | 核对收发器与上拉漏电 |

判定 R03-HW-01-005 时把STM32F103C8T6 Blue Pill的时序与建立保持核验拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_SR1。

## 知识点 7：STM32F103C8T6 Blue Pill在速率、功耗与版本间的权衡

从量产角度，STM32F103C8T6 Blue Pill的时序与建立保持核验的 HAL_I2C_ERROR_TIMEOUT 与 HAL_I2C_ERROR_AF（地址或数据 NACK） 应纳入产测脚本，配合 PB6/PB7 回环与 I2C1_ER_IRQn 计数判定，避免不良品流入下一工位。在 R03-HW-01-005 的对照实验中，STM32F103C8T6 Blue Pill的时序与建立保持核验分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 I2C1_CCR 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-HW-01-005 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CCR + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Mem_Read | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 19200 bit/s，抖动 5 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 630 µA，唤醒 85 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Mem_Read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-HW-01-005 的同一组 1000 kHz/19200 用例，若 STM32F103C8T6 Blue Pill 的 时序与建立保持核验 涉及低功耗唤醒，还需复测 85 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-HW-01-005 中的STM32F103C8T6 Blue Pill与时序与建立保持核验放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [UDS 诊断服务入门：低功耗唤醒与总线保持（低功耗）](/docs/software/r03-sw06-can-protocol-stack/164-sw-06-11-14)（软件编程 · SW-06）
- [总线一致性测试计划：工具清单与环境准备（对照）](/docs/course/r03-cr10-bus-cert-interview/037-cr-10-01-16)（课程路线 · CR-10）
- [ESP32 RS485 模式：寄存器位域与初始化顺序（面试）](/docs/chips/r03-ch02-esp-bus/019-ch-02-07-04)（芯片专栏 · CH-02）
- 原页互链：[深化：RP2040 Pico：电气特性与安全边界（复盘）](/docs/hardware/hw-01-deepen/002-shenhua-obj08-asp04)（同栏目既有页面，独立深化对应原页）
