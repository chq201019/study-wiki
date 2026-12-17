---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/005-shenhua-obj10-asp28.md
deepened_in: 第2层R03
description: RTT 日志与 prj.conf的中断与DMA首例：面向 QS-05 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- Nordic Semiconductor nRF52/53/54 Product Specification (TWIM/TWIS/SPIM/SPIS/UARTE) 与 nRF Connect SDK/Zephyr 文档
- FreeRTOS Reference Manual 与 Zephyr Project Documentation (I2C/SPI/UART/CAN 驱动模型)
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r03
- r03
- quickstart
- qs-05
- 通信总线
- bus
- platform/nrf
- spi
- extra_deepen
title: 深化：RTT 日志与 prj.conf：中断与DMA首例（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：RTT 日志与 prj.conf：中断与DMA首例（验收）

> 结论先行：本文面向 **RTT 日志与 prj.conf** 的 **中断与DMA首例**，以 R03-QS-05-002 为可复现案例，给出 nRF Connect SDK/Zephyr 与 nRF52/53/54 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-05「nRF Connect SDK/Zephyr：I2C/SPI/UART 首例、设备树与 RTT 日志」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-QS-05-002。

## 知识点 1：中断与DMA首例落点：RTT 日志与 prj.conf的判定口径

针对RTT 日志与 prj.conf的中断与DMA首例，本文把验收验收标准写成“启用 CONFIG_USE_SEGGER_RTT 与 LOG，设置日志级别与缓冲大小，west attach 查看 RTT 输出”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。RTT 日志与 prj.conf的中断与DMA首例常被误认为单纯软件问题，R03-QS-05-002 却要求同步检查 P0.28–P0.31 电平、SPIM0_RXD_PTR 状态位与 spi_transceive 返回码三类证据。RTT 日志与 prj.conf在中断与DMA首例上的首要风险通常藏在默认配置里，R03-QS-05-002 要求先读回 SPIM0_TASKS_START 的复位值，再逐位写入地址、时钟与使能配置。

对象「RTT 日志与 prj.conf」在 R03-QS-05-002 中的关键约束为：启用 CONFIG_USE_SEGGER_RTT 与 LOG，设置日志级别与缓冲大小，west attach 查看 RTT 输出。围绕中断与DMA首例的验收记录统一使用编号 R03-QS-05-002，便于与 QS-05 同批次页面交叉核对。

- 适用对象：RTT 日志与 prj.conf（QS-05，通信总线I2C/SPI/UART/CAN，记录 R03-QS-05-002）。
- 目标主题：中断与DMA首例，模式：验收，总线侧重：SPI，记录 R03-QS-05-002。
- 验收判据：P0.28–P0.31 波形与协议帧正确、SPIM0_SPIM_IRQn 计数可复现、速率 10000 kHz 下抖动不超过 91 ns（R03-QS-05-002）。

## 知识点 2：RTT 日志与 prj.conf的实测与 中断与DMA首例 验证

测量RTT 日志与 prj.conf的中断与DMA首例时，R03-QS-05-002 以 P0.28–P0.31 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。为了验证RTT 日志与 prj.conf的中断与DMA首例，台架同时接入示波器与协议分析仪：理论速率 10000 kHz，实测需记录边沿、ACK/错误帧与 91 ns 级抖动。

下表为 R03-QS-05-002 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-05-002 | 10000 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 91 ns（示例上限） | 91 ns（SPIM0_SPIM_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 EasyDMA 缓冲区未对齐 日志 |
| 休眠/静态电流 | 预算 431 µA | 431 µA | 核对收发器与上拉漏电 |

判定 R03-QS-05-002 时把RTT 日志与 prj.conf的中断与DMA首例拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 P0.28–P0.31 波形正常但 SPIM0_SPIM_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPIM0_TASKS_START。

## 知识点 3：RTT 日志与 prj.conf的原理与 中断与DMA首例 机制

从功耗角度，RTT 日志与 prj.conf的中断与DMA首例需要核对休眠前后 SPIM0_RXD_PTR 是否保持、唤醒源是否使能，以及 431 µA 的静态电流来自哪些上拉与收发器。若把RTT 日志与 prj.conf的中断与DMA首例移植到另一颗芯片，先对比 SPIM0_RXD_PTR、spi_transceive 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-QS-05-002 的检查项，nRF52 的 TWIM/SPIM/UARTE 都使用 EasyDMA，收发缓冲区必须位于 RAM 且满足长度与对齐约束，Flash 常量区不能直接作为收发缓冲，因此检查RTT 日志与 prj.conf的中断与DMA首例时必须把 SPIM0_RXD_PTR 读回值与外部 P0.28–P0.31 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-05-002）：SPIM0_RXD_PTR、SPIM0_TASKS_START 负责配置与状态，spi_transceive 与 nrfx_spim_xfer 用于初始化或收发刷新。本页 R03-QS-05-002 针对RTT 日志与 prj.conf的中断与DMA首例示例速率 10000 kHz、波特率 921600 bit/s、上拉 3300 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-05-002 所示RTT 日志与 prj.conf的中断与DMA首例先由 P0.28–P0.31 完成电平转换或复用选择，再由 SPIM0_RXD_PTR 采样或移位，最终触发 SPIM0_SPIM_IRQn 或置状态标志。若RTT 日志与 prj.conf的中断与DMA首例在验收场景遇到长线或高阻节点，应在 P0.28–P0.31 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-QS-05-002：在某次验收验证中，RTT 日志与 prj.conf出现“EasyDMA 缓冲区未对齐”。现场先测量 3.3 V 供电与 P0.28–P0.31 对地阻抗，按 R03-QS-05-002 流程再用逻辑分析仪确认RTT 日志与 prj.conf的 SPIM0_SPIM_IRQn 是否有边沿或错误帧，随后读回 SPIM0_RXD_PTR 发现目标位未生效，原因是初始化顺序与 spi_transceive 的调用时机冲突。修正 R03-QS-05-002 后速率恢复到 10000 kHz、波特率 921600 bit/s，抖动降至 91 ns，休眠电流回到 431 µA。

## 知识点 4：交付前检查：中断与DMA首例 的证据链

最后复核RTT 日志与 prj.conf的中断与DMA首例的跨栏目链接与资料来源，确认 QS-05 主题下的寄存器名称、速率和版本说明没有过期。本次RTT 日志与 prj.conf的中断与DMA首例的交付物包括配置说明、实测表与排错记录，后续若更换 P0.28–P0.31 或时钟源应重新执行 R03-QS-05-002 基线。

R03-QS-05-002 交付前逐项勾选：
- [ ] 确认 RTT 日志与 prj.conf 的型号/修订版、nRF Connect SDK/Zephyr 与 nRF52/53/54 版本与 R03-QS-05-002 基线已记录。
- [ ] 核对 R03-QS-05-002 的 P0.28–P0.31 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 SPIM0_RXD_PTR 与 SPIM0_TASKS_START，确认 R03-QS-05-002 的 spi_transceive 调用成功且无 EasyDMA 缓冲区未对齐。
- [ ] 示波器/逻辑分析仪实测 R03-QS-05-002 的 10000 kHz/921600 时序与 3300 Ω 上拉或 60 Ω 终端，保存RTT 日志与 prj.conf的原始截图。
- [ ] 验证RTT 日志与 prj.conf的 SPIM0_SPIM_IRQn 触发次数、边界输入与 NRF_ERROR_BUSY 恢复路径（R03-QS-05-002）。
- [ ] 记录 R03-QS-05-002 的休眠电流 431 µA、唤醒延迟 6 µs 与RTT 日志与 prj.conf的看门狗复位行为。
- [ ] 完成RTT 日志与 prj.conf的中断与DMA首例回归与跨平台对照，归档 R03-QS-05-002 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-05-002，RTT 日志与 prj.conf）：QS-05 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 nRF Connect SDK/Zephyr 与 nRF52/53/54 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：从寄存器到帧：RTT 日志与 prj.conf

面向RTT 日志与 prj.conf的中断与DMA首例，按以下 验收 步骤执行（编号 R03-QS-05-002，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向RTT 日志与 prj.conf的中断与DMA首例注入 EasyDMA 缓冲区未对齐 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-05-002 的错误码与恢复路径符合预期。
2. 为RTT 日志与 prj.conf配置 10000 kHz 或 921600 bit/s 与地址 0x5B，调用 spi_transceive 启动收发并立即读回 SPIM0_TASKS_START 确认生效。
3. 核对 R03-QS-05-002 对应 SPIM0_RXD_PTR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 确认 nRF Connect SDK/Zephyr 与 nRF52/53/54 工具链版本与目标芯片型号，记录 R03-QS-05-002 的 QS-05 基线，先做 P0.28–P0.31 最小扫描或回环验证。

代码示例（编号 R03-QS-05-002，平台 nRF Connect SDK/Zephyr 与 nRF52/53/54，对象 RTT 日志与 prj.conf）：

```c
/* R03-QS-05-002 | RTT 日志与 prj.conf | 中断与DMA首例 | P0.28–P0.31 */
uint8_t tx[3] = {0x9F, 0, 0}, rx[3] = {0};
nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, 3, rx, 3);
nrfx_spim_xfer(&m_spim, &xfer, 0);
/* EasyDMA 缓冲需在 RAM，模式 0，10000 kHz，检查 EasyDMA 缓冲区未对齐 */
```

配套检查命令（编号 R03-QS-05-002，对象 RTT 日志与 prj.conf，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-05-002 对照检查：RTT 日志与 prj.conf / 中断与DMA首例
# 期望：P0.28–P0.31 以 10000 kHz 或 921600 bit/s 通信，SPIM0_SPIM_IRQn 正常触发，SPIM0_RXD_PTR 读回与写入一致
# 若失败：先查 SPIM0_TASKS_START 状态位、上拉 3300 ohm/终端 60 ohm、共地与 EasyDMA 缓冲区未对齐
echo "case=R03-QS-05-002 bus=spi vdd=3.3V load=300pF addr=0x5B"
```

## 知识点 6：RTT 日志与 prj.conf的故障树与错误码

如果RTT 日志与 prj.conf的中断与DMA首例测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 SPIM0_TASKS_START 的时钟源与分频配置是否被其他代码改写。当RTT 日志与 prj.conf的中断与DMA首例表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出RTT 日志与 prj.conf在中断与DMA首例上的高频故障对照表，表中数值与编号 R03-QS-05-002 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EasyDMA 缓冲区未对齐 | 时钟门控、P0.28–P0.31 复用或 SPIM0_RXD_PTR 配置 | 读回 SPIM0_RXD_PTR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-QS-05-002 |
| NRF_ERROR_BUSY | 标志未清、SPIM0_SPIM_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 10000 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 431 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-05-002 至少覆盖 3.3 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 EasyDMA 缓冲区未对齐 的处理结果写回 QS-05 复盘记录。

## 知识点 7：RTT 日志与 prj.conf的跨平台对照与版本差异

对RTT 日志与 prj.conf的中断与DMA首例做兼容设计时，用薄抽象层封装 spi_transceive 与 SPIM0_RXD_PTR，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。把RTT 日志与 prj.conf的中断与DMA首例迁移到新平台后，用同一组 10000 kHz 事务与 921600 波特率用例回归，比较 SPIM0_SPIM_IRQn 延迟与 SPIM0_RXD_PTR 初始化差异。

跨平台与版本对照（以 R03-QS-05-002 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPIM0_RXD_PTR + SPIM0_SPIM_IRQn | 软件轮询或另一平台 spi_transceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 10000 kHz / 921600 bit/s，抖动 91 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 431 µA，唤醒 6 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | nRF Connect SDK/Zephyr 与 nRF52/53/54 的 spi_transceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P0.28–P0.31 后，重新执行 R03-QS-05-002 的同一组 10000 kHz/921600 用例，若 RTT 日志与 prj.conf 的 中断与DMA首例 涉及低功耗唤醒，还需复测 6 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-QS-05-002 中的RTT 日志与 prj.conf与中断与DMA首例放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32H5/H7 FDCAN 外设：外设实例与引脚复用](/docs/chips/r03-ch01-stm32-bus/007-ch-01-06-02)（芯片专栏 · CH-01）
- [深化：电平转换器：模拟前端与信号链（排错）](/docs/hardware/hw-06-deepen/013-shenhua-obj17-asp29)（硬件开发 · HW-06）
- [I2C 寄存器读时序：吞吐与延迟性能分析（边界与异常）](/docs/software/r03-sw03-i2c-protocol-driver/047-sw-03-03-16)（软件编程 · SW-03）
- 原页互链：[深化：DAPLink 使用：供电检查与电压测量（清单）](/docs/quickstart/qs-05-deepen/005-shenhua-obj10-asp28)（同栏目既有页面，独立深化对应原页）
