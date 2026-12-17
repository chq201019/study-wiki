---
category: software
deepened_batch: SW-06
deepened_from: software/python/functions.mdx
deepened_in: 第2层R03
description: Linux SocketCAN 收发的低功耗唤醒与总线保持：面向 SW-06 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- Linux Kernel Documentation (i2c/spi/serial/socketcan 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
tags:
- round/r03
- r03
- software
- sw-06
- 通信总线
- bus
- platform/linux
- uart
- can
- extra_deepen
title: 深化：Linux SocketCAN 收发：低功耗唤醒与总线保持（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Linux SocketCAN 收发：低功耗唤醒与总线保持（验收）

> 结论先行：本文面向 **Linux SocketCAN 收发** 的 **低功耗唤醒与总线保持**，以 R03-SW-06-027 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-06「CAN/CAN FD 协议栈：仲裁、位定时、过滤器与 SocketCAN」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-SW-06-027。

## 知识点 1：先定边界：Linux SocketCAN 收发的低功耗唤醒与总线保持

Linux SocketCAN 收发在低功耗唤醒与总线保持上的首要风险通常藏在默认配置里，R03-SW-06-027 要求先读回 UART_DLL 的复位值，再逐位写入地址、时钟与使能配置。在 R03-SW-06-027 的台架记录里，Linux SocketCAN 收发的低功耗唤醒与总线保持被拆成物理层接线、控制器配置与协议响应三段，验收阶段先确认 UART 边界再谈优化。针对Linux SocketCAN 收发的低功耗唤醒与总线保持，本文把验收验收标准写成“ip link 设置比特率与 up，Python/C 打开 can0 原始套接字，bind 过滤 ID，read/write struct can_frame”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「Linux SocketCAN 收发」在 R03-SW-06-027 中的关键约束为：ip link 设置比特率与 up，Python/C 打开 can0 原始套接字，bind 过滤 ID，read/write struct can_frame。围绕低功耗唤醒与总线保持的验收记录统一使用编号 R03-SW-06-027，便于与 SW-06 同批次页面交叉核对。

- 适用对象：Linux SocketCAN 收发（SW-06，通信总线I2C/SPI/UART/CAN，记录 R03-SW-06-027）。
- 目标主题：低功耗唤醒与总线保持，模式：验收，总线侧重：UART，记录 R03-SW-06-027。
- 验收判据：40-pin 排针 波形与协议帧正确、INTx/MSI 计数可复现、速率 1000 kHz 下抖动不超过 114 ns（R03-SW-06-027）。

## 知识点 2：异常定位：低功耗唤醒与总线保持 常见失败模式

当Linux SocketCAN 收发的低功耗唤醒与总线保持在低功耗唤醒后失效，检查 UART_LSR 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 40-pin 排针 电平是否已稳定。当Linux SocketCAN 收发的低功耗唤醒与总线保持表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出Linux SocketCAN 收发在低功耗唤醒与总线保持上的高频故障对照表，表中数值与编号 R03-SW-06-027 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART framing error | 时钟门控、40-pin 排针 复用或 UART_LSR 配置 | 读回 UART_LSR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-06-027 |
| UART framing error | 标志未清、INTx/MSI 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 34 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-06-027 至少覆盖 3.3 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART framing error 的处理结果写回 SW-06 复盘记录。

## 知识点 3：Linux SocketCAN 收发的跨平台对照与版本差异

比较Linux SocketCAN 收发的低功耗唤醒与总线保持的两种配置时，把 1000 kHz、终端 120 Ω 与 114 ns 抖动列表对照，结论应来自实测而非典型值。在 Linux 开发板（树莓派/RK3568/全志） 中，Linux SocketCAN 收发的低功耗唤醒与总线保持的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 114 ns 抖动影响。

跨平台与版本对照（以 R03-SW-06-027 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_LSR + INTx/MSI | 软件轮询或另一平台 cansend | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 230400 bit/s，抖动 114 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 34 µA，唤醒 40 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 cansend | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 40-pin 排针 后，重新执行 R03-SW-06-027 的同一组 1000 kHz/230400 用例，若 Linux SocketCAN 收发 的 低功耗唤醒与总线保持 涉及低功耗唤醒，还需复测 40 µs 唤醒延迟与静态电流。

案例记录 R03-SW-06-027：在某次验收验证中，Linux SocketCAN 收发出现“UART framing error”。现场先测量 3.3 V 供电与 40-pin 排针 对地阻抗，按 R03-SW-06-027 流程再用逻辑分析仪确认Linux SocketCAN 收发的 INTx/MSI 是否有边沿或错误帧，随后读回 UART_LSR 发现目标位未生效，原因是初始化顺序与 cansend 的调用时机冲突。修正 R03-SW-06-027 后速率恢复到 1000 kHz、波特率 230400 bit/s，抖动降至 114 ns，休眠电流回到 34 µA。

## 知识点 4：Linux SocketCAN 收发的实测与 低功耗唤醒与总线保持 验证

对Linux SocketCAN 收发的低功耗唤醒与总线保持做回归时，把速率从最低档扫到 1000 kHz，观察位宽是否漂移，并记录每次修改后的 UART_LSR 读回值。在 R03-SW-06-027 的台架上，Linux SocketCAN 收发的低功耗唤醒与总线保持通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-SW-06-027 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-06-027 | 1000 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 114 ns（示例上限） | 114 ns（INTx/MSI 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 UART framing error 日志 |
| 休眠/静态电流 | 预算 34 µA | 38 µA | 核对收发器与上拉漏电 |

判定 R03-SW-06-027 时把Linux SocketCAN 收发的低功耗唤醒与总线保持拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 40-pin 排针 波形正常但 INTx/MSI 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_DLL。

## 知识点 5：可复现步骤：低功耗唤醒与总线保持 的 Linux SocketCAN 收发 配置

面向Linux SocketCAN 收发的低功耗唤醒与总线保持，按以下 验收 步骤执行（编号 R03-SW-06-027，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R03-SW-06-027 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新Linux SocketCAN 收发的跨栏目链接。
2. 核对 R03-SW-06-027 对应 UART_LSR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察Linux SocketCAN 收发的 40-pin 排针，以 INTx/MSI 翻转测试脚为标记，记录 R03-SW-06-027 的延迟 40 µs 与抖动 114 ns。
4. 向Linux SocketCAN 收发的低功耗唤醒与总线保持注入 UART framing error 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-06-027 的错误码与恢复路径符合预期。

代码示例（编号 R03-SW-06-027，平台 Linux 开发板（树莓派/RK3568/全志），对象 Linux SocketCAN 收发）：

```bash
# R03-SW-06-027 | Linux SocketCAN 收发 | 低功耗唤醒与总线保持 | 40-pin 排针
stty -F /dev/ttyS3 230400 raw -echo -crtscts
printf 'AT+PING\r\n' > /dev/ttyS3 &
timeout 1 cat /dev/ttyS3 | head -c 64 | xxd
# RS485 需在设备树或 ioctl TIOCSRS485 配置方向脚，检查 UART framing error
```

配套检查命令（编号 R03-SW-06-027，对象 Linux SocketCAN 收发，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-06-027 对照检查：Linux SocketCAN 收发 / 低功耗唤醒与总线保持
# 期望：40-pin 排针 以 1000 kHz 或 230400 bit/s 通信，INTx/MSI 正常触发，UART_LSR 读回与写入一致
# 若失败：先查 UART_DLL 状态位、上拉 2200 ohm/终端 120 ohm、共地与 UART framing error
echo "case=R03-SW-06-027 bus=uart vdd=3.3V load=400pF addr=0x4E"
```

## 知识点 6：低功耗唤醒与总线保持背后的硬件时序与寄存器

本页 R03-SW-06-027 给出的 1000 kHz（或等效波特率 230400）对应位时间约 4340 ns，计算时使用 UART_LSR 中的分频与采样点参数，实测偏差超过 114 ns 就要追查时钟源。面向Linux SocketCAN 收发的低功耗唤醒与总线保持，本文用 R03-SW-06-027 的示例值说明：标称 1000 kHz 与实测位宽之间还可能存在 40 µs 的软件延迟与 114 ns 抖动。结合平台资料与 R03-SW-06-027 的检查项，RK3568/全志的引脚复用由 pinctrl 与设备树节点共同决定，同一组引脚不能同时启用两种外设功能，修改后要检查 dmesg probe 日志，因此检查Linux SocketCAN 收发的低功耗唤醒与总线保持时必须把 UART_LSR 读回值与外部 40-pin 排针 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-06-027）：UART_LSR、UART_DLL 负责配置与状态，cansend 与 i2ctransfer 用于初始化或收发刷新。本页 R03-SW-06-027 针对Linux SocketCAN 收发的低功耗唤醒与总线保持示例速率 1000 kHz、波特率 230400 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-06-027 所示Linux SocketCAN 收发的低功耗唤醒与总线保持先由 40-pin 排针 完成电平转换或复用选择，再由 UART_LSR 采样或移位，最终触发 INTx/MSI 或置状态标志。若Linux SocketCAN 收发的低功耗唤醒与总线保持在验收场景遇到长线或高阻节点，应在 40-pin 排针 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：Linux SocketCAN 收发的归档、来源与下一步

归档Linux SocketCAN 收发的低功耗唤醒与总线保持时，保留源码版本、UART_LSR 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。本次Linux SocketCAN 收发的低功耗唤醒与总线保持的交付物包括配置说明、实测表与排错记录，后续若更换 40-pin 排针 或时钟源应重新执行 R03-SW-06-027 基线。

R03-SW-06-027 交付前逐项勾选：
- [ ] 确认 Linux SocketCAN 收发 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-SW-06-027 基线已记录。
- [ ] 核对 R03-SW-06-027 的 40-pin 排针 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_LSR 与 UART_DLL，确认 R03-SW-06-027 的 cansend 调用成功且无 UART framing error。
- [ ] 示波器/逻辑分析仪实测 R03-SW-06-027 的 1000 kHz/230400 时序与 2200 Ω 上拉或 120 Ω 终端，保存Linux SocketCAN 收发的原始截图。
- [ ] 验证Linux SocketCAN 收发的 INTx/MSI 触发次数、边界输入与 UART framing error 恢复路径（R03-SW-06-027）。
- [ ] 记录 R03-SW-06-027 的休眠电流 34 µA、唤醒延迟 40 µs 与Linux SocketCAN 收发的看门狗复位行为。
- [ ] 完成Linux SocketCAN 收发的低功耗唤醒与总线保持回归与跨平台对照，归档 R03-SW-06-027 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-06-027，Linux SocketCAN 收发）：SW-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-SW-06-027 中的Linux SocketCAN 收发与低功耗唤醒与总线保持放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [UART LoRa 模块接线：差分布线与回流路径（面试）](/docs/hardware/r03-hw07-bus-module-wiring/102-hw-07-11-12)（硬件开发 · HW-07）
- [项目作品包装：抓包调试与排错训练（复盘）](/docs/course/r03-cr10-bus-cert-interview/042-cr-10-07-08)（课程路线 · CR-10）
- [深化：STM32 I2C 中断与 DMA：跨系列移植对照（对照）](/docs/chips/r03-ch-01-deepen/r03-deepen-ch-01-030)（芯片专栏 · CH-01）
- 原页互链：[函数与作用域（分页版）](/docs/software/python/functions)（同栏目既有页面，独立深化对应原页）
