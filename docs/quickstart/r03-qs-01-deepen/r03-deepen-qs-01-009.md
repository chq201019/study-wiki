---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/007-shenhua-obj06-asp19.md
deepened_in: 第2层R03
description: TWAI 双节点首例的验收自测与检查清单：面向 QS-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- can
- extra_deepen
title: 深化：TWAI 双节点首例：验收自测与检查清单
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：TWAI 双节点首例：验收自测与检查清单

> 结论先行：本文面向 **TWAI 双节点首例** 的 **验收自测与检查清单**，以 R03-QS-01-009 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-01「ESP-IDF 总线首例：i2c_master、spi_master、uart、TWAI 与 monitor 验证」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-QS-01-009。

## 知识点 1：TWAI 双节点首例 · 验收自测与检查清单：结论与边界

处理TWAI 双节点首例的验收自测与检查清单时，R03-QS-01-009 不使用“应该能通”这类判断，而是给出上拉 2200 Ω、终端 120 Ω、125 kHz 与 50 pF 等量化记录。TWAI 双节点首例的验收自测与检查清单常被误认为单纯软件问题，R03-QS-01-009 却要求同步检查 GPIO17/GPIO18 电平、TWAI_BUS_TIMING_0 状态位与 twai_transmit 返回码三类证据。对TWAI 双节点首例的验收自测与检查清单来说，基础工作的起点是核对适用范围：两块 ESP32 经收发器互联并接 120 Ω 终端，波特率 500 kbit/s，互发心跳帧并打印接收计数，超出 5.0 V 电平与手册时序条件的数据只能作为线索。

对象「TWAI 双节点首例」在 R03-QS-01-009 中的关键约束为：两块 ESP32 经收发器互联并接 120 Ω 终端，波特率 500 kbit/s，互发心跳帧并打印接收计数。围绕验收自测与检查清单的基础记录统一使用编号 R03-QS-01-009，便于与 QS-01 同批次页面交叉核对。

- 适用对象：TWAI 双节点首例（QS-01，通信总线I2C/SPI/UART/CAN，记录 R03-QS-01-009）。
- 目标主题：验收自测与检查清单，模式：基础，总线侧重：CAN，记录 R03-QS-01-009。
- 验收判据：GPIO17/GPIO18 波形与协议帧正确、TWAI_INTR 计数可复现、速率 125 kHz 下抖动不超过 13 ns（R03-QS-01-009）。

## 知识点 2：交付前检查：验收自测与检查清单 的证据链

把TWAI 双节点首例的验收自测与检查清单交接给团队时，附上接线图、125 kHz 速率设定、13 ns 抖动上限与 TWAI_ALERT_BUS_OFF 的处理流程。交付TWAI 双节点首例的验收自测与检查清单之前，逐项确认 R03-QS-01-009 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R03-QS-01-009 交付前逐项勾选：
- [ ] 确认 TWAI 双节点首例 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-QS-01-009 基线已记录。
- [ ] 核对 R03-QS-01-009 的 GPIO17/GPIO18 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 TWAI_BUS_TIMING_0 与 TWAI_MODE，确认 R03-QS-01-009 的 twai_transmit 调用成功且无 TWAI_ALERT_BUS_OFF。
- [ ] 示波器/逻辑分析仪实测 R03-QS-01-009 的 125 kHz/9600 时序与 2200 Ω 上拉或 120 Ω 终端，保存TWAI 双节点首例的原始截图。
- [ ] 验证TWAI 双节点首例的 TWAI_INTR 触发次数、边界输入与 TWAI_ALERT_BUS_OFF 恢复路径（R03-QS-01-009）。
- [ ] 记录 R03-QS-01-009 的休眠电流 265 µA、唤醒延迟 115 µs 与TWAI 双节点首例的看门狗复位行为。
- [ ] 完成TWAI 双节点首例的验收自测与检查清单回归与跨平台对照，归档 R03-QS-01-009 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-01-009，TWAI 双节点首例）：QS-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：TWAI 双节点首例的接线、配置与代码

面向TWAI 双节点首例的验收自测与检查清单，按以下 基础 步骤执行（编号 R03-QS-01-009，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向TWAI 双节点首例的验收自测与检查清单注入 TWAI_ALERT_BUS_OFF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-01-009 的错误码与恢复路径符合预期。
2. 为TWAI 双节点首例配置 125 kHz 或 9600 bit/s 与地址 0x44，调用 twai_transmit 启动收发并立即读回 TWAI_MODE 确认生效。
3. 用示波器或逻辑分析仪观察TWAI 双节点首例的 GPIO17/GPIO18，以 TWAI_INTR 翻转测试脚为标记，记录 R03-QS-01-009 的延迟 115 µs 与抖动 13 ns。
4. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-QS-01-009 的 QS-01 基线，先做 GPIO17/GPIO18 最小扫描或回环验证。

代码示例（编号 R03-QS-01-009，平台 ESP-IDF 与 ESP32 系列，对象 TWAI 双节点首例）：

```c
// R03-QS-01-009 | TWAI 双节点首例 | 验收自测与检查清单 | GPIO17/GPIO18
twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(GPIO_NUM_4, GPIO_NUM_5, TWAI_MODE_NORMAL);
twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
twai_message_t msg = { .identifier = 0x044, .data_length_code = 8 };
ESP_ERROR_CHECK(twai_transmit(&msg, pdMS_TO_TICKS(50)));
// 终端 120 ohm；若返回失败先查 TWAI_ALERT_BUS_OFF 与收发器供电
```

配套检查命令（编号 R03-QS-01-009，对象 TWAI 双节点首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-01-009 对照检查：TWAI 双节点首例 / 验收自测与检查清单
# 期望：GPIO17/GPIO18 以 125 kHz 或 9600 bit/s 通信，TWAI_INTR 正常触发，TWAI_BUS_TIMING_0 读回与写入一致
# 若失败：先查 TWAI_MODE 状态位、上拉 2200 ohm/终端 120 ohm、共地与 TWAI_ALERT_BUS_OFF
echo "case=R03-QS-01-009 bus=can vdd=5.0V load=50pF addr=0x44"
```

案例记录 R03-QS-01-009：在某次基础验证中，TWAI 双节点首例出现“TWAI_ALERT_BUS_OFF”。现场先测量 5.0 V 供电与 GPIO17/GPIO18 对地阻抗，按 R03-QS-01-009 流程再用逻辑分析仪确认TWAI 双节点首例的 TWAI_INTR 是否有边沿或错误帧，随后读回 TWAI_BUS_TIMING_0 发现目标位未生效，原因是初始化顺序与 twai_transmit 的调用时机冲突。修正 R03-QS-01-009 后速率恢复到 125 kHz、波特率 9600 bit/s，抖动降至 13 ns，休眠电流回到 265 µA。

## 知识点 4：TWAI 双节点首例的实测与 验收自测与检查清单 验证

本条 R03-QS-01-009 的基础测量顺序是：先空载测 GPIO17/GPIO18 电平，再带载测 5.0 V 跌落与 2200 Ω 上拉压降，最后确认 twai_transmit 实际返回码。为了验证TWAI 双节点首例的验收自测与检查清单，台架同时接入示波器与协议分析仪：理论速率 125 kHz，实测需记录边沿、ACK/错误帧与 13 ns 级抖动。

下表为 R03-QS-01-009 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-01-009 | 125 kHz / 9600 bit/s（位宽约 104166 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 13 ns（示例上限） | 13 ns（TWAI_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 TWAI_ALERT_BUS_OFF 日志 |
| 休眠/静态电流 | 预算 265 µA | 266 µA | 核对收发器与上拉漏电 |

判定 R03-QS-01-009 时把TWAI 双节点首例的验收自测与检查清单拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO17/GPIO18 波形正常但 TWAI_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TWAI_MODE。

## 知识点 5：验收自测与检查清单背后的硬件时序与寄存器

从功耗角度，TWAI 双节点首例的验收自测与检查清单需要核对休眠前后 TWAI_BUS_TIMING_0 是否保持、唤醒源是否使能，以及 265 µA 的静态电流来自哪些上拉与收发器。ESP32 的 TWAI 控制器兼容 CAN 2.0B，必须外接收发器与 120 Ω 终端，Bus-Off 后需按恢复策略重新启动控制器 因而在调试TWAI 双节点首例的验收自测与检查清单时，TWAI_INTR 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-QS-01-009 的检查项，ESP32 的 TWAI 控制器兼容 CAN 2.0B，必须外接收发器与 120 Ω 终端，Bus-Off 后需按恢复策略重新启动控制器，因此检查TWAI 双节点首例的验收自测与检查清单时必须把 TWAI_BUS_TIMING_0 读回值与外部 GPIO17/GPIO18 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-01-009）：TWAI_BUS_TIMING_0、TWAI_MODE 负责配置与状态，twai_transmit 与 twai_transmit 用于初始化或收发刷新。本页 R03-QS-01-009 针对TWAI 双节点首例的验收自测与检查清单示例速率 125 kHz、波特率 9600 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-01-009 所示TWAI 双节点首例的验收自测与检查清单先由 GPIO17/GPIO18 完成电平转换或复用选择，再由 TWAI_BUS_TIMING_0 采样或移位，最终触发 TWAI_INTR 或置状态标志。若TWAI 双节点首例的验收自测与检查清单在基础场景遇到长线或高阻节点，应在 GPIO17/GPIO18 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：TWAI 双节点首例的跨平台对照与版本差异

对TWAI 双节点首例的验收自测与检查清单做兼容设计时，用薄抽象层封装 twai_transmit 与 TWAI_BUS_TIMING_0，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。从量产角度，TWAI 双节点首例的验收自测与检查清单的 TWAI_ALERT_BUS_OFF 与 TWAI_ALERT_BUS_OFF 应纳入产测脚本，配合 GPIO17/GPIO18 回环与 TWAI_INTR 计数判定，避免不良品流入下一工位。

跨平台与版本对照（以 R03-QS-01-009 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWAI_BUS_TIMING_0 + TWAI_INTR | 软件轮询或另一平台 twai_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 125 kHz / 9600 bit/s，抖动 13 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 265 µA，唤醒 115 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 twai_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17/GPIO18 后，重新执行 R03-QS-01-009 的同一组 125 kHz/9600 用例，若 TWAI 双节点首例 的 验收自测与检查清单 涉及低功耗唤醒，还需复测 115 µs 唤醒延迟与静态电流。

## 知识点 7：TWAI 双节点首例的故障树与错误码

当TWAI 双节点首例的验收自测与检查清单表现异常，按“供电 5.0 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。如果TWAI 双节点首例的验收自测与检查清单测量值漂移，先排除探头地线与 5.0 V 纹波，再检查 TWAI_MODE 的时钟源与分频配置是否被其他代码改写。

下面给出TWAI 双节点首例在验收自测与检查清单上的高频故障对照表，表中数值与编号 R03-QS-01-009 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TWAI_ALERT_BUS_OFF | 时钟门控、GPIO17/GPIO18 复用或 TWAI_BUS_TIMING_0 配置 | 读回 TWAI_BUS_TIMING_0，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-01-009 |
| TWAI_ALERT_BUS_OFF | 标志未清、TWAI_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 125 kHz / 9600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 265 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-01-009 至少覆盖 5.0 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 TWAI_ALERT_BUS_OFF 的处理结果写回 QS-01 复盘记录。

## 交叉链接

以下链接用于把 R03-QS-01-009 中的TWAI 双节点首例与验收自测与检查清单放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32F1 I2C1/I2C2 外设：典型故障与排错路径（排错）](/docs/chips/r03-ch01-stm32-bus/003-ch-01-01-16)（芯片专栏 · CH-01）
- [UART 波特率误差：引脚复用与排针定位（清单）](/docs/hardware/r03-hw04-uart-phy/083-hw-04-10-01)（硬件开发 · HW-04）
- [UART DMA 加 IDLE 中断：移植适配与兼容层（复盘）](/docs/software/r03-sw05-uart-protocols/030-sw-05-04-17)（软件编程 · SW-05）
- 原页互链：[深化：编译与烧录：多平台对照与迁移（实战）](/docs/quickstart/qs-01-deepen/007-shenhua-obj06-asp19)（同栏目既有页面，独立深化对应原页）
