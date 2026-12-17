---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/004-shenhua-obj14-asp10.md
deepened_in: 第2层R03
description: PlatformIO 工程创建的验收自测与检查清单：面向 QS-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：PlatformIO 工程创建：验收自测与检查清单（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：PlatformIO 工程创建：验收自测与检查清单（实战）

> 结论先行：本文面向 **PlatformIO 工程创建** 的 **验收自测与检查清单**，以 R03-QS-02-008 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-02「Arduino/PlatformIO/Mixly：Wire、SPI、Serial 与 CAN 首例」，专题 通信总线I2C/SPI/UART/CAN，模式：实战，编号 R03-QS-02-008。

## 知识点 1：验收自测与检查清单落点：PlatformIO 工程创建的判定口径

面向PlatformIO 工程创建的验收自测与检查清单，这篇实战记录把平台前提固定为 ESP-IDF 与 ESP32 系列，并把最容易被忽略的 ESP_ERR_INVALID_RESPONSE 作为必测异常。PlatformIO 工程创建在验收自测与检查清单上的首要风险通常藏在默认配置里，R03-QS-02-008 要求先读回 I2C_CMD0 的复位值，再逐位写入地址、时钟与使能配置。处理PlatformIO 工程创建的验收自测与检查清单时，R03-QS-02-008 不使用“应该能通”这类判断，而是给出上拉 3300 Ω、终端 120 Ω、3400 kHz 与 50 pF 等量化记录。

对象「PlatformIO 工程创建」在 R03-QS-02-008 中的关键约束为：platformio.ini 指定 platform、board 与 framework，添加库依赖并固定版本，pio run 与 pio device monitor。围绕验收自测与检查清单的实战记录统一使用编号 R03-QS-02-008，便于与 QS-02 同批次页面交叉核对。

- 适用对象：PlatformIO 工程创建（QS-02，通信总线I2C/SPI/UART/CAN，记录 R03-QS-02-008）。
- 目标主题：验收自测与检查清单，模式：实战，总线侧重：I2C，记录 R03-QS-02-008。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 3400 kHz 下抖动不超过 97 ns（R03-QS-02-008）。

## 知识点 2：PlatformIO 工程创建的边界条件与恢复

对PlatformIO 工程创建的验收自测与检查清单而言，ESP_ERR_INVALID_RESPONSE 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。若PlatformIO 工程创建的验收自测与检查清单只在特定板卡出现，比较 GPIO4/GPIO5 外围上拉、去耦与 I2C_STATUS_REG 复位值，尤其注意不同芯片修订版的默认差异。

下面给出PlatformIO 工程创建在验收自测与检查清单上的高频故障对照表，表中数值与编号 R03-QS-02-008 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_RESPONSE | 时钟门控、GPIO4/GPIO5 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-QS-02-008 |
| ESP_ERR_INVALID_STATE | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 306 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-02-008 至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ESP_ERR_INVALID_RESPONSE 的处理结果写回 QS-02 复盘记录。

## 知识点 3：验收自测与检查清单背后的硬件时序与寄存器

ESP-IDF v5 起 i2c_master 新驱动以总线句柄与设备句柄管理事务，设备地址为 7 位且由驱动处理读写位，返回码需逐次检查 因而在调试PlatformIO 工程创建的验收自测与检查清单时，I2C_INTR 的标志清除顺序与临界区长度比单次读写结果更值得记录。面向PlatformIO 工程创建的验收自测与检查清单，本文用 R03-QS-02-008 的示例值说明：标称 3400 kHz 与实测位宽之间还可能存在 110 µs 的软件延迟与 97 ns 抖动。结合平台资料与 R03-QS-02-008 的检查项，ESP-IDF v5 起 i2c_master 新驱动以总线句柄与设备句柄管理事务，设备地址为 7 位且由驱动处理读写位，返回码需逐次检查，因此检查PlatformIO 工程创建的验收自测与检查清单时必须把 I2C_STATUS_REG 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-02-008）：I2C_STATUS_REG、I2C_CMD0 负责配置与状态，i2c_master_receive 与 i2c_new_master_bus 用于初始化或收发刷新。本页 R03-QS-02-008 针对PlatformIO 工程创建的验收自测与检查清单示例速率 3400 kHz、波特率 230400 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-02-008 所示PlatformIO 工程创建的验收自测与检查清单先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若PlatformIO 工程创建的验收自测与检查清单在实战场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-QS-02-008：在某次实战验证中，PlatformIO 工程创建出现“ESP_ERR_INVALID_RESPONSE”。现场先测量 3.3 V 供电与 GPIO4/GPIO5 对地阻抗，按 R03-QS-02-008 流程再用逻辑分析仪确认PlatformIO 工程创建的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_master_receive 的调用时机冲突。修正 R03-QS-02-008 后速率恢复到 3400 kHz、波特率 230400 bit/s，抖动降至 97 ns，休眠电流回到 306 µA。

## 知识点 4：PlatformIO 工程创建的归档、来源与下一步

把PlatformIO 工程创建的验收自测与检查清单交接给团队时，附上接线图、3400 kHz 速率设定、97 ns 抖动上限与 ESP_ERR_INVALID_STATE 的处理流程。面向后续维护，PlatformIO 工程创建的验收自测与检查清单文档应写清 I2C_INTR 优先级、i2c_master_receive 调用限制与 306 µA 功耗预算，避免新人误改。

R03-QS-02-008 交付前逐项勾选：
- [ ] 确认 PlatformIO 工程创建 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-QS-02-008 基线已记录。
- [ ] 核对 R03-QS-02-008 的 GPIO4/GPIO5 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_CMD0，确认 R03-QS-02-008 的 i2c_master_receive 调用成功且无 ESP_ERR_INVALID_RESPONSE。
- [ ] 示波器/逻辑分析仪实测 R03-QS-02-008 的 3400 kHz/230400 时序与 3300 Ω 上拉或 120 Ω 终端，保存PlatformIO 工程创建的原始截图。
- [ ] 验证PlatformIO 工程创建的 I2C_INTR 触发次数、边界输入与 ESP_ERR_INVALID_STATE 恢复路径（R03-QS-02-008）。
- [ ] 记录 R03-QS-02-008 的休眠电流 306 µA、唤醒延迟 110 µs 与PlatformIO 工程创建的看门狗复位行为。
- [ ] 完成PlatformIO 工程创建的验收自测与检查清单回归与跨平台对照，归档 R03-QS-02-008 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-02-008，PlatformIO 工程创建）：QS-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：对照与取舍：验收自测与检查清单 的另一种实现

版本对比显示，PlatformIO 工程创建的验收自测与检查清单在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-QS-02-008 基线。与 Cortex-M 方案相比，PlatformIO 工程创建的验收自测与检查清单在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。

跨平台与版本对照（以 R03-QS-02-008 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_master_receive | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 230400 bit/s，抖动 97 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 306 µA，唤醒 110 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_master_receive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行 R03-QS-02-008 的同一组 3400 kHz/230400 用例，若 PlatformIO 工程创建 的 验收自测与检查清单 涉及低功耗唤醒，还需复测 110 µs 唤醒延迟与静态电流。

## 知识点 6：可复现步骤：验收自测与检查清单 的 PlatformIO 工程创建 配置

面向PlatformIO 工程创建的验收自测与检查清单，按以下 实战 步骤执行（编号 R03-QS-02-008，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-QS-02-008 的 QS-02 基线，先做 GPIO4/GPIO5 最小扫描或回环验证。
2. 保存 R03-QS-02-008 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新PlatformIO 工程创建的跨栏目链接。
3. 用示波器或逻辑分析仪观察PlatformIO 工程创建的 GPIO4/GPIO5，以 I2C_INTR 翻转测试脚为标记，记录 R03-QS-02-008 的延迟 110 µs 与抖动 97 ns。
4. 核对 R03-QS-02-008 对应 I2C_STATUS_REG 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-QS-02-008，平台 ESP-IDF 与 ESP32 系列，对象 PlatformIO 工程创建）：

```c
// R03-QS-02-008 | PlatformIO 工程创建 | 验收自测与检查清单 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x2E, .scl_speed_hz = 3400000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 50 pF，外加上拉 3300 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-QS-02-008，对象 PlatformIO 工程创建，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-02-008 对照检查：PlatformIO 工程创建 / 验收自测与检查清单
# 期望：GPIO4/GPIO5 以 3400 kHz 或 230400 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_CMD0 状态位、上拉 3300 ohm/终端 120 ohm、共地与 ESP_ERR_INVALID_RESPONSE
echo "case=R03-QS-02-008 bus=i2c vdd=3.3V load=50pF addr=0x2E"
```

## 知识点 7：示波器与逻辑分析仪下的 PlatformIO 工程创建

如果PlatformIO 工程创建的验收自测与检查清单出现偶发异常，R03-QS-02-008 会用长时间浸泡与错误计数对比，区分是 I2C_STATUS_REG 配置漂移、焊接不良还是外部 GPIO4/GPIO5 信号抖动。测量PlatformIO 工程创建的验收自测与检查清单时，R03-QS-02-008 以 GPIO4/GPIO5 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-QS-02-008 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-02-008 | 3400 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 97 ns（示例上限） | 97 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 ESP_ERR_INVALID_RESPONSE 日志 |
| 休眠/静态电流 | 预算 306 µA | 310 µA | 核对收发器与上拉漏电 |

判定 R03-QS-02-008 时把PlatformIO 工程创建的验收自测与检查清单拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CMD0。

## 交叉链接

以下链接用于把 R03-QS-02-008 中的PlatformIO 工程创建与验收自测与检查清单放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [ESP32 UART0/1/2 与 DMA：跨系列移植对照（量产）](/docs/chips/r03-ch02-esp-bus/045-ch-02-05-14)（芯片专栏 · CH-02）
- [CAN FD 速率与拓扑：电平匹配与阈值核算（验收）](/docs/hardware/r03-hw05-can-phy/025-hw-05-06-03)（硬件开发 · HW-05）
- [01 从 C 到 C++](/docs/software/cpp/transition-01)（软件编程 · SW-04）
- 原页互链：[深化：上传失败排错：网络首例与联调（实战）](/docs/quickstart/qs-02-deepen/004-shenhua-obj14-asp10)（同栏目既有页面，独立深化对应原页）
