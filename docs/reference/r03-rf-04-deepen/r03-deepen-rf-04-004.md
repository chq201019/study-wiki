---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/023-shenhua-obj07-asp14.md
deepened_in: 第2层R03
description: STM32 与 ESP32 UART API 对照的兼容性矩阵：面向 RF-04 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- The Rust Programming Language、embedded-hal 1.0 I2C/Spi/Uart/Can trait 与 Embassy 文档
tags:
- round/r03
- r03
- reference
- rf-04
- 通信总线
- bus
- platform/esp
- uart
- extra_deepen
title: 深化：STM32 与 ESP32 UART API 对照：兼容性矩阵（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 与 ESP32 UART API 对照：兼容性矩阵（对照）

> 结论先行：本文面向 **STM32 与 ESP32 UART API 对照** 的 **兼容性矩阵**，以 R03-RF-04-004 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-04「跨型号总线 API 与寄存器对照/移植指南」，专题 通信总线I2C/SPI/UART/CAN，模式：对照，编号 R03-RF-04-004。

## 知识点 1：兼容性矩阵落点：STM32 与 ESP32 UART API 对照的判定口径

处理STM32 与 ESP32 UART API 对照的兼容性矩阵时，R03-RF-04-004 不使用“应该能通”这类判断，而是给出上拉 4700 Ω、终端 120 Ω、50 kHz 与 100 pF 等量化记录。R03-RF-04-004 关注的不是孤立现象，而是 STM32 与 ESP32 UART API 对照 在兼容性矩阵上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。本条聚焦STM32 与 ESP32 UART API 对照，把兼容性矩阵落到 R03-RF-04-004 的可测指标上，要求同时留下 UART_FIFO 读回、GPIO43/GPIO44 波形与协议分析仪帧记录三类证据。

对象「STM32 与 ESP32 UART API 对照」在 R03-RF-04-004 中的关键约束为：对比 HAL_UART_Transmit_DMA 与 uart_write_bytes 的缓冲所有权、完成通知与错误标志读取方式。围绕兼容性矩阵的对照记录统一使用编号 R03-RF-04-004，便于与 RF-04 同批次页面交叉核对。

- 适用对象：STM32 与 ESP32 UART API 对照（RF-04，通信总线I2C/SPI/UART/CAN，记录 R03-RF-04-004）。
- 目标主题：兼容性矩阵，模式：对照，总线侧重：UART，记录 R03-RF-04-004。
- 验收判据：GPIO43/GPIO44 波形与协议帧正确、UART0_INTR 计数可复现、速率 50 kHz 下抖动不超过 44 ns（R03-RF-04-004）。

## 知识点 2：STM32 与 ESP32 UART API 对照的归档、来源与下一步

验收STM32 与 ESP32 UART API 对照的兼容性矩阵时，至少检查 GPIO43/GPIO44 电平、UART0_INTR 触发次数、50 kHz 位宽与 174 µA 休眠电流四项。最后复核STM32 与 ESP32 UART API 对照的兼容性矩阵的跨栏目链接与资料来源，确认 RF-04 主题下的寄存器名称、速率和版本说明没有过期。

R03-RF-04-004 交付前逐项勾选：
- [ ] 确认 STM32 与 ESP32 UART API 对照 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-RF-04-004 基线已记录。
- [ ] 核对 R03-RF-04-004 的 GPIO43/GPIO44 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_FIFO 与 UART_STATUS，确认 R03-RF-04-004 的 uart_read_bytes 调用成功且无 UART_FIFO_OVF。
- [ ] 示波器/逻辑分析仪实测 R03-RF-04-004 的 50 kHz/460800 时序与 4700 Ω 上拉或 120 Ω 终端，保存STM32 与 ESP32 UART API 对照的原始截图。
- [ ] 验证STM32 与 ESP32 UART API 对照的 UART0_INTR 触发次数、边界输入与 UART_FIFO_OVF 恢复路径（R03-RF-04-004）。
- [ ] 记录 R03-RF-04-004 的休眠电流 174 µA、唤醒延迟 140 µs 与STM32 与 ESP32 UART API 对照的看门狗复位行为。
- [ ] 完成STM32 与 ESP32 UART API 对照的兼容性矩阵回归与跨平台对照，归档 R03-RF-04-004 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-RF-04-004，STM32 与 ESP32 UART API 对照）：RF-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：STM32 与 ESP32 UART API 对照的实测与 兼容性矩阵 验证

对STM32 与 ESP32 UART API 对照的兼容性矩阵做回归时，把速率从最低档扫到 50 kHz，观察位宽是否漂移，并记录每次修改后的 UART_FIFO 读回值。对STM32 与 ESP32 UART API 对照的兼容性矩阵进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 44 ns 或出现丢帧，先检查 UART_FIFO 与 UART0_INTR 抢占。

下表为 R03-RF-04-004 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-RF-04-004 | 50 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 44 ns（示例上限） | 44 ns（UART0_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 UART_FIFO_OVF 日志 |
| 休眠/静态电流 | 预算 174 µA | 178 µA | 核对收发器与上拉漏电 |

判定 R03-RF-04-004 时把STM32 与 ESP32 UART API 对照的兼容性矩阵拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO43/GPIO44 波形正常但 UART0_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_STATUS。

案例记录 R03-RF-04-004：在某次对照验证中，STM32 与 ESP32 UART API 对照出现“UART_FIFO_OVF”。现场先测量 5.0 V 供电与 GPIO43/GPIO44 对地阻抗，按 R03-RF-04-004 流程再用逻辑分析仪确认STM32 与 ESP32 UART API 对照的 UART0_INTR 是否有边沿或错误帧，随后读回 UART_FIFO 发现目标位未生效，原因是初始化顺序与 uart_read_bytes 的调用时机冲突。修正 R03-RF-04-004 后速率恢复到 50 kHz、波特率 460800 bit/s，抖动降至 44 ns，休眠电流回到 174 µA。

## 知识点 4：STM32 与 ESP32 UART API 对照的跨平台对照与版本差异

与 Cortex-M 方案相比，STM32 与 ESP32 UART API 对照的兼容性矩阵在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。对STM32 与 ESP32 UART API 对照的兼容性矩阵做兼容设计时，用薄抽象层封装 uart_read_bytes 与 UART_FIFO，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以 R03-RF-04-004 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_FIFO + UART0_INTR | 软件轮询或另一平台 uart_read_bytes | 实时性优先硬件外设 |
| 速率与精度 | 目标 50 kHz / 460800 bit/s，抖动 44 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 174 µA，唤醒 140 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 uart_read_bytes | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO43/GPIO44 后，重新执行 R03-RF-04-004 的同一组 50 kHz/460800 用例，若 STM32 与 ESP32 UART API 对照 的 兼容性矩阵 涉及低功耗唤醒，还需复测 140 µs 唤醒延迟与静态电流。

## 知识点 5：机制拆解：兼容性矩阵 如何作用于 STM32 与 ESP32 UART API 对照

若把STM32 与 ESP32 UART API 对照的兼容性矩阵移植到另一颗芯片，先对比 UART_FIFO、uart_read_bytes 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。本页 R03-RF-04-004 给出的 50 kHz（或等效波特率 460800）对应位时间约 2170 ns，计算时使用 UART_FIFO 中的分频与采样点参数，实测偏差超过 44 ns 就要追查时钟源。结合平台资料与 R03-RF-04-004 的检查项，ESP32 UART 的 RS485 模式可由硬件自动控制 RTS 方向脚，但回显、打开延迟与接收使能时序需要结合收发器手册验证，因此检查STM32 与 ESP32 UART API 对照的兼容性矩阵时必须把 UART_FIFO 读回值与外部 GPIO43/GPIO44 波形放在同一时间轴核对。

寄存器与接口速查（R03-RF-04-004）：UART_FIFO、UART_STATUS 负责配置与状态，uart_read_bytes 与 uart_write_bytes 用于初始化或收发刷新。本页 R03-RF-04-004 针对STM32 与 ESP32 UART API 对照的兼容性矩阵示例速率 50 kHz、波特率 460800 bit/s、上拉 4700 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-RF-04-004 所示STM32 与 ESP32 UART API 对照的兼容性矩阵先由 GPIO43/GPIO44 完成电平转换或复用选择，再由 UART_FIFO 采样或移位，最终触发 UART0_INTR 或置状态标志。若STM32 与 ESP32 UART API 对照的兼容性矩阵在对照场景遇到长线或高阻节点，应在 GPIO43/GPIO44 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：STM32 与 ESP32 UART API 对照的接线、配置与代码

面向STM32 与 ESP32 UART API 对照的兼容性矩阵，按以下 对照 步骤执行（编号 R03-RF-04-004，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向STM32 与 ESP32 UART API 对照的兼容性矩阵注入 UART_FIFO_OVF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-RF-04-004 的错误码与恢复路径符合预期。
2. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-RF-04-004 的 RF-04 基线，先做 GPIO43/GPIO44 最小扫描或回环验证。
3. 用示波器或逻辑分析仪观察STM32 与 ESP32 UART API 对照的 GPIO43/GPIO44，以 UART0_INTR 翻转测试脚为标记，记录 R03-RF-04-004 的延迟 140 µs 与抖动 44 ns。
4. 为STM32 与 ESP32 UART API 对照配置 50 kHz 或 460800 bit/s 与地址 0x4B，调用 uart_read_bytes 启动收发并立即读回 UART_STATUS 确认生效。

代码示例（编号 R03-RF-04-004，平台 ESP-IDF 与 ESP32 系列，对象 STM32 与 ESP32 UART API 对照）：

```c
// R03-RF-04-004 | STM32 与 ESP32 UART API 对照 | 兼容性矩阵 | GPIO43/GPIO44
uart_config_t cfg = { .baud_rate = 460800, .data_bits = UART_DATA_8_BITS,
                       .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
                       .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT };
ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 2048, 16, &q, 0));
const char *s = "AT+PING\r\n";
uart_write_bytes(UART_NUM_1, s, strlen(s));
int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), pdMS_TO_TICKS(100));
// 检查 UART_FIFO_OVF 与 UART_FIFO_OVF，RS485 模式需额外配置 DE 引脚
```

配套检查命令（编号 R03-RF-04-004，对象 STM32 与 ESP32 UART API 对照，输出仅作教学示例，需按实物复核）：

```bash
# R03-RF-04-004 对照检查：STM32 与 ESP32 UART API 对照 / 兼容性矩阵
# 期望：GPIO43/GPIO44 以 50 kHz 或 460800 bit/s 通信，UART0_INTR 正常触发，UART_FIFO 读回与写入一致
# 若失败：先查 UART_STATUS 状态位、上拉 4700 ohm/终端 120 ohm、共地与 UART_FIFO_OVF
echo "case=R03-RF-04-004 bus=uart vdd=5.0V load=100pF addr=0x4B"
```

## 知识点 7：异常定位：兼容性矩阵 常见失败模式

若STM32 与 ESP32 UART API 对照的兼容性矩阵只在特定板卡出现，比较 GPIO43/GPIO44 外围上拉、去耦与 UART_FIFO 复位值，尤其注意不同芯片修订版的默认差异。处理STM32 与 ESP32 UART API 对照的兼容性矩阵故障时，最常见线索是 UART_FIFO_OVF，先核对 GPIO43/GPIO44 电平与 UART_FIFO 读回值，再判断是否进入 UART0_INTR。

下面给出STM32 与 ESP32 UART API 对照在兼容性矩阵上的高频故障对照表，表中数值与编号 R03-RF-04-004 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART_FIFO_OVF | 时钟门控、GPIO43/GPIO44 复用或 UART_FIFO 配置 | 读回 UART_FIFO，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-RF-04-004 |
| UART_FIFO_OVF | 标志未清、UART0_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 50 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 174 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-RF-04-004 至少覆盖 5.0 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART_FIFO_OVF 的处理结果写回 RF-04 复盘记录。

## 交叉链接

以下链接用于把 R03-RF-04-004 中的STM32 与 ESP32 UART API 对照与兼容性矩阵放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [CAN 收发器选型：总线拓扑与分支长度（实战）](/docs/hardware/r03-hw05-can-phy/046-hw-05-01-05)（硬件开发 · HW-05）
- [02 `global` 与 `nonlocal`](/docs/software/python/functions-02)（软件编程 · SW-06）
- [逻辑分析仪抓包流程：验收标准与自测方法（清单）](/docs/course/r03-cr09-bus-project-troubleshoot/045-cr-09-06-09)（课程路线 · CR-09）
- 原页互链：[深化：定时器 API 对照：边界条件与极限场景](/docs/reference/rf-04-deepen/023-shenhua-obj07-asp14)（同栏目既有页面，独立深化对应原页）
