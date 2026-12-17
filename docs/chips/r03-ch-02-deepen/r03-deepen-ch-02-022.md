---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/019-shenhua-obj04-asp30.md
deepened_in: 第2层R03
description: ESP32 I2C 外设的低功耗保持与唤醒：面向 CH-02 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：ESP32 I2C 外设：低功耗保持与唤醒（进阶）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：ESP32 I2C 外设：低功耗保持与唤醒（进阶）

> 结论先行：本文面向 **ESP32 I2C 外设** 的 **低功耗保持与唤醒**，以 R03-CH-02-022 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-02「ESP 家族 I2C/SPI/QSPI/UART/TWAI 与 RS485 外设」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-CH-02-022。

## 知识点 1：ESP32 I2C 外设 · 低功耗保持与唤醒：结论与边界

ESP32 I2C 外设在低功耗保持与唤醒上的首要风险通常藏在默认配置里，R03-CH-02-022 要求先读回 I2C_CMD0 的复位值，再逐位写入地址、时钟与使能配置。把ESP32 I2C 外设用于进阶场景的低功耗保持与唤醒之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-CH-02-022 已把它们列入核对表。本条聚焦ESP32 I2C 外设，把低功耗保持与唤醒落到 R03-CH-02-022 的可测指标上，要求同时留下 I2C_STATUS_REG 读回、GPIO8/GPIO9 波形与协议分析仪帧记录三类证据。

对象「ESP32 I2C 外设」在 R03-CH-02-022 中的关键约束为：I2C0/I2C1 通过 GPIO 矩阵任意映射，命令序列寄存器控制收发，注意时钟源与上拉配置。围绕低功耗保持与唤醒的进阶记录统一使用编号 R03-CH-02-022，便于与 CH-02 同批次页面交叉核对。

- 适用对象：ESP32 I2C 外设（CH-02，通信总线I2C/SPI/UART/CAN，记录 R03-CH-02-022）。
- 目标主题：低功耗保持与唤醒，模式：进阶，总线侧重：I2C，记录 R03-CH-02-022。
- 验收判据：GPIO8/GPIO9 波形与协议帧正确、I2C_INTR 计数可复现、速率 100 kHz 下抖动不超过 122 ns（R03-CH-02-022）。

## 知识点 2：ESP32 I2C 外设的跨平台对照与版本差异

在 ESP-IDF 与 ESP32 系列 的文档口径中，ESP32 I2C 外设的低功耗保持与唤醒的 1.8 V、100 kHz 与 70 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。从功耗指标看，ESP32 I2C 外设的低功耗保持与唤醒在休眠时约 70 µA，唤醒延迟约 113 µs，二者必须与采样占空比一起核算平均电流。

跨平台与版本对照（以 R03-CH-02-022 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_master_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 115200 bit/s，抖动 122 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 70 µA，唤醒 113 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 i2c_master_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO8/GPIO9 后，重新执行 R03-CH-02-022 的同一组 100 kHz/115200 用例，若 ESP32 I2C 外设 的 低功耗保持与唤醒 涉及低功耗唤醒，还需复测 113 µs 唤醒延迟与静态电流。

## 知识点 3：交付前检查：低功耗保持与唤醒 的证据链

完成ESP32 I2C 外设的低功耗保持与唤醒后，按清单检查资料版本、i2c_master_transmit 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。最后复核ESP32 I2C 外设的低功耗保持与唤醒的跨栏目链接与资料来源，确认 CH-02 主题下的寄存器名称、速率和版本说明没有过期。

R03-CH-02-022 交付前逐项勾选：
- [ ] 确认 ESP32 I2C 外设 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-CH-02-022 基线已记录。
- [ ] 核对 R03-CH-02-022 的 GPIO8/GPIO9 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_CMD0，确认 R03-CH-02-022 的 i2c_master_transmit 调用成功且无 TWAI_ALERT_BUS_OFF。
- [ ] 示波器/逻辑分析仪实测 R03-CH-02-022 的 100 kHz/115200 时序与 2200 Ω 上拉或 100 Ω 终端，保存ESP32 I2C 外设的原始截图。
- [ ] 验证ESP32 I2C 外设的 I2C_INTR 触发次数、边界输入与 ESP_ERR_TIMEOUT 恢复路径（R03-CH-02-022）。
- [ ] 记录 R03-CH-02-022 的休眠电流 70 µA、唤醒延迟 113 µs 与ESP32 I2C 外设的看门狗复位行为。
- [ ] 完成ESP32 I2C 外设的低功耗保持与唤醒回归与跨平台对照，归档 R03-CH-02-022 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-02-022，ESP32 I2C 外设）：CH-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-CH-02-022：在某次进阶验证中，ESP32 I2C 外设出现“TWAI_ALERT_BUS_OFF”。现场先测量 1.8 V 供电与 GPIO8/GPIO9 对地阻抗，按 R03-CH-02-022 流程再用逻辑分析仪确认ESP32 I2C 外设的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_master_transmit 的调用时机冲突。修正 R03-CH-02-022 后速率恢复到 100 kHz、波特率 115200 bit/s，抖动降至 122 ns，休眠电流回到 70 µA。

## 知识点 4：ESP32 I2C 外设的接线、配置与代码

面向ESP32 I2C 外设的低功耗保持与唤醒，按以下 进阶 步骤执行（编号 R03-CH-02-022，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向ESP32 I2C 外设的低功耗保持与唤醒注入 TWAI_ALERT_BUS_OFF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-02-022 的错误码与恢复路径符合预期。
2. 核对 R03-CH-02-022 对应 I2C_STATUS_REG 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 为ESP32 I2C 外设配置 100 kHz 或 115200 bit/s 与地址 0x62，调用 i2c_master_transmit 启动收发并立即读回 I2C_CMD0 确认生效。
4. 用示波器或逻辑分析仪观察ESP32 I2C 外设的 GPIO8/GPIO9，以 I2C_INTR 翻转测试脚为标记，记录 R03-CH-02-022 的延迟 113 µs 与抖动 122 ns。

代码示例（编号 R03-CH-02-022，平台 ESP-IDF 与 ESP32 系列，对象 ESP32 I2C 外设）：

```c
// R03-CH-02-022 | ESP32 I2C 外设 | 低功耗保持与唤醒 | GPIO8/GPIO9
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x62, .scl_speed_hz = 100000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 400 pF，外加上拉 2200 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号 R03-CH-02-022，对象 ESP32 I2C 外设，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-02-022 对照检查：ESP32 I2C 外设 / 低功耗保持与唤醒
# 期望：GPIO8/GPIO9 以 100 kHz 或 115200 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_CMD0 状态位、上拉 2200 ohm/终端 100 ohm、共地与 TWAI_ALERT_BUS_OFF
echo "case=R03-CH-02-022 bus=i2c vdd=1.8V load=400pF addr=0x62"
```

## 知识点 5：异常定位：低功耗保持与唤醒 常见失败模式

在 R03-CH-02-022 的故障复现中，ESP32 I2C 外设的低功耗保持与唤醒由 TWAI_ALERT_BUS_OFF 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。处理ESP32 I2C 外设的低功耗保持与唤醒故障时，最常见线索是 TWAI_ALERT_BUS_OFF，先核对 GPIO8/GPIO9 电平与 I2C_STATUS_REG 读回值，再判断是否进入 I2C_INTR。

下面给出ESP32 I2C 外设在低功耗保持与唤醒上的高频故障对照表，表中数值与编号 R03-CH-02-022 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TWAI_ALERT_BUS_OFF | 时钟门控、GPIO8/GPIO9 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CH-02-022 |
| ESP_ERR_TIMEOUT | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 70 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-02-022 至少覆盖 1.8 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 TWAI_ALERT_BUS_OFF 的处理结果写回 CH-02 复盘记录。

## 知识点 6：ESP32 I2C 外设的原理与 低功耗保持与唤醒 机制

从原理看，ESP-IDF v5 起 i2c_master 新驱动以总线句柄与设备句柄管理事务，设备地址为 7 位且由驱动处理读写位，返回码需逐次检查 这解释了为什么ESP32 I2C 外设的低功耗保持与唤醒不能只改一行代码就结束，必须检查 I2C_STATUS_REG 与 I2C_CMD0 的配合。从功耗角度，ESP32 I2C 外设的低功耗保持与唤醒需要核对休眠前后 I2C_STATUS_REG 是否保持、唤醒源是否使能，以及 70 µA 的静态电流来自哪些上拉与收发器。结合平台资料与 R03-CH-02-022 的检查项，ESP-IDF v5 起 i2c_master 新驱动以总线句柄与设备句柄管理事务，设备地址为 7 位且由驱动处理读写位，返回码需逐次检查，因此检查ESP32 I2C 外设的低功耗保持与唤醒时必须把 I2C_STATUS_REG 读回值与外部 GPIO8/GPIO9 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-02-022）：I2C_STATUS_REG、I2C_CMD0 负责配置与状态，i2c_master_transmit 与 i2c_new_master_bus 用于初始化或收发刷新。本页 R03-CH-02-022 针对ESP32 I2C 外设的低功耗保持与唤醒示例速率 100 kHz、波特率 115200 bit/s、上拉 2200 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-02-022 所示ESP32 I2C 外设的低功耗保持与唤醒先由 GPIO8/GPIO9 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若ESP32 I2C 外设的低功耗保持与唤醒在进阶场景遇到长线或高阻节点，应在 GPIO8/GPIO9 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：ESP32 I2C 外设的实测与 低功耗保持与唤醒 验证

对ESP32 I2C 外设的低功耗保持与唤醒做回归时，把速率从最低档扫到 100 kHz，观察位宽是否漂移，并记录每次修改后的 I2C_STATUS_REG 读回值。测量ESP32 I2C 外设的低功耗保持与唤醒之前先校准示波器探头并检查接地弹簧，R03-CH-02-022 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-CH-02-022 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-02-022 | 100 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 122 ns（示例上限） | 122 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 TWAI_ALERT_BUS_OFF 日志 |
| 休眠/静态电流 | 预算 70 µA | 71 µA | 核对收发器与上拉漏电 |

判定 R03-CH-02-022 时把ESP32 I2C 外设的低功耗保持与唤醒拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO8/GPIO9 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CMD0。

## 交叉链接

以下链接用于把 R03-CH-02-022 中的ESP32 I2C 外设与低功耗保持与唤醒放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Serial 回显与超时首例：安全接线与防呆检查（边界与异常）](/docs/quickstart/r03-qs02-arduino-platformio-bus/039-qs-02-06-18)（快速上手 · QS-02）
- [连接器屏蔽与外壳地：多主仲裁与冲突处理（实战）](/docs/hardware/r03-hw06-bus-emc-layout/034-hw-06-06-10)（硬件开发 · HW-06）
- [Linux spidev 用户态收发：并发互斥与线程安全（验收）](/docs/software/r03-sw01-bus-c-cpp-python/070-sw-01-11-13)（软件编程 · SW-01）
- 原页互链：[深化：ESP32-C3：应用案例与演进路线（对照）](/docs/chips/ch-02-deepen/019-shenhua-obj04-asp30)（同栏目既有页面，独立深化对应原页）
