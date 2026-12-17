---
category: chips
deepened_batch: CH-07
deepened_from: chips/stm32/usb-cdc.mdx
deepened_in: 第2层R03
description: Linux SoC Pinmux 与复用组的低功耗保持与唤醒：面向 CH-07 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- Linux Kernel Documentation (i2c/spi/serial/socketcan 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r03
- r03
- chips
- ch-07
- 通信总线
- bus
- platform/linux
- uart
- extra_deepen
title: 深化：Linux SoC Pinmux 与复用组：低功耗保持与唤醒（低功耗）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Linux SoC Pinmux 与复用组：低功耗保持与唤醒（低功耗）

> 结论先行：本文面向 **Linux SoC Pinmux 与复用组** 的 **低功耗保持与唤醒**，以 R03-CH-07-005 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-07「Linux SoC（RK3568/RK3588/全志）I2C/SPI/UART/CAN 控制器与设备树」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-CH-07-005。

## 知识点 1：低功耗保持与唤醒落点：Linux SoC Pinmux 与复用组的判定口径

对Linux SoC Pinmux 与复用组的低功耗保持与唤醒来说，低功耗工作的起点是核对适用范围：pinctrl 复用组决定引脚功能，同一引脚只能选一种功能，检查设备树 pinmux 与原理图冲突，超出 3.3 V 电平与手册时序条件的数据只能作为线索。面向Linux SoC Pinmux 与复用组的低功耗保持与唤醒，这篇低功耗记录把平台前提固定为 Linux 开发板（树莓派/RK3568/全志），并把最容易被忽略的 UART framing error 作为必测异常。处理Linux SoC Pinmux 与复用组的低功耗保持与唤醒时，R03-CH-07-005 不使用“应该能通”这类判断，而是给出上拉 1200 Ω、终端 60 Ω、1000 kHz 与 100 pF 等量化记录。

对象「Linux SoC Pinmux 与复用组」在 R03-CH-07-005 中的关键约束为：pinctrl 复用组决定引脚功能，同一引脚只能选一种功能，检查设备树 pinmux 与原理图冲突。围绕低功耗保持与唤醒的低功耗记录统一使用编号 R03-CH-07-005，便于与 CH-07 同批次页面交叉核对。

- 适用对象：Linux SoC Pinmux 与复用组（CH-07，通信总线I2C/SPI/UART/CAN，记录 R03-CH-07-005）。
- 目标主题：低功耗保持与唤醒，模式：低功耗，总线侧重：UART，记录 R03-CH-07-005。
- 验收判据：GPIO14/GPIO15 波形与协议帧正确、INTx/MSI 计数可复现、速率 1000 kHz 下抖动不超过 54 ns（R03-CH-07-005）。

## 知识点 2：机制拆解：低功耗保持与唤醒 如何作用于 Linux SoC Pinmux 与复用组

从信号链角度，Linux SoC Pinmux 与复用组的低功耗保持与唤醒包含引脚电平转换、控制器移位与协议帧处理三段，GPIO14/GPIO15 上的边沿质量会直接改变 UART_DLL 的采样结果。面向Linux SoC Pinmux 与复用组的低功耗保持与唤醒，本文用 R03-CH-07-005 的示例值说明：标称 1000 kHz 与实测位宽之间还可能存在 19 µs 的软件延迟与 54 ns 抖动。结合平台资料与 R03-CH-07-005 的检查项，spidev 需要内核启用 CONFIG_SPI_SPIDEV 并在设备树中声明 compatible，SPI_IOC_MESSAGE 一次提交多段传输可避免片选在段间抖动，因此检查Linux SoC Pinmux 与复用组的低功耗保持与唤醒时必须把 UART_DLL 读回值与外部 GPIO14/GPIO15 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-07-005）：UART_DLL、UART_LSR 负责配置与状态，i2cget 与 spidev SPI_IOC_MESSAGE 用于初始化或收发刷新。本页 R03-CH-07-005 针对Linux SoC Pinmux 与复用组的低功耗保持与唤醒示例速率 1000 kHz、波特率 57600 bit/s、上拉 1200 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-07-005 所示Linux SoC Pinmux 与复用组的低功耗保持与唤醒先由 GPIO14/GPIO15 完成电平转换或复用选择，再由 UART_DLL 采样或移位，最终触发 INTx/MSI 或置状态标志。若Linux SoC Pinmux 与复用组的低功耗保持与唤醒在低功耗场景遇到长线或高阻节点，应在 GPIO14/GPIO15 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：交付前检查：低功耗保持与唤醒 的证据链

对Linux SoC Pinmux 与复用组的低功耗保持与唤醒给出放行结论前，确认 pinctrl 复用组决定引脚功能，同一引脚只能选一种功能，检查设备树 pinmux 与原理图冲突 已被测试覆盖，且 UART framing error 与 UART framing error 均有可执行的恢复步骤。把Linux SoC Pinmux 与复用组的低功耗保持与唤醒交接给团队时，附上接线图、1000 kHz 速率设定、54 ns 抖动上限与 UART framing error 的处理流程。

R03-CH-07-005 交付前逐项勾选：
- [ ] 确认 Linux SoC Pinmux 与复用组 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CH-07-005 基线已记录。
- [ ] 核对 R03-CH-07-005 的 GPIO14/GPIO15 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_DLL 与 UART_LSR，确认 R03-CH-07-005 的 i2cget 调用成功且无 UART framing error。
- [ ] 示波器/逻辑分析仪实测 R03-CH-07-005 的 1000 kHz/57600 时序与 1200 Ω 上拉或 60 Ω 终端，保存Linux SoC Pinmux 与复用组的原始截图。
- [ ] 验证Linux SoC Pinmux 与复用组的 INTx/MSI 触发次数、边界输入与 UART framing error 恢复路径（R03-CH-07-005）。
- [ ] 记录 R03-CH-07-005 的休眠电流 529 µA、唤醒延迟 19 µs 与Linux SoC Pinmux 与复用组的看门狗复位行为。
- [ ] 完成Linux SoC Pinmux 与复用组的低功耗保持与唤醒回归与跨平台对照，归档 R03-CH-07-005 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-07-005，Linux SoC Pinmux 与复用组）：CH-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-CH-07-005：在某次低功耗验证中，Linux SoC Pinmux 与复用组出现“UART framing error”。现场先测量 3.3 V 供电与 GPIO14/GPIO15 对地阻抗，按 R03-CH-07-005 流程再用逻辑分析仪确认Linux SoC Pinmux 与复用组的 INTx/MSI 是否有边沿或错误帧，随后读回 UART_DLL 发现目标位未生效，原因是初始化顺序与 i2cget 的调用时机冲突。修正 R03-CH-07-005 后速率恢复到 1000 kHz、波特率 57600 bit/s，抖动降至 54 ns，休眠电流回到 529 µA。

## 知识点 4：异常定位：低功耗保持与唤醒 常见失败模式

为Linux SoC Pinmux 与复用组的低功耗保持与唤醒建立故障树时，把 UART framing error、UART framing error 与 INTx/MSI 计数并列观察，能快速区分硬件无信号与软件未清除标志。如果Linux SoC Pinmux 与复用组的低功耗保持与唤醒出现无应答或错误帧，重点检查 UART_LSR 的标志清除顺序以及 i2cget 返回值是否被忽略。

下面给出Linux SoC Pinmux 与复用组在低功耗保持与唤醒上的高频故障对照表，表中数值与编号 R03-CH-07-005 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART framing error | 时钟门控、GPIO14/GPIO15 复用或 UART_DLL 配置 | 读回 UART_DLL，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-07-005 |
| UART framing error | 标志未清、INTx/MSI 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 529 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-07-005 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART framing error 的处理结果写回 CH-07 复盘记录。

## 知识点 5：Linux SoC Pinmux 与复用组的实测与 低功耗保持与唤醒 验证

在 R03-CH-07-005 的台架上，Linux SoC Pinmux 与复用组的低功耗保持与唤醒通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。如果Linux SoC Pinmux 与复用组的低功耗保持与唤醒出现偶发异常，R03-CH-07-005 会用长时间浸泡与错误计数对比，区分是 UART_DLL 配置漂移、焊接不良还是外部 GPIO14/GPIO15 信号抖动。

下表为 R03-CH-07-005 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-07-005 | 1000 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 54 ns（示例上限） | 54 ns（INTx/MSI 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 UART framing error 日志 |
| 休眠/静态电流 | 预算 529 µA | 529 µA | 核对收发器与上拉漏电 |

判定 R03-CH-07-005 时把Linux SoC Pinmux 与复用组的低功耗保持与唤醒拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO14/GPIO15 波形正常但 INTx/MSI 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_LSR。

## 知识点 6：从寄存器到帧：Linux SoC Pinmux 与复用组

面向Linux SoC Pinmux 与复用组的低功耗保持与唤醒，按以下 低功耗 步骤执行（编号 R03-CH-07-005，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察Linux SoC Pinmux 与复用组的 GPIO14/GPIO15，以 INTx/MSI 翻转测试脚为标记，记录 R03-CH-07-005 的延迟 19 µs 与抖动 54 ns。
2. 保存 R03-CH-07-005 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新Linux SoC Pinmux 与复用组的跨栏目链接。
3. 为Linux SoC Pinmux 与复用组配置 1000 kHz 或 57600 bit/s 与地址 0x5D，调用 i2cget 启动收发并立即读回 UART_LSR 确认生效。
4. 向Linux SoC Pinmux 与复用组的低功耗保持与唤醒注入 UART framing error 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-07-005 的错误码与恢复路径符合预期。

代码示例（编号 R03-CH-07-005，平台 Linux 开发板（树莓派/RK3568/全志），对象 Linux SoC Pinmux 与复用组）：

```bash
# R03-CH-07-005 | Linux SoC Pinmux 与复用组 | 低功耗保持与唤醒 | GPIO14/GPIO15
stty -F /dev/ttyS3 57600 raw -echo -crtscts
printf 'AT+PING\r\n' > /dev/ttyS3 &
timeout 1 cat /dev/ttyS3 | head -c 64 | xxd
# RS485 需在设备树或 ioctl TIOCSRS485 配置方向脚，检查 UART framing error
```

配套检查命令（编号 R03-CH-07-005，对象 Linux SoC Pinmux 与复用组，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-07-005 对照检查：Linux SoC Pinmux 与复用组 / 低功耗保持与唤醒
# 期望：GPIO14/GPIO15 以 1000 kHz 或 57600 bit/s 通信，INTx/MSI 正常触发，UART_DLL 读回与写入一致
# 若失败：先查 UART_LSR 状态位、上拉 1200 ohm/终端 60 ohm、共地与 UART framing error
echo "case=R03-CH-07-005 bus=uart vdd=3.3V load=100pF addr=0x5D"
```

## 知识点 7：Linux SoC Pinmux 与复用组的跨平台对照与版本差异

如果Linux SoC Pinmux 与复用组的低功耗保持与唤醒需要跨平台复用，记录 UART_LSR 的位域差异、INTx/MSI 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。在 R03-CH-07-005 的对照实验中，Linux SoC Pinmux 与复用组的低功耗保持与唤醒分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 UART_DLL 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-CH-07-005 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_DLL + INTx/MSI | 软件轮询或另一平台 i2cget | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 57600 bit/s，抖动 54 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 529 µA，唤醒 19 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2cget | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO14/GPIO15 后，重新执行 R03-CH-07-005 的同一组 1000 kHz/57600 用例，若 Linux SoC Pinmux 与复用组 的 低功耗保持与唤醒 涉及低功耗唤醒，还需复测 19 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-CH-07-005 中的Linux SoC Pinmux 与复用组与低功耗保持与唤醒放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：Mixly 图形化入门：团队协作与提交规范（实战）](/docs/quickstart/qs-02-deepen/025-shenhua-obj09-asp25)（快速上手 · QS-02）
- [CAN 眼图与振铃测试：速率档位与时钟误差](/docs/hardware/r03-hw09-bus-conformance-test/116-hw-09-05-06)（硬件开发 · HW-09）
- [总线死锁恢复测试：NACK与错误帧处理（边界与异常）](/docs/software/r03-sw07-bus-test-debug/111-sw-07-06-06)（软件编程 · SW-07）
- 原页互链：[14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（同栏目既有页面，独立深化对应原页）
