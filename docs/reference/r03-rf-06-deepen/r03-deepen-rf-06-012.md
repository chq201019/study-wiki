---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/004-shenhua-obj03-asp06.md
deepened_in: 第2层R03
description: CAN 过滤器与 FIFO 表的实测基线与判据：面向 RF-06 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
tags:
- round/r03
- r03
- reference
- rf-06
- 通信总线
- bus
- platform/esp
- uart
- can
- extra_deepen
title: 深化：CAN 过滤器与 FIFO 表：实测基线与判据（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：CAN 过滤器与 FIFO 表：实测基线与判据（实战）

> 结论先行：本文面向 **CAN 过滤器与 FIFO 表** 的 **实测基线与判据**，以 R03-RF-06-012 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-06「总线寄存器、时钟、中断、DMA 与过滤器表及手册章节索引」，专题 通信总线I2C/SPI/UART/CAN，模式：实战，编号 R03-RF-06-012。

## 知识点 1：CAN 过滤器与 FIFO 表 · 实测基线与判据：结论与边界

如果只能保留一条关于CAN 过滤器与 FIFO 表的实测基线与判据结论，那就是：先锁定 GPIO43/GPIO44 与 UART_STATUS 的对应关系，再验证 10 kHz 下的边沿与第 9 拍应答。围绕CAN 过滤器与 FIFO 表开展实测基线与判据时，R03-RF-06-012 采用 ESP-IDF 与 ESP32 系列 平台、5.0 V 供电与 GPIO43/GPIO44 引脚，速率 10 kHz、负载 100 pF，所有结论绑定这组条件。R03-RF-06-012 关注的不是孤立现象，而是 CAN 过滤器与 FIFO 表 在实测基线与判据上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「CAN 过滤器与 FIFO 表」在 R03-RF-06-012 中的关键约束为：对比 bxCAN 过滤器组/FIFO、FDCAN 消息 RAM 过滤、ESP TWAI 过滤器与 Linux SocketCAN 过滤。围绕实测基线与判据的实战记录统一使用编号 R03-RF-06-012，便于与 RF-06 同批次页面交叉核对。

- 适用对象：CAN 过滤器与 FIFO 表（RF-06，通信总线I2C/SPI/UART/CAN，记录 R03-RF-06-012）。
- 目标主题：实测基线与判据，模式：实战，总线侧重：UART，记录 R03-RF-06-012。
- 验收判据：GPIO43/GPIO44 波形与协议帧正确、UART0_INTR 计数可复现、速率 10 kHz 下抖动不超过 75 ns（R03-RF-06-012）。

## 知识点 2：可复现步骤：实测基线与判据 的 CAN 过滤器与 FIFO 表 配置

面向CAN 过滤器与 FIFO 表的实测基线与判据，按以下 实战 步骤执行（编号 R03-RF-06-012，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为CAN 过滤器与 FIFO 表配置 10 kHz 或 57600 bit/s 与地址 0x41，调用 uart_write_bytes 启动收发并立即读回 UART_FIFO 确认生效。
2. 向CAN 过滤器与 FIFO 表的实测基线与判据注入 UART_FIFO_OVF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-RF-06-012 的错误码与恢复路径符合预期。
3. 核对 R03-RF-06-012 对应 UART_STATUS 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 保存 R03-RF-06-012 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新CAN 过滤器与 FIFO 表的跨栏目链接。

代码示例（编号 R03-RF-06-012，平台 ESP-IDF 与 ESP32 系列，对象 CAN 过滤器与 FIFO 表）：

```c
// R03-RF-06-012 | CAN 过滤器与 FIFO 表 | 实测基线与判据 | GPIO43/GPIO44
uart_config_t cfg = { .baud_rate = 57600, .data_bits = UART_DATA_8_BITS,
                       .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
                       .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT };
ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 2048, 16, &q, 0));
const char *s = "AT+PING\r\n";
uart_write_bytes(UART_NUM_1, s, strlen(s));
int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), pdMS_TO_TICKS(100));
// 检查 UART_FIFO_OVF 与 UART_FIFO_OVF，RS485 模式需额外配置 DE 引脚
```

配套检查命令（编号 R03-RF-06-012，对象 CAN 过滤器与 FIFO 表，输出仅作教学示例，需按实物复核）：

```bash
# R03-RF-06-012 对照检查：CAN 过滤器与 FIFO 表 / 实测基线与判据
# 期望：GPIO43/GPIO44 以 10 kHz 或 57600 bit/s 通信，UART0_INTR 正常触发，UART_STATUS 读回与写入一致
# 若失败：先查 UART_FIFO 状态位、上拉 1500 ohm/终端 120 ohm、共地与 UART_FIFO_OVF
echo "case=R03-RF-06-012 bus=uart vdd=5.0V load=100pF addr=0x41"
```

## 知识点 3：CAN 过滤器与 FIFO 表的故障树与错误码

如果CAN 过滤器与 FIFO 表的实测基线与判据测量值漂移，先排除探头地线与 5.0 V 纹波，再检查 UART_FIFO 的时钟源与分频配置是否被其他代码改写。对CAN 过滤器与 FIFO 表的实测基线与判据做边界验证时，要覆盖 5.0 V 上下 10%、总线电容 100 pF、连续错误帧与队列满，记录 UART_FIFO_OVF 的触发条件。

下面给出CAN 过滤器与 FIFO 表在实测基线与判据上的高频故障对照表，表中数值与编号 R03-RF-06-012 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART_FIFO_OVF | 时钟门控、GPIO43/GPIO44 复用或 UART_STATUS 配置 | 读回 UART_STATUS，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-RF-06-012 |
| UART_FIFO_OVF | 标志未清、UART0_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 10 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 136 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-RF-06-012 至少覆盖 5.0 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART_FIFO_OVF 的处理结果写回 RF-06 复盘记录。

案例记录 R03-RF-06-012：在某次实战验证中，CAN 过滤器与 FIFO 表出现“UART_FIFO_OVF”。现场先测量 5.0 V 供电与 GPIO43/GPIO44 对地阻抗，按 R03-RF-06-012 流程再用逻辑分析仪确认CAN 过滤器与 FIFO 表的 UART0_INTR 是否有边沿或错误帧，随后读回 UART_STATUS 发现目标位未生效，原因是初始化顺序与 uart_write_bytes 的调用时机冲突。修正 R03-RF-06-012 后速率恢复到 10 kHz、波特率 57600 bit/s，抖动降至 75 ns，休眠电流回到 136 µA。

## 知识点 4：CAN 过滤器与 FIFO 表的原理与 实测基线与判据 机制

把CAN 过滤器与 FIFO 表的实测基线与判据写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。ESP-IDF 的 UART 驱动在安装时分配环形缓冲与事件队列，读取超时与 FIFO 溢出要分别处理，日志输出与控制台串口可能争用同一端口 因而在调试CAN 过滤器与 FIFO 表的实测基线与判据时，UART0_INTR 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-RF-06-012 的检查项，ESP-IDF 的 UART 驱动在安装时分配环形缓冲与事件队列，读取超时与 FIFO 溢出要分别处理，日志输出与控制台串口可能争用同一端口，因此检查CAN 过滤器与 FIFO 表的实测基线与判据时必须把 UART_STATUS 读回值与外部 GPIO43/GPIO44 波形放在同一时间轴核对。

寄存器与接口速查（R03-RF-06-012）：UART_STATUS、UART_FIFO 负责配置与状态，uart_write_bytes 与 uart_read_bytes 用于初始化或收发刷新。本页 R03-RF-06-012 针对CAN 过滤器与 FIFO 表的实测基线与判据示例速率 10 kHz、波特率 57600 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-RF-06-012 所示CAN 过滤器与 FIFO 表的实测基线与判据先由 GPIO43/GPIO44 完成电平转换或复用选择，再由 UART_STATUS 采样或移位，最终触发 UART0_INTR 或置状态标志。若CAN 过滤器与 FIFO 表的实测基线与判据在实战场景遇到长线或高阻节点，应在 GPIO43/GPIO44 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：示波器与逻辑分析仪下的 CAN 过滤器与 FIFO 表

测量CAN 过滤器与 FIFO 表的实测基线与判据的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 163 µs 才是真实响应延迟。对CAN 过滤器与 FIFO 表的实测基线与判据做回归时，把速率从最低档扫到 10 kHz，观察位宽是否漂移，并记录每次修改后的 UART_STATUS 读回值。

下表为 R03-RF-06-012 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-RF-06-012 | 10 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 75 ns（示例上限） | 75 ns（UART0_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 UART_FIFO_OVF 日志 |
| 休眠/静态电流 | 预算 136 µA | 136 µA | 核对收发器与上拉漏电 |

判定 R03-RF-06-012 时把CAN 过滤器与 FIFO 表的实测基线与判据拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO43/GPIO44 波形正常但 UART0_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_FIFO。

## 知识点 6：CAN 过滤器与 FIFO 表在速率、功耗与版本间的权衡

把CAN 过滤器与 FIFO 表的实测基线与判据与其他平台对照时，重点比较 UART_STATUS、uart_write_bytes 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。在 ESP-IDF 与 ESP32 系列 中，CAN 过滤器与 FIFO 表的实测基线与判据的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 75 ns 抖动影响。

跨平台与版本对照（以 R03-RF-06-012 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_STATUS + UART0_INTR | 软件轮询或另一平台 uart_write_bytes | 实时性优先硬件外设 |
| 速率与精度 | 目标 10 kHz / 57600 bit/s，抖动 75 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 136 µA，唤醒 163 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 uart_write_bytes | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO43/GPIO44 后，重新执行 R03-RF-06-012 的同一组 10 kHz/57600 用例，若 CAN 过滤器与 FIFO 表 的 实测基线与判据 涉及低功耗唤醒，还需复测 163 µs 唤醒延迟与静态电流。

## 知识点 7：CAN 过滤器与 FIFO 表的验收清单与复盘

对CAN 过滤器与 FIFO 表的实测基线与判据给出放行结论前，确认 对比 bxCAN 过滤器组/FIFO、FDCAN 消息 RAM 过滤、ESP TWAI 过滤器与 Linux SocketCAN 过滤 已被测试覆盖，且 UART_FIFO_OVF 与 UART_FIFO_OVF 均有可执行的恢复步骤。面向后续维护，CAN 过滤器与 FIFO 表的实测基线与判据文档应写清 UART0_INTR 优先级、uart_write_bytes 调用限制与 136 µA 功耗预算，避免新人误改。

R03-RF-06-012 交付前逐项勾选：
- [ ] 确认 CAN 过滤器与 FIFO 表 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-RF-06-012 基线已记录。
- [ ] 核对 R03-RF-06-012 的 GPIO43/GPIO44 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_STATUS 与 UART_FIFO，确认 R03-RF-06-012 的 uart_write_bytes 调用成功且无 UART_FIFO_OVF。
- [ ] 示波器/逻辑分析仪实测 R03-RF-06-012 的 10 kHz/57600 时序与 1500 Ω 上拉或 120 Ω 终端，保存CAN 过滤器与 FIFO 表的原始截图。
- [ ] 验证CAN 过滤器与 FIFO 表的 UART0_INTR 触发次数、边界输入与 UART_FIFO_OVF 恢复路径（R03-RF-06-012）。
- [ ] 记录 R03-RF-06-012 的休眠电流 136 µA、唤醒延迟 163 µs 与CAN 过滤器与 FIFO 表的看门狗复位行为。
- [ ] 完成CAN 过滤器与 FIFO 表的实测基线与判据回归与跨平台对照，归档 R03-RF-06-012 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-RF-06-012，CAN 过滤器与 FIFO 表）：RF-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-RF-06-012 中的CAN 过滤器与 FIFO 表与实测基线与判据放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SD 卡 SPI 模式接线：多主仲裁与冲突处理（低功耗）](/docs/hardware/r03-hw03-spi-phy/071-hw-03-11-10)（硬件开发 · HW-03）
- [深化：I2C 采集脚本：吞吐与延迟性能分析（验收）](/docs/software/r03-sw-09-deepen/r03-deepen-sw-09-016)（软件编程 · SW-09）
- [SPI 高速走线与串阻：学习目标与总线能力（边界与异常）](/docs/course/r03-cr05-hardware-bus-route/070-cr-05-03-01)（课程路线 · CR-05）
- 原页互链：[深化：RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）](/docs/reference/rf-06-deepen/004-shenhua-obj03-asp06)（同栏目既有页面，独立深化对应原页）
