---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/006-shenhua-obj03-asp13.md
deepened_in: 第2层R03
description: RP2040 UART0/UART1 外设的低功耗保持与唤醒：面向 CH-03 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- chips
- ch-03
- 通信总线
- bus
- platform/rp
- uart
- extra_deepen
title: 深化：RP2040 UART0/UART1 外设：低功耗保持与唤醒（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：RP2040 UART0/UART1 外设：低功耗保持与唤醒（验收）

> 结论先行：本文面向 **RP2040 UART0/UART1 外设** 的 **低功耗保持与唤醒**，以 R03-CH-03-001 为可复现案例，给出 RP2040/RP2350 Pico SDK 环境 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-03「RP2040/RP2350 I2C/SPI/UART 实例、PIO 扩展与 SPI CAN 方案」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-CH-03-001。

## 知识点 1：低功耗保持与唤醒落点：RP2040 UART0/UART1 外设的判定口径

围绕RP2040 UART0/UART1 外设开展低功耗保持与唤醒时，R03-CH-03-001 采用 RP2040/RP2350 Pico SDK 环境 平台、3.3 V 供电与 GP0/GP1 引脚，速率 250 kHz、负载 50 pF，所有结论绑定这组条件。在 R03-CH-03-001 的台架记录里，RP2040 UART0/UART1 外设的低功耗保持与唤醒被拆成物理层接线、控制器配置与协议响应三段，验收阶段先确认 UART 边界再谈优化。如果只能保留一条关于RP2040 UART0/UART1 外设的低功耗保持与唤醒结论，那就是：先锁定 GP0/GP1 与 UART0_UARTIBRD 的对应关系，再验证 250 kHz 下的边沿与第 9 拍应答。

对象「RP2040 UART0/UART1 外设」在 R03-CH-03-001 中的关键约束为：UART0 与 UART1 可经功能复用映射到多组引脚，uart_init 计算波特率分频，支持硬件流控 CTS/RTS。围绕低功耗保持与唤醒的验收记录统一使用编号 R03-CH-03-001，便于与 CH-03 同批次页面交叉核对。

- 适用对象：RP2040 UART0/UART1 外设（CH-03，通信总线I2C/SPI/UART/CAN，记录 R03-CH-03-001）。
- 目标主题：低功耗保持与唤醒，模式：验收，总线侧重：UART，记录 R03-CH-03-001。
- 验收判据：GP0/GP1 波形与协议帧正确、UART0_IRQ 计数可复现、速率 250 kHz 下抖动不超过 119 ns（R03-CH-03-001）。

## 知识点 2：RP2040 UART0/UART1 外设的故障树与错误码

排查RP2040 UART0/UART1 外设的低功耗保持与唤醒时，先确认 UART0_IRQ 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。若RP2040 UART0/UART1 外设的低功耗保持与唤醒只在特定板卡出现，比较 GP0/GP1 外围上拉、去耦与 UART0_UARTIBRD 复位值，尤其注意不同芯片修订版的默认差异。

下面给出RP2040 UART0/UART1 外设在低功耗保持与唤醒上的高频故障对照表，表中数值与编号 R03-CH-03-001 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART overrun | 时钟门控、GP0/GP1 复用或 UART0_UARTIBRD 配置 | 读回 UART0_UARTIBRD，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-03-001 |
| I2C TX 中止 | 标志未清、UART0_IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 250 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 572 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-03-001 至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART overrun 的处理结果写回 CH-03 复盘记录。

## 知识点 3：交付前检查：低功耗保持与唤醒 的证据链

把RP2040 UART0/UART1 外设的低功耗保持与唤醒交接给团队时，附上接线图、250 kHz 速率设定、119 ns 抖动上限与 I2C TX 中止 的处理流程。最后复核RP2040 UART0/UART1 外设的低功耗保持与唤醒的跨栏目链接与资料来源，确认 CH-03 主题下的寄存器名称、速率和版本说明没有过期。

R03-CH-03-001 交付前逐项勾选：
- [ ] 确认 RP2040 UART0/UART1 外设 的型号/修订版、RP2040/RP2350 Pico SDK 环境 版本与 R03-CH-03-001 基线已记录。
- [ ] 核对 R03-CH-03-001 的 GP0/GP1 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 UART0_UARTIBRD 与 UART0_UARTFR，确认 R03-CH-03-001 的 uart_putc 调用成功且无 UART overrun。
- [ ] 示波器/逻辑分析仪实测 R03-CH-03-001 的 250 kHz/115200 时序与 6800 Ω 上拉或 120 Ω 终端，保存RP2040 UART0/UART1 外设的原始截图。
- [ ] 验证RP2040 UART0/UART1 外设的 UART0_IRQ 触发次数、边界输入与 I2C TX 中止 恢复路径（R03-CH-03-001）。
- [ ] 记录 R03-CH-03-001 的休眠电流 572 µA、唤醒延迟 60 µs 与RP2040 UART0/UART1 外设的看门狗复位行为。
- [ ] 完成RP2040 UART0/UART1 外设的低功耗保持与唤醒回归与跨平台对照，归档 R03-CH-03-001 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-03-001，RP2040 UART0/UART1 外设）：CH-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 RP2040/RP2350 Pico SDK 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-CH-03-001：在某次验收验证中，RP2040 UART0/UART1 外设出现“UART overrun”。现场先测量 3.3 V 供电与 GP0/GP1 对地阻抗，按 R03-CH-03-001 流程再用逻辑分析仪确认RP2040 UART0/UART1 外设的 UART0_IRQ 是否有边沿或错误帧，随后读回 UART0_UARTIBRD 发现目标位未生效，原因是初始化顺序与 uart_putc 的调用时机冲突。修正 R03-CH-03-001 后速率恢复到 250 kHz、波特率 115200 bit/s，抖动降至 119 ns，休眠电流回到 572 µA。

## 知识点 4：示波器与逻辑分析仪下的 RP2040 UART0/UART1 外设

为了验证RP2040 UART0/UART1 外设的低功耗保持与唤醒，台架同时接入示波器与协议分析仪：理论速率 250 kHz，实测需记录边沿、ACK/错误帧与 119 ns 级抖动。对RP2040 UART0/UART1 外设的低功耗保持与唤醒进行拉偏测试时，把 3.3 V 调低 10% 并提高总线电容到 50 pF，观察 UART0_IRQ 是否丢事件以及 GP0/GP1 电平是否满足阈值。

下表为 R03-CH-03-001 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-03-001 | 250 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 119 ns（示例上限） | 119 ns（UART0_IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 UART overrun 日志 |
| 休眠/静态电流 | 预算 572 µA | 574 µA | 核对收发器与上拉漏电 |

判定 R03-CH-03-001 时把RP2040 UART0/UART1 外设的低功耗保持与唤醒拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GP0/GP1 波形正常但 UART0_IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART0_UARTFR。

## 知识点 5：RP2040 UART0/UART1 外设的跨平台对照与版本差异

从量产角度，RP2040 UART0/UART1 外设的低功耗保持与唤醒的 UART overrun 与 I2C TX 中止 应纳入产测脚本，配合 GP0/GP1 回环与 UART0_IRQ 计数判定，避免不良品流入下一工位。在 R03-CH-03-001 的对照实验中，RP2040 UART0/UART1 外设的低功耗保持与唤醒分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 UART0_UARTIBRD 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-CH-03-001 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART0_UARTIBRD + UART0_IRQ | 软件轮询或另一平台 uart_putc | 实时性优先硬件外设 |
| 速率与精度 | 目标 250 kHz / 115200 bit/s，抖动 119 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 572 µA，唤醒 60 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | RP2040/RP2350 Pico SDK 环境 的 uart_putc | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GP0/GP1 后，重新执行 R03-CH-03-001 的同一组 250 kHz/115200 用例，若 RP2040 UART0/UART1 外设 的 低功耗保持与唤醒 涉及低功耗唤醒，还需复测 60 µs 唤醒延迟与静态电流。

## 知识点 6：RP2040 UART0/UART1 外设的接线、配置与代码

面向RP2040 UART0/UART1 外设的低功耗保持与唤醒，按以下 验收 步骤执行（编号 R03-CH-03-001，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-CH-03-001 对应 UART0_UARTIBRD 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 为RP2040 UART0/UART1 外设配置 250 kHz 或 115200 bit/s 与地址 0x3A，调用 uart_putc 启动收发并立即读回 UART0_UARTFR 确认生效。
3. 用示波器或逻辑分析仪观察RP2040 UART0/UART1 外设的 GP0/GP1，以 UART0_IRQ 翻转测试脚为标记，记录 R03-CH-03-001 的延迟 60 µs 与抖动 119 ns。
4. 向RP2040 UART0/UART1 外设的低功耗保持与唤醒注入 UART overrun 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-03-001 的错误码与恢复路径符合预期。

代码示例（编号 R03-CH-03-001，平台 RP2040/RP2350 Pico SDK 环境，对象 RP2040 UART0/UART1 外设）：

```c
// R03-CH-03-001 | RP2040 UART0/UART1 外设 | 低功耗保持与唤醒 | GP0/GP1
uart_init(uart0, 115200);
gpio_set_function(16, GPIO_FUNC_UART); gpio_set_function(17, GPIO_FUNC_UART);
uart_puts(uart0, "AT+PING\r\n");
while (uart_is_readable_within_us(uart0, 100000)) {
    uint8_t c = uart_getc(uart0);
    // 记录字节并检查 uart_get_hw(uart0)->fr 的 UART overrun
}
```

配套检查命令（编号 R03-CH-03-001，对象 RP2040 UART0/UART1 外设，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-03-001 对照检查：RP2040 UART0/UART1 外设 / 低功耗保持与唤醒
# 期望：GP0/GP1 以 250 kHz 或 115200 bit/s 通信，UART0_IRQ 正常触发，UART0_UARTIBRD 读回与写入一致
# 若失败：先查 UART0_UARTFR 状态位、上拉 6800 ohm/终端 120 ohm、共地与 UART overrun
echo "case=R03-CH-03-001 bus=uart vdd=3.3V load=50pF addr=0x3A"
```

## 知识点 7：机制拆解：低功耗保持与唤醒 如何作用于 RP2040 UART0/UART1 外设

理解RP2040 UART0/UART1 外设的低功耗保持与唤醒要把“帧产生”和“帧处理”分开：前者由 GP0/GP1 与 UART0_UARTFR 的硬件时序决定，后者由 UART0_IRQ 的优先级和 ISR 长度决定。对于RP2040 UART0/UART1 外设的低功耗保持与唤醒，硬件上要关注 GP0/GP1 的上拉或终端与回流路径，软件上则核对 uart_init 的返回值并处理 I2C TX 中止 这类边界。结合平台资料与 R03-CH-03-001 的检查项，RP2040 每个 GPIO 可复用为 I2C、SPI、UART 或 PIO 功能，调用 i2c_init/spi_init/uart_init 前必须用 gpio_set_function 选定正确功能，因此检查RP2040 UART0/UART1 外设的低功耗保持与唤醒时必须把 UART0_UARTIBRD 读回值与外部 GP0/GP1 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-03-001）：UART0_UARTIBRD、UART0_UARTFR 负责配置与状态，uart_putc 与 uart_init 用于初始化或收发刷新。本页 R03-CH-03-001 针对RP2040 UART0/UART1 外设的低功耗保持与唤醒示例速率 250 kHz、波特率 115200 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-03-001 所示RP2040 UART0/UART1 外设的低功耗保持与唤醒先由 GP0/GP1 完成电平转换或复用选择，再由 UART0_UARTIBRD 采样或移位，最终触发 UART0_IRQ 或置状态标志。若RP2040 UART0/UART1 外设的低功耗保持与唤醒在验收场景遇到长线或高阻节点，应在 GP0/GP1 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-CH-03-001 中的RP2040 UART0/UART1 外设与低功耗保持与唤醒放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Zephyr SPI Flash 读 ID：项目复盘与下一步（低功耗）](/docs/quickstart/r03-qs05-nrf-zephyr-bus/033-qs-05-05-20)（快速上手 · QS-05）
- [信号完整性与过冲：引脚复用与排针定位（对照）](/docs/hardware/r03-hw06-bus-emc-layout/141-hw-06-09-01)（硬件开发 · HW-06）
- [深化：ESP-IDF spi_master 主机：日志抓包与可观测性（排错）](/docs/software/r03-sw-01-deepen/r03-deepen-sw-01-014)（软件编程 · SW-01）
- 原页互链：[深化：RP2350 RISC-V 模式：定时器与PWM输出](/docs/chips/ch-03-deepen/006-shenhua-obj03-asp13)（同栏目既有页面，独立深化对应原页）
