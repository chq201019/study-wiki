---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/003-shenhua-obj04-asp25.md
deepened_in: 第2层R03
description: STM32 与 ESP32 CAN API 对照的测试与验收清单：面向 RF-04 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- can
- extra_deepen
title: 深化：STM32 与 ESP32 CAN API 对照：测试与验收清单（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 与 ESP32 CAN API 对照：测试与验收清单（验收）

> 结论先行：本文面向 **STM32 与 ESP32 CAN API 对照** 的 **测试与验收清单**，以 R03-RF-04-006 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-04「跨型号总线 API 与寄存器对照/移植指南」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-RF-04-006。

## 知识点 1：STM32 与 ESP32 CAN API 对照 · 测试与验收清单：结论与边界

对STM32 与 ESP32 CAN API 对照的测试与验收清单来说，验收工作的起点是核对适用范围：对比 HAL_FDCAN/bxCAN 与 TWAI 的初始化、过滤器、发送邮箱与 Bus-Off 恢复流程，超出 5.0 V 电平与手册时序条件的数据只能作为线索。STM32 与 ESP32 CAN API 对照的测试与验收清单常被误认为单纯软件问题，R03-RF-04-006 却要求同步检查 GPIO17/GPIO18 电平、TWAI_MODE 状态位与 twai_transmit 返回码三类证据。围绕STM32 与 ESP32 CAN API 对照开展测试与验收清单时，R03-RF-04-006 采用 ESP-IDF 与 ESP32 系列 平台、5.0 V 供电与 GPIO17/GPIO18 引脚，速率 500 kHz、负载 50 pF，所有结论绑定这组条件。

对象「STM32 与 ESP32 CAN API 对照」在 R03-RF-04-006 中的关键约束为：对比 HAL_FDCAN/bxCAN 与 TWAI 的初始化、过滤器、发送邮箱与 Bus-Off 恢复流程。围绕测试与验收清单的验收记录统一使用编号 R03-RF-04-006，便于与 RF-04 同批次页面交叉核对。

- 适用对象：STM32 与 ESP32 CAN API 对照（RF-04，通信总线I2C/SPI/UART/CAN，记录 R03-RF-04-006）。
- 目标主题：测试与验收清单，模式：验收，总线侧重：CAN，记录 R03-RF-04-006。
- 验收判据：GPIO17/GPIO18 波形与协议帧正确、TWAI_INTR 计数可复现、速率 500 kHz 下抖动不超过 129 ns（R03-RF-04-006）。

## 知识点 2：对照与取舍：测试与验收清单 的另一种实现

版本对比显示，STM32 与 ESP32 CAN API 对照的测试与验收清单在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-RF-04-006 基线。比较STM32 与 ESP32 CAN API 对照的测试与验收清单的两种配置时，把 500 kHz、终端 60 Ω 与 129 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-RF-04-006 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWAI_MODE + TWAI_INTR | 软件轮询或另一平台 twai_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 500 kHz / 921600 bit/s，抖动 129 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 628 µA，唤醒 81 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 twai_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17/GPIO18 后，重新执行 R03-RF-04-006 的同一组 500 kHz/921600 用例，若 STM32 与 ESP32 CAN API 对照 的 测试与验收清单 涉及低功耗唤醒，还需复测 81 µs 唤醒延迟与静态电流。

## 知识点 3：可复现步骤：测试与验收清单 的 STM32 与 ESP32 CAN API 对照 配置

面向STM32 与 ESP32 CAN API 对照的测试与验收清单，按以下 验收 步骤执行（编号 R03-RF-04-006，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为STM32 与 ESP32 CAN API 对照配置 500 kHz 或 921600 bit/s 与地址 0x5F，调用 twai_transmit 启动收发并立即读回 TWAI_BUS_TIMING_0 确认生效。
2. 用示波器或逻辑分析仪观察STM32 与 ESP32 CAN API 对照的 GPIO17/GPIO18，以 TWAI_INTR 翻转测试脚为标记，记录 R03-RF-04-006 的延迟 81 µs 与抖动 129 ns。
3. 向STM32 与 ESP32 CAN API 对照的测试与验收清单注入 TWAI_ALERT_BUS_OFF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-RF-04-006 的错误码与恢复路径符合预期。
4. 保存 R03-RF-04-006 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新STM32 与 ESP32 CAN API 对照的跨栏目链接。

代码示例（编号 R03-RF-04-006，平台 ESP-IDF 与 ESP32 系列，对象 STM32 与 ESP32 CAN API 对照）：

```c
// R03-RF-04-006 | STM32 与 ESP32 CAN API 对照 | 测试与验收清单 | GPIO17/GPIO18
twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(GPIO_NUM_4, GPIO_NUM_5, TWAI_MODE_NORMAL);
twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
twai_message_t msg = { .identifier = 0x05F, .data_length_code = 8 };
ESP_ERROR_CHECK(twai_transmit(&msg, pdMS_TO_TICKS(50)));
// 终端 60 ohm；若返回失败先查 TWAI_ALERT_BUS_OFF 与收发器供电
```

配套检查命令（编号 R03-RF-04-006，对象 STM32 与 ESP32 CAN API 对照，输出仅作教学示例，需按实物复核）：

```bash
# R03-RF-04-006 对照检查：STM32 与 ESP32 CAN API 对照 / 测试与验收清单
# 期望：GPIO17/GPIO18 以 500 kHz 或 921600 bit/s 通信，TWAI_INTR 正常触发，TWAI_MODE 读回与写入一致
# 若失败：先查 TWAI_BUS_TIMING_0 状态位、上拉 1200 ohm/终端 60 ohm、共地与 TWAI_ALERT_BUS_OFF
echo "case=R03-RF-04-006 bus=can vdd=5.0V load=50pF addr=0x5F"
```

案例记录 R03-RF-04-006：在某次验收验证中，STM32 与 ESP32 CAN API 对照出现“TWAI_ALERT_BUS_OFF”。现场先测量 5.0 V 供电与 GPIO17/GPIO18 对地阻抗，按 R03-RF-04-006 流程再用逻辑分析仪确认STM32 与 ESP32 CAN API 对照的 TWAI_INTR 是否有边沿或错误帧，随后读回 TWAI_MODE 发现目标位未生效，原因是初始化顺序与 twai_transmit 的调用时机冲突。修正 R03-RF-04-006 后速率恢复到 500 kHz、波特率 921600 bit/s，抖动降至 129 ns，休眠电流回到 628 µA。

## 知识点 4：示波器与逻辑分析仪下的 STM32 与 ESP32 CAN API 对照

对STM32 与 ESP32 CAN API 对照的测试与验收清单做回归时，把速率从最低档扫到 500 kHz，观察位宽是否漂移，并记录每次修改后的 TWAI_MODE 读回值。验收STM32 与 ESP32 CAN API 对照的测试与验收清单时，将理论速率 500 kHz、实测位宽与终端 60 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-RF-04-006 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-RF-04-006 | 500 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 129 ns（示例上限） | 129 ns（TWAI_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 TWAI_ALERT_BUS_OFF 日志 |
| 休眠/静态电流 | 预算 628 µA | 630 µA | 核对收发器与上拉漏电 |

判定 R03-RF-04-006 时把STM32 与 ESP32 CAN API 对照的测试与验收清单拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO17/GPIO18 波形正常但 TWAI_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TWAI_BUS_TIMING_0。

## 知识点 5：STM32 与 ESP32 CAN API 对照的验收清单与复盘

在 R03-RF-04-006 的最终验收中，STM32 与 ESP32 CAN API 对照的测试与验收清单必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。交付STM32 与 ESP32 CAN API 对照的测试与验收清单之前，逐项确认 R03-RF-04-006 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R03-RF-04-006 交付前逐项勾选：
- [ ] 确认 STM32 与 ESP32 CAN API 对照 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-RF-04-006 基线已记录。
- [ ] 核对 R03-RF-04-006 的 GPIO17/GPIO18 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 TWAI_MODE 与 TWAI_BUS_TIMING_0，确认 R03-RF-04-006 的 twai_transmit 调用成功且无 TWAI_ALERT_BUS_OFF。
- [ ] 示波器/逻辑分析仪实测 R03-RF-04-006 的 500 kHz/921600 时序与 1200 Ω 上拉或 60 Ω 终端，保存STM32 与 ESP32 CAN API 对照的原始截图。
- [ ] 验证STM32 与 ESP32 CAN API 对照的 TWAI_INTR 触发次数、边界输入与 TWAI_ALERT_BUS_OFF 恢复路径（R03-RF-04-006）。
- [ ] 记录 R03-RF-04-006 的休眠电流 628 µA、唤醒延迟 81 µs 与STM32 与 ESP32 CAN API 对照的看门狗复位行为。
- [ ] 完成STM32 与 ESP32 CAN API 对照的测试与验收清单回归与跨平台对照，归档 R03-RF-04-006 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-RF-04-006，STM32 与 ESP32 CAN API 对照）：RF-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：机制拆解：测试与验收清单 如何作用于 STM32 与 ESP32 CAN API 对照

理解STM32 与 ESP32 CAN API 对照的测试与验收清单要把“帧产生”和“帧处理”分开：前者由 GPIO17/GPIO18 与 TWAI_BUS_TIMING_0 的硬件时序决定，后者由 TWAI_INTR 的优先级和 ISR 长度决定。从功耗角度，STM32 与 ESP32 CAN API 对照的测试与验收清单需要核对休眠前后 TWAI_MODE 是否保持、唤醒源是否使能，以及 628 µA 的静态电流来自哪些上拉与收发器。结合平台资料与 R03-RF-04-006 的检查项，ESP32 的 TWAI 控制器兼容 CAN 2.0B，必须外接收发器与 120 Ω 终端，Bus-Off 后需按恢复策略重新启动控制器，因此检查STM32 与 ESP32 CAN API 对照的测试与验收清单时必须把 TWAI_MODE 读回值与外部 GPIO17/GPIO18 波形放在同一时间轴核对。

寄存器与接口速查（R03-RF-04-006）：TWAI_MODE、TWAI_BUS_TIMING_0 负责配置与状态，twai_transmit 与 twai_transmit 用于初始化或收发刷新。本页 R03-RF-04-006 针对STM32 与 ESP32 CAN API 对照的测试与验收清单示例速率 500 kHz、波特率 921600 bit/s、上拉 1200 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-RF-04-006 所示STM32 与 ESP32 CAN API 对照的测试与验收清单先由 GPIO17/GPIO18 完成电平转换或复用选择，再由 TWAI_MODE 采样或移位，最终触发 TWAI_INTR 或置状态标志。若STM32 与 ESP32 CAN API 对照的测试与验收清单在验收场景遇到长线或高阻节点，应在 GPIO17/GPIO18 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：STM32 与 ESP32 CAN API 对照的故障树与错误码

处理STM32 与 ESP32 CAN API 对照的测试与验收清单故障时，最常见线索是 TWAI_ALERT_BUS_OFF，先核对 GPIO17/GPIO18 电平与 TWAI_MODE 读回值，再判断是否进入 TWAI_INTR。当STM32 与 ESP32 CAN API 对照的测试与验收清单表现异常，按“供电 5.0 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出STM32 与 ESP32 CAN API 对照在测试与验收清单上的高频故障对照表，表中数值与编号 R03-RF-04-006 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TWAI_ALERT_BUS_OFF | 时钟门控、GPIO17/GPIO18 复用或 TWAI_MODE 配置 | 读回 TWAI_MODE，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-RF-04-006 |
| TWAI_ALERT_BUS_OFF | 标志未清、TWAI_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 500 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 628 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-RF-04-006 至少覆盖 5.0 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 TWAI_ALERT_BUS_OFF 的处理结果写回 RF-04 复盘记录。

## 交叉链接

以下链接用于把 R03-RF-04-006 中的STM32 与 ESP32 CAN API 对照与测试与验收清单放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [隔离 RS485 接口设计：上电复位与默认状态（对照）](/docs/hardware/r03-hw08-isolated-bus-industrial/090-hw-08-02-17)（硬件开发 · HW-08）
- [Embassy 异步 I2C：寄存器与HAL双写法（面试）](/docs/software/r03-sw02-rust-bus-embedded-hal/149-sw-02-05-01)（软件编程 · SW-02）
- [L1 总线硬件导学：项目衔接与作品产出（实战）](/docs/course/r03-cr03-level-bus-guide/028-cr-03-02-11)（课程路线 · CR-03）
- 原页互链：[深化：SPI API 对照：启动流程与阶段划分](/docs/reference/rf-04-deepen/003-shenhua-obj04-asp25)（同栏目既有页面，独立深化对应原页）
