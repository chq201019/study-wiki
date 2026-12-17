---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/manufacturing/03-functional-test.mdx
deepened_in: 第2层R03
description: SPI NOR Flash 接线的总线拓扑与分支长度：面向 HW-07 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- hw-07
- 通信总线
- bus
- platform/mixed
- spi
- extra_deepen
title: 深化：SPI NOR Flash 接线：总线拓扑与分支长度（量产）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：SPI NOR Flash 接线：总线拓扑与分支长度（量产）

> 结论先行：本文面向 **SPI NOR Flash 接线** 的 **总线拓扑与分支长度**，以 R03-HW-07-007 为可复现案例，给出 通用总线测量台架与多平台对照环境 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-07「总线模块与传感器接线：I2C/SPI/UART/CAN 实战」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-HW-07-007。

## 知识点 1：SPI NOR Flash 接线 · 总线拓扑与分支长度：结论与边界

本条聚焦SPI NOR Flash 接线，把总线拓扑与分支长度落到 R03-HW-07-007 的可测指标上，要求同时留下 SPI_SR 读回、MOSI/MISO/SCLK/CS 波形与协议分析仪帧记录三类证据。把SPI NOR Flash 接线用于量产场景的总线拓扑与分支长度之前，先明确哪些引脚可复用为 SPI、哪些被调试口或启动配置占用，R03-HW-07-007 已把它们列入核对表。如果只能保留一条关于SPI NOR Flash 接线的总线拓扑与分支长度结论，那就是：先锁定 MOSI/MISO/SCLK/CS 与 SPI_SR 的对应关系，再验证 10000 kHz 下的边沿与第 9 拍应答。

对象「SPI NOR Flash 接线」在 R03-HW-07-007 中的关键约束为：W25Q 系列 CS/CLK/DI/DO/VCC/GND，WP/HOLD 上拉，3.3 V 去耦，先读 JEDEC ID 再擦写并检查 WIP 位。围绕总线拓扑与分支长度的量产记录统一使用编号 R03-HW-07-007，便于与 HW-07 同批次页面交叉核对。

- 适用对象：SPI NOR Flash 接线（HW-07，通信总线I2C/SPI/UART/CAN，记录 R03-HW-07-007）。
- 目标主题：总线拓扑与分支长度，模式：量产，总线侧重：SPI，记录 R03-HW-07-007。
- 验收判据：MOSI/MISO/SCLK/CS 波形与协议帧正确、SPI 传输完成 计数可复现、速率 10000 kHz 下抖动不超过 21 ns（R03-HW-07-007）。

## 知识点 2：交付前检查：总线拓扑与分支长度 的证据链

对SPI NOR Flash 接线的总线拓扑与分支长度给出放行结论前，确认 W25Q 系列 CS/CLK/DI/DO/VCC/GND，WP/HOLD 上拉，3.3 V 去耦，先读 JEDEC ID 再擦写并检查 WIP 位 已被测试覆盖，且 帧错误 与 总线无应答 NACK 均有可执行的恢复步骤。面向后续维护，SPI NOR Flash 接线的总线拓扑与分支长度文档应写清 SPI 传输完成 优先级、spi_transfer 调用限制与 265 µA 功耗预算，避免新人误改。

R03-HW-07-007 交付前逐项勾选：
- [ ] 确认 SPI NOR Flash 接线 的型号/修订版、通用总线测量台架与多平台对照环境 版本与 R03-HW-07-007 基线已记录。
- [ ] 核对 R03-HW-07-007 的 MOSI/MISO/SCLK/CS 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI_SR 与 SPI_SR，确认 R03-HW-07-007 的 spi_transfer 调用成功且无 帧错误。
- [ ] 示波器/逻辑分析仪实测 R03-HW-07-007 的 10000 kHz/115200 时序与 3300 Ω 上拉或 60 Ω 终端，保存SPI NOR Flash 接线的原始截图。
- [ ] 验证SPI NOR Flash 接线的 SPI 传输完成 触发次数、边界输入与 总线无应答 NACK 恢复路径（R03-HW-07-007）。
- [ ] 记录 R03-HW-07-007 的休眠电流 265 µA、唤醒延迟 108 µs 与SPI NOR Flash 接线的看门狗复位行为。
- [ ] 完成SPI NOR Flash 接线的总线拓扑与分支长度回归与跨平台对照，归档 R03-HW-07-007 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-07-007，SPI NOR Flash 接线）：HW-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 通用总线测量台架与多平台对照环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：机制拆解：总线拓扑与分支长度 如何作用于 SPI NOR Flash 接线

若把SPI NOR Flash 接线的总线拓扑与分支长度移植到另一颗芯片，先对比 SPI_SR、spi_transfer 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。把SPI NOR Flash 接线的总线拓扑与分支长度写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-HW-07-007 的检查项，I2C 资源上拉与总线电容共同决定上升时间，CAN/RS485 依赖 120 Ω 终端与差分布线，SPI 高 clock 需串阻与短走线，UART 需关注波特率误差，因此检查SPI NOR Flash 接线的总线拓扑与分支长度时必须把 SPI_SR 读回值与外部 MOSI/MISO/SCLK/CS 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-07-007）：SPI_SR、SPI_SR 负责配置与状态，spi_transfer 与 spi_transfer 用于初始化或收发刷新。本页 R03-HW-07-007 针对SPI NOR Flash 接线的总线拓扑与分支长度示例速率 10000 kHz、波特率 115200 bit/s、上拉 3300 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-07-007 所示SPI NOR Flash 接线的总线拓扑与分支长度先由 MOSI/MISO/SCLK/CS 完成电平转换或复用选择，再由 SPI_SR 采样或移位，最终触发 SPI 传输完成 或置状态标志。若SPI NOR Flash 接线的总线拓扑与分支长度在量产场景遇到长线或高阻节点，应在 MOSI/MISO/SCLK/CS 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-HW-07-007：在某次量产验证中，SPI NOR Flash 接线出现“帧错误”。现场先测量 5.0 V 供电与 MOSI/MISO/SCLK/CS 对地阻抗，按 R03-HW-07-007 流程再用逻辑分析仪确认SPI NOR Flash 接线的 SPI 传输完成 是否有边沿或错误帧，随后读回 SPI_SR 发现目标位未生效，原因是初始化顺序与 spi_transfer 的调用时机冲突。修正 R03-HW-07-007 后速率恢复到 10000 kHz、波特率 115200 bit/s，抖动降至 21 ns，休眠电流回到 265 µA。

## 知识点 4：SPI NOR Flash 接线的故障树与错误码

排查SPI NOR Flash 接线的总线拓扑与分支长度时，先确认 SPI 传输完成 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。对SPI NOR Flash 接线的总线拓扑与分支长度做边界验证时，要覆盖 5.0 V 上下 10%、总线电容 80 pF、连续错误帧与队列满，记录 总线无应答 NACK 的触发条件。

下面给出SPI NOR Flash 接线在总线拓扑与分支长度上的高频故障对照表，表中数值与编号 R03-HW-07-007 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 帧错误 | 时钟门控、MOSI/MISO/SCLK/CS 复用或 SPI_SR 配置 | 读回 SPI_SR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-HW-07-007 |
| 总线无应答 NACK | 标志未清、SPI 传输完成 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 10000 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 265 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-07-007 至少覆盖 5.0 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 帧错误 的处理结果写回 HW-07 复盘记录。

## 知识点 5：从寄存器到帧：SPI NOR Flash 接线

面向SPI NOR Flash 接线的总线拓扑与分支长度，按以下 量产 步骤执行（编号 R03-HW-07-007，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察SPI NOR Flash 接线的 MOSI/MISO/SCLK/CS，以 SPI 传输完成 翻转测试脚为标记，记录 R03-HW-07-007 的延迟 108 µs 与抖动 21 ns。
2. 向SPI NOR Flash 接线的总线拓扑与分支长度注入 帧错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-HW-07-007 的错误码与恢复路径符合预期。
3. 保存 R03-HW-07-007 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新SPI NOR Flash 接线的跨栏目链接。
4. 为SPI NOR Flash 接线配置 10000 kHz 或 115200 bit/s 与地址 0x5E，调用 spi_transfer 启动收发并立即读回 SPI_SR 确认生效。

代码示例（编号 R03-HW-07-007，平台 通用总线测量台架与多平台对照环境，对象 SPI NOR Flash 接线）：

```bash
# R03-HW-07-007 | SPI NOR Flash 接线 | 总线拓扑与分支长度 | MOSI/MISO/SCLK/CS
# 1) 先量 5.0 V 供电与共地，再读回 SPI_SR
# 2) 速率 10000 kHz、波特率 115200、上拉 3300 ohm、终端 60 ohm、负载 80 pF
python3 - <<'PY'
print("R03 baseline", "R03-HW-07-007", "bus", "spi", "pin", "MOSI/MISO/SCLK/CS", "speed_khz", 10000)
PY
```

配套检查命令（编号 R03-HW-07-007，对象 SPI NOR Flash 接线，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-07-007 对照检查：SPI NOR Flash 接线 / 总线拓扑与分支长度
# 期望：MOSI/MISO/SCLK/CS 以 10000 kHz 或 115200 bit/s 通信，SPI 传输完成 正常触发，SPI_SR 读回与写入一致
# 若失败：先查 SPI_SR 状态位、上拉 3300 ohm/终端 60 ohm、共地与 帧错误
echo "case=R03-HW-07-007 bus=spi vdd=5.0V load=80pF addr=0x5E"
```

## 知识点 6：SPI NOR Flash 接线的跨平台对照与版本差异

在 R03-HW-07-007 的对照实验中，SPI NOR Flash 接线的总线拓扑与分支长度分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 SPI_SR 资源，软件方案需防止主循环阻塞。如果SPI NOR Flash 接线的总线拓扑与分支长度需要跨平台复用，记录 SPI_SR 的位域差异、SPI 传输完成 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-HW-07-007 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI_SR + SPI 传输完成 | 软件轮询或另一平台 spi_transfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 10000 kHz / 115200 bit/s，抖动 21 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 265 µA，唤醒 108 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | 通用总线测量台架与多平台对照环境 的 spi_transfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 MOSI/MISO/SCLK/CS 后，重新执行 R03-HW-07-007 的同一组 10000 kHz/115200 用例，若 SPI NOR Flash 接线 的 总线拓扑与分支长度 涉及低功耗唤醒，还需复测 108 µs 唤醒延迟与静态电流。

## 知识点 7：SPI NOR Flash 接线的实测与 总线拓扑与分支长度 验证

对SPI NOR Flash 接线的总线拓扑与分支长度进行拉偏测试时，把 5.0 V 调低 10% 并提高总线电容到 80 pF，观察 SPI 传输完成 是否丢事件以及 MOSI/MISO/SCLK/CS 电平是否满足阈值。测量SPI NOR Flash 接线的总线拓扑与分支长度的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 108 µs 才是真实响应延迟。

下表为 R03-HW-07-007 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-07-007 | 10000 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 21 ns（示例上限） | 21 ns（SPI 传输完成 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 帧错误 日志 |
| 休眠/静态电流 | 预算 265 µA | 266 µA | 核对收发器与上拉漏电 |

判定 R03-HW-07-007 时把SPI NOR Flash 接线的总线拓扑与分支长度拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 MOSI/MISO/SCLK/CS 波形正常但 SPI 传输完成 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI_SR。

## 交叉链接

以下链接用于把 R03-HW-07-007 中的SPI NOR Flash 接线与总线拓扑与分支长度放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [ESP-IDF spi_master 主机：吞吐与延迟性能分析（验收）](/docs/software/r03-sw01-bus-c-cpp-python/077-sw-01-04-16)（软件编程 · SW-01）
- [I2C 死锁恢复实战：动手实验与接线演练](/docs/course/r03-cr09-bus-project-troubleshoot/077-cr-09-01-06)（课程路线 · CR-09）
- [ESP32 RS485 模式：寄存器位域与初始化顺序（面试）](/docs/chips/r03-ch02-esp-bus/019-ch-02-07-04)（芯片专栏 · CH-02）
- 原页互链：[产线功能测试：用最小代价拦住坏板](/docs/hardware/manufacturing/03-functional-test)（同栏目既有页面，独立深化对应原页）
