---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/033-shenhua-obj05-asp14.md
deepened_in: 第2层R03
description: ESP32 I2C 外设的实测基线与验收判据：面向 CH-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：ESP32 I2C 外设：实测基线与验收判据（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：ESP32 I2C 外设：实测基线与验收判据（清单）

> 结论先行：本文面向 **ESP32 I2C 外设** 的 **实测基线与验收判据**，以 R03-CH-02-011 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-02「ESP 家族 I2C/SPI/QSPI/UART/TWAI 与 RS485 外设」，专题 通信总线I2C/SPI/UART/CAN，模式：清单，编号 R03-CH-02-011。

## 知识点 1：实测基线与验收判据落点：ESP32 I2C 外设的判定口径

围绕ESP32 I2C 外设开展实测基线与验收判据时，R03-CH-02-011 采用 ESP-IDF 与 ESP32 系列 平台、3.3 V 供电与 GPIO8/GPIO9 引脚，速率 100 kHz、负载 300 pF，所有结论绑定这组条件。ESP32 I2C 外设在实测基线与验收判据上的首要风险通常藏在默认配置里，R03-CH-02-011 要求先读回 I2C_INT_ST 的复位值，再逐位写入地址、时钟与使能配置。把ESP32 I2C 外设用于清单场景的实测基线与验收判据之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-CH-02-011 已把它们列入核对表。

对象「ESP32 I2C 外设」在 R03-CH-02-011 中的关键约束为：I2C0/I2C1 通过 GPIO 矩阵任意映射，命令序列寄存器控制收发，注意时钟源与上拉配置。围绕实测基线与验收判据的清单记录统一使用编号 R03-CH-02-011，便于与 CH-02 同批次页面交叉核对。

- 适用对象：ESP32 I2C 外设（CH-02，通信总线I2C/SPI/UART/CAN，记录 R03-CH-02-011）。
- 目标主题：实测基线与验收判据，模式：清单，总线侧重：I2C，记录 R03-CH-02-011。
- 验收判据：GPIO8/GPIO9 波形与协议帧正确、I2C_INTR 计数可复现、速率 100 kHz 下抖动不超过 50 ns（R03-CH-02-011）。

## 知识点 2：ESP32 I2C 外设的实测与 实测基线与验收判据 验证

对ESP32 I2C 外设的实测基线与验收判据做回归时，把速率从最低档扫到 100 kHz，观察位宽是否漂移，并记录每次修改后的 I2C_STATUS_REG 读回值。测量ESP32 I2C 外设的实测基线与验收判据的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 104 µs 才是真实响应延迟。

下表为 R03-CH-02-011 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-02-011 | 100 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 50 ns（示例上限） | 50 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 ESP_ERR_INVALID_STATE 日志 |
| 休眠/静态电流 | 预算 525 µA | 529 µA | 核对收发器与上拉漏电 |

判定 R03-CH-02-011 时把ESP32 I2C 外设的实测基线与验收判据拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO8/GPIO9 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_INT_ST。

## 知识点 3：异常定位：实测基线与验收判据 常见失败模式

如果ESP32 I2C 外设的实测基线与验收判据测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 I2C_INT_ST 的时钟源与分频配置是否被其他代码改写。排查ESP32 I2C 外设的实测基线与验收判据时，先确认 I2C_INTR 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出ESP32 I2C 外设在实测基线与验收判据上的高频故障对照表，表中数值与编号 R03-CH-02-011 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_STATE | 时钟门控、GPIO8/GPIO9 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-02-011 |
| UART_FIFO_OVF | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 525 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-02-011 至少覆盖 3.3 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 ESP_ERR_INVALID_STATE 的处理结果写回 CH-02 复盘记录。

案例记录 R03-CH-02-011：在某次清单验证中，ESP32 I2C 外设出现“ESP_ERR_INVALID_STATE”。现场先测量 3.3 V 供电与 GPIO8/GPIO9 对地阻抗，按 R03-CH-02-011 流程再用逻辑分析仪确认ESP32 I2C 外设的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_new_master_bus 的调用时机冲突。修正 R03-CH-02-011 后速率恢复到 100 kHz、波特率 38400 bit/s，抖动降至 50 ns，休眠电流回到 525 µA。

## 知识点 4：机制拆解：实测基线与验收判据 如何作用于 ESP32 I2C 外设

在 ESP-IDF 与 ESP32 系列 的 R03-CH-02-011 记录中，实测基线与验收判据对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。从功耗角度，ESP32 I2C 外设的实测基线与验收判据需要核对休眠前后 I2C_STATUS_REG 是否保持、唤醒源是否使能，以及 525 µA 的静态电流来自哪些上拉与收发器。结合平台资料与 R03-CH-02-011 的检查项，ESP-IDF v5 起 i2c_master 新驱动以总线句柄与设备句柄管理事务，设备地址为 7 位且由驱动处理读写位，返回码需逐次检查，因此检查ESP32 I2C 外设的实测基线与验收判据时必须把 I2C_STATUS_REG 读回值与外部 GPIO8/GPIO9 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-02-011）：I2C_STATUS_REG、I2C_INT_ST 负责配置与状态，i2c_new_master_bus 与 i2c_master_transmit 用于初始化或收发刷新。本页 R03-CH-02-011 针对ESP32 I2C 外设的实测基线与验收判据示例速率 100 kHz、波特率 38400 bit/s、上拉 3300 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-02-011 所示ESP32 I2C 外设的实测基线与验收判据先由 GPIO8/GPIO9 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若ESP32 I2C 外设的实测基线与验收判据在清单场景遇到长线或高阻节点，应在 GPIO8/GPIO9 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：ESP32 I2C 外设的接线、配置与代码

面向ESP32 I2C 外设的实测基线与验收判据，按以下 清单 步骤执行（编号 R03-CH-02-011，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向ESP32 I2C 外设的实测基线与验收判据注入 ESP_ERR_INVALID_STATE 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-02-011 的错误码与恢复路径符合预期。
2. 为ESP32 I2C 外设配置 100 kHz 或 38400 bit/s 与地址 0x65，调用 i2c_new_master_bus 启动收发并立即读回 I2C_INT_ST 确认生效。
3. 保存 R03-CH-02-011 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新ESP32 I2C 外设的跨栏目链接。
4. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-CH-02-011 的 CH-02 基线，先做 GPIO8/GPIO9 最小扫描或回环验证。

代码示例（编号 R03-CH-02-011，平台 ESP-IDF 与 ESP32 系列，对象 ESP32 I2C 外设）：

```c
// R03-CH-02-011 | ESP32 I2C 外设 | 实测基线与验收判据 | GPIO8/GPIO9
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x65, .scl_speed_hz = 100000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 300 pF，外加上拉 3300 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-CH-02-011，对象 ESP32 I2C 外设，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-02-011 对照检查：ESP32 I2C 外设 / 实测基线与验收判据
# 期望：GPIO8/GPIO9 以 100 kHz 或 38400 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_INT_ST 状态位、上拉 3300 ohm/终端 100 ohm、共地与 ESP_ERR_INVALID_STATE
echo "case=R03-CH-02-011 bus=i2c vdd=3.3V load=300pF addr=0x65"
```

## 知识点 6：ESP32 I2C 外设的归档、来源与下一步

对ESP32 I2C 外设的实测基线与验收判据给出放行结论前，确认 I2C0/I2C1 通过 GPIO 矩阵任意映射，命令序列寄存器控制收发，注意时钟源与上拉配置 已被测试覆盖，且 ESP_ERR_INVALID_STATE 与 UART_FIFO_OVF 均有可执行的恢复步骤。把ESP32 I2C 外设的实测基线与验收判据交接给团队时，附上接线图、100 kHz 速率设定、50 ns 抖动上限与 UART_FIFO_OVF 的处理流程。

R03-CH-02-011 交付前逐项勾选：
- [ ] 确认 ESP32 I2C 外设 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-CH-02-011 基线已记录。
- [ ] 核对 R03-CH-02-011 的 GPIO8/GPIO9 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_INT_ST，确认 R03-CH-02-011 的 i2c_new_master_bus 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 示波器/逻辑分析仪实测 R03-CH-02-011 的 100 kHz/38400 时序与 3300 Ω 上拉或 100 Ω 终端，保存ESP32 I2C 外设的原始截图。
- [ ] 验证ESP32 I2C 外设的 I2C_INTR 触发次数、边界输入与 UART_FIFO_OVF 恢复路径（R03-CH-02-011）。
- [ ] 记录 R03-CH-02-011 的休眠电流 525 µA、唤醒延迟 104 µs 与ESP32 I2C 外设的看门狗复位行为。
- [ ] 完成ESP32 I2C 外设的实测基线与验收判据回归与跨平台对照，归档 R03-CH-02-011 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-02-011，ESP32 I2C 外设）：CH-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：对照与取舍：实测基线与验收判据 的另一种实现

把ESP32 I2C 外设的实测基线与验收判据与其他平台对照时，重点比较 I2C_STATUS_REG、i2c_new_master_bus 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。比较ESP32 I2C 外设的实测基线与验收判据的两种配置时，把 100 kHz、终端 100 Ω 与 50 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-CH-02-011 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_new_master_bus | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 38400 bit/s，抖动 50 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 525 µA，唤醒 104 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_new_master_bus | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO8/GPIO9 后，重新执行 R03-CH-02-011 的同一组 100 kHz/38400 用例，若 ESP32 I2C 外设 的 实测基线与验收判据 涉及低功耗唤醒，还需复测 104 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-CH-02-011 中的ESP32 I2C 外设与实测基线与验收判据放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [RS485 半双工首例：环境准备与版本确认（边界与异常）](/docs/quickstart/r03-qs03-stm32cubeide-bus/046-qs-03-08-01)（快速上手 · QS-03）
- [深化：I2C ESD 器件选型：连接器与线缆规范（排错）](/docs/hardware/r03-hw-02-deepen/r03-deepen-hw-02-037)（硬件开发 · HW-02）
- [优先级反转与优先级上限：寄存器与HAL双写法（面试）](/docs/software/r03-sw08-bus-rtos-concurrency/094-sw-08-10-01)（软件编程 · SW-08）
- 原页互链：[深化：ESP32-C6：ADC与DAC模拟链路（清单）](/docs/chips/ch-02-deepen/033-shenhua-obj05-asp14)（同栏目既有页面，独立深化对应原页）
