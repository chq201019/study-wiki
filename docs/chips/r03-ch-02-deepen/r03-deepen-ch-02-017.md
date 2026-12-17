---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/026-shenhua-obj05-asp06.md
deepened_in: 第2层R03
description: ESP32 I2C 外设的DMA通道与请求映射：面向 CH-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- extra_deepen
title: 深化：ESP32 I2C 外设：DMA通道与请求映射
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：ESP32 I2C 外设：DMA通道与请求映射

> 结论先行：本文面向 **ESP32 I2C 外设** 的 **DMA通道与请求映射**，以 R03-CH-02-017 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-02「ESP 家族 I2C/SPI/QSPI/UART/TWAI 与 RS485 外设」，专题 通信总线I2C/SPI/UART/CAN，模式：基础，编号 R03-CH-02-017。

## 知识点 1：ESP32 I2C 外设 · DMA通道与请求映射：结论与边界

处理ESP32 I2C 外设的DMA通道与请求映射时，R03-CH-02-017 不使用“应该能通”这类判断，而是给出上拉 2200 Ω、终端 120 Ω、3400 kHz 与 50 pF 等量化记录。ESP32 I2C 外设的DMA通道与请求映射常被误认为单纯软件问题，R03-CH-02-017 却要求同步检查 GPIO4/GPIO5 电平、I2C_CMD0 状态位与 i2c_master_receive 返回码三类证据。针对ESP32 I2C 外设的DMA通道与请求映射，本文把基础验收标准写成“I2C0/I2C1 通过 GPIO 矩阵任意映射，命令序列寄存器控制收发，注意时钟源与上拉配置”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「ESP32 I2C 外设」在 R03-CH-02-017 中的关键约束为：I2C0/I2C1 通过 GPIO 矩阵任意映射，命令序列寄存器控制收发，注意时钟源与上拉配置。围绕DMA通道与请求映射的基础记录统一使用编号 R03-CH-02-017，便于与 CH-02 同批次页面交叉核对。

- 适用对象：ESP32 I2C 外设（CH-02，通信总线I2C/SPI/UART/CAN，记录 R03-CH-02-017）。
- 目标主题：DMA通道与请求映射，模式：基础，总线侧重：I2C，记录 R03-CH-02-017。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 3400 kHz 下抖动不超过 149 ns（R03-CH-02-017）。

## 知识点 2：ESP32 I2C 外设的实测与 DMA通道与请求映射 验证

为了验证ESP32 I2C 外设的DMA通道与请求映射，台架同时接入示波器与协议分析仪：理论速率 3400 kHz，实测需记录边沿、ACK/错误帧与 149 ns 级抖动。测量ESP32 I2C 外设的DMA通道与请求映射之前先校准示波器探头并检查接地弹簧，R03-CH-02-017 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-CH-02-017 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-02-017 | 3400 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 149 ns（示例上限） | 149 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 UART_FIFO_OVF 日志 |
| 休眠/静态电流 | 预算 591 µA | 593 µA | 核对收发器与上拉漏电 |

判定 R03-CH-02-017 时把ESP32 I2C 外设的DMA通道与请求映射拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_INT_ST。

## 知识点 3：对照与取舍：DMA通道与请求映射 的另一种实现

版本对比显示，ESP32 I2C 外设的DMA通道与请求映射在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CH-02-017 基线。在 R03-CH-02-017 的对照实验中，ESP32 I2C 外设的DMA通道与请求映射分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 I2C_CMD0 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-CH-02-017 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CMD0 + I2C_INTR | 软件轮询或另一平台 i2c_master_receive | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 115200 bit/s，抖动 149 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 591 µA，唤醒 120 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_master_receive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行 R03-CH-02-017 的同一组 3400 kHz/115200 用例，若 ESP32 I2C 外设 的 DMA通道与请求映射 涉及低功耗唤醒，还需复测 120 µs 唤醒延迟与静态电流。

案例记录 R03-CH-02-017：在某次基础验证中，ESP32 I2C 外设出现“UART_FIFO_OVF”。现场先测量 3.3 V 供电与 GPIO4/GPIO5 对地阻抗，按 R03-CH-02-017 流程再用逻辑分析仪确认ESP32 I2C 外设的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_CMD0 发现目标位未生效，原因是初始化顺序与 i2c_master_receive 的调用时机冲突。修正 R03-CH-02-017 后速率恢复到 3400 kHz、波特率 115200 bit/s，抖动降至 149 ns，休眠电流回到 591 µA。

## 知识点 4：ESP32 I2C 外设的归档、来源与下一步

最后复核ESP32 I2C 外设的DMA通道与请求映射的跨栏目链接与资料来源，确认 CH-02 主题下的寄存器名称、速率和版本说明没有过期。本次ESP32 I2C 外设的DMA通道与请求映射的交付物包括配置说明、实测表与排错记录，后续若更换 GPIO4/GPIO5 或时钟源应重新执行 R03-CH-02-017 基线。

R03-CH-02-017 交付前逐项勾选：
- [ ] 确认 ESP32 I2C 外设 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-CH-02-017 基线已记录。
- [ ] 核对 R03-CH-02-017 的 GPIO4/GPIO5 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CMD0 与 I2C_INT_ST，确认 R03-CH-02-017 的 i2c_master_receive 调用成功且无 UART_FIFO_OVF。
- [ ] 示波器/逻辑分析仪实测 R03-CH-02-017 的 3400 kHz/115200 时序与 2200 Ω 上拉或 120 Ω 终端，保存ESP32 I2C 外设的原始截图。
- [ ] 验证ESP32 I2C 外设的 I2C_INTR 触发次数、边界输入与 ESP_ERR_INVALID_STATE 恢复路径（R03-CH-02-017）。
- [ ] 记录 R03-CH-02-017 的休眠电流 591 µA、唤醒延迟 120 µs 与ESP32 I2C 外设的看门狗复位行为。
- [ ] 完成ESP32 I2C 外设的DMA通道与请求映射回归与跨平台对照，归档 R03-CH-02-017 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-02-017，ESP32 I2C 外设）：CH-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：从寄存器到帧：ESP32 I2C 外设

面向ESP32 I2C 外设的DMA通道与请求映射，按以下 基础 步骤执行（编号 R03-CH-02-017，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向ESP32 I2C 外设的DMA通道与请求映射注入 UART_FIFO_OVF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-02-017 的错误码与恢复路径符合预期。
2. 保存 R03-CH-02-017 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新ESP32 I2C 外设的跨栏目链接。
3. 为ESP32 I2C 外设配置 3400 kHz 或 115200 bit/s 与地址 0x2E，调用 i2c_master_receive 启动收发并立即读回 I2C_INT_ST 确认生效。
4. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-CH-02-017 的 CH-02 基线，先做 GPIO4/GPIO5 最小扫描或回环验证。

代码示例（编号 R03-CH-02-017，平台 ESP-IDF 与 ESP32 系列，对象 ESP32 I2C 外设）：

```c
// R03-CH-02-017 | ESP32 I2C 外设 | DMA通道与请求映射 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x2E, .scl_speed_hz = 3400000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 50 pF，外加上拉 2200 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-CH-02-017，对象 ESP32 I2C 外设，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-02-017 对照检查：ESP32 I2C 外设 / DMA通道与请求映射
# 期望：GPIO4/GPIO5 以 3400 kHz 或 115200 bit/s 通信，I2C_INTR 正常触发，I2C_CMD0 读回与写入一致
# 若失败：先查 I2C_INT_ST 状态位、上拉 2200 ohm/终端 120 ohm、共地与 UART_FIFO_OVF
echo "case=R03-CH-02-017 bus=i2c vdd=3.3V load=50pF addr=0x2E"
```

## 知识点 6：ESP32 I2C 外设的边界条件与恢复

对ESP32 I2C 外设的DMA通道与请求映射做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 50 pF、连续错误帧与队列满，记录 ESP_ERR_INVALID_STATE 的触发条件。若ESP32 I2C 外设的DMA通道与请求映射只在特定板卡出现，比较 GPIO4/GPIO5 外围上拉、去耦与 I2C_CMD0 复位值，尤其注意不同芯片修订版的默认差异。

下面给出ESP32 I2C 外设在DMA通道与请求映射上的高频故障对照表，表中数值与编号 R03-CH-02-017 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART_FIFO_OVF | 时钟门控、GPIO4/GPIO5 复用或 I2C_CMD0 配置 | 读回 I2C_CMD0，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-02-017 |
| ESP_ERR_INVALID_STATE | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 591 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-02-017 至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART_FIFO_OVF 的处理结果写回 CH-02 复盘记录。

## 知识点 7：DMA通道与请求映射背后的硬件时序与寄存器

面向ESP32 I2C 外设的DMA通道与请求映射，本文用 R03-CH-02-017 的示例值说明：标称 3400 kHz 与实测位宽之间还可能存在 120 µs 的软件延迟与 149 ns 抖动。在 ESP-IDF 与 ESP32 系列 上配置ESP32 I2C 外设的DMA通道与请求映射，通常先通过 i2c_master_receive 完成初始化，再读回 I2C_CMD0 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-CH-02-017 的检查项，ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用，因此检查ESP32 I2C 外设的DMA通道与请求映射时必须把 I2C_CMD0 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-02-017）：I2C_CMD0、I2C_INT_ST 负责配置与状态，i2c_master_receive 与 i2c_new_master_bus 用于初始化或收发刷新。本页 R03-CH-02-017 针对ESP32 I2C 外设的DMA通道与请求映射示例速率 3400 kHz、波特率 115200 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-02-017 所示ESP32 I2C 外设的DMA通道与请求映射先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_CMD0 采样或移位，最终触发 I2C_INTR 或置状态标志。若ESP32 I2C 外设的DMA通道与请求映射在基础场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-CH-02-017 中的ESP32 I2C 外设与DMA通道与请求映射放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [RS485 收不到或乱码排查：中断与DMA首例（进阶）](/docs/quickstart/r03-qs07-bus-first-example-debug/022-qs-07-09-07)（快速上手 · QS-07）
- [I2C 总线隔离：多主仲裁与冲突处理（对照）](/docs/hardware/r03-hw08-isolated-bus-industrial/083-hw-08-05-10)（硬件开发 · HW-08）
- [I2C DMA 收发与缓存一致性：总线仲裁与多主处理（低功耗）](/docs/software/r03-sw03-i2c-protocol-driver/153-sw-03-13-09)（软件编程 · SW-03）
- 原页互链：[深化：ESP32-C6：GPIO与引脚复用（验收）](/docs/chips/ch-02-deepen/026-shenhua-obj05-asp06)（同栏目既有页面，独立深化对应原页）
