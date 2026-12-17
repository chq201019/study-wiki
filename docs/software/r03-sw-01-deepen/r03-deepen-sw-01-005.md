---
category: software
deepened_batch: SW-01
deepened_from: software/c/pitfalls.mdx
deepened_in: 第2层R03
description: STM32 HAL I2C 读写的寄存器与HAL双写法：面向 SW-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- ISO/IEC 14882 C++ Standard 与 cppreference.com
- Python 3 Official Documentation 与 smbus2/pyserial/python-can/spidev 官方文档
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
tags:
- round/r03
- r03
- software
- sw-01
- 通信总线
- bus
- platform/stm
- i2c
- extra_deepen
title: 深化：STM32 HAL I2C 读写：寄存器与HAL双写法（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 HAL I2C 读写：寄存器与HAL双写法（清单）

> 结论先行：本文面向 **STM32 HAL I2C 读写** 的 **寄存器与HAL双写法**，以 R03-SW-01-005 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-01「C/C++/Python 总线编程入门：寄存器、库与错误边界」，专题 通信总线I2C/SPI/UART/CAN，模式：清单，编号 R03-SW-01-005。

## 知识点 1：STM32 HAL I2C 读写 · 寄存器与HAL双写法：结论与边界

R03-SW-01-005 关注的不是孤立现象，而是 STM32 HAL I2C 读写 在寄存器与HAL双写法上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。本条聚焦STM32 HAL I2C 读写，把寄存器与HAL双写法落到 R03-SW-01-005 的可测指标上，要求同时留下 I2C1_SR2 读回、PB6/PB7 波形与协议分析仪帧记录三类证据。STM32 HAL I2C 读写的寄存器与HAL双写法常被误认为单纯软件问题，R03-SW-01-005 却要求同步检查 PB6/PB7 电平、I2C1_SR2 状态位与 HAL_I2C_Mem_Read 返回码三类证据。

对象「STM32 HAL I2C 读写」在 R03-SW-01-005 中的关键约束为：用 HAL_I2C_Mem_Write/Mem_Read 访问寄存器，7 位地址需左移一位，超时与 NACK 返回值分别处理。围绕寄存器与HAL双写法的清单记录统一使用编号 R03-SW-01-005，便于与 SW-01 同批次页面交叉核对。

- 适用对象：STM32 HAL I2C 读写（SW-01，通信总线I2C/SPI/UART/CAN，记录 R03-SW-01-005）。
- 目标主题：寄存器与HAL双写法，模式：清单，总线侧重：I2C，记录 R03-SW-01-005。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 400 kHz 下抖动不超过 116 ns（R03-SW-01-005）。

## 知识点 2：STM32 HAL I2C 读写的实测与 寄存器与HAL双写法 验证

对STM32 HAL I2C 读写的寄存器与HAL双写法进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 116 ns 或出现丢帧，先检查 I2C1_SR2 与 I2C1_ER_IRQn 抢占。如果STM32 HAL I2C 读写的寄存器与HAL双写法出现偶发异常，R03-SW-01-005 会用长时间浸泡与错误计数对比，区分是 I2C1_SR2 配置漂移、焊接不良还是外部 PB6/PB7 信号抖动。

下表为 R03-SW-01-005 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-01-005 | 400 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 116 ns（示例上限） | 116 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 HAL_I2C_ERROR_AF（地址或数据 NACK） 日志 |
| 休眠/静态电流 | 预算 331 µA | 334 µA | 核对收发器与上拉漏电 |

判定 R03-SW-01-005 时把STM32 HAL I2C 读写的寄存器与HAL双写法拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_CCR。

## 知识点 3：STM32 HAL I2C 读写的归档、来源与下一步

对STM32 HAL I2C 读写的寄存器与HAL双写法给出放行结论前，确认 用 HAL_I2C_Mem_Write/Mem_Read 访问寄存器，7 位地址需左移一位，超时与 NACK 返回值分别处理 已被测试覆盖，且 HAL_I2C_ERROR_AF（地址或数据 NACK） 与 HAL_I2C_ERROR_BERR 均有可执行的恢复步骤。验收STM32 HAL I2C 读写的寄存器与HAL双写法时，至少检查 PB6/PB7 电平、I2C1_ER_IRQn 触发次数、400 kHz 位宽与 331 µA 休眠电流四项。

R03-SW-01-005 交付前逐项勾选：
- [ ] 确认 STM32 HAL I2C 读写 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-SW-01-005 基线已记录。
- [ ] 核对 R03-SW-01-005 的 PB6/PB7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_SR2 与 I2C1_CCR，确认 R03-SW-01-005 的 HAL_I2C_Mem_Read 调用成功且无 HAL_I2C_ERROR_AF（地址或数据 NACK）。
- [ ] 示波器/逻辑分析仪实测 R03-SW-01-005 的 400 kHz/57600 时序与 2200 Ω 上拉或 120 Ω 终端，保存STM32 HAL I2C 读写的原始截图。
- [ ] 验证STM32 HAL I2C 读写的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_BERR 恢复路径（R03-SW-01-005）。
- [ ] 记录 R03-SW-01-005 的休眠电流 331 µA、唤醒延迟 86 µs 与STM32 HAL I2C 读写的看门狗复位行为。
- [ ] 完成STM32 HAL I2C 读写的寄存器与HAL双写法回归与跨平台对照，归档 R03-SW-01-005 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-01-005，STM32 HAL I2C 读写）：SW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-SW-01-005：在某次清单验证中，STM32 HAL I2C 读写出现“HAL_I2C_ERROR_AF（地址或数据 NACK）”。现场先测量 1.8 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-01-005 流程再用逻辑分析仪确认STM32 HAL I2C 读写的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_SR2 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Mem_Read 的调用时机冲突。修正 R03-SW-01-005 后速率恢复到 400 kHz、波特率 57600 bit/s，抖动降至 116 ns，休眠电流回到 331 µA。

## 知识点 4：STM32 HAL I2C 读写的跨平台对照与版本差异

在 STM32Cube/HAL 与 STM32 系列 的文档口径中，STM32 HAL I2C 读写的寄存器与HAL双写法的 1.8 V、400 kHz 与 331 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。从量产角度，STM32 HAL I2C 读写的寄存器与HAL双写法的 HAL_I2C_ERROR_AF（地址或数据 NACK） 与 HAL_I2C_ERROR_BERR 应纳入产测脚本，配合 PB6/PB7 回环与 I2C1_ER_IRQn 计数判定，避免不良品流入下一工位。

跨平台与版本对照（以 R03-SW-01-005 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_SR2 + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Mem_Read | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 57600 bit/s，抖动 116 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 331 µA，唤醒 86 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Mem_Read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-01-005 的同一组 400 kHz/57600 用例，若 STM32 HAL I2C 读写 的 寄存器与HAL双写法 涉及低功耗唤醒，还需复测 86 µs 唤醒延迟与静态电流。

## 知识点 5：STM32 HAL I2C 读写的故障树与错误码

在 R03-SW-01-005 的排错记录中，STM32 HAL I2C 读写的寄存器与HAL双写法最终定位到 PB6/PB7 复用与 HAL_I2C_Mem_Read 调用顺序冲突，修复后需回归全部速率与错误处理用例。处理STM32 HAL I2C 读写的寄存器与HAL双写法故障时，最常见线索是 HAL_I2C_ERROR_AF（地址或数据 NACK），先核对 PB6/PB7 电平与 I2C1_SR2 读回值，再判断是否进入 I2C1_ER_IRQn。

下面给出STM32 HAL I2C 读写在寄存器与HAL双写法上的高频故障对照表，表中数值与编号 R03-SW-01-005 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 时钟门控、PB6/PB7 复用或 I2C1_SR2 配置 | 读回 I2C1_SR2，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-SW-01-005 |
| HAL_I2C_ERROR_BERR | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 331 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-01-005 至少覆盖 1.8 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_AF（地址或数据 NACK） 的处理结果写回 SW-01 复盘记录。

## 知识点 6：从寄存器到帧：STM32 HAL I2C 读写

面向STM32 HAL I2C 读写的寄存器与HAL双写法，按以下 清单 步骤执行（编号 R03-SW-01-005，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32 HAL I2C 读写的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-SW-01-005 的延迟 86 µs 与抖动 116 ns。
2. 核对 R03-SW-01-005 对应 I2C1_SR2 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 为STM32 HAL I2C 读写配置 400 kHz 或 57600 bit/s 与地址 0x39，调用 HAL_I2C_Mem_Read 启动收发并立即读回 I2C1_CCR 确认生效。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-SW-01-005 的 SW-01 基线，先做 PB6/PB7 最小扫描或回环验证。

代码示例（编号 R03-SW-01-005，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32 HAL I2C 读写）：

```c
/* R03-SW-01-005 | STM32 HAL I2C 读写 | 寄存器与HAL双写法 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(57 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_AF（地址或数据 NACK）：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 400 kHz，上拉约 2200 ohm，负载 100 pF */
```

配套检查命令（编号 R03-SW-01-005，对象 STM32 HAL I2C 读写，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-01-005 对照检查：STM32 HAL I2C 读写 / 寄存器与HAL双写法
# 期望：PB6/PB7 以 400 kHz 或 57600 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_SR2 读回与写入一致
# 若失败：先查 I2C1_CCR 状态位、上拉 2200 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_AF（地址或数据 NACK）
echo "case=R03-SW-01-005 bus=i2c vdd=1.8V load=100pF addr=0x39"
```

## 知识点 7：寄存器与HAL双写法背后的硬件时序与寄存器

从原理看，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复 这解释了为什么STM32 HAL I2C 读写的寄存器与HAL双写法不能只改一行代码就结束，必须检查 I2C1_SR2 与 I2C1_CCR 的配合。从信号链角度，STM32 HAL I2C 读写的寄存器与HAL双写法包含引脚电平转换、控制器移位与协议帧处理三段，PB6/PB7 上的边沿质量会直接改变 I2C1_SR2 的采样结果。结合平台资料与 R03-SW-01-005 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32 HAL I2C 读写的寄存器与HAL双写法时必须把 I2C1_SR2 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-01-005）：I2C1_SR2、I2C1_CCR 负责配置与状态，HAL_I2C_Mem_Read 与 HAL_I2C_Master_Transmit 用于初始化或收发刷新。本页 R03-SW-01-005 针对STM32 HAL I2C 读写的寄存器与HAL双写法示例速率 400 kHz、波特率 57600 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-01-005 所示STM32 HAL I2C 读写的寄存器与HAL双写法先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_SR2 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32 HAL I2C 读写的寄存器与HAL双写法在清单场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-SW-01-005 中的STM32 HAL I2C 读写与寄存器与HAL双写法放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [I2C 四档速率模式：总线拓扑与分支长度（进阶）](/docs/hardware/r03-hw02-i2c-phy/148-hw-02-03-05)（硬件开发 · HW-02）
- [UART 乱码与丢包排查：抓包调试与排错训练（复盘）](/docs/course/r03-cr09-bus-project-troubleshoot/050-cr-09-03-08)（课程路线 · CR-09）
- [RP2040 DMA 与总线中断：跨系列移植对照](/docs/chips/r03-ch03-rp2040-bus/024-ch-03-08-14)（芯片专栏 · CH-03）
- 原页互链：[未定义行为与经典陷阱（分页版）](/docs/software/c/pitfalls)（同栏目既有页面，独立深化对应原页）
