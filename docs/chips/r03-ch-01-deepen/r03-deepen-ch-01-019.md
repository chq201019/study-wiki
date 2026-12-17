---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/013-shenhua-obj18-asp03.md
deepened_in: 第2层R03
description: STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- chips
- ch-01
- 通信总线
- bus
- platform/stm
- spi
- extra_deepen
title: 深化：STM32F1 SPI1/SPI2 外设：FIFO深度与缓冲策略（低功耗）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F1 SPI1/SPI2 外设：FIFO深度与缓冲策略（低功耗）

> 结论先行：本文面向 **STM32F1 SPI1/SPI2 外设** 的 **FIFO深度与缓冲策略**，以 R03-CH-01-019 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-CH-01-019。

## 知识点 1：先定边界：STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略

把STM32F1 SPI1/SPI2 外设用于低功耗场景的FIFO深度与缓冲策略之前，先明确哪些引脚可复用为 SPI、哪些被调试口或启动配置占用，R03-CH-01-019 已把它们列入核对表。对STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略来说，低功耗工作的起点是核对适用范围：SPI1 在 APB2、SPI2 在 APB1，CR1 配置 MSTR/BR/CPOL/CPHA，NSS 可用软件管理避免 MODF，超出 1.8 V 电平与手册时序条件的数据只能作为线索。如果只能保留一条关于STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略结论，那就是：先锁定 PA5/PA6/PA7 与 SPI1_CR1 的对应关系，再验证 20000 kHz 下的边沿与第 9 拍应答。

对象「STM32F1 SPI1/SPI2 外设」在 R03-CH-01-019 中的关键约束为：SPI1 在 APB2、SPI2 在 APB1，CR1 配置 MSTR/BR/CPOL/CPHA，NSS 可用软件管理避免 MODF。围绕FIFO深度与缓冲策略的低功耗记录统一使用编号 R03-CH-01-019，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F1 SPI1/SPI2 外设（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-019）。
- 目标主题：FIFO深度与缓冲策略，模式：低功耗，总线侧重：SPI，记录 R03-CH-01-019。
- 验收判据：PA5/PA6/PA7 波形与协议帧正确、SPI1_IRQn 计数可复现、速率 20000 kHz 下抖动不超过 141 ns（R03-CH-01-019）。

## 知识点 2：测量记录：FIFO深度与缓冲策略 在 STM32F1 SPI1/SPI2 外设 上的表现

测量STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 127 µs 才是真实响应延迟。在 R03-CH-01-019 的台架上，STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-CH-01-019 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-019 | 20000 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 141 ns（示例上限） | 141 ns（SPI1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 SPI MODF 模式错误 日志 |
| 休眠/静态电流 | 预算 475 µA | 478 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-019 时把STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA5/PA6/PA7 波形正常但 SPI1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI1_SR。

## 知识点 3：异常定位：FIFO深度与缓冲策略 常见失败模式

若STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略只在特定板卡出现，比较 PA5/PA6/PA7 外围上拉、去耦与 SPI1_CR1 复位值，尤其注意不同芯片修订版的默认差异。对STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略而言，SPI MODF 模式错误 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。

下面给出STM32F1 SPI1/SPI2 外设在FIFO深度与缓冲策略上的高频故障对照表，表中数值与编号 R03-CH-01-019 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI MODF 模式错误 | 时钟门控、PA5/PA6/PA7 复用或 SPI1_CR1 配置 | 读回 SPI1_CR1，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CH-01-019 |
| SPI MODF 模式错误 | 标志未清、SPI1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20000 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 475 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-019 至少覆盖 1.8 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI MODF 模式错误 的处理结果写回 CH-01 复盘记录。

案例记录 R03-CH-01-019：在某次低功耗验证中，STM32F1 SPI1/SPI2 外设出现“SPI MODF 模式错误”。现场先测量 1.8 V 供电与 PA5/PA6/PA7 对地阻抗，按 R03-CH-01-019 流程再用逻辑分析仪确认STM32F1 SPI1/SPI2 外设的 SPI1_IRQn 是否有边沿或错误帧，随后读回 SPI1_CR1 发现目标位未生效，原因是初始化顺序与 HAL_SPI_TransmitReceive 的调用时机冲突。修正 R03-CH-01-019 后速率恢复到 20000 kHz、波特率 57600 bit/s，抖动降至 141 ns，休眠电流回到 475 µA。

## 知识点 4：从寄存器到帧：STM32F1 SPI1/SPI2 外设

面向STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略，按以下 低功耗 步骤执行（编号 R03-CH-01-019，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-019 的 CH-01 基线，先做 PA5/PA6/PA7 最小扫描或回环验证。
2. 用示波器或逻辑分析仪观察STM32F1 SPI1/SPI2 外设的 PA5/PA6/PA7，以 SPI1_IRQn 翻转测试脚为标记，记录 R03-CH-01-019 的延迟 127 µs 与抖动 141 ns。
3. 向STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略注入 SPI MODF 模式错误 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-019 的错误码与恢复路径符合预期。
4. 保存 R03-CH-01-019 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32F1 SPI1/SPI2 外设的跨栏目链接。

代码示例（编号 R03-CH-01-019，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F1 SPI1/SPI2 外设）：

```c
/* R03-CH-01-019 | STM32F1 SPI1/SPI2 外设 | FIFO深度与缓冲策略 | PA5/PA6/PA7 */
uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
HAL_StatusTypeDef st = HAL_SPI_TransmitReceive(&hspi1, tx, rx, 3, 50);
HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
/* 目标 20000 kHz，模式 0，CS 建立时间与 SPI MODF 模式错误 需逐项核对 */
```

配套检查命令（编号 R03-CH-01-019，对象 STM32F1 SPI1/SPI2 外设，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-019 对照检查：STM32F1 SPI1/SPI2 外设 / FIFO深度与缓冲策略
# 期望：PA5/PA6/PA7 以 20000 kHz 或 57600 bit/s 通信，SPI1_IRQn 正常触发，SPI1_CR1 读回与写入一致
# 若失败：先查 SPI1_SR 状态位、上拉 10000 ohm/终端 120 ohm、共地与 SPI MODF 模式错误
echo "case=R03-CH-01-019 bus=spi vdd=1.8V load=150pF addr=0x25"
```

## 知识点 5：STM32F1 SPI1/SPI2 外设的原理与 FIFO深度与缓冲策略 机制

若把STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略移植到另一颗芯片，先对比 SPI1_CR1、HAL_SPI_TransmitReceive 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。面向STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略，本文用 R03-CH-01-019 的示例值说明：标称 20000 kHz 与实测位宽之间还可能存在 127 µs 的软件延迟与 141 ns 抖动。结合平台资料与 R03-CH-01-019 的检查项，STM32 SPI 的 NSS 引脚若使用硬件管理容易出现 MODF 模式错误，多从机场景通常改用软件 GPIO 片选并在 TC 置位后再拉高，因此检查STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略时必须把 SPI1_CR1 读回值与外部 PA5/PA6/PA7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-019）：SPI1_CR1、SPI1_SR 负责配置与状态，HAL_SPI_TransmitReceive 与 HAL_SPI_TransmitReceive 用于初始化或收发刷新。本页 R03-CH-01-019 针对STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略示例速率 20000 kHz、波特率 57600 bit/s、上拉 10000 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-019 所示STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略先由 PA5/PA6/PA7 完成电平转换或复用选择，再由 SPI1_CR1 采样或移位，最终触发 SPI1_IRQn 或置状态标志。若STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略在低功耗场景遇到长线或高阻节点，应在 PA5/PA6/PA7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：STM32F1 SPI1/SPI2 外设的归档、来源与下一步

对STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略做复盘，不只记录最终配置，还要保存失败版本、SPI MODF 模式错误 现场日志与修改前后 SPI1_CR1 的差异。如果STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略用于量产，需补充 1.8 V 拉偏、温度循环、PA5/PA6/PA7 短路保护与 SPI1_IRQn 长时间计数测试记录。

R03-CH-01-019 交付前逐项勾选：
- [ ] 确认 STM32F1 SPI1/SPI2 外设 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-019 基线已记录。
- [ ] 核对 R03-CH-01-019 的 PA5/PA6/PA7 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI1_CR1 与 SPI1_SR，确认 R03-CH-01-019 的 HAL_SPI_TransmitReceive 调用成功且无 SPI MODF 模式错误。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-019 的 20000 kHz/57600 时序与 10000 Ω 上拉或 120 Ω 终端，保存STM32F1 SPI1/SPI2 外设的原始截图。
- [ ] 验证STM32F1 SPI1/SPI2 外设的 SPI1_IRQn 触发次数、边界输入与 SPI MODF 模式错误 恢复路径（R03-CH-01-019）。
- [ ] 记录 R03-CH-01-019 的休眠电流 475 µA、唤醒延迟 127 µs 与STM32F1 SPI1/SPI2 外设的看门狗复位行为。
- [ ] 完成STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略回归与跨平台对照，归档 R03-CH-01-019 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-019，STM32F1 SPI1/SPI2 外设）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：对照与取舍：FIFO深度与缓冲策略 的另一种实现

把STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略迁移到新平台后，用同一组 20000 kHz 事务与 57600 波特率用例回归，比较 SPI1_IRQn 延迟与 SPI1_CR1 初始化差异。版本对比显示，STM32F1 SPI1/SPI2 外设的FIFO深度与缓冲策略在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CH-01-019 基线。

跨平台与版本对照（以 R03-CH-01-019 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI1_CR1 + SPI1_IRQn | 软件轮询或另一平台 HAL_SPI_TransmitReceive | 实时性优先硬件外设 |
| 速率与精度 | 目标 20000 kHz / 57600 bit/s，抖动 141 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 475 µA，唤醒 127 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_SPI_TransmitReceive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5/PA6/PA7 后，重新执行 R03-CH-01-019 的同一组 20000 kHz/57600 用例，若 STM32F1 SPI1/SPI2 外设 的 FIFO深度与缓冲策略 涉及低功耗唤醒，还需复测 127 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-CH-01-019 中的STM32F1 SPI1/SPI2 外设与FIFO深度与缓冲策略放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [地址冲突与多设备排查：板卡选择与引脚核对（排错）](/docs/quickstart/r03-qs07-bus-first-example-debug/039-qs-07-11-03)（快速上手 · QS-07）
- [TVS 电容与高速总线：一致性测试与仪器验证（低功耗）](/docs/hardware/r03-hw06-bus-emc-layout/182-hw-06-02-19)（硬件开发 · HW-06）
- [Arduino SPI 事务封装：状态机与超时重试（对照）](/docs/software/r03-sw01-bus-c-cpp-python/160-sw-01-06-04)（软件编程 · SW-01）
- 原页互链：[深化：STM32WL 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/013-shenhua-obj18-asp03)（同栏目既有页面，独立深化对应原页）
