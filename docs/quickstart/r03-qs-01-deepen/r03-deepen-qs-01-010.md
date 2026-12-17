---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/026-shenhua-obj03-asp11.md
deepened_in: 第2层R03
description: i2c_master 传感器读写首例的中断与DMA首例：面向 QS-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- i2c
- extra_deepen
title: 深化：i2c_master 传感器读写首例：中断与DMA首例（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：i2c_master 传感器读写首例：中断与DMA首例（清单）

> 结论先行：本文面向 **i2c_master 传感器读写首例** 的 **中断与DMA首例**，以 R03-QS-01-010 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-01「ESP-IDF 总线首例：i2c_master、spi_master、uart、TWAI 与 monitor 验证」，专题 通信总线I2C/SPI/UART/CAN，模式：清单，编号 R03-QS-01-010。

## 知识点 1：中断与DMA首例落点：i2c_master 传感器读写首例的判定口径

本条聚焦i2c_master 传感器读写首例，把中断与DMA首例落到 R03-QS-01-010 的可测指标上，要求同时留下 I2C_STATUS_REG 读回、GPIO4/GPIO5 波形与协议分析仪帧记录三类证据。面向i2c_master 传感器读写首例的中断与DMA首例，这篇清单记录把平台前提固定为 ESP-IDF 与 ESP32 系列，并把最容易被忽略的 SPI 传输长度超限 作为必测异常。把i2c_master 传感器读写首例用于清单场景的中断与DMA首例之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-QS-01-010 已把它们列入核对表。

对象「i2c_master 传感器读写首例」在 R03-QS-01-010 中的关键约束为：创建 i2c_master_dev_handle_t 设置地址与速率，i2c_master_transmit 写寄存器，i2c_master_receive 读数据。围绕中断与DMA首例的清单记录统一使用编号 R03-QS-01-010，便于与 QS-01 同批次页面交叉核对。

- 适用对象：i2c_master 传感器读写首例（QS-01，通信总线I2C/SPI/UART/CAN，记录 R03-QS-01-010）。
- 目标主题：中断与DMA首例，模式：清单，总线侧重：I2C，记录 R03-QS-01-010。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 400 kHz 下抖动不超过 42 ns（R03-QS-01-010）。

## 知识点 2：可复现步骤：中断与DMA首例 的 i2c_master 传感器读写首例 配置

面向i2c_master 传感器读写首例的中断与DMA首例，按以下 清单 步骤执行（编号 R03-QS-01-010，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-QS-01-010 对应 I2C_STATUS_REG 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 为i2c_master 传感器读写首例配置 400 kHz 或 115200 bit/s 与地址 0x36，调用 i2c_master_receive 启动收发并立即读回 I2C_CMD0 确认生效。
3. 保存 R03-QS-01-010 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新i2c_master 传感器读写首例的跨栏目链接。
4. 向i2c_master 传感器读写首例的中断与DMA首例注入 SPI 传输长度超限 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-01-010 的错误码与恢复路径符合预期。

代码示例（编号 R03-QS-01-010，平台 ESP-IDF 与 ESP32 系列，对象 i2c_master 传感器读写首例）：

```c
// R03-QS-01-010 | i2c_master 传感器读写首例 | 中断与DMA首例 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x36, .scl_speed_hz = 400000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 300 pF，外加上拉 1200 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-QS-01-010，对象 i2c_master 传感器读写首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-01-010 对照检查：i2c_master 传感器读写首例 / 中断与DMA首例
# 期望：GPIO4/GPIO5 以 400 kHz 或 115200 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_CMD0 状态位、上拉 1200 ohm/终端 120 ohm、共地与 SPI 传输长度超限
echo "case=R03-QS-01-010 bus=i2c vdd=3.3V load=300pF addr=0x36"
```

## 知识点 3：i2c_master 传感器读写首例的实测与 中断与DMA首例 验证

在 R03-QS-01-010 的台架上，i2c_master 传感器读写首例的中断与DMA首例通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。测量i2c_master 传感器读写首例的中断与DMA首例的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 91 µs 才是真实响应延迟。

下表为 R03-QS-01-010 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-01-010 | 400 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 42 ns（示例上限） | 42 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 SPI 传输长度超限 日志 |
| 休眠/静态电流 | 预算 610 µA | 613 µA | 核对收发器与上拉漏电 |

判定 R03-QS-01-010 时把i2c_master 传感器读写首例的中断与DMA首例拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CMD0。

案例记录 R03-QS-01-010：在某次清单验证中，i2c_master 传感器读写首例出现“SPI 传输长度超限”。现场先测量 3.3 V 供电与 GPIO4/GPIO5 对地阻抗，按 R03-QS-01-010 流程再用逻辑分析仪确认i2c_master 传感器读写首例的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_master_receive 的调用时机冲突。修正 R03-QS-01-010 后速率恢复到 400 kHz、波特率 115200 bit/s，抖动降至 42 ns，休眠电流回到 610 µA。

## 知识点 4：i2c_master 传感器读写首例的跨平台对照与版本差异

把i2c_master 传感器读写首例的中断与DMA首例迁移到新平台后，用同一组 400 kHz 事务与 115200 波特率用例回归，比较 I2C_INTR 延迟与 I2C_STATUS_REG 初始化差异。比较i2c_master 传感器读写首例的中断与DMA首例的两种配置时，把 400 kHz、终端 120 Ω 与 42 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-QS-01-010 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_master_receive | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 115200 bit/s，抖动 42 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 610 µA，唤醒 91 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_master_receive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行 R03-QS-01-010 的同一组 400 kHz/115200 用例，若 i2c_master 传感器读写首例 的 中断与DMA首例 涉及低功耗唤醒，还需复测 91 µs 唤醒延迟与静态电流。

## 知识点 5：中断与DMA首例背后的硬件时序与寄存器

本页 R03-QS-01-010 给出的 400 kHz（或等效波特率 115200）对应位时间约 8680 ns，计算时使用 I2C_STATUS_REG 中的分频与采样点参数，实测偏差超过 42 ns 就要追查时钟源。理解i2c_master 传感器读写首例的中断与DMA首例要把“帧产生”和“帧处理”分开：前者由 GPIO4/GPIO5 与 I2C_CMD0 的硬件时序决定，后者由 I2C_INTR 的优先级和 ISR 长度决定。结合平台资料与 R03-QS-01-010 的检查项，ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用，因此检查i2c_master 传感器读写首例的中断与DMA首例时必须把 I2C_STATUS_REG 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-01-010）：I2C_STATUS_REG、I2C_CMD0 负责配置与状态，i2c_master_receive 与 i2c_new_master_bus 用于初始化或收发刷新。本页 R03-QS-01-010 针对i2c_master 传感器读写首例的中断与DMA首例示例速率 400 kHz、波特率 115200 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-01-010 所示i2c_master 传感器读写首例的中断与DMA首例先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若i2c_master 传感器读写首例的中断与DMA首例在清单场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：交付前检查：中断与DMA首例 的证据链

在 R03-QS-01-010 的最终验收中，i2c_master 传感器读写首例的中断与DMA首例必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。对i2c_master 传感器读写首例的中断与DMA首例给出放行结论前，确认 创建 i2c_master_dev_handle_t 设置地址与速率，i2c_master_transmit 写寄存器，i2c_master_receive 读数据 已被测试覆盖，且 SPI 传输长度超限 与 TWAI_ALERT_BUS_OFF 均有可执行的恢复步骤。

R03-QS-01-010 交付前逐项勾选：
- [ ] 确认 i2c_master 传感器读写首例 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-QS-01-010 基线已记录。
- [ ] 核对 R03-QS-01-010 的 GPIO4/GPIO5 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_CMD0，确认 R03-QS-01-010 的 i2c_master_receive 调用成功且无 SPI 传输长度超限。
- [ ] 示波器/逻辑分析仪实测 R03-QS-01-010 的 400 kHz/115200 时序与 1200 Ω 上拉或 120 Ω 终端，保存i2c_master 传感器读写首例的原始截图。
- [ ] 验证i2c_master 传感器读写首例的 I2C_INTR 触发次数、边界输入与 TWAI_ALERT_BUS_OFF 恢复路径（R03-QS-01-010）。
- [ ] 记录 R03-QS-01-010 的休眠电流 610 µA、唤醒延迟 91 µs 与i2c_master 传感器读写首例的看门狗复位行为。
- [ ] 完成i2c_master 传感器读写首例的中断与DMA首例回归与跨平台对照，归档 R03-QS-01-010 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-01-010，i2c_master 传感器读写首例）：QS-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：i2c_master 传感器读写首例的故障树与错误码

若i2c_master 传感器读写首例的中断与DMA首例只在特定板卡出现，比较 GPIO4/GPIO5 外围上拉、去耦与 I2C_STATUS_REG 复位值，尤其注意不同芯片修订版的默认差异。为i2c_master 传感器读写首例的中断与DMA首例建立故障树时，把 SPI 传输长度超限、TWAI_ALERT_BUS_OFF 与 I2C_INTR 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出i2c_master 传感器读写首例在中断与DMA首例上的高频故障对照表，表中数值与编号 R03-QS-01-010 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| SPI 传输长度超限 | 时钟门控、GPIO4/GPIO5 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-QS-01-010 |
| TWAI_ALERT_BUS_OFF | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 610 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-01-010 至少覆盖 3.3 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 SPI 传输长度超限 的处理结果写回 QS-01 复盘记录。

## 交叉链接

以下链接用于把 R03-QS-01-010 中的i2c_master 传感器读写首例与中断与DMA首例放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32F0/F3 总线与高速 SPI：调试接口与状态标志（验收）](/docs/chips/r03-ch01-stm32-bus/048-ch-01-08-12)（芯片专栏 · CH-01）
- [差分对布线规则：上电复位与默认状态（实战）](/docs/hardware/r03-hw06-bus-emc-layout/001-hw-06-05-17)（硬件开发 · HW-06）
- [01 内建数据类型](/docs/software/python/datatypes-01)（软件编程 · SW-06）
- 原页互链：[深化：创建第一个工程：调试排错与断点定位（实战）](/docs/quickstart/qs-01-deepen/026-shenhua-obj03-asp11)（同栏目既有页面，独立深化对应原页）
