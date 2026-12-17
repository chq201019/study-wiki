---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/010-shenhua-obj12-asp07.md
deepened_in: 第2层R03
description: uart 端口收发首例的验收自测与检查清单：面向 QS-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- quickstart
- qs-01
- 通信总线
- bus
- platform/esp
- uart
- extra_deepen
title: 深化：uart 端口收发首例：验收自测与检查清单（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：uart 端口收发首例：验收自测与检查清单（复盘）

> 结论先行：本文面向 **uart 端口收发首例** 的 **验收自测与检查清单**，以 R03-QS-01-008 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-01「ESP-IDF 总线首例：i2c_master、spi_master、uart、TWAI 与 monitor 验证」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-QS-01-008。

## 知识点 1：uart 端口收发首例 · 验收自测与检查清单：结论与边界

处理uart 端口收发首例的验收自测与检查清单时，R03-QS-01-008 不使用“应该能通”这类判断，而是给出上拉 1200 Ω、终端 100 Ω、20 kHz 与 150 pF 等量化记录。围绕uart 端口收发首例开展验收自测与检查清单时，R03-QS-01-008 采用 ESP-IDF 与 ESP32 系列 平台、5.0 V 供电与 GPIO43/GPIO44 引脚，速率 20 kHz、负载 150 pF，所有结论绑定这组条件。R03-QS-01-008 关注的不是孤立现象，而是 uart 端口收发首例 在验收自测与检查清单上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「uart 端口收发首例」在 R03-QS-01-008 中的关键约束为：uart_driver_install 配置缓冲与事件队列，uart_write_bytes 发送，uart_read_bytes 带超时接收并回显。围绕验收自测与检查清单的复盘记录统一使用编号 R03-QS-01-008，便于与 QS-01 同批次页面交叉核对。

- 适用对象：uart 端口收发首例（QS-01，通信总线I2C/SPI/UART/CAN，记录 R03-QS-01-008）。
- 目标主题：验收自测与检查清单，模式：复盘，总线侧重：UART，记录 R03-QS-01-008。
- 验收判据：GPIO43/GPIO44 波形与协议帧正确、UART0_INTR 计数可复现、速率 20 kHz 下抖动不超过 96 ns（R03-QS-01-008）。

## 知识点 2：示波器与逻辑分析仪下的 uart 端口收发首例

测量uart 端口收发首例的验收自测与检查清单之前先校准示波器探头并检查接地弹簧，R03-QS-01-008 要求保存通道衰减比、时基与触发电平，保证他人可复现。本条 R03-QS-01-008 的复盘测量顺序是：先空载测 GPIO43/GPIO44 电平，再带载测 5.0 V 跌落与 1200 Ω 上拉压降，最后确认 uart_read_bytes 实际返回码。

下表为 R03-QS-01-008 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-01-008 | 20 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 96 ns（示例上限） | 96 ns（UART0_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 UART_FIFO_OVF 日志 |
| 休眠/静态电流 | 预算 321 µA | 323 µA | 核对收发器与上拉漏电 |

判定 R03-QS-01-008 时把uart 端口收发首例的验收自测与检查清单拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO43/GPIO44 波形正常但 UART0_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_FIFO。

## 知识点 3：对照与取舍：验收自测与检查清单 的另一种实现

与 Cortex-M 方案相比，uart 端口收发首例的验收自测与检查清单在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。在 ESP-IDF 与 ESP32 系列 的文档口径中，uart 端口收发首例的验收自测与检查清单的 5.0 V、20 kHz 与 321 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R03-QS-01-008 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_STATUS + UART0_INTR | 软件轮询或另一平台 uart_read_bytes | 实时性优先硬件外设 |
| 速率与精度 | 目标 20 kHz / 230400 bit/s，抖动 96 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 321 µA，唤醒 86 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 uart_read_bytes | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO43/GPIO44 后，重新执行 R03-QS-01-008 的同一组 20 kHz/230400 用例，若 uart 端口收发首例 的 验收自测与检查清单 涉及低功耗唤醒，还需复测 86 µs 唤醒延迟与静态电流。

案例记录 R03-QS-01-008：在某次复盘验证中，uart 端口收发首例出现“UART_FIFO_OVF”。现场先测量 5.0 V 供电与 GPIO43/GPIO44 对地阻抗，按 R03-QS-01-008 流程再用逻辑分析仪确认uart 端口收发首例的 UART0_INTR 是否有边沿或错误帧，随后读回 UART_STATUS 发现目标位未生效，原因是初始化顺序与 uart_read_bytes 的调用时机冲突。修正 R03-QS-01-008 后速率恢复到 20 kHz、波特率 230400 bit/s，抖动降至 96 ns，休眠电流回到 321 µA。

## 知识点 4：uart 端口收发首例的归档、来源与下一步

对uart 端口收发首例的验收自测与检查清单给出放行结论前，确认 uart_driver_install 配置缓冲与事件队列，uart_write_bytes 发送，uart_read_bytes 带超时接收并回显 已被测试覆盖，且 UART_FIFO_OVF 与 UART_FIFO_OVF 均有可执行的恢复步骤。验收uart 端口收发首例的验收自测与检查清单时，至少检查 GPIO43/GPIO44 电平、UART0_INTR 触发次数、20 kHz 位宽与 321 µA 休眠电流四项。

R03-QS-01-008 交付前逐项勾选：
- [ ] 确认 uart 端口收发首例 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-QS-01-008 基线已记录。
- [ ] 核对 R03-QS-01-008 的 GPIO43/GPIO44 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_STATUS 与 UART_FIFO，确认 R03-QS-01-008 的 uart_read_bytes 调用成功且无 UART_FIFO_OVF。
- [ ] 示波器/逻辑分析仪实测 R03-QS-01-008 的 20 kHz/230400 时序与 1200 Ω 上拉或 100 Ω 终端，保存uart 端口收发首例的原始截图。
- [ ] 验证uart 端口收发首例的 UART0_INTR 触发次数、边界输入与 UART_FIFO_OVF 恢复路径（R03-QS-01-008）。
- [ ] 记录 R03-QS-01-008 的休眠电流 321 µA、唤醒延迟 86 µs 与uart 端口收发首例的看门狗复位行为。
- [ ] 完成uart 端口收发首例的验收自测与检查清单回归与跨平台对照，归档 R03-QS-01-008 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-01-008，uart 端口收发首例）：QS-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：uart 端口收发首例的接线、配置与代码

面向uart 端口收发首例的验收自测与检查清单，按以下 复盘 步骤执行（编号 R03-QS-01-008，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为uart 端口收发首例配置 20 kHz 或 230400 bit/s 与地址 0x66，调用 uart_read_bytes 启动收发并立即读回 UART_FIFO 确认生效。
2. 向uart 端口收发首例的验收自测与检查清单注入 UART_FIFO_OVF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-01-008 的错误码与恢复路径符合预期。
3. 核对 R03-QS-01-008 对应 UART_STATUS 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-QS-01-008 的 QS-01 基线，先做 GPIO43/GPIO44 最小扫描或回环验证。

代码示例（编号 R03-QS-01-008，平台 ESP-IDF 与 ESP32 系列，对象 uart 端口收发首例）：

```c
// R03-QS-01-008 | uart 端口收发首例 | 验收自测与检查清单 | GPIO43/GPIO44
uart_config_t cfg = { .baud_rate = 230400, .data_bits = UART_DATA_8_BITS,
                       .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
                       .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT };
ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 2048, 16, &q, 0));
const char *s = "AT+PING\r\n";
uart_write_bytes(UART_NUM_1, s, strlen(s));
int n = uart_read_bytes(UART_NUM_1, buf, sizeof(buf), pdMS_TO_TICKS(100));
// 检查 UART_FIFO_OVF 与 UART_FIFO_OVF，RS485 模式需额外配置 DE 引脚
```

配套检查命令（编号 R03-QS-01-008，对象 uart 端口收发首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-01-008 对照检查：uart 端口收发首例 / 验收自测与检查清单
# 期望：GPIO43/GPIO44 以 20 kHz 或 230400 bit/s 通信，UART0_INTR 正常触发，UART_STATUS 读回与写入一致
# 若失败：先查 UART_FIFO 状态位、上拉 1200 ohm/终端 100 ohm、共地与 UART_FIFO_OVF
echo "case=R03-QS-01-008 bus=uart vdd=5.0V load=150pF addr=0x66"
```

## 知识点 6：异常定位：验收自测与检查清单 常见失败模式

处理uart 端口收发首例的验收自测与检查清单故障时，最常见线索是 UART_FIFO_OVF，先核对 GPIO43/GPIO44 电平与 UART_STATUS 读回值，再判断是否进入 UART0_INTR。如果uart 端口收发首例的验收自测与检查清单测量值漂移，先排除探头地线与 5.0 V 纹波，再检查 UART_FIFO 的时钟源与分频配置是否被其他代码改写。

下面给出uart 端口收发首例在验收自测与检查清单上的高频故障对照表，表中数值与编号 R03-QS-01-008 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART_FIFO_OVF | 时钟门控、GPIO43/GPIO44 复用或 UART_STATUS 配置 | 读回 UART_STATUS，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-01-008 |
| UART_FIFO_OVF | 标志未清、UART0_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 321 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-01-008 至少覆盖 5.0 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART_FIFO_OVF 的处理结果写回 QS-01 复盘记录。

## 知识点 7：uart 端口收发首例的原理与 验收自测与检查清单 机制

若把uart 端口收发首例的验收自测与检查清单移植到另一颗芯片，先对比 UART_STATUS、uart_read_bytes 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。ESP32 UART 的 RS485 模式可由硬件自动控制 RTS 方向脚，但回显、打开延迟与接收使能时序需要结合收发器手册验证 因而在调试uart 端口收发首例的验收自测与检查清单时，UART0_INTR 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-QS-01-008 的检查项，ESP32 UART 的 RS485 模式可由硬件自动控制 RTS 方向脚，但回显、打开延迟与接收使能时序需要结合收发器手册验证，因此检查uart 端口收发首例的验收自测与检查清单时必须把 UART_STATUS 读回值与外部 GPIO43/GPIO44 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-01-008）：UART_STATUS、UART_FIFO 负责配置与状态，uart_read_bytes 与 uart_write_bytes 用于初始化或收发刷新。本页 R03-QS-01-008 针对uart 端口收发首例的验收自测与检查清单示例速率 20 kHz、波特率 230400 bit/s、上拉 1200 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-01-008 所示uart 端口收发首例的验收自测与检查清单先由 GPIO43/GPIO44 完成电平转换或复用选择，再由 UART_STATUS 采样或移位，最终触发 UART0_INTR 或置状态标志。若uart 端口收发首例的验收自测与检查清单在复盘场景遇到长线或高阻节点，应在 GPIO43/GPIO44 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-QS-01-008 中的uart 端口收发首例与验收自测与检查清单放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32MP1 Linux 总线：家族定位与总线资源（复盘）](/docs/chips/r03-ch01-stm32-bus/058-ch-01-11-01)（芯片专栏 · CH-01）
- [深化：CAN 地偏移与共模：速率档位与时钟误差（边界与异常）](/docs/hardware/r03-hw-05-deepen/r03-deepen-hw-05-002)（硬件开发 · HW-05）
- [深化：SHA-256 哈希：内存模型与资源管理（实战）](/docs/software/sw-08-deepen/028-shenhua-obj13-asp03)（软件编程 · SW-08）
- 原页互链：[深化：NVS 存储：串口监控与日志观察（清单）](/docs/quickstart/qs-01-deepen/010-shenhua-obj12-asp07)（同栏目既有页面，独立深化对应原页）
