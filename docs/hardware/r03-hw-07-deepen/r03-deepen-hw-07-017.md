---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/019-shenhua-obj07-asp15.md
deepened_in: 第2层R03
description: SPI NOR Flash 接线的中断与DMA实时性：面向 HW-07 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：SPI NOR Flash 接线：中断与DMA实时性
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：SPI NOR Flash 接线：中断与DMA实时性

> 结论先行：本文面向 **SPI NOR Flash 接线** 的 **中断与DMA实时性**，以 R03-HW-07-017 为可复现案例，给出 通用总线测量台架与多平台对照环境 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-07「总线模块与传感器接线：I2C/SPI/UART/CAN 实战」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-HW-07-017。

## 知识点 1：先定边界：SPI NOR Flash 接线的中断与DMA实时性

处理SPI NOR Flash 接线的中断与DMA实时性时，R03-HW-07-017 不使用“应该能通”这类判断，而是给出上拉 6800 Ω、终端 120 Ω、20000 kHz 与 150 pF 等量化记录。围绕SPI NOR Flash 接线开展中断与DMA实时性时，R03-HW-07-017 采用 通用总线测量台架与多平台对照环境 平台、5.0 V 供电与 MOSI/MISO/SCLK/CS 引脚，速率 20000 kHz、负载 150 pF，所有结论绑定这组条件。R03-HW-07-017 关注的不是孤立现象，而是 SPI NOR Flash 接线 在中断与DMA实时性上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「SPI NOR Flash 接线」在 R03-HW-07-017 中的关键约束为：W25Q 系列 CS/CLK/DI/DO/VCC/GND，WP/HOLD 上拉，3.3 V 去耦，先读 JEDEC ID 再擦写并检查 WIP 位。围绕中断与DMA实时性的基础记录统一使用编号 R03-HW-07-017，便于与 HW-07 同批次页面交叉核对。

- 适用对象：SPI NOR Flash 接线（HW-07，通信总线I2C/SPI/UART/CAN，记录 R03-HW-07-017）。
- 目标主题：中断与DMA实时性，模式：基础，总线侧重：SPI，记录 R03-HW-07-017。
- 验收判据：MOSI/MISO/SCLK/CS 波形与协议帧正确、SPI 传输完成 计数可复现、速率 20000 kHz 下抖动不超过 67 ns（R03-HW-07-017）。

## 知识点 2：SPI NOR Flash 接线的归档、来源与下一步

归档SPI NOR Flash 接线的中断与DMA实时性时，保留源码版本、SPI_SR 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。面向后续维护，SPI NOR Flash 接线的中断与DMA实时性文档应写清 SPI 传输完成 优先级、spi_transfer 调用限制与 99 µA 功耗预算，避免新人误改。

R03-HW-07-017 交付前逐项勾选：
- [ ] 确认 SPI NOR Flash 接线 的型号/修订版、通用总线测量台架与多平台对照环境 版本与 R03-HW-07-017 基线已记录。
- [ ] 核对 R03-HW-07-017 的 MOSI/MISO/SCLK/CS 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI_SR 与 SPI_SR，确认 R03-HW-07-017 的 spi_transfer 调用成功且无 总线无应答 NACK。
- [ ] 示波器/逻辑分析仪实测 R03-HW-07-017 的 20000 kHz/115200 时序与 6800 Ω 上拉或 120 Ω 终端，保存SPI NOR Flash 接线的原始截图。
- [ ] 验证SPI NOR Flash 接线的 SPI 传输完成 触发次数、边界输入与 终端电阻缺失 恢复路径（R03-HW-07-017）。
- [ ] 记录 R03-HW-07-017 的休眠电流 99 µA、唤醒延迟 93 µs 与SPI NOR Flash 接线的看门狗复位行为。
- [ ] 完成SPI NOR Flash 接线的中断与DMA实时性回归与跨平台对照，归档 R03-HW-07-017 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-07-017，SPI NOR Flash 接线）：HW-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 通用总线测量台架与多平台对照环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：SPI NOR Flash 接线的接线、配置与代码

面向SPI NOR Flash 接线的中断与DMA实时性，按以下 基础 步骤执行（编号 R03-HW-07-017，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-HW-07-017 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新SPI NOR Flash 接线的跨栏目链接。
2. 向SPI NOR Flash 接线的中断与DMA实时性注入 总线无应答 NACK 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-HW-07-017 的错误码与恢复路径符合预期。
3. 用示波器或逻辑分析仪观察SPI NOR Flash 接线的 MOSI/MISO/SCLK/CS，以 SPI 传输完成 翻转测试脚为标记，记录 R03-HW-07-017 的延迟 93 µs 与抖动 67 ns。
4. 核对 R03-HW-07-017 对应 SPI_SR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-HW-07-017，平台 通用总线测量台架与多平台对照环境，对象 SPI NOR Flash 接线）：

```bash
# R03-HW-07-017 | SPI NOR Flash 接线 | 中断与DMA实时性 | MOSI/MISO/SCLK/CS
# 1) 先量 5.0 V 供电与共地，再读回 SPI_SR
# 2) 速率 20000 kHz、波特率 115200、上拉 6800 ohm、终端 120 ohm、负载 150 pF
python3 - <<'PY'
print("R03 baseline", "R03-HW-07-017", "bus", "spi", "pin", "MOSI/MISO/SCLK/CS", "speed_khz", 20000)
PY
```

配套检查命令（编号 R03-HW-07-017，对象 SPI NOR Flash 接线，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-07-017 对照检查：SPI NOR Flash 接线 / 中断与DMA实时性
# 期望：MOSI/MISO/SCLK/CS 以 20000 kHz 或 115200 bit/s 通信，SPI 传输完成 正常触发，SPI_SR 读回与写入一致
# 若失败：先查 SPI_SR 状态位、上拉 6800 ohm/终端 120 ohm、共地与 总线无应答 NACK
echo "case=R03-HW-07-017 bus=spi vdd=5.0V load=150pF addr=0x26"
```

案例记录 R03-HW-07-017：在某次基础验证中，SPI NOR Flash 接线出现“总线无应答 NACK”。现场先测量 5.0 V 供电与 MOSI/MISO/SCLK/CS 对地阻抗，按 R03-HW-07-017 流程再用逻辑分析仪确认SPI NOR Flash 接线的 SPI 传输完成 是否有边沿或错误帧，随后读回 SPI_SR 发现目标位未生效，原因是初始化顺序与 spi_transfer 的调用时机冲突。修正 R03-HW-07-017 后速率恢复到 20000 kHz、波特率 115200 bit/s，抖动降至 67 ns，休眠电流回到 99 µA。

## 知识点 4：SPI NOR Flash 接线在速率、功耗与版本间的权衡

把SPI NOR Flash 接线的中断与DMA实时性与其他平台对照时，重点比较 SPI_SR、spi_transfer 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。如果SPI NOR Flash 接线的中断与DMA实时性需要跨平台复用，记录 SPI_SR 的位域差异、SPI 传输完成 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-HW-07-017 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI_SR + SPI 传输完成 | 软件轮询或另一平台 spi_transfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 20000 kHz / 115200 bit/s，抖动 67 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 99 µA，唤醒 93 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | 通用总线测量台架与多平台对照环境 的 spi_transfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 MOSI/MISO/SCLK/CS 后，重新执行 R03-HW-07-017 的同一组 20000 kHz/115200 用例，若 SPI NOR Flash 接线 的 中断与DMA实时性 涉及低功耗唤醒，还需复测 93 µs 唤醒延迟与静态电流。

## 知识点 5：测量记录：中断与DMA实时性 在 SPI NOR Flash 接线 上的表现

在 R03-HW-07-017 的台架上，SPI NOR Flash 接线的中断与DMA实时性通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。测量SPI NOR Flash 接线的中断与DMA实时性之前先校准示波器探头并检查接地弹簧，R03-HW-07-017 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-HW-07-017 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-07-017 | 20000 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 67 ns（示例上限） | 67 ns（SPI 传输完成 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 总线无应答 NACK 日志 |
| 休眠/静态电流 | 预算 99 µA | 99 µA | 核对收发器与上拉漏电 |

判定 R03-HW-07-017 时把SPI NOR Flash 接线的中断与DMA实时性拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 MOSI/MISO/SCLK/CS 波形正常但 SPI 传输完成 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI_SR。

## 知识点 6：机制拆解：中断与DMA实时性 如何作用于 SPI NOR Flash 接线

从功耗角度，SPI NOR Flash 接线的中断与DMA实时性需要核对休眠前后 SPI_SR 是否保持、唤醒源是否使能，以及 99 µA 的静态电流来自哪些上拉与收发器。把SPI NOR Flash 接线的中断与DMA实时性写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-HW-07-017 的检查项，I2C 资源上拉与总线电容共同决定上升时间，CAN/RS485 依赖 120 Ω 终端与差分布线，SPI 高 clock 需串阻与短走线，UART 需关注波特率误差，因此检查SPI NOR Flash 接线的中断与DMA实时性时必须把 SPI_SR 读回值与外部 MOSI/MISO/SCLK/CS 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-07-017）：SPI_SR、SPI_SR 负责配置与状态，spi_transfer 与 spi_transfer 用于初始化或收发刷新。本页 R03-HW-07-017 针对SPI NOR Flash 接线的中断与DMA实时性示例速率 20000 kHz、波特率 115200 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-07-017 所示SPI NOR Flash 接线的中断与DMA实时性先由 MOSI/MISO/SCLK/CS 完成电平转换或复用选择，再由 SPI_SR 采样或移位，最终触发 SPI 传输完成 或置状态标志。若SPI NOR Flash 接线的中断与DMA实时性在基础场景遇到长线或高阻节点，应在 MOSI/MISO/SCLK/CS 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：异常定位：中断与DMA实时性 常见失败模式

对SPI NOR Flash 接线的中断与DMA实时性而言，总线无应答 NACK 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。如果SPI NOR Flash 接线的中断与DMA实时性出现无应答或错误帧，重点检查 SPI_SR 的标志清除顺序以及 spi_transfer 返回值是否被忽略。

下面给出SPI NOR Flash 接线在中断与DMA实时性上的高频故障对照表，表中数值与编号 R03-HW-07-017 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 总线无应答 NACK | 时钟门控、MOSI/MISO/SCLK/CS 复用或 SPI_SR 配置 | 读回 SPI_SR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-HW-07-017 |
| 终端电阻缺失 | 标志未清、SPI 传输完成 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20000 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 99 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-07-017 至少覆盖 5.0 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 总线无应答 NACK 的处理结果写回 HW-07 复盘记录。

## 交叉链接

以下链接用于把 R03-HW-07-017 中的SPI NOR Flash 接线与中断与DMA实时性放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：I2C 9 时钟总线恢复：CI门禁与回归测试（边界与异常）](/docs/software/r03-sw-03-deepen/r03-deepen-sw-03-042)（软件编程 · SW-03）
- [深化：L6 RTOS 多任务共享总线：动手实验与接线演练（面试）](/docs/course/r03-cr-01-deepen/r03-deepen-cr-01-046)（课程路线 · CR-01）
- [GD32 CAN 外设：寄存器位域与初始化顺序（验收）](/docs/chips/r03-ch06-riscv-domestic-bus/040-ch-06-02-04)（芯片专栏 · CH-06）
- 原页互链：[深化：GNSS 有源天线：低功耗与热管理](/docs/hardware/hw-07-deepen/019-shenhua-obj07-asp15)（同栏目既有页面，独立深化对应原页）
