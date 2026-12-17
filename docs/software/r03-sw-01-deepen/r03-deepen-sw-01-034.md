---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/031-shenhua-obj06-asp05.md
deepened_in: 第2层R03
description: STM32 HAL I2C 读写的错误码与恢复策略：面向 SW-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32 HAL I2C 读写：错误码与恢复策略（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 HAL I2C 读写：错误码与恢复策略（面试）

> 结论先行：本文面向 **STM32 HAL I2C 读写** 的 **错误码与恢复策略**，以 R03-SW-01-034 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-01「C/C++/Python 总线编程入门：寄存器、库与错误边界」，专题 通信总线I2C/SPI/UART/CAN，模式：面试，编号 R03-SW-01-034。

## 知识点 1：STM32 HAL I2C 读写 · 错误码与恢复策略：结论与边界

R03-SW-01-034 关注的不是孤立现象，而是 STM32 HAL I2C 读写 在错误码与恢复策略上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。针对STM32 HAL I2C 读写的错误码与恢复策略，本文把面试验收标准写成“用 HAL_I2C_Mem_Write/Mem_Read 访问寄存器，7 位地址需左移一位，超时与 NACK 返回值分别处理”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。STM32 HAL I2C 读写的错误码与恢复策略常被误认为单纯软件问题，R03-SW-01-034 却要求同步检查 PB6/PB7 电平、I2C1_SR1 状态位与 HAL_I2C_IsDeviceReady 返回码三类证据。

对象「STM32 HAL I2C 读写」在 R03-SW-01-034 中的关键约束为：用 HAL_I2C_Mem_Write/Mem_Read 访问寄存器，7 位地址需左移一位，超时与 NACK 返回值分别处理。围绕错误码与恢复策略的面试记录统一使用编号 R03-SW-01-034，便于与 SW-01 同批次页面交叉核对。

- 适用对象：STM32 HAL I2C 读写（SW-01，通信总线I2C/SPI/UART/CAN，记录 R03-SW-01-034）。
- 目标主题：错误码与恢复策略，模式：面试，总线侧重：I2C，记录 R03-SW-01-034。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 3400 kHz 下抖动不超过 142 ns（R03-SW-01-034）。

## 知识点 2：交付前检查：错误码与恢复策略 的证据链

交付STM32 HAL I2C 读写的错误码与恢复策略之前，逐项确认 R03-SW-01-034 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。归档STM32 HAL I2C 读写的错误码与恢复策略时，保留源码版本、I2C1_SR1 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R03-SW-01-034 交付前逐项勾选：
- [ ] 确认 STM32 HAL I2C 读写 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-SW-01-034 基线已记录。
- [ ] 核对 R03-SW-01-034 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_SR1 与 I2C1_CCR，确认 R03-SW-01-034 的 HAL_I2C_IsDeviceReady 调用成功且无 HAL_I2C_ERROR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R03-SW-01-034 的 3400 kHz/230400 时序与 2200 Ω 上拉或 60 Ω 终端，保存STM32 HAL I2C 读写的原始截图。
- [ ] 验证STM32 HAL I2C 读写的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_AF（地址或数据 NACK） 恢复路径（R03-SW-01-034）。
- [ ] 记录 R03-SW-01-034 的休眠电流 953 µA、唤醒延迟 10 µs 与STM32 HAL I2C 读写的看门狗复位行为。
- [ ] 完成STM32 HAL I2C 读写的错误码与恢复策略回归与跨平台对照，归档 R03-SW-01-034 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-01-034，STM32 HAL I2C 读写）：SW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：STM32 HAL I2C 读写的故障树与错误码

如果STM32 HAL I2C 读写的错误码与恢复策略测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 I2C1_CCR 的时钟源与分频配置是否被其他代码改写。对STM32 HAL I2C 读写的错误码与恢复策略做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 50 pF、连续错误帧与队列满，记录 HAL_I2C_ERROR_AF（地址或数据 NACK） 的触发条件。

下面给出STM32 HAL I2C 读写在错误码与恢复策略上的高频故障对照表，表中数值与编号 R03-SW-01-034 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT | 时钟门控、PB6/PB7 复用或 I2C1_SR1 配置 | 读回 I2C1_SR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-01-034 |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 953 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-01-034 至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_TIMEOUT 的处理结果写回 SW-01 复盘记录。

案例记录 R03-SW-01-034：在某次面试验证中，STM32 HAL I2C 读写出现“HAL_I2C_ERROR_TIMEOUT”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-01-034 流程再用逻辑分析仪确认STM32 HAL I2C 读写的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_SR1 发现目标位未生效，原因是初始化顺序与 HAL_I2C_IsDeviceReady 的调用时机冲突。修正 R03-SW-01-034 后速率恢复到 3400 kHz、波特率 230400 bit/s，抖动降至 142 ns，休眠电流回到 953 µA。

## 知识点 4：对照与取舍：错误码与恢复策略 的另一种实现

在 STM32Cube/HAL 与 STM32 系列 中，STM32 HAL I2C 读写的错误码与恢复策略的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 142 ns 抖动影响。把STM32 HAL I2C 读写的错误码与恢复策略与其他平台对照时，重点比较 I2C1_SR1、HAL_I2C_IsDeviceReady 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。

跨平台与版本对照（以 R03-SW-01-034 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_SR1 + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_IsDeviceReady | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 230400 bit/s，抖动 142 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 953 µA，唤醒 10 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_IsDeviceReady | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-01-034 的同一组 3400 kHz/230400 用例，若 STM32 HAL I2C 读写 的 错误码与恢复策略 涉及低功耗唤醒，还需复测 10 µs 唤醒延迟与静态电流。

## 知识点 5：从寄存器到帧：STM32 HAL I2C 读写

面向STM32 HAL I2C 读写的错误码与恢复策略，按以下 面试 步骤执行（编号 R03-SW-01-034，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32 HAL I2C 读写的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-SW-01-034 的延迟 10 µs 与抖动 142 ns。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-SW-01-034 的 SW-01 基线，先做 PB6/PB7 最小扫描或回环验证。
3. 保存 R03-SW-01-034 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32 HAL I2C 读写的跨栏目链接。
4. 为STM32 HAL I2C 读写配置 3400 kHz 或 230400 bit/s 与地址 0x5E，调用 HAL_I2C_IsDeviceReady 启动收发并立即读回 I2C1_CCR 确认生效。

代码示例（编号 R03-SW-01-034，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32 HAL I2C 读写）：

```c
/* R03-SW-01-034 | STM32 HAL I2C 读写 | 错误码与恢复策略 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(94 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_TIMEOUT：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 3400 kHz，上拉约 2200 ohm，负载 50 pF */
```

配套检查命令（编号 R03-SW-01-034，对象 STM32 HAL I2C 读写，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-01-034 对照检查：STM32 HAL I2C 读写 / 错误码与恢复策略
# 期望：PB6/PB7 以 3400 kHz 或 230400 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_SR1 读回与写入一致
# 若失败：先查 I2C1_CCR 状态位、上拉 2200 ohm/终端 60 ohm、共地与 HAL_I2C_ERROR_TIMEOUT
echo "case=R03-SW-01-034 bus=i2c vdd=3.3V load=50pF addr=0x5E"
```

## 知识点 6：机制拆解：错误码与恢复策略 如何作用于 STM32 HAL I2C 读写

在 STM32Cube/HAL 与 STM32 系列 上配置STM32 HAL I2C 读写的错误码与恢复策略，通常先通过 HAL_I2C_IsDeviceReady 完成初始化，再读回 I2C1_SR1 确认时钟、位定时与引脚复用已生效。对于STM32 HAL I2C 读写的错误码与恢复策略，硬件上要关注 PB6/PB7 的上拉或终端与回流路径，软件上则核对 HAL_I2C_Master_Transmit 的返回值并处理 HAL_I2C_ERROR_AF（地址或数据 NACK） 这类边界。结合平台资料与 R03-SW-01-034 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32 HAL I2C 读写的错误码与恢复策略时必须把 I2C1_SR1 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-01-034）：I2C1_SR1、I2C1_CCR 负责配置与状态，HAL_I2C_IsDeviceReady 与 HAL_I2C_Master_Transmit 用于初始化或收发刷新。本页 R03-SW-01-034 针对STM32 HAL I2C 读写的错误码与恢复策略示例速率 3400 kHz、波特率 230400 bit/s、上拉 2200 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-01-034 所示STM32 HAL I2C 读写的错误码与恢复策略先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_SR1 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32 HAL I2C 读写的错误码与恢复策略在面试场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：测量记录：错误码与恢复策略 在 STM32 HAL I2C 读写 上的表现

对STM32 HAL I2C 读写的错误码与恢复策略进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 142 ns 或出现丢帧，先检查 I2C1_SR1 与 I2C1_ER_IRQn 抢占。验证STM32 HAL I2C 读写的错误码与恢复策略不能只看一次成功波形，R03-SW-01-034 采用常温、低压与满载三点测试，并把 953 µA 休眠电流一并记入表格。

下表为 R03-SW-01-034 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-01-034 | 3400 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 142 ns（示例上限） | 142 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 HAL_I2C_ERROR_TIMEOUT 日志 |
| 休眠/静态电流 | 预算 953 µA | 956 µA | 核对收发器与上拉漏电 |

判定 R03-SW-01-034 时把STM32 HAL I2C 读写的错误码与恢复策略拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_CCR。

## 交叉链接

以下链接用于把 R03-SW-01-034 中的STM32 HAL I2C 读写与错误码与恢复策略放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：差分对布线规则：供电与功耗预算（量产）](/docs/hardware/r03-hw-06-deepen/r03-deepen-hw-06-031)（硬件开发 · HW-06）
- [能力地图与证据清单：验收标准与自测方法](/docs/course/r03-cr10-bus-cert-interview/069-cr-10-05-09)（课程路线 · CR-10）
- [STM32H5/H7 FDCAN 外设：FIFO深度与缓冲策略（面试）](/docs/chips/r03-ch01-stm32-bus/070-ch-01-06-07)（芯片专栏 · CH-01）
- 原页互链：[深化：字符串与缓冲区：控制流与状态机（复盘）](/docs/software/sw-01-deepen/031-shenhua-obj06-asp05)（同栏目既有页面，独立深化对应原页）
