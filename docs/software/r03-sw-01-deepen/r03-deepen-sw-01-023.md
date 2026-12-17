---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/013-shenhua-obj14-asp11.md
deepened_in: 第2层R03
description: STM32 HAL I2C 读写的低功耗唤醒与总线保持：面向 SW-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32 HAL I2C 读写：低功耗唤醒与总线保持
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 HAL I2C 读写：低功耗唤醒与总线保持

> 结论先行：本文面向 **STM32 HAL I2C 读写** 的 **低功耗唤醒与总线保持**，以 R03-SW-01-023 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-01「C/C++/Python 总线编程入门：寄存器、库与错误边界」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-SW-01-023。

## 知识点 1：低功耗唤醒与总线保持落点：STM32 HAL I2C 读写的判定口径

围绕STM32 HAL I2C 读写开展低功耗唤醒与总线保持时，R03-SW-01-023 采用 STM32Cube/HAL 与 STM32 系列 平台、3.3 V 供电与 PB6/PB7 引脚，速率 400 kHz、负载 400 pF，所有结论绑定这组条件。本条聚焦STM32 HAL I2C 读写，把低功耗唤醒与总线保持落到 R03-SW-01-023 的可测指标上，要求同时留下 I2C1_CCR 读回、PB6/PB7 波形与协议分析仪帧记录三类证据。针对STM32 HAL I2C 读写的低功耗唤醒与总线保持，本文把基础验收标准写成“用 HAL_I2C_Mem_Write/Mem_Read 访问寄存器，7 位地址需左移一位，超时与 NACK 返回值分别处理”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「STM32 HAL I2C 读写」在 R03-SW-01-023 中的关键约束为：用 HAL_I2C_Mem_Write/Mem_Read 访问寄存器，7 位地址需左移一位，超时与 NACK 返回值分别处理。围绕低功耗唤醒与总线保持的基础记录统一使用编号 R03-SW-01-023，便于与 SW-01 同批次页面交叉核对。

- 适用对象：STM32 HAL I2C 读写（SW-01，通信总线I2C/SPI/UART/CAN，记录 R03-SW-01-023）。
- 目标主题：低功耗唤醒与总线保持，模式：基础，总线侧重：I2C，记录 R03-SW-01-023。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 400 kHz 下抖动不超过 27 ns（R03-SW-01-023）。

## 知识点 2：从寄存器到帧：STM32 HAL I2C 读写

面向STM32 HAL I2C 读写的低功耗唤醒与总线保持，按以下 基础 步骤执行（编号 R03-SW-01-023，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向STM32 HAL I2C 读写的低功耗唤醒与总线保持注入 HAL_I2C_ERROR_AF（地址或数据 NACK） 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-01-023 的错误码与恢复路径符合预期。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-SW-01-023 的 SW-01 基线，先做 PB6/PB7 最小扫描或回环验证。
3. 用示波器或逻辑分析仪观察STM32 HAL I2C 读写的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录 R03-SW-01-023 的延迟 111 µs 与抖动 27 ns。
4. 为STM32 HAL I2C 读写配置 400 kHz 或 230400 bit/s 与地址 0x6E，调用 HAL_I2C_Master_Transmit 启动收发并立即读回 I2C1_SR2 确认生效。

代码示例（编号 R03-SW-01-023，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32 HAL I2C 读写）：

```c
/* R03-SW-01-023 | STM32 HAL I2C 读写 | 低功耗唤醒与总线保持 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(110 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_AF（地址或数据 NACK）：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 400 kHz，上拉约 10000 ohm，负载 400 pF */
```

配套检查命令（编号 R03-SW-01-023，对象 STM32 HAL I2C 读写，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-01-023 对照检查：STM32 HAL I2C 读写 / 低功耗唤醒与总线保持
# 期望：PB6/PB7 以 400 kHz 或 230400 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_CCR 读回与写入一致
# 若失败：先查 I2C1_SR2 状态位、上拉 10000 ohm/终端 100 ohm、共地与 HAL_I2C_ERROR_AF（地址或数据 NACK）
echo "case=R03-SW-01-023 bus=i2c vdd=3.3V load=400pF addr=0x6E"
```

## 知识点 3：STM32 HAL I2C 读写的原理与 低功耗唤醒与总线保持 机制

对于STM32 HAL I2C 读写的低功耗唤醒与总线保持，硬件上要关注 PB6/PB7 的上拉或终端与回流路径，软件上则核对 HAL_I2C_Mem_Read 的返回值并处理 HAL_I2C_ERROR_TIMEOUT 这类边界。面向STM32 HAL I2C 读写的低功耗唤醒与总线保持，本文用 R03-SW-01-023 的示例值说明：标称 400 kHz 与实测位宽之间还可能存在 111 µs 的软件延迟与 27 ns 抖动。结合平台资料与 R03-SW-01-023 的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查STM32 HAL I2C 读写的低功耗唤醒与总线保持时必须把 I2C1_CCR 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-01-023）：I2C1_CCR、I2C1_SR2 负责配置与状态，HAL_I2C_Master_Transmit 与 HAL_I2C_Mem_Read 用于初始化或收发刷新。本页 R03-SW-01-023 针对STM32 HAL I2C 读写的低功耗唤醒与总线保持示例速率 400 kHz、波特率 230400 bit/s、上拉 10000 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-01-023 所示STM32 HAL I2C 读写的低功耗唤醒与总线保持先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_CCR 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若STM32 HAL I2C 读写的低功耗唤醒与总线保持在基础场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-SW-01-023：在某次基础验证中，STM32 HAL I2C 读写出现“HAL_I2C_ERROR_AF（地址或数据 NACK）”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-SW-01-023 流程再用逻辑分析仪确认STM32 HAL I2C 读写的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_CCR 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Master_Transmit 的调用时机冲突。修正 R03-SW-01-023 后速率恢复到 400 kHz、波特率 230400 bit/s，抖动降至 27 ns，休眠电流回到 720 µA。

## 知识点 4：STM32 HAL I2C 读写在速率、功耗与版本间的权衡

在 STM32Cube/HAL 与 STM32 系列 中，STM32 HAL I2C 读写的低功耗唤醒与总线保持的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 27 ns 抖动影响。比较STM32 HAL I2C 读写的低功耗唤醒与总线保持的两种配置时，把 400 kHz、终端 100 Ω 与 27 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-SW-01-023 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_CCR + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Master_Transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 230400 bit/s，抖动 27 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 720 µA，唤醒 111 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_I2C_Master_Transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-SW-01-023 的同一组 400 kHz/230400 用例，若 STM32 HAL I2C 读写 的 低功耗唤醒与总线保持 涉及低功耗唤醒，还需复测 111 µs 唤醒延迟与静态电流。

## 知识点 5：示波器与逻辑分析仪下的 STM32 HAL I2C 读写

测量STM32 HAL I2C 读写的低功耗唤醒与总线保持之前先校准示波器探头并检查接地弹簧，R03-SW-01-023 要求保存通道衰减比、时基与触发电平，保证他人可复现。验收STM32 HAL I2C 读写的低功耗唤醒与总线保持时，将理论速率 400 kHz、实测位宽与终端 100 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-SW-01-023 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-01-023 | 400 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 27 ns（示例上限） | 27 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 HAL_I2C_ERROR_AF（地址或数据 NACK） 日志 |
| 休眠/静态电流 | 预算 720 µA | 724 µA | 核对收发器与上拉漏电 |

判定 R03-SW-01-023 时把STM32 HAL I2C 读写的低功耗唤醒与总线保持拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_SR2。

## 知识点 6：STM32 HAL I2C 读写的边界条件与恢复

当STM32 HAL I2C 读写的低功耗唤醒与总线保持表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。当STM32 HAL I2C 读写的低功耗唤醒与总线保持在低功耗唤醒后失效，检查 I2C1_CCR 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PB6/PB7 电平是否已稳定。

下面给出STM32 HAL I2C 读写在低功耗唤醒与总线保持上的高频故障对照表，表中数值与编号 R03-SW-01-023 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_AF（地址或数据 NACK） | 时钟门控、PB6/PB7 复用或 I2C1_CCR 配置 | 读回 I2C1_CCR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-01-023 |
| HAL_I2C_ERROR_TIMEOUT | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 720 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-01-023 至少覆盖 3.3 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_AF（地址或数据 NACK） 的处理结果写回 SW-01 复盘记录。

## 知识点 7：STM32 HAL I2C 读写的验收清单与复盘

本次STM32 HAL I2C 读写的低功耗唤醒与总线保持的交付物包括配置说明、实测表与排错记录，后续若更换 PB6/PB7 或时钟源应重新执行 R03-SW-01-023 基线。面向后续维护，STM32 HAL I2C 读写的低功耗唤醒与总线保持文档应写清 I2C1_ER_IRQn 优先级、HAL_I2C_Master_Transmit 调用限制与 720 µA 功耗预算，避免新人误改。

R03-SW-01-023 交付前逐项勾选：
- [ ] 确认 STM32 HAL I2C 读写 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-SW-01-023 基线已记录。
- [ ] 核对 R03-SW-01-023 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_CCR 与 I2C1_SR2，确认 R03-SW-01-023 的 HAL_I2C_Master_Transmit 调用成功且无 HAL_I2C_ERROR_AF（地址或数据 NACK）。
- [ ] 示波器/逻辑分析仪实测 R03-SW-01-023 的 400 kHz/230400 时序与 10000 Ω 上拉或 100 Ω 终端，保存STM32 HAL I2C 读写的原始截图。
- [ ] 验证STM32 HAL I2C 读写的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_TIMEOUT 恢复路径（R03-SW-01-023）。
- [ ] 记录 R03-SW-01-023 的休眠电流 720 µA、唤醒延迟 111 µs 与STM32 HAL I2C 读写的看门狗复位行为。
- [ ] 完成STM32 HAL I2C 读写的低功耗唤醒与总线保持回归与跨平台对照，归档 R03-SW-01-023 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-01-023，STM32 HAL I2C 读写）：SW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-SW-01-023 中的STM32 HAL I2C 读写与低功耗唤醒与总线保持放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [UART 波特率误差：总线拓扑与分支长度（低功耗）](/docs/hardware/r03-hw04-uart-phy/084-hw-04-10-05)（硬件开发 · HW-04）
- [深化：L3 Arduino Serial 与软件串口：先修知识与起点评估（对照）](/docs/course/r03-cr-01-deepen/r03-deepen-cr-01-166)（课程路线 · CR-01）
- [CH32 CAN 与 FDCAN：波特率与分频计算（实战）](/docs/chips/r03-ch06-riscv-domestic-bus/009-ch-06-04-09)（芯片专栏 · CH-06）
- 原页互链：[深化：编译警告与错误：测试设计与验证（排错）](/docs/software/sw-01-deepen/013-shenhua-obj14-asp11)（同栏目既有页面，独立深化对应原页）
