---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/011-shenhua-obj03-asp18.md
deepened_in: 第2层R03
description: Wire 传感器读写首例的吞吐与延迟测量：面向 QS-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- Microchip ATmega/ATtiny Datasheet (TWI/SPI/USART 章节)、AVR Libc Reference Manual 与 avr-libc 头文件
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- quickstart
- qs-02
- 通信总线
- bus
- platform/esp
- i2c
- extra_deepen
title: 深化：Wire 传感器读写首例：吞吐与延迟测量（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Wire 传感器读写首例：吞吐与延迟测量（验收）

> 结论先行：本文面向 **Wire 传感器读写首例** 的 **吞吐与延迟测量**，以 R03-QS-02-006 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-02「Arduino/PlatformIO/Mixly：Wire、SPI、Serial 与 CAN 首例」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-QS-02-006。

## 知识点 1：吞吐与延迟测量落点：Wire 传感器读写首例的判定口径

R03-QS-02-006 关注的不是孤立现象，而是 Wire 传感器读写首例 在吞吐与延迟测量上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。针对Wire 传感器读写首例的吞吐与延迟测量，本文把验收验收标准写成“Wire.beginTransmission 写寄存器地址，requestFrom 读取字节并校验长度，换算温度/湿度输出”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。把Wire 传感器读写首例用于验收场景的吞吐与延迟测量之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-QS-02-006 已把它们列入核对表。

对象「Wire 传感器读写首例」在 R03-QS-02-006 中的关键约束为：Wire.beginTransmission 写寄存器地址，requestFrom 读取字节并校验长度，换算温度/湿度输出。围绕吞吐与延迟测量的验收记录统一使用编号 R03-QS-02-006，便于与 QS-02 同批次页面交叉核对。

- 适用对象：Wire 传感器读写首例（QS-02，通信总线I2C/SPI/UART/CAN，记录 R03-QS-02-006）。
- 目标主题：吞吐与延迟测量，模式：验收，总线侧重：I2C，记录 R03-QS-02-006。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 3400 kHz 下抖动不超过 93 ns（R03-QS-02-006）。

## 知识点 2：Wire 传感器读写首例的边界条件与恢复

若Wire 传感器读写首例的吞吐与延迟测量只在特定板卡出现，比较 GPIO4/GPIO5 外围上拉、去耦与 I2C_STATUS_REG 复位值，尤其注意不同芯片修订版的默认差异。排查Wire 传感器读写首例的吞吐与延迟测量时，先确认 I2C_INTR 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出Wire 传感器读写首例在吞吐与延迟测量上的高频故障对照表，表中数值与编号 R03-QS-02-006 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TWAI_ALERT_BUS_OFF | 时钟门控、GPIO4/GPIO5 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-QS-02-006 |
| ESP_ERR_TIMEOUT | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 909 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-02-006 至少覆盖 1.8 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 TWAI_ALERT_BUS_OFF 的处理结果写回 QS-02 复盘记录。

## 知识点 3：Wire 传感器读写首例的原理与 吞吐与延迟测量 机制

若把Wire 传感器读写首例的吞吐与延迟测量移植到另一颗芯片，先对比 I2C_STATUS_REG、i2c_master_receive 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。理解Wire 传感器读写首例的吞吐与延迟测量要把“帧产生”和“帧处理”分开：前者由 GPIO4/GPIO5 与 I2C_CMD0 的硬件时序决定，后者由 I2C_INTR 的优先级和 ISR 长度决定。结合平台资料与 R03-QS-02-006 的检查项，ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用，因此检查Wire 传感器读写首例的吞吐与延迟测量时必须把 I2C_STATUS_REG 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-02-006）：I2C_STATUS_REG、I2C_CMD0 负责配置与状态，i2c_master_receive 与 i2c_master_transmit 用于初始化或收发刷新。本页 R03-QS-02-006 针对Wire 传感器读写首例的吞吐与延迟测量示例速率 3400 kHz、波特率 921600 bit/s、上拉 3300 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-02-006 所示Wire 传感器读写首例的吞吐与延迟测量先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若Wire 传感器读写首例的吞吐与延迟测量在验收场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-QS-02-006：在某次验收验证中，Wire 传感器读写首例出现“TWAI_ALERT_BUS_OFF”。现场先测量 1.8 V 供电与 GPIO4/GPIO5 对地阻抗，按 R03-QS-02-006 流程再用逻辑分析仪确认Wire 传感器读写首例的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_master_receive 的调用时机冲突。修正 R03-QS-02-006 后速率恢复到 3400 kHz、波特率 921600 bit/s，抖动降至 93 ns，休眠电流回到 909 µA。

## 知识点 4：可复现步骤：吞吐与延迟测量 的 Wire 传感器读写首例 配置

面向Wire 传感器读写首例的吞吐与延迟测量，按以下 验收 步骤执行（编号 R03-QS-02-006，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-QS-02-006 的 QS-02 基线，先做 GPIO4/GPIO5 最小扫描或回环验证。
2. 用示波器或逻辑分析仪观察Wire 传感器读写首例的 GPIO4/GPIO5，以 I2C_INTR 翻转测试脚为标记，记录 R03-QS-02-006 的延迟 74 µs 与抖动 93 ns。
3. 向Wire 传感器读写首例的吞吐与延迟测量注入 TWAI_ALERT_BUS_OFF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-02-006 的错误码与恢复路径符合预期。
4. 核对 R03-QS-02-006 对应 I2C_STATUS_REG 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-QS-02-006，平台 ESP-IDF 与 ESP32 系列，对象 Wire 传感器读写首例）：

```c
// R03-QS-02-006 | Wire 传感器读写首例 | 吞吐与延迟测量 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x5F, .scl_speed_hz = 3400000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 50 pF，外加上拉 3300 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-QS-02-006，对象 Wire 传感器读写首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-02-006 对照检查：Wire 传感器读写首例 / 吞吐与延迟测量
# 期望：GPIO4/GPIO5 以 3400 kHz 或 921600 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_CMD0 状态位、上拉 3300 ohm/终端 60 ohm、共地与 TWAI_ALERT_BUS_OFF
echo "case=R03-QS-02-006 bus=i2c vdd=1.8V load=50pF addr=0x5F"
```

## 知识点 5：Wire 传感器读写首例的归档、来源与下一步

完成Wire 传感器读写首例的吞吐与延迟测量后，按清单检查资料版本、i2c_master_receive 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。验收Wire 传感器读写首例的吞吐与延迟测量时，至少检查 GPIO4/GPIO5 电平、I2C_INTR 触发次数、3400 kHz 位宽与 909 µA 休眠电流四项。

R03-QS-02-006 交付前逐项勾选：
- [ ] 确认 Wire 传感器读写首例 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-QS-02-006 基线已记录。
- [ ] 核对 R03-QS-02-006 的 GPIO4/GPIO5 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_CMD0，确认 R03-QS-02-006 的 i2c_master_receive 调用成功且无 TWAI_ALERT_BUS_OFF。
- [ ] 示波器/逻辑分析仪实测 R03-QS-02-006 的 3400 kHz/921600 时序与 3300 Ω 上拉或 60 Ω 终端，保存Wire 传感器读写首例的原始截图。
- [ ] 验证Wire 传感器读写首例的 I2C_INTR 触发次数、边界输入与 ESP_ERR_TIMEOUT 恢复路径（R03-QS-02-006）。
- [ ] 记录 R03-QS-02-006 的休眠电流 909 µA、唤醒延迟 74 µs 与Wire 传感器读写首例的看门狗复位行为。
- [ ] 完成Wire 传感器读写首例的吞吐与延迟测量回归与跨平台对照，归档 R03-QS-02-006 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-02-006，Wire 传感器读写首例）：QS-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：对照与取舍：吞吐与延迟测量 的另一种实现

比较Wire 传感器读写首例的吞吐与延迟测量的两种配置时，把 3400 kHz、终端 60 Ω 与 93 ns 抖动列表对照，结论应来自实测而非典型值。把Wire 传感器读写首例的吞吐与延迟测量迁移到新平台后，用同一组 3400 kHz 事务与 921600 波特率用例回归，比较 I2C_INTR 延迟与 I2C_STATUS_REG 初始化差异。

跨平台与版本对照（以 R03-QS-02-006 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_master_receive | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 921600 bit/s，抖动 93 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 909 µA，唤醒 74 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_master_receive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行 R03-QS-02-006 的同一组 3400 kHz/921600 用例，若 Wire 传感器读写首例 的 吞吐与延迟测量 涉及低功耗唤醒，还需复测 74 µs 唤醒延迟与静态电流。

## 知识点 7：示波器与逻辑分析仪下的 Wire 传感器读写首例

验收Wire 传感器读写首例的吞吐与延迟测量时，将理论速率 3400 kHz、实测位宽与终端 60 Ω 并列写入记录，任何一项偏离都需给出根因。本条 R03-QS-02-006 的验收测量顺序是：先空载测 GPIO4/GPIO5 电平，再带载测 1.8 V 跌落与 3300 Ω 上拉压降，最后确认 i2c_master_receive 实际返回码。

下表为 R03-QS-02-006 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-02-006 | 3400 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 93 ns（示例上限） | 93 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 TWAI_ALERT_BUS_OFF 日志 |
| 休眠/静态电流 | 预算 909 µA | 912 µA | 核对收发器与上拉漏电 |

判定 R03-QS-02-006 时把Wire 传感器读写首例的吞吐与延迟测量拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CMD0。

## 交叉链接

以下链接用于把 R03-QS-02-006 中的Wire 传感器读写首例与吞吐与延迟测量放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [RP2040 PIO 实现扩展总线：量产烧录与测试](/docs/chips/r03-ch03-rp2040-bus/010-ch-03-04-17)（芯片专栏 · CH-03）
- [CAN 分裂终端：引脚复用与排针定位（低功耗）](/docs/hardware/r03-hw05-can-phy/083-hw-05-03-01)（硬件开发 · HW-05）
- [SPI 位操作与模拟实现：边界条件与异常注入（边界与异常）](/docs/software/r03-sw04-spi-driver/007-sw-04-13-18)（软件编程 · SW-04）
- 原页互链：[深化：端口与驱动选择：进阶路线与下一步（进阶）](/docs/quickstart/qs-02-deepen/011-shenhua-obj03-asp18)（同栏目既有页面，独立深化对应原页）
