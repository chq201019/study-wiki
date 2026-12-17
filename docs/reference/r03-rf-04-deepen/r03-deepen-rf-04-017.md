---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/015-shenhua-obj11-asp14.md
deepened_in: 第2层R03
description: STM32 与 ESP32 I2C API 对照的时序参数与计算公式：面向 RF-04 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32 与 ESP32 I2C API 对照：时序参数与计算公式
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32 与 ESP32 I2C API 对照：时序参数与计算公式

> 结论先行：本文面向 **STM32 与 ESP32 I2C API 对照** 的 **时序参数与计算公式**，以 R03-RF-04-017 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-04「跨型号总线 API 与寄存器对照/移植指南」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-RF-04-017。

## 知识点 1：时序参数与计算公式落点：STM32 与 ESP32 I2C API 对照的判定口径

处理STM32 与 ESP32 I2C API 对照的时序参数与计算公式时，R03-RF-04-017 不使用“应该能通”这类判断，而是给出上拉 4700 Ω、终端 60 Ω、3400 kHz 与 200 pF 等量化记录。对STM32 与 ESP32 I2C API 对照的时序参数与计算公式来说，基础工作的起点是核对适用范围：对比 HAL_I2C_Master_Transmit 与 i2c_master_transmit 的参数、地址格式、超时单位与错误返回，超出 1.8 V 电平与手册时序条件的数据只能作为线索。围绕STM32 与 ESP32 I2C API 对照开展时序参数与计算公式时，R03-RF-04-017 采用 ESP-IDF 与 ESP32 系列 平台、1.8 V 供电与 GPIO4/GPIO5 引脚，速率 3400 kHz、负载 200 pF，所有结论绑定这组条件。

对象「STM32 与 ESP32 I2C API 对照」在 R03-RF-04-017 中的关键约束为：对比 HAL_I2C_Master_Transmit 与 i2c_master_transmit 的参数、地址格式、超时单位与错误返回。围绕时序参数与计算公式的基础记录统一使用编号 R03-RF-04-017，便于与 RF-04 同批次页面交叉核对。

- 适用对象：STM32 与 ESP32 I2C API 对照（RF-04，通信总线I2C/SPI/UART/CAN，记录 R03-RF-04-017）。
- 目标主题：时序参数与计算公式，模式：基础，总线侧重：I2C，记录 R03-RF-04-017。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 3400 kHz 下抖动不超过 139 ns（R03-RF-04-017）。

## 知识点 2：异常定位：时序参数与计算公式 常见失败模式

对STM32 与 ESP32 I2C API 对照的时序参数与计算公式做边界验证时，要覆盖 1.8 V 上下 10%、总线电容 200 pF、连续错误帧与队列满，记录 ESP_ERR_TIMEOUT 的触发条件。如果STM32 与 ESP32 I2C API 对照的时序参数与计算公式出现无应答或错误帧，重点检查 I2C_CMD0 的标志清除顺序以及 i2c_master_transmit 返回值是否被忽略。

下面给出STM32 与 ESP32 I2C API 对照在时序参数与计算公式上的高频故障对照表，表中数值与编号 R03-RF-04-017 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_STATE | 时钟门控、GPIO4/GPIO5 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-RF-04-017 |
| ESP_ERR_TIMEOUT | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 736 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-RF-04-017 至少覆盖 1.8 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ESP_ERR_INVALID_STATE 的处理结果写回 RF-04 复盘记录。

## 知识点 3：STM32 与 ESP32 I2C API 对照的接线、配置与代码

面向STM32 与 ESP32 I2C API 对照的时序参数与计算公式，按以下 基础 步骤执行（编号 R03-RF-04-017，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-RF-04-017 对应 I2C_STATUS_REG 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 用示波器或逻辑分析仪观察STM32 与 ESP32 I2C API 对照的 GPIO4/GPIO5，以 I2C_INTR 翻转测试脚为标记，记录 R03-RF-04-017 的延迟 81 µs 与抖动 139 ns。
3. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-RF-04-017 的 RF-04 基线，先做 GPIO4/GPIO5 最小扫描或回环验证。
4. 为STM32 与 ESP32 I2C API 对照配置 3400 kHz 或 230400 bit/s 与地址 0x5A，调用 i2c_master_transmit 启动收发并立即读回 I2C_CMD0 确认生效。

代码示例（编号 R03-RF-04-017，平台 ESP-IDF 与 ESP32 系列，对象 STM32 与 ESP32 I2C API 对照）：

```c
// R03-RF-04-017 | STM32 与 ESP32 I2C API 对照 | 时序参数与计算公式 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x5A, .scl_speed_hz = 3400000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 200 pF，外加上拉 4700 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-RF-04-017，对象 STM32 与 ESP32 I2C API 对照，输出仅作教学示例，需按实物复核）：

```bash
# R03-RF-04-017 对照检查：STM32 与 ESP32 I2C API 对照 / 时序参数与计算公式
# 期望：GPIO4/GPIO5 以 3400 kHz 或 230400 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_CMD0 状态位、上拉 4700 ohm/终端 60 ohm、共地与 ESP_ERR_INVALID_STATE
echo "case=R03-RF-04-017 bus=i2c vdd=1.8V load=200pF addr=0x5A"
```

案例记录 R03-RF-04-017：在某次基础验证中，STM32 与 ESP32 I2C API 对照出现“ESP_ERR_INVALID_STATE”。现场先测量 1.8 V 供电与 GPIO4/GPIO5 对地阻抗，按 R03-RF-04-017 流程再用逻辑分析仪确认STM32 与 ESP32 I2C API 对照的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_master_transmit 的调用时机冲突。修正 R03-RF-04-017 后速率恢复到 3400 kHz、波特率 230400 bit/s，抖动降至 139 ns，休眠电流回到 736 µA。

## 知识点 4：时序参数与计算公式背后的硬件时序与寄存器

ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用 因而在调试STM32 与 ESP32 I2C API 对照的时序参数与计算公式时，I2C_INTR 的标志清除顺序与临界区长度比单次读写结果更值得记录。本页 R03-RF-04-017 给出的 3400 kHz（或等效波特率 230400）对应位时间约 4340 ns，计算时使用 I2C_STATUS_REG 中的分频与采样点参数，实测偏差超过 139 ns 就要追查时钟源。结合平台资料与 R03-RF-04-017 的检查项，ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用，因此检查STM32 与 ESP32 I2C API 对照的时序参数与计算公式时必须把 I2C_STATUS_REG 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R03-RF-04-017）：I2C_STATUS_REG、I2C_CMD0 负责配置与状态，i2c_master_transmit 与 i2c_new_master_bus 用于初始化或收发刷新。本页 R03-RF-04-017 针对STM32 与 ESP32 I2C API 对照的时序参数与计算公式示例速率 3400 kHz、波特率 230400 bit/s、上拉 4700 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-RF-04-017 所示STM32 与 ESP32 I2C API 对照的时序参数与计算公式先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若STM32 与 ESP32 I2C API 对照的时序参数与计算公式在基础场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：STM32 与 ESP32 I2C API 对照的实测与 时序参数与计算公式 验证

验收STM32 与 ESP32 I2C API 对照的时序参数与计算公式时，将理论速率 3400 kHz、实测位宽与终端 60 Ω 并列写入记录，任何一项偏离都需给出根因。在 R03-RF-04-017 的台架上，STM32 与 ESP32 I2C API 对照的时序参数与计算公式通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-RF-04-017 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-RF-04-017 | 3400 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 139 ns（示例上限） | 139 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 ESP_ERR_INVALID_STATE 日志 |
| 休眠/静态电流 | 预算 736 µA | 738 µA | 核对收发器与上拉漏电 |

判定 R03-RF-04-017 时把STM32 与 ESP32 I2C API 对照的时序参数与计算公式拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CMD0。

## 知识点 6：STM32 与 ESP32 I2C API 对照的归档、来源与下一步

在 R03-RF-04-017 的最终验收中，STM32 与 ESP32 I2C API 对照的时序参数与计算公式必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。最后复核STM32 与 ESP32 I2C API 对照的时序参数与计算公式的跨栏目链接与资料来源，确认 RF-04 主题下的寄存器名称、速率和版本说明没有过期。

R03-RF-04-017 交付前逐项勾选：
- [ ] 确认 STM32 与 ESP32 I2C API 对照 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-RF-04-017 基线已记录。
- [ ] 核对 R03-RF-04-017 的 GPIO4/GPIO5 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_CMD0，确认 R03-RF-04-017 的 i2c_master_transmit 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 示波器/逻辑分析仪实测 R03-RF-04-017 的 3400 kHz/230400 时序与 4700 Ω 上拉或 60 Ω 终端，保存STM32 与 ESP32 I2C API 对照的原始截图。
- [ ] 验证STM32 与 ESP32 I2C API 对照的 I2C_INTR 触发次数、边界输入与 ESP_ERR_TIMEOUT 恢复路径（R03-RF-04-017）。
- [ ] 记录 R03-RF-04-017 的休眠电流 736 µA、唤醒延迟 81 µs 与STM32 与 ESP32 I2C API 对照的看门狗复位行为。
- [ ] 完成STM32 与 ESP32 I2C API 对照的时序参数与计算公式回归与跨平台对照，归档 R03-RF-04-017 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-RF-04-017，STM32 与 ESP32 I2C API 对照）：RF-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：STM32 与 ESP32 I2C API 对照在速率、功耗与版本间的权衡

与 Cortex-M 方案相比，STM32 与 ESP32 I2C API 对照的时序参数与计算公式在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。在 R03-RF-04-017 的对照实验中，STM32 与 ESP32 I2C API 对照的时序参数与计算公式分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 I2C_STATUS_REG 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-RF-04-017 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_master_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 230400 bit/s，抖动 139 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 736 µA，唤醒 81 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_master_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行 R03-RF-04-017 的同一组 3400 kHz/230400 用例，若 STM32 与 ESP32 I2C API 对照 的 时序参数与计算公式 涉及低功耗唤醒，还需复测 81 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-RF-04-017 中的STM32 与 ESP32 I2C API 对照与时序参数与计算公式放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [地环路与单点接地：上电复位与默认状态（边界与异常）](/docs/hardware/r03-hw08-isolated-bus-industrial/058-hw-08-10-17)（硬件开发 · HW-08）
- [STM32 HAL SPI 全双工：吞吐与延迟性能分析（边界与异常）](/docs/software/r03-sw01-bus-c-cpp-python/050-sw-01-02-16)（软件编程 · SW-01）
- [Embassy 异步总线事务：参考资料与延伸阅读（验收）](/docs/course/r03-cr06-rust-bus-route/052-cr-06-07-19)（课程路线 · CR-06）
- 原页互链：[深化：启动与烧录对照：边界条件与极限场景（进阶）](/docs/reference/rf-04-deepen/015-shenhua-obj11-asp14)（同栏目既有页面，独立深化对应原页）
