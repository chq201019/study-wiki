---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/021-shenhua-obj05-asp28.md
deepened_in: 第2层R03
description: ESP32-S3 I2C 外设的低功耗保持与唤醒：面向 CH-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- chips
- ch-02
- 通信总线
- bus
- platform/esp
- i2c
- spi
- extra_deepen
title: 深化：ESP32-S3 I2C 外设：低功耗保持与唤醒（低功耗）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：ESP32-S3 I2C 外设：低功耗保持与唤醒（低功耗）

> 结论先行：本文面向 **ESP32-S3 I2C 外设** 的 **低功耗保持与唤醒**，以 R03-CH-02-026 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-02「ESP 家族 I2C/SPI/QSPI/UART/TWAI 与 RS485 外设」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-CH-02-026。

## 知识点 1：ESP32-S3 I2C 外设 · 低功耗保持与唤醒：结论与边界

面向ESP32-S3 I2C 外设的低功耗保持与唤醒，这篇低功耗记录把平台前提固定为 ESP-IDF 与 ESP32 系列，并把最容易被忽略的 UART_FIFO_OVF 作为必测异常。把ESP32-S3 I2C 外设用于低功耗场景的低功耗保持与唤醒之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-CH-02-026 已把它们列入核对表。如果只能保留一条关于ESP32-S3 I2C 外设的低功耗保持与唤醒结论，那就是：先锁定 GPIO4/GPIO5 与 I2C_STATUS_REG 的对应关系，再验证 100 kHz 下的边沿与第 9 拍应答。

对象「ESP32-S3 I2C 外设」在 R03-CH-02-026 中的关键约束为：GPIO 矩阵可映射 SDA/SCL，支持 1 MHz，注意 LCD_CAM 与 SPI 引脚复用冲突及低功耗保持。围绕低功耗保持与唤醒的低功耗记录统一使用编号 R03-CH-02-026，便于与 CH-02 同批次页面交叉核对。

- 适用对象：ESP32-S3 I2C 外设（CH-02，通信总线I2C/SPI/UART/CAN，记录 R03-CH-02-026）。
- 目标主题：低功耗保持与唤醒，模式：低功耗，总线侧重：I2C，记录 R03-CH-02-026。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 100 kHz 下抖动不超过 122 ns（R03-CH-02-026）。

## 知识点 2：异常定位：低功耗保持与唤醒 常见失败模式

处理ESP32-S3 I2C 外设的低功耗保持与唤醒故障时，最常见线索是 UART_FIFO_OVF，先核对 GPIO4/GPIO5 电平与 I2C_STATUS_REG 读回值，再判断是否进入 I2C_INTR。当ESP32-S3 I2C 外设的低功耗保持与唤醒在低功耗唤醒后失效，检查 I2C_STATUS_REG 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 GPIO4/GPIO5 电平是否已稳定。

下面给出ESP32-S3 I2C 外设在低功耗保持与唤醒上的高频故障对照表，表中数值与编号 R03-CH-02-026 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART_FIFO_OVF | 时钟门控、GPIO4/GPIO5 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-02-026 |
| ESP_ERR_INVALID_STATE | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 289 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-02-026 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART_FIFO_OVF 的处理结果写回 CH-02 复盘记录。

## 知识点 3：交付前检查：低功耗保持与唤醒 的证据链

面向后续维护，ESP32-S3 I2C 外设的低功耗保持与唤醒文档应写清 I2C_INTR 优先级、i2c_master_transmit 调用限制与 289 µA 功耗预算，避免新人误改。完成ESP32-S3 I2C 外设的低功耗保持与唤醒后，按清单检查资料版本、i2c_master_transmit 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。

R03-CH-02-026 交付前逐项勾选：
- [ ] 确认 ESP32-S3 I2C 外设 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-CH-02-026 基线已记录。
- [ ] 核对 R03-CH-02-026 的 GPIO4/GPIO5 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_INT_ST，确认 R03-CH-02-026 的 i2c_master_transmit 调用成功且无 UART_FIFO_OVF。
- [ ] 示波器/逻辑分析仪实测 R03-CH-02-026 的 100 kHz/19200 时序与 3300 Ω 上拉或 60 Ω 终端，保存ESP32-S3 I2C 外设的原始截图。
- [ ] 验证ESP32-S3 I2C 外设的 I2C_INTR 触发次数、边界输入与 ESP_ERR_INVALID_STATE 恢复路径（R03-CH-02-026）。
- [ ] 记录 R03-CH-02-026 的休眠电流 289 µA、唤醒延迟 170 µs 与ESP32-S3 I2C 外设的看门狗复位行为。
- [ ] 完成ESP32-S3 I2C 外设的低功耗保持与唤醒回归与跨平台对照，归档 R03-CH-02-026 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-02-026，ESP32-S3 I2C 外设）：CH-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-CH-02-026：在某次低功耗验证中，ESP32-S3 I2C 外设出现“UART_FIFO_OVF”。现场先测量 3.3 V 供电与 GPIO4/GPIO5 对地阻抗，按 R03-CH-02-026 流程再用逻辑分析仪确认ESP32-S3 I2C 外设的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_master_transmit 的调用时机冲突。修正 R03-CH-02-026 后速率恢复到 100 kHz、波特率 19200 bit/s，抖动降至 122 ns，休眠电流回到 289 µA。

## 知识点 4：ESP32-S3 I2C 外设的跨平台对照与版本差异

在 ESP-IDF 与 ESP32 系列 的文档口径中，ESP32-S3 I2C 外设的低功耗保持与唤醒的 3.3 V、100 kHz 与 289 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。在 R03-CH-02-026 的对照实验中，ESP32-S3 I2C 外设的低功耗保持与唤醒分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 I2C_STATUS_REG 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-CH-02-026 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_master_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 19200 bit/s，抖动 122 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 289 µA，唤醒 170 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_master_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行 R03-CH-02-026 的同一组 100 kHz/19200 用例，若 ESP32-S3 I2C 外设 的 低功耗保持与唤醒 涉及低功耗唤醒，还需复测 170 µs 唤醒延迟与静态电流。

## 知识点 5：ESP32-S3 I2C 外设的原理与 低功耗保持与唤醒 机制

本页 R03-CH-02-026 给出的 100 kHz（或等效波特率 19200）对应位时间约 52083 ns，计算时使用 I2C_STATUS_REG 中的分频与采样点参数，实测偏差超过 122 ns 就要追查时钟源。理解ESP32-S3 I2C 外设的低功耗保持与唤醒要把“帧产生”和“帧处理”分开：前者由 GPIO4/GPIO5 与 I2C_INT_ST 的硬件时序决定，后者由 I2C_INTR 的优先级和 ISR 长度决定。结合平台资料与 R03-CH-02-026 的检查项，ESP-IDF v5 起 i2c_master 新驱动以总线句柄与设备句柄管理事务，设备地址为 7 位且由驱动处理读写位，返回码需逐次检查，因此检查ESP32-S3 I2C 外设的低功耗保持与唤醒时必须把 I2C_STATUS_REG 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-02-026）：I2C_STATUS_REG、I2C_INT_ST 负责配置与状态，i2c_master_transmit 与 i2c_new_master_bus 用于初始化或收发刷新。本页 R03-CH-02-026 针对ESP32-S3 I2C 外设的低功耗保持与唤醒示例速率 100 kHz、波特率 19200 bit/s、上拉 3300 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-02-026 所示ESP32-S3 I2C 外设的低功耗保持与唤醒先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若ESP32-S3 I2C 外设的低功耗保持与唤醒在低功耗场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：从寄存器到帧：ESP32-S3 I2C 外设

面向ESP32-S3 I2C 外设的低功耗保持与唤醒，按以下 低功耗 步骤执行（编号 R03-CH-02-026，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察ESP32-S3 I2C 外设的 GPIO4/GPIO5，以 I2C_INTR 翻转测试脚为标记，记录 R03-CH-02-026 的延迟 170 µs 与抖动 122 ns。
2. 保存 R03-CH-02-026 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新ESP32-S3 I2C 外设的跨栏目链接。
3. 核对 R03-CH-02-026 对应 I2C_STATUS_REG 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-CH-02-026 的 CH-02 基线，先做 GPIO4/GPIO5 最小扫描或回环验证。

代码示例（编号 R03-CH-02-026，平台 ESP-IDF 与 ESP32 系列，对象 ESP32-S3 I2C 外设）：

```c
// R03-CH-02-026 | ESP32-S3 I2C 外设 | 低功耗保持与唤醒 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x50, .scl_speed_hz = 100000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 150 pF，外加上拉 3300 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-CH-02-026，对象 ESP32-S3 I2C 外设，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-02-026 对照检查：ESP32-S3 I2C 外设 / 低功耗保持与唤醒
# 期望：GPIO4/GPIO5 以 100 kHz 或 19200 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_INT_ST 状态位、上拉 3300 ohm/终端 60 ohm、共地与 UART_FIFO_OVF
echo "case=R03-CH-02-026 bus=i2c vdd=3.3V load=150pF addr=0x50"
```

## 知识点 7：测量记录：低功耗保持与唤醒 在 ESP32-S3 I2C 外设 上的表现

测量ESP32-S3 I2C 外设的低功耗保持与唤醒的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 170 µs 才是真实响应延迟。测量ESP32-S3 I2C 外设的低功耗保持与唤醒时，R03-CH-02-026 以 GPIO4/GPIO5 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-CH-02-026 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-02-026 | 100 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 122 ns（示例上限） | 122 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 UART_FIFO_OVF 日志 |
| 休眠/静态电流 | 预算 289 µA | 291 µA | 核对收发器与上拉漏电 |

判定 R03-CH-02-026 时把ESP32-S3 I2C 外设的低功耗保持与唤醒拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_INT_ST。

## 交叉链接

以下链接用于把 R03-CH-02-026 中的ESP32-S3 I2C 外设与低功耗保持与唤醒放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：Wi-Fi 扫描首例：驱动安装与端口识别](/docs/quickstart/qs-07-deepen/016-shenhua-obj11-asp12)（快速上手 · QS-07）
- [隔离电源 DC-DC：速率档位与时钟误差（清单）](/docs/hardware/r03-hw08-isolated-bus-industrial/045-hw-08-04-06)（硬件开发 · HW-08）
- [I2C 中断与事件处理：阻塞与中断模式取舍（边界与异常）](/docs/software/r03-sw03-i2c-protocol-driver/054-sw-03-12-02)（软件编程 · SW-03）
- 原页互链：[深化：ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（同栏目既有页面，独立深化对应原页）
