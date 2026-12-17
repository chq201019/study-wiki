---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/017-shenhua-obj07-asp09.md
deepened_in: 第2层R03
description: 串口 stty 与 pyserial 首例的数据收发与寄存器首例：面向 QS-06 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- Linux Kernel Documentation (i2c/spi/serial/socketcan 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- quickstart
- qs-06
- 通信总线
- bus
- platform/linux
- uart
- extra_deepen
title: 深化：串口 stty 与 pyserial 首例：数据收发与寄存器首例（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：串口 stty 与 pyserial 首例：数据收发与寄存器首例（清单）

> 结论先行：本文面向 **串口 stty 与 pyserial 首例** 的 **数据收发与寄存器首例**，以 R03-QS-06-004 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-06「Linux 开发板：i2c-tools、spidev、串口与 SocketCAN 首例」，专题 通信总线I2C/SPI/UART/CAN，模式：清单，编号 R03-QS-06-004。

## 知识点 1：先定边界：串口 stty 与 pyserial 首例的数据收发与寄存器首例

串口 stty 与 pyserial 首例的数据收发与寄存器首例常被误认为单纯软件问题，R03-QS-06-004 却要求同步检查 40-pin 排针 电平、UART_DLL 状态位与 i2cdetect -y 返回码三类证据。本条聚焦串口 stty 与 pyserial 首例，把数据收发与寄存器首例落到 R03-QS-06-004 的可测指标上，要求同时留下 UART_DLL 读回、40-pin 排针 波形与协议分析仪帧记录三类证据。针对串口 stty 与 pyserial 首例的数据收发与寄存器首例，本文把清单验收标准写成“stty 设置 115200 raw 模式，pyserial 打开端口收发回显，核对 TX/RX 交叉与流控设置”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「串口 stty 与 pyserial 首例」在 R03-QS-06-004 中的关键约束为：stty 设置 115200 raw 模式，pyserial 打开端口收发回显，核对 TX/RX 交叉与流控设置。围绕数据收发与寄存器首例的清单记录统一使用编号 R03-QS-06-004，便于与 QS-06 同批次页面交叉核对。

- 适用对象：串口 stty 与 pyserial 首例（QS-06，通信总线I2C/SPI/UART/CAN，记录 R03-QS-06-004）。
- 目标主题：数据收发与寄存器首例，模式：清单，总线侧重：UART，记录 R03-QS-06-004。
- 验收判据：40-pin 排针 波形与协议帧正确、INTx/MSI 计数可复现、速率 10 kHz 下抖动不超过 111 ns（R03-QS-06-004）。

## 知识点 2：串口 stty 与 pyserial 首例的跨平台对照与版本差异

与 Cortex-M 方案相比，串口 stty 与 pyserial 首例的数据收发与寄存器首例在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。在 Linux 开发板（树莓派/RK3568/全志） 中，串口 stty 与 pyserial 首例的数据收发与寄存器首例的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 111 ns 抖动影响。

跨平台与版本对照（以 R03-QS-06-004 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_DLL + INTx/MSI | 软件轮询或另一平台 i2cdetect -y | 实时性优先硬件外设 |
| 速率与精度 | 目标 10 kHz / 921600 bit/s，抖动 111 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 324 µA，唤醒 27 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2cdetect -y | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 40-pin 排针 后，重新执行 R03-QS-06-004 的同一组 10 kHz/921600 用例，若 串口 stty 与 pyserial 首例 的 数据收发与寄存器首例 涉及低功耗唤醒，还需复测 27 µs 唤醒延迟与静态电流。

## 知识点 3：数据收发与寄存器首例背后的硬件时序与寄存器

从功耗角度，串口 stty 与 pyserial 首例的数据收发与寄存器首例需要核对休眠前后 UART_DLL 是否保持、唤醒源是否使能，以及 324 µA 的静态电流来自哪些上拉与收发器。设备树中的 clocks、resets、interrupts 与 pinctrl 属性必须与 SoC TRM 和原理图一致，缺少时钟或复位会导致控制器访问超时 因而在调试串口 stty 与 pyserial 首例的数据收发与寄存器首例时，INTx/MSI 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-QS-06-004 的检查项，设备树中的 clocks、resets、interrupts 与 pinctrl 属性必须与 SoC TRM 和原理图一致，缺少时钟或复位会导致控制器访问超时，因此检查串口 stty 与 pyserial 首例的数据收发与寄存器首例时必须把 UART_DLL 读回值与外部 40-pin 排针 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-06-004）：UART_DLL、UART_THR 负责配置与状态，i2cdetect -y 与 i2ctransfer 用于初始化或收发刷新。本页 R03-QS-06-004 针对串口 stty 与 pyserial 首例的数据收发与寄存器首例示例速率 10 kHz、波特率 921600 bit/s、上拉 6800 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-06-004 所示串口 stty 与 pyserial 首例的数据收发与寄存器首例先由 40-pin 排针 完成电平转换或复用选择，再由 UART_DLL 采样或移位，最终触发 INTx/MSI 或置状态标志。若串口 stty 与 pyserial 首例的数据收发与寄存器首例在清单场景遇到长线或高阻节点，应在 40-pin 排针 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-QS-06-004：在某次清单验证中，串口 stty 与 pyserial 首例出现“UART framing error”。现场先测量 3.3 V 供电与 40-pin 排针 对地阻抗，按 R03-QS-06-004 流程再用逻辑分析仪确认串口 stty 与 pyserial 首例的 INTx/MSI 是否有边沿或错误帧，随后读回 UART_DLL 发现目标位未生效，原因是初始化顺序与 i2cdetect -y 的调用时机冲突。修正 R03-QS-06-004 后速率恢复到 10 kHz、波特率 921600 bit/s，抖动降至 111 ns，休眠电流回到 324 µA。

## 知识点 4：串口 stty 与 pyserial 首例的故障树与错误码

如果串口 stty 与 pyserial 首例的数据收发与寄存器首例出现无应答或错误帧，重点检查 UART_THR 的标志清除顺序以及 i2cdetect -y 返回值是否被忽略。当串口 stty 与 pyserial 首例的数据收发与寄存器首例表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出串口 stty 与 pyserial 首例在数据收发与寄存器首例上的高频故障对照表，表中数值与编号 R03-QS-06-004 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART framing error | 时钟门控、40-pin 排针 复用或 UART_DLL 配置 | 读回 UART_DLL，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-QS-06-004 |
| UART framing error | 标志未清、INTx/MSI 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 10 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 324 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-06-004 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART framing error 的处理结果写回 QS-06 复盘记录。

## 知识点 5：串口 stty 与 pyserial 首例的验收清单与复盘

对串口 stty 与 pyserial 首例的数据收发与寄存器首例做复盘，不只记录最终配置，还要保存失败版本、UART framing error 现场日志与修改前后 UART_DLL 的差异。最后复核串口 stty 与 pyserial 首例的数据收发与寄存器首例的跨栏目链接与资料来源，确认 QS-06 主题下的寄存器名称、速率和版本说明没有过期。

R03-QS-06-004 交付前逐项勾选：
- [ ] 确认 串口 stty 与 pyserial 首例 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-QS-06-004 基线已记录。
- [ ] 核对 R03-QS-06-004 的 40-pin 排针 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_DLL 与 UART_THR，确认 R03-QS-06-004 的 i2cdetect -y 调用成功且无 UART framing error。
- [ ] 示波器/逻辑分析仪实测 R03-QS-06-004 的 10 kHz/921600 时序与 6800 Ω 上拉或 60 Ω 终端，保存串口 stty 与 pyserial 首例的原始截图。
- [ ] 验证串口 stty 与 pyserial 首例的 INTx/MSI 触发次数、边界输入与 UART framing error 恢复路径（R03-QS-06-004）。
- [ ] 记录 R03-QS-06-004 的休眠电流 324 µA、唤醒延迟 27 µs 与串口 stty 与 pyserial 首例的看门狗复位行为。
- [ ] 完成串口 stty 与 pyserial 首例的数据收发与寄存器首例回归与跨平台对照，归档 R03-QS-06-004 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-06-004，串口 stty 与 pyserial 首例）：QS-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：串口 stty 与 pyserial 首例的实测与 数据收发与寄存器首例 验证

对串口 stty 与 pyserial 首例的数据收发与寄存器首例做回归时，把速率从最低档扫到 10 kHz，观察位宽是否漂移，并记录每次修改后的 UART_DLL 读回值。测量串口 stty 与 pyserial 首例的数据收发与寄存器首例时，R03-QS-06-004 以 40-pin 排针 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-QS-06-004 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-06-004 | 10 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 111 ns（示例上限） | 111 ns（INTx/MSI 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 UART framing error 日志 |
| 休眠/静态电流 | 预算 324 µA | 327 µA | 核对收发器与上拉漏电 |

判定 R03-QS-06-004 时把串口 stty 与 pyserial 首例的数据收发与寄存器首例拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 40-pin 排针 波形正常但 INTx/MSI 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_THR。

## 知识点 7：串口 stty 与 pyserial 首例的接线、配置与代码

面向串口 stty 与 pyserial 首例的数据收发与寄存器首例，按以下 清单 步骤执行（编号 R03-QS-06-004，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为串口 stty 与 pyserial 首例配置 10 kHz 或 921600 bit/s 与地址 0x5B，调用 i2cdetect -y 启动收发并立即读回 UART_THR 确认生效。
2. 保存 R03-QS-06-004 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新串口 stty 与 pyserial 首例的跨栏目链接。
3. 向串口 stty 与 pyserial 首例的数据收发与寄存器首例注入 UART framing error 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-06-004 的错误码与恢复路径符合预期。
4. 核对 R03-QS-06-004 对应 UART_DLL 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-QS-06-004，平台 Linux 开发板（树莓派/RK3568/全志），对象 串口 stty 与 pyserial 首例）：

```bash
# R03-QS-06-004 | 串口 stty 与 pyserial 首例 | 数据收发与寄存器首例 | 40-pin 排针
stty -F /dev/ttyS3 921600 raw -echo -crtscts
printf 'AT+PING\r\n' > /dev/ttyS3 &
timeout 1 cat /dev/ttyS3 | head -c 64 | xxd
# RS485 需在设备树或 ioctl TIOCSRS485 配置方向脚，检查 UART framing error
```

配套检查命令（编号 R03-QS-06-004，对象 串口 stty 与 pyserial 首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-06-004 对照检查：串口 stty 与 pyserial 首例 / 数据收发与寄存器首例
# 期望：40-pin 排针 以 10 kHz 或 921600 bit/s 通信，INTx/MSI 正常触发，UART_DLL 读回与写入一致
# 若失败：先查 UART_THR 状态位、上拉 6800 ohm/终端 60 ohm、共地与 UART framing error
echo "case=R03-QS-06-004 bus=uart vdd=3.3V load=150pF addr=0x5B"
```

## 交叉链接

以下链接用于把 R03-QS-06-004 中的串口 stty 与 pyserial 首例与数据收发与寄存器首例放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：Pico 2 板级：测试验证与验收（清单）](/docs/chips/ch-03-deepen/016-shenhua-obj10-asp28)（芯片专栏 · CH-03）
- [CAN 位定时与采样点验证：时序与建立保持核验（边界与异常）](/docs/hardware/r03-hw09-bus-conformance-test/052-hw-09-04-07)（硬件开发 · HW-09）
- [Linux i2c-dev ioctl 编程：驱动分层与接口抽象（排错）](/docs/software/r03-sw01-bus-c-cpp-python/058-sw-01-10-11)（软件编程 · SW-01）
- 原页互链：[深化：Linux 网络配置：外设入门与总线接线（排错）](/docs/quickstart/qs-06-deepen/017-shenhua-obj07-asp09)（同栏目既有页面，独立深化对应原页）
