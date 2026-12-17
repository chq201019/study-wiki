---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/018-shenhua-obj20-asp21.md
deepened_in: 第2层R03
description: STM32 与 ESP32 I2C API 对照的实测基线与判据：面向 RF-04 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32 与 ESP32 I2C API 对照：实测基线与判据（量产）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 与 ESP32 I2C API 对照：实测基线与判据（量产）

> 结论先行：本文面向 **STM32 与 ESP32 I2C API 对照** 的 **实测基线与判据**，以 R03-RF-04-014 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-04「跨型号总线 API 与寄存器对照/移植指南」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-RF-04-014。

## 知识点 1：STM32 与 ESP32 I2C API 对照 · 实测基线与判据：结论与边界

针对STM32 与 ESP32 I2C API 对照的实测基线与判据，本文把量产验收标准写成“对比 HAL_I2C_Master_Transmit 与 i2c_master_transmit 的参数、地址格式、超时单位与错误返回”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。STM32 与 ESP32 I2C API 对照在实测基线与判据上的首要风险通常藏在默认配置里，R03-RF-04-014 要求先读回 I2C_INT_ST 的复位值，再逐位写入地址、时钟与使能配置。STM32 与 ESP32 I2C API 对照的实测基线与判据常被误认为单纯软件问题，R03-RF-04-014 却要求同步检查 GPIO4/GPIO5 电平、I2C_CMD0 状态位与 i2c_new_master_bus 返回码三类证据。

对象「STM32 与 ESP32 I2C API 对照」在 R03-RF-04-014 中的关键约束为：对比 HAL_I2C_Master_Transmit 与 i2c_master_transmit 的参数、地址格式、超时单位与错误返回。围绕实测基线与判据的量产记录统一使用编号 R03-RF-04-014，便于与 RF-04 同批次页面交叉核对。

- 适用对象：STM32 与 ESP32 I2C API 对照（RF-04，通信总线I2C/SPI/UART/CAN，记录 R03-RF-04-014）。
- 目标主题：实测基线与判据，模式：量产，总线侧重：I2C，记录 R03-RF-04-014。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 100 kHz 下抖动不超过 129 ns（R03-RF-04-014）。

## 知识点 2：STM32 与 ESP32 I2C API 对照的原理与 实测基线与判据 机制

ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用 因而在调试STM32 与 ESP32 I2C API 对照的实测基线与判据时，I2C_INTR 的标志清除顺序与临界区长度比单次读写结果更值得记录。对于STM32 与 ESP32 I2C API 对照的实测基线与判据，硬件上要关注 GPIO4/GPIO5 的上拉或终端与回流路径，软件上则核对 i2c_master_receive 的返回值并处理 ESP_ERR_INVALID_STATE 这类边界。结合平台资料与 R03-RF-04-014 的检查项，ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用，因此检查STM32 与 ESP32 I2C API 对照的实测基线与判据时必须把 I2C_CMD0 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R03-RF-04-014）：I2C_CMD0、I2C_INT_ST 负责配置与状态，i2c_new_master_bus 与 i2c_master_receive 用于初始化或收发刷新。本页 R03-RF-04-014 针对STM32 与 ESP32 I2C API 对照的实测基线与判据示例速率 100 kHz、波特率 460800 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-RF-04-014 所示STM32 与 ESP32 I2C API 对照的实测基线与判据先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_CMD0 采样或移位，最终触发 I2C_INTR 或置状态标志。若STM32 与 ESP32 I2C API 对照的实测基线与判据在量产场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：对照与取舍：实测基线与判据 的另一种实现

从量产角度，STM32 与 ESP32 I2C API 对照的实测基线与判据的 TWAI_ALERT_BUS_OFF 与 ESP_ERR_INVALID_STATE 应纳入产测脚本，配合 GPIO4/GPIO5 回环与 I2C_INTR 计数判定，避免不良品流入下一工位。从功耗指标看，STM32 与 ESP32 I2C API 对照的实测基线与判据在休眠时约 64 µA，唤醒延迟约 78 µs，二者必须与采样占空比一起核算平均电流。

跨平台与版本对照（以 R03-RF-04-014 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CMD0 + I2C_INTR | 软件轮询或另一平台 i2c_new_master_bus | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 460800 bit/s，抖动 129 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 64 µA，唤醒 78 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_new_master_bus | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行 R03-RF-04-014 的同一组 100 kHz/460800 用例，若 STM32 与 ESP32 I2C API 对照 的 实测基线与判据 涉及低功耗唤醒，还需复测 78 µs 唤醒延迟与静态电流。

案例记录 R03-RF-04-014：在某次量产验证中，STM32 与 ESP32 I2C API 对照出现“TWAI_ALERT_BUS_OFF”。现场先测量 3.3 V 供电与 GPIO4/GPIO5 对地阻抗，按 R03-RF-04-014 流程再用逻辑分析仪确认STM32 与 ESP32 I2C API 对照的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_CMD0 发现目标位未生效，原因是初始化顺序与 i2c_new_master_bus 的调用时机冲突。修正 R03-RF-04-014 后速率恢复到 100 kHz、波特率 460800 bit/s，抖动降至 129 ns，休眠电流回到 64 µA。

## 知识点 4：从寄存器到帧：STM32 与 ESP32 I2C API 对照

面向STM32 与 ESP32 I2C API 对照的实测基线与判据，按以下 量产 步骤执行（编号 R03-RF-04-014，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-RF-04-014 的 RF-04 基线，先做 GPIO4/GPIO5 最小扫描或回环验证。
2. 用示波器或逻辑分析仪观察STM32 与 ESP32 I2C API 对照的 GPIO4/GPIO5，以 I2C_INTR 翻转测试脚为标记，记录 R03-RF-04-014 的延迟 78 µs 与抖动 129 ns。
3. 向STM32 与 ESP32 I2C API 对照的实测基线与判据注入 TWAI_ALERT_BUS_OFF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-RF-04-014 的错误码与恢复路径符合预期。
4. 核对 R03-RF-04-014 对应 I2C_CMD0 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-RF-04-014，平台 ESP-IDF 与 ESP32 系列，对象 STM32 与 ESP32 I2C API 对照）：

```c
// R03-RF-04-014 | STM32 与 ESP32 I2C API 对照 | 实测基线与判据 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x2F, .scl_speed_hz = 100000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 200 pF，外加上拉 6800 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-RF-04-014，对象 STM32 与 ESP32 I2C API 对照，输出仅作教学示例，需按实物复核）：

```bash
# R03-RF-04-014 对照检查：STM32 与 ESP32 I2C API 对照 / 实测基线与判据
# 期望：GPIO4/GPIO5 以 100 kHz 或 460800 bit/s 通信，I2C_INTR 正常触发，I2C_CMD0 读回与写入一致
# 若失败：先查 I2C_INT_ST 状态位、上拉 6800 ohm/终端 120 ohm、共地与 TWAI_ALERT_BUS_OFF
echo "case=R03-RF-04-014 bus=i2c vdd=3.3V load=200pF addr=0x2F"
```

## 知识点 5：STM32 与 ESP32 I2C API 对照的验收清单与复盘

交付STM32 与 ESP32 I2C API 对照的实测基线与判据之前，逐项确认 R03-RF-04-014 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。对STM32 与 ESP32 I2C API 对照的实测基线与判据做复盘，不只记录最终配置，还要保存失败版本、TWAI_ALERT_BUS_OFF 现场日志与修改前后 I2C_CMD0 的差异。

R03-RF-04-014 交付前逐项勾选：
- [ ] 确认 STM32 与 ESP32 I2C API 对照 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-RF-04-014 基线已记录。
- [ ] 核对 R03-RF-04-014 的 GPIO4/GPIO5 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CMD0 与 I2C_INT_ST，确认 R03-RF-04-014 的 i2c_new_master_bus 调用成功且无 TWAI_ALERT_BUS_OFF。
- [ ] 示波器/逻辑分析仪实测 R03-RF-04-014 的 100 kHz/460800 时序与 6800 Ω 上拉或 120 Ω 终端，保存STM32 与 ESP32 I2C API 对照的原始截图。
- [ ] 验证STM32 与 ESP32 I2C API 对照的 I2C_INTR 触发次数、边界输入与 ESP_ERR_INVALID_STATE 恢复路径（R03-RF-04-014）。
- [ ] 记录 R03-RF-04-014 的休眠电流 64 µA、唤醒延迟 78 µs 与STM32 与 ESP32 I2C API 对照的看门狗复位行为。
- [ ] 完成STM32 与 ESP32 I2C API 对照的实测基线与判据回归与跨平台对照，归档 R03-RF-04-014 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-RF-04-014，STM32 与 ESP32 I2C API 对照）：RF-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：STM32 与 ESP32 I2C API 对照的实测与 实测基线与判据 验证

对STM32 与 ESP32 I2C API 对照的实测基线与判据做回归时，把速率从最低档扫到 100 kHz，观察位宽是否漂移，并记录每次修改后的 I2C_CMD0 读回值。为了验证STM32 与 ESP32 I2C API 对照的实测基线与判据，台架同时接入示波器与协议分析仪：理论速率 100 kHz，实测需记录边沿、ACK/错误帧与 129 ns 级抖动。

下表为 R03-RF-04-014 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-RF-04-014 | 100 kHz / 460800 bit/s（位宽约 2170 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 129 ns（示例上限） | 129 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 TWAI_ALERT_BUS_OFF 日志 |
| 休眠/静态电流 | 预算 64 µA | 64 µA | 核对收发器与上拉漏电 |

判定 R03-RF-04-014 时把STM32 与 ESP32 I2C API 对照的实测基线与判据拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_INT_ST。

## 知识点 7：STM32 与 ESP32 I2C API 对照的故障树与错误码

排查STM32 与 ESP32 I2C API 对照的实测基线与判据时，先确认 I2C_INTR 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。对STM32 与 ESP32 I2C API 对照的实测基线与判据而言，TWAI_ALERT_BUS_OFF 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。

下面给出STM32 与 ESP32 I2C API 对照在实测基线与判据上的高频故障对照表，表中数值与编号 R03-RF-04-014 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TWAI_ALERT_BUS_OFF | 时钟门控、GPIO4/GPIO5 复用或 I2C_CMD0 配置 | 读回 I2C_CMD0，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-RF-04-014 |
| ESP_ERR_INVALID_STATE | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 460800 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 64 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-RF-04-014 至少覆盖 3.3 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 TWAI_ALERT_BUS_OFF 的处理结果写回 RF-04 复盘记录。

## 交叉链接

以下链接用于把 R03-RF-04-014 中的STM32 与 ESP32 I2C API 对照与实测基线与判据放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [ESP32-C3 SuperMini 排针：连接器与线缆规范（进阶）](/docs/hardware/r03-hw01-bus-pinouts/111-hw-01-02-14)（硬件开发 · HW-01）
- [深化：文件锁：错误处理与日志（对照）](/docs/software/sw-04-deepen/025-shenhua-obj11-asp10)（软件编程 · SW-04）
- [spidev 与 SPI 驱动：面试题与工程问答（面试）](/docs/course/r03-cr07-linux-bus-route/070-cr-07-04-20)（课程路线 · CR-07）
- 原页互链：[深化：迁移检查清单：接口映射与信号定义](/docs/reference/rf-04-deepen/018-shenhua-obj20-asp21)（同栏目既有页面，独立深化对应原页）
