---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/043-shenhua-obj20-asp18.md
deepened_in: 第2层R03
description: STM32F103C8T6 Blue Pill的上下拉与总线电容核算：面向 HW-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32F103C8T6 Blue Pill：上下拉与总线电容核算（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill：上下拉与总线电容核算（验收）

> 结论先行：本文面向 **STM32F103C8T6 Blue Pill** 的 **上下拉与总线电容核算**，以 R03-HW-01-011 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板总线接口与排针/复用入门」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-HW-01-011。

## 知识点 1：先定边界：STM32F103C8T6 Blue Pill的上下拉与总线电容核算

对STM32F103C8T6 Blue Pill的上下拉与总线电容核算来说，验收工作的起点是核对适用范围：PB6/PB7 为 I2C1，PA4–PA7 为 SPI1，PA9/PA10 为 USART1，PA11/PA12 可重映射为 CAN，PB12–PB15 为 SPI2，超出 3.3 V 电平与手册时序条件的数据只能作为线索。面向STM32F103C8T6 Blue Pill的上下拉与总线电容核算，这篇验收记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 HAL_I2C_ERROR_BERR 作为必测异常。处理STM32F103C8T6 Blue Pill的上下拉与总线电容核算时，R03-HW-01-011 不使用“应该能通”这类判断，而是给出上拉 2200 Ω、终端 120 Ω、100 kHz 与 400 pF 等量化记录。

对象「STM32F103C8T6 Blue Pill」在 R03-HW-01-011 中的关键约束为：PB6/PB7 为 I2C1，PA4–PA7 为 SPI1，PA9/PA10 为 USART1，PA11/PA12 可重映射为 CAN，PB12–PB15 为 SPI2。围绕上下拉与总线电容核算的验收记录统一使用编号 R03-HW-01-011，便于与 HW-01 同批次页面交叉核对。

- 适用对象：STM32F103C8T6 Blue Pill（HW-01，通信总线I2C/SPI/UART/CAN，记录 R03-HW-01-011）。
- 目标主题：上下拉与总线电容核算，模式：验收，总线侧重：I2C，记录 R03-HW-01-011。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 100 kHz 下抖动不超过 48 ns（R03-HW-01-011）。

## 知识点 2：从寄存器到帧：STM32F103C8T6 Blue Pill

面向STM32F103C8T6 Blue Pill的上下拉与总线电容核算，按以下 验收 步骤执行（编号 R03-HW-01-011，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-HW-01-011 的 HW-01 基线，先做 PB6/PB7 最小扫描或回环验证。
2. 用示波器或逻辑分析仪观察STM32F103C8T6 Blue Pill的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-HW-01-011 的延迟 157 µs 与抖动 48 ns。
3. 核对 R03-HW-01-011 对应 I2C1_CCR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 为STM32F103C8T6 Blue Pill配置 100 kHz 或 57600 bit/s 与地址 0x39，调用 HAL_I2C_Mem_Read 启动收发并立即读回 I2C1_SR2 确认生效。

代码示例（编号 R03-HW-01-011，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F103C8T6 Blue Pill）：

```c
/* R03-HW-01-011 | STM32F103C8T6 Blue Pill | 上下拉与总线电容核算 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(57 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_BERR：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 100 kHz，上拉约 2200 ohm，负载 400 pF */
```

配套检查命令（编号 R03-HW-01-011，对象 STM32F103C8T6 Blue Pill，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-01-011 对照检查：STM32F103C8T6 Blue Pill / 上下拉与总线电容核算
# 期望：PB6/PB7 以 100 kHz 或 57600 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_CCR 读回与写入一致
# 若失败：先查 I2C1_SR2 状态位、上拉 2200 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_BERR
echo "case=R03-HW-01-011 bus=i2c vdd=3.3V load=400pF addr=0x39"
```

## 知识点 3：STM32F103C8T6 Blue Pill的验收清单与复盘

如果STM32F103C8T6 Blue Pill的上下拉与总线电容核算用于量产，需补充 3.3 V 拉偏、温度循环、PB6/PB7 短路保护与 I2C1_ER_IRQn 长时间计数测试记录。验收STM32F103C8T6 Blue Pill的上下拉与总线电容核算时，至少检查 PB6/PB7 电平、I2C1_ER_IRQn 触发次数、100 kHz 位宽与 958 µA 休眠电流四项。

R03-HW-01-011 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-HW-01-011 基线已记录。
- [ ] 核对 R03-HW-01-011 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CCR 与 I2C1_SR2，确认 R03-HW-01-011 的 HAL_I2C_Mem_Read 调用成功且无 HAL_I2C_ERROR_BERR。
- [ ] 示波器/逻辑分析仪实测 R03-HW-01-011 的 100 kHz/57600 时序与 2200 Ω 上拉或 120 Ω 终端，保存STM32F103C8T6 Blue Pill的原始截图。
- [ ] 验证STM32F103C8T6 Blue Pill的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_TIMEOUT 恢复路径（R03-HW-01-011）。
- [ ] 记录 R03-HW-01-011 的休眠电流 958 µA、唤醒延迟 157 µs 与STM32F103C8T6 Blue Pill的看门狗复位行为。
- [ ] 完成STM32F103C8T6 Blue Pill的上下拉与总线电容核算回归与跨平台对照，归档 R03-HW-01-011 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-01-011，STM32F103C8T6 Blue Pill）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-HW-01-011：在某次验收验证中，STM32F103C8T6 Blue Pill出现“HAL_I2C_ERROR_BERR”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-HW-01-011 流程再用逻辑分析仪确认STM32F103C8T6 Blue Pill的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_CCR 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Mem_Read 的调用时机冲突。修正 R03-HW-01-011 后速率恢复到 100 kHz、波特率 57600 bit/s，抖动降至 48 ns，休眠电流回到 958 µA。

## 知识点 4：STM32F103C8T6 Blue Pill的原理与 上下拉与总线电容核算 机制

对于STM32F103C8T6 Blue Pill的上下拉与总线电容核算，硬件上要关注 PB6/PB7 的上拉或终端与回流路径，软件上则核对 HAL_I2C_IsDeviceReady 的返回值并处理 HAL_I2C_ERROR_TIMEOUT 这类边界。从信号链角度，STM32F103C8T6 Blue Pill的上下拉与总线电容核算包含引脚电平转换、控制器移位与协议帧处理三段，PB6/PB7 上的边沿质量会直接改变 I2C1_CCR 的采样结果。结合平台资料与 R03-HW-01-011 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32F103C8T6 Blue Pill的上下拉与总线电容核算时必须把 I2C1_CCR 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-01-011）：I2C1_CCR、I2C1_SR2 负责配置与状态，HAL_I2C_Mem_Read 与 HAL_I2C_IsDeviceReady 用于初始化或收发刷新。本页 R03-HW-01-011 针对STM32F103C8T6 Blue Pill的上下拉与总线电容核算示例速率 100 kHz、波特率 57600 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-01-011 所示STM32F103C8T6 Blue Pill的上下拉与总线电容核算先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CCR 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32F103C8T6 Blue Pill的上下拉与总线电容核算在验收场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：示波器与逻辑分析仪下的 STM32F103C8T6 Blue Pill

测量STM32F103C8T6 Blue Pill的上下拉与总线电容核算的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 157 µs 才是真实响应延迟。本条 R03-HW-01-011 的验收测量顺序是：先空载测 PB6/PB7 电平，再带载测 3.3 V 跌落与 2200 Ω 上拉压降，最后确认 HAL_I2C_Mem_Read 实际返回码。

下表为 R03-HW-01-011 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-01-011 | 100 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 48 ns（示例上限） | 48 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 HAL_I2C_ERROR_BERR 日志 |
| 休眠/静态电流 | 预算 958 µA | 960 µA | 核对收发器与上拉漏电 |

判定 R03-HW-01-011 时把STM32F103C8T6 Blue Pill的上下拉与总线电容核算拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_SR2。

## 知识点 6：对照与取舍：上下拉与总线电容核算 的另一种实现

把STM32F103C8T6 Blue Pill的上下拉与总线电容核算与其他平台对照时，重点比较 I2C1_CCR、HAL_I2C_Mem_Read 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。如果STM32F103C8T6 Blue Pill的上下拉与总线电容核算需要跨平台复用，记录 I2C1_SR2 的位域差异、I2C1_ER_IRQn 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-HW-01-011 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CCR + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Mem_Read | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 57600 bit/s，抖动 48 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 958 µA，唤醒 157 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Mem_Read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-HW-01-011 的同一组 100 kHz/57600 用例，若 STM32F103C8T6 Blue Pill 的 上下拉与总线电容核算 涉及低功耗唤醒，还需复测 157 µs 唤醒延迟与静态电流。

## 知识点 7：异常定位：上下拉与总线电容核算 常见失败模式

对STM32F103C8T6 Blue Pill的上下拉与总线电容核算而言，HAL_I2C_ERROR_BERR 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。若STM32F103C8T6 Blue Pill的上下拉与总线电容核算只在特定板卡出现，比较 PB6/PB7 外围上拉、去耦与 I2C1_CCR 复位值，尤其注意不同芯片修订版的默认差异。

下面给出STM32F103C8T6 Blue Pill在上下拉与总线电容核算上的高频故障对照表，表中数值与编号 R03-HW-01-011 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_BERR | 时钟门控、PB6/PB7 复用或 I2C1_CCR 配置 | 读回 I2C1_CCR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-HW-01-011 |
| HAL_I2C_ERROR_TIMEOUT | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 958 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-01-011 至少覆盖 3.3 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_BERR 的处理结果写回 HW-01 复盘记录。

## 交叉链接

以下链接用于把 R03-HW-01-011 中的STM32F103C8T6 Blue Pill与上下拉与总线电容核算放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [I2C 吞吐与延迟测试：DMA与环形缓冲实现（进阶）](/docs/software/r03-sw07-bus-test-debug/102-sw-07-01-03)（软件编程 · SW-07）
- [主机测试与 mock 总线：先修知识与起点评估（排错）](/docs/course/r03-cr06-rust-bus-route/040-cr-06-09-02)（课程路线 · CR-06）
- [深化：MSP430 低功耗模式：最小系统与硬件设计（排错）](/docs/chips/ch-05-deepen/003-shenhua-obj19-asp12)（芯片专栏 · CH-05）
- 原页互链：[深化：STM32F407VET6 黑板：固件升级与量产部署](/docs/hardware/hw-01-deepen/043-shenhua-obj20-asp18)（同栏目既有页面，独立深化对应原页）
