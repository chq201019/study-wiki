---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/005-shenhua-obj06-asp18.md
deepened_in: 第2层R03
description: STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器：面向 CH-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- uart
- extra_deepen
title: 深化：STM32L0/L1/L4/L5 LPUART：地址匹配与过滤器（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32L0/L1/L4/L5 LPUART：地址匹配与过滤器（复盘）

> 结论先行：本文面向 **STM32L0/L1/L4/L5 LPUART** 的 **地址匹配与过滤器**，以 R03-CH-01-042 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 I2C/SPI/USART/LPUART/FDCAN 外设与复用」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-CH-01-042。

## 知识点 1：STM32L0/L1/L4/L5 LPUART · 地址匹配与过滤器：结论与边界

本条聚焦STM32L0/L1/L4/L5 LPUART，把地址匹配与过滤器落到 R03-CH-01-042 的可测指标上，要求同时留下 USART1_BRR 读回、PA9/PA10 波形与协议分析仪帧记录三类证据。围绕STM32L0/L1/L4/L5 LPUART开展地址匹配与过滤器时，R03-CH-01-042 采用 STM32Cube/HAL 与 STM32 系列 平台、3.3 V 供电与 PA9/PA10 引脚，速率 500 kHz、负载 80 pF，所有结论绑定这组条件。面向STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器，这篇复盘记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 HAL_UART_ERROR_ORE/FE 作为必测异常。

对象「STM32L0/L1/L4/L5 LPUART」在 R03-CH-01-042 中的关键约束为：LPUART 可由 LSE 32.768 kHz 驱动，在 Stop 模式唤醒接收，波特率计算需按 256×fck/baud 公式。围绕地址匹配与过滤器的复盘记录统一使用编号 R03-CH-01-042，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32L0/L1/L4/L5 LPUART（CH-01，通信总线I2C/SPI/UART/CAN，记录 R03-CH-01-042）。
- 目标主题：地址匹配与过滤器，模式：复盘，总线侧重：UART，记录 R03-CH-01-042。
- 验收判据：PA9/PA10 波形与协议帧正确、USART1_IRQn 计数可复现、速率 500 kHz 下抖动不超过 43 ns（R03-CH-01-042）。

## 知识点 2：对照与取舍：地址匹配与过滤器 的另一种实现

在 STM32Cube/HAL 与 STM32 系列 的文档口径中，STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器的 3.3 V、500 kHz 与 803 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。从功耗指标看，STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器在休眠时约 803 µA，唤醒延迟约 137 µs，二者必须与采样占空比一起核算平均电流。

跨平台与版本对照（以 R03-CH-01-042 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | USART1_BRR + USART1_IRQn | 软件轮询或另一平台 HAL_UART_Transmit_DMA | 实时性优先硬件外设 |
| 速率与精度 | 目标 500 kHz / 921600 bit/s，抖动 43 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 803 µA，唤醒 137 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_UART_Transmit_DMA | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA9/PA10 后，重新执行 R03-CH-01-042 的同一组 500 kHz/921600 用例，若 STM32L0/L1/L4/L5 LPUART 的 地址匹配与过滤器 涉及低功耗唤醒，还需复测 137 µs 唤醒延迟与静态电流。

## 知识点 3：机制拆解：地址匹配与过滤器 如何作用于 STM32L0/L1/L4/L5 LPUART

在 STM32Cube/HAL 与 STM32 系列 上配置STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器，通常先通过 HAL_UART_Transmit_DMA 完成初始化，再读回 USART1_BRR 确认时钟、位定时与引脚复用已生效。STM32 LPUART 可由 LSE 或 HSI 在低功耗模式驱动，波特率公式为 256×fck/baud，进入 Stop 前需保留唤醒源与引脚复用配置 因而在调试STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器时，USART1_IRQn 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-CH-01-042 的检查项，STM32 LPUART 可由 LSE 或 HSI 在低功耗模式驱动，波特率公式为 256×fck/baud，进入 Stop 前需保留唤醒源与引脚复用配置，因此检查STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器时必须把 USART1_BRR 读回值与外部 PA9/PA10 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-01-042）：USART1_BRR、FDCAN_RXF0S 负责配置与状态，HAL_UART_Transmit_DMA 与 HAL_UART_Transmit_DMA 用于初始化或收发刷新。本页 R03-CH-01-042 针对STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器示例速率 500 kHz、波特率 921600 bit/s、上拉 3300 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-01-042 所示STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器先由 PA9/PA10 完成电平转换或复用选择，再由 USART1_BRR 采样或移位，最终触发 USART1_IRQn 或置状态标志。若STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器在复盘场景遇到长线或高阻节点，应在 PA9/PA10 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-CH-01-042：在某次复盘验证中，STM32L0/L1/L4/L5 LPUART出现“HAL_UART_ERROR_ORE/FE”。现场先测量 3.3 V 供电与 PA9/PA10 对地阻抗，按 R03-CH-01-042 流程再用逻辑分析仪确认STM32L0/L1/L4/L5 LPUART的 USART1_IRQn 是否有边沿或错误帧，随后读回 USART1_BRR 发现目标位未生效，原因是初始化顺序与 HAL_UART_Transmit_DMA 的调用时机冲突。修正 R03-CH-01-042 后速率恢复到 500 kHz、波特率 921600 bit/s，抖动降至 43 ns，休眠电流回到 803 µA。

## 知识点 4：STM32L0/L1/L4/L5 LPUART的故障树与错误码

为STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器建立故障树时，把 HAL_UART_ERROR_ORE/FE、HAL_UART_ERROR_ORE/FE 与 USART1_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。当STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出STM32L0/L1/L4/L5 LPUART在地址匹配与过滤器上的高频故障对照表，表中数值与编号 R03-CH-01-042 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_UART_ERROR_ORE/FE | 时钟门控、PA9/PA10 复用或 USART1_BRR 配置 | 读回 USART1_BRR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-01-042 |
| HAL_UART_ERROR_ORE/FE | 标志未清、USART1_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 500 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 803 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-01-042 至少覆盖 3.3 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_UART_ERROR_ORE/FE 的处理结果写回 CH-01 复盘记录。

## 知识点 5：可复现步骤：地址匹配与过滤器 的 STM32L0/L1/L4/L5 LPUART 配置

面向STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器，按以下 复盘 步骤执行（编号 R03-CH-01-042，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器注入 HAL_UART_ERROR_ORE/FE 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-01-042 的错误码与恢复路径符合预期。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R03-CH-01-042 的 CH-01 基线，先做 PA9/PA10 最小扫描或回环验证。
3. 为STM32L0/L1/L4/L5 LPUART配置 500 kHz 或 921600 bit/s 与地址 0x53，调用 HAL_UART_Transmit_DMA 启动收发并立即读回 FDCAN_RXF0S 确认生效。
4. 用示波器或逻辑分析仪观察STM32L0/L1/L4/L5 LPUART的 PA9/PA10，以 USART1_IRQn 翻转测试脚为标记，记录 R03-CH-01-042 的延迟 137 µs 与抖动 43 ns。

代码示例（编号 R03-CH-01-042，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32L0/L1/L4/L5 LPUART）：

```c
/* R03-CH-01-042 | STM32L0/L1/L4/L5 LPUART | 地址匹配与过滤器 | PA9/PA10 */
const uint8_t msg[] = "AT+RST\r\n";
HAL_UART_Transmit_DMA(&huart1, (uint8_t *)msg, sizeof(msg) - 1);
/* BRR 目标 921600 bit/s，核对 USART1_SR 的 HAL_UART_ERROR_ORE/FE 标志 */
__HAL_UART_CLEAR_OREFLAG(&huart1);
```

配套检查命令（编号 R03-CH-01-042，对象 STM32L0/L1/L4/L5 LPUART，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-01-042 对照检查：STM32L0/L1/L4/L5 LPUART / 地址匹配与过滤器
# 期望：PA9/PA10 以 500 kHz 或 921600 bit/s 通信，USART1_IRQn 正常触发，USART1_BRR 读回与写入一致
# 若失败：先查 FDCAN_RXF0S 状态位、上拉 3300 ohm/终端 60 ohm、共地与 HAL_UART_ERROR_ORE/FE
echo "case=R03-CH-01-042 bus=uart vdd=3.3V load=80pF addr=0x53"
```

## 知识点 6：测量记录：地址匹配与过滤器 在 STM32L0/L1/L4/L5 LPUART 上的表现

对STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 43 ns 或出现丢帧，先检查 USART1_BRR 与 USART1_IRQn 抢占。验收STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器时，将理论速率 500 kHz、实测位宽与终端 60 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-CH-01-042 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-01-042 | 500 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 43 ns（示例上限） | 43 ns（USART1_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 HAL_UART_ERROR_ORE/FE 日志 |
| 休眠/静态电流 | 预算 803 µA | 807 µA | 核对收发器与上拉漏电 |

判定 R03-CH-01-042 时把STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA9/PA10 波形正常但 USART1_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 FDCAN_RXF0S。

## 知识点 7：STM32L0/L1/L4/L5 LPUART的验收清单与复盘

对STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器做复盘，不只记录最终配置，还要保存失败版本、HAL_UART_ERROR_ORE/FE 现场日志与修改前后 USART1_BRR 的差异。交付STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器之前，逐项确认 R03-CH-01-042 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R03-CH-01-042 交付前逐项勾选：
- [ ] 确认 STM32L0/L1/L4/L5 LPUART 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R03-CH-01-042 基线已记录。
- [ ] 核对 R03-CH-01-042 的 PA9/PA10 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 USART1_BRR 与 FDCAN_RXF0S，确认 R03-CH-01-042 的 HAL_UART_Transmit_DMA 调用成功且无 HAL_UART_ERROR_ORE/FE。
- [ ] 示波器/逻辑分析仪实测 R03-CH-01-042 的 500 kHz/921600 时序与 3300 Ω 上拉或 60 Ω 终端，保存STM32L0/L1/L4/L5 LPUART的原始截图。
- [ ] 验证STM32L0/L1/L4/L5 LPUART的 USART1_IRQn 触发次数、边界输入与 HAL_UART_ERROR_ORE/FE 恢复路径（R03-CH-01-042）。
- [ ] 记录 R03-CH-01-042 的休眠电流 803 µA、唤醒延迟 137 µs 与STM32L0/L1/L4/L5 LPUART的看门狗复位行为。
- [ ] 完成STM32L0/L1/L4/L5 LPUART的地址匹配与过滤器回归与跨平台对照，归档 R03-CH-01-042 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-01-042，STM32L0/L1/L4/L5 LPUART）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-CH-01-042 中的STM32L0/L1/L4/L5 LPUART与地址匹配与过滤器放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SPI 转 CAN 模块首例：环境准备与版本确认（排错）](/docs/quickstart/r03-qs04-rp2040-sdk-bus/007-qs-04-09-01)（快速上手 · QS-04）
- [I2C 串阻与振铃抑制：帧格式与协议握手（进阶）](/docs/hardware/r03-hw02-i2c-phy/096-hw-02-09-08)（硬件开发 · HW-02）
- [串口日志解析与分帧：低功耗唤醒与总线保持（低功耗）](/docs/software/r03-sw05-uart-protocols/026-sw-05-08-14)（软件编程 · SW-05）
- 原页互链：[深化：STM32F7 系列：工具链与SDK生态（清单）](/docs/chips/ch-01-deepen/005-shenhua-obj06-asp18)（同栏目既有页面，独立深化对应原页）
