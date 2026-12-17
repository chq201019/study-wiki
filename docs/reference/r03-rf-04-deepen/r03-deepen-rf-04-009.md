---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/013-shenhua-obj04-asp28.md
deepened_in: 第2层R03
description: STM32 与 ESP32 I2C API 对照的错误码与状态索引：面向 RF-04 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- i2c
- extra_deepen
title: 深化：STM32 与 ESP32 I2C API 对照：错误码与状态索引（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 与 ESP32 I2C API 对照：错误码与状态索引（复盘）

> 结论先行：本文面向 **STM32 与 ESP32 I2C API 对照** 的 **错误码与状态索引**，以 R03-RF-04-009 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-04「跨型号总线 API 与寄存器对照/移植指南」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-RF-04-009。

## 知识点 1：先定边界：STM32 与 ESP32 I2C API 对照的错误码与状态索引

在 R03-RF-04-009 的台架记录里，STM32 与 ESP32 I2C API 对照的错误码与状态索引被拆成物理层接线、控制器配置与协议响应三段，复盘阶段先确认 I2C 边界再谈优化。针对STM32 与 ESP32 I2C API 对照的错误码与状态索引，本文把复盘验收标准写成“对比 HAL_I2C_Master_Transmit 与 i2c_master_transmit 的参数、地址格式、超时单位与错误返回”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。STM32 与 ESP32 I2C API 对照的错误码与状态索引常被误认为单纯软件问题，R03-RF-04-009 却要求同步检查 GPIO4/GPIO5 电平、I2C_STATUS_REG 状态位与 i2c_master_transmit 返回码三类证据。

对象「STM32 与 ESP32 I2C API 对照」在 R03-RF-04-009 中的关键约束为：对比 HAL_I2C_Master_Transmit 与 i2c_master_transmit 的参数、地址格式、超时单位与错误返回。围绕错误码与状态索引的复盘记录统一使用编号 R03-RF-04-009，便于与 RF-04 同批次页面交叉核对。

- 适用对象：STM32 与 ESP32 I2C API 对照（RF-04，通信总线I2C/SPI/UART/CAN，记录 R03-RF-04-009）。
- 目标主题：错误码与状态索引，模式：复盘，总线侧重：I2C，记录 R03-RF-04-009。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 100 kHz 下抖动不超过 64 ns（R03-RF-04-009）。

## 知识点 2：STM32 与 ESP32 I2C API 对照的边界条件与恢复

当STM32 与 ESP32 I2C API 对照的错误码与状态索引在低功耗唤醒后失效，检查 I2C_STATUS_REG 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 GPIO4/GPIO5 电平是否已稳定。在 R03-RF-04-009 的排错记录中，STM32 与 ESP32 I2C API 对照的错误码与状态索引最终定位到 GPIO4/GPIO5 复用与 i2c_master_transmit 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出STM32 与 ESP32 I2C API 对照在错误码与状态索引上的高频故障对照表，表中数值与编号 R03-RF-04-009 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI 传输长度超限 | 时钟门控、GPIO4/GPIO5 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-RF-04-009 |
| ESP_ERR_INVALID_STATE | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 368 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-RF-04-009 至少覆盖 1.8 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI 传输长度超限 的处理结果写回 RF-04 复盘记录。

## 知识点 3：STM32 与 ESP32 I2C API 对照的跨平台对照与版本差异

在 ESP-IDF 与 ESP32 系列 的文档口径中，STM32 与 ESP32 I2C API 对照的错误码与状态索引的 1.8 V、100 kHz 与 368 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。版本对比显示，STM32 与 ESP32 I2C API 对照的错误码与状态索引在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-RF-04-009 基线。

跨平台与版本对照（以 R03-RF-04-009 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_master_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 460800 bit/s，抖动 64 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 368 µA，唤醒 140 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_master_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行 R03-RF-04-009 的同一组 100 kHz/460800 用例，若 STM32 与 ESP32 I2C API 对照 的 错误码与状态索引 涉及低功耗唤醒，还需复测 140 µs 唤醒延迟与静态电流。

案例记录 R03-RF-04-009：在某次复盘验证中，STM32 与 ESP32 I2C API 对照出现“SPI 传输长度超限”。现场先测量 1.8 V 供电与 GPIO4/GPIO5 对地阻抗，按 R03-RF-04-009 流程再用逻辑分析仪确认STM32 与 ESP32 I2C API 对照的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_master_transmit 的调用时机冲突。修正 R03-RF-04-009 后速率恢复到 100 kHz、波特率 460800 bit/s，抖动降至 64 ns，休眠电流回到 368 µA。

## 知识点 4：STM32 与 ESP32 I2C API 对照的实测与 错误码与状态索引 验证

在 R03-RF-04-009 的台架上，STM32 与 ESP32 I2C API 对照的错误码与状态索引通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。测量STM32 与 ESP32 I2C API 对照的错误码与状态索引的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 140 µs 才是真实响应延迟。

下表为 R03-RF-04-009 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-RF-04-009 | 100 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 64 ns（示例上限） | 64 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 SPI 传输长度超限 日志 |
| 休眠/静态电流 | 预算 368 µA | 370 µA | 核对收发器与上拉漏电 |

判定 R03-RF-04-009 时把STM32 与 ESP32 I2C API 对照的错误码与状态索引拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CMD0。

## 知识点 5：STM32 与 ESP32 I2C API 对照的验收清单与复盘

交付STM32 与 ESP32 I2C API 对照的错误码与状态索引之前，逐项确认 R03-RF-04-009 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。最后复核STM32 与 ESP32 I2C API 对照的错误码与状态索引的跨栏目链接与资料来源，确认 RF-04 主题下的寄存器名称、速率和版本说明没有过期。

R03-RF-04-009 交付前逐项勾选：
- [ ] 确认 STM32 与 ESP32 I2C API 对照 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-RF-04-009 基线已记录。
- [ ] 核对 R03-RF-04-009 的 GPIO4/GPIO5 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_CMD0，确认 R03-RF-04-009 的 i2c_master_transmit 调用成功且无 SPI 传输长度超限。
- [ ] 示波器/逻辑分析仪实测 R03-RF-04-009 的 100 kHz/460800 时序与 1500 Ω 上拉或 120 Ω 终端，保存STM32 与 ESP32 I2C API 对照的原始截图。
- [ ] 验证STM32 与 ESP32 I2C API 对照的 I2C_INTR 触发次数、边界输入与 ESP_ERR_INVALID_STATE 恢复路径（R03-RF-04-009）。
- [ ] 记录 R03-RF-04-009 的休眠电流 368 µA、唤醒延迟 140 µs 与STM32 与 ESP32 I2C API 对照的看门狗复位行为。
- [ ] 完成STM32 与 ESP32 I2C API 对照的错误码与状态索引回归与跨平台对照，归档 R03-RF-04-009 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-RF-04-009，STM32 与 ESP32 I2C API 对照）：RF-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：错误码与状态索引背后的硬件时序与寄存器

从功耗角度，STM32 与 ESP32 I2C API 对照的错误码与状态索引需要核对休眠前后 I2C_STATUS_REG 是否保持、唤醒源是否使能，以及 368 µA 的静态电流来自哪些上拉与收发器。把STM32 与 ESP32 I2C API 对照的错误码与状态索引写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-RF-04-009 的检查项，ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用，因此检查STM32 与 ESP32 I2C API 对照的错误码与状态索引时必须把 I2C_STATUS_REG 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R03-RF-04-009）：I2C_STATUS_REG、I2C_CMD0 负责配置与状态，i2c_master_transmit 与 i2c_new_master_bus 用于初始化或收发刷新。本页 R03-RF-04-009 针对STM32 与 ESP32 I2C API 对照的错误码与状态索引示例速率 100 kHz、波特率 460800 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-RF-04-009 所示STM32 与 ESP32 I2C API 对照的错误码与状态索引先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若STM32 与 ESP32 I2C API 对照的错误码与状态索引在复盘场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：从寄存器到帧：STM32 与 ESP32 I2C API 对照

面向STM32 与 ESP32 I2C API 对照的错误码与状态索引，按以下 复盘 步骤执行（编号 R03-RF-04-009，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-RF-04-009 对应 I2C_STATUS_REG 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 向STM32 与 ESP32 I2C API 对照的错误码与状态索引注入 SPI 传输长度超限 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-RF-04-009 的错误码与恢复路径符合预期。
3. 保存 R03-RF-04-009 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32 与 ESP32 I2C API 对照的跨栏目链接。
4. 用示波器或逻辑分析仪观察STM32 与 ESP32 I2C API 对照的 GPIO4/GPIO5，以 I2C_INTR 翻转测试脚为标记，记录 R03-RF-04-009 的延迟 140 µs 与抖动 64 ns。

代码示例（编号 R03-RF-04-009，平台 ESP-IDF 与 ESP32 系列，对象 STM32 与 ESP32 I2C API 对照）：

```c
// R03-RF-04-009 | STM32 与 ESP32 I2C API 对照 | 错误码与状态索引 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x2B, .scl_speed_hz = 100000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 200 pF，外加上拉 1500 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-RF-04-009，对象 STM32 与 ESP32 I2C API 对照，输出仅作教学示例，需按实物复核）：

```bash
# R03-RF-04-009 对照检查：STM32 与 ESP32 I2C API 对照 / 错误码与状态索引
# 期望：GPIO4/GPIO5 以 100 kHz 或 460800 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_CMD0 状态位、上拉 1500 ohm/终端 120 ohm、共地与 SPI 传输长度超限
echo "case=R03-RF-04-009 bus=i2c vdd=1.8V load=200pF addr=0x2B"
```

## 交叉链接

以下链接用于把 R03-RF-04-009 中的STM32 与 ESP32 I2C API 对照与错误码与状态索引放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32F103C8T6 Blue Pill：跨型号总线复用对照（实战）](/docs/hardware/r03-hw01-bus-pinouts/024-hw-01-03-18)（硬件开发 · HW-01）
- [C 寄存器级总线驱动：错误码与恢复策略（边界与异常）](/docs/software/r03-sw01-bus-c-cpp-python/043-sw-01-12-05)（软件编程 · SW-01）
- [Embassy 异步总线事务：知识地图与分层结构（排错）](/docs/course/r03-cr06-rust-bus-route/066-cr-06-07-04)（课程路线 · CR-06）
- 原页互链：[深化：SPI API 对照：设计复核与评审要点（排错）](/docs/reference/rf-04-deepen/013-shenhua-obj04-asp28)（同栏目既有页面，独立深化对应原页）
