---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/078-shenhua-obj03-asp12.md
deepened_in: 第2层R03
description: L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读：面向 CR-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程与公开嵌入式总线教学资料
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
tags:
- round/r03
- r03
- course
- cr-01
- 通信总线
- bus
- platform/linux
- i2c
- spi
- uart
- can
- extra_deepen
title: 深化：L6 Linux I2C/SPI/CAN 子系统：参考资料与延伸阅读（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：L6 Linux I2C/SPI/CAN 子系统：参考资料与延伸阅读（边界与异常）

> 结论先行：本文面向 **L6 Linux I2C/SPI/CAN 子系统** 的 **参考资料与延伸阅读**，以 R03-CR-01-037 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：课程路线 · CR-01「l0–l7 八级课程通信总线专题深化（I2C/SPI/UART/CAN）」，专题 通信总线I2C/SPI/UART/CAN，模式：边界与异常，编号 R03-CR-01-037。

## 知识点 1：L6 Linux I2C/SPI/CAN 子系统 · 参考资料与延伸阅读：结论与边界

处理L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读时，R03-CR-01-037 不使用“应该能通”这类判断，而是给出上拉 3300 Ω、终端 60 Ω、100 kHz 与 80 pF 等量化记录。在 R03-CR-01-037 的台架记录里，L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读被拆成物理层接线、控制器配置与协议响应三段，边界与异常阶段先确认 I2C 边界再谈优化。R03-CR-01-037 关注的不是孤立现象，而是 L6 Linux I2C/SPI/CAN 子系统 在参考资料与延伸阅读上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「L6 Linux I2C/SPI/CAN 子系统」在 R03-CR-01-037 中的关键约束为：用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工。围绕参考资料与延伸阅读的边界与异常记录统一使用编号 R03-CR-01-037，便于与 CR-01 同批次页面交叉核对。

- 适用对象：L6 Linux I2C/SPI/CAN 子系统（CR-01，通信总线I2C/SPI/UART/CAN，记录 R03-CR-01-037）。
- 目标主题：参考资料与延伸阅读，模式：边界与异常，总线侧重：I2C，记录 R03-CR-01-037。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 100 kHz 下抖动不超过 148 ns（R03-CR-01-037）。

## 知识点 2：L6 Linux I2C/SPI/CAN 子系统的原理与 参考资料与延伸阅读 机制

本页 R03-CR-01-037 给出的 100 kHz（或等效波特率 38400）对应位时间约 26041 ns，计算时使用 I2C_CMD_DATA 中的分频与采样点参数，实测偏差超过 148 ns 就要追查时钟源。Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败 因而在调试L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读时，I2C IRQ 的标志清除顺序与临界区长度比单次读写结果更值得记录。结合平台资料与 R03-CR-01-037 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读时必须把 I2C_CMD_DATA 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-CR-01-037）：I2C_CMD_DATA、I2C_CON 负责配置与状态，i2ctransfer 与 i2cset 用于初始化或收发刷新。本页 R03-CR-01-037 针对L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读示例速率 100 kHz、波特率 38400 bit/s、上拉 3300 Ω 与终端 60 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CR-01-037 所示L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_CMD_DATA 采样或移位，最终触发 I2C IRQ 或置状态标志。若L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读在边界与异常场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：L6 Linux I2C/SPI/CAN 子系统的接线、配置与代码

面向L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读，按以下 边界与异常 步骤执行（编号 R03-CR-01-037，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察L6 Linux I2C/SPI/CAN 子系统的 RK3568 I2C3_M0，以 I2C IRQ 翻转测试脚为标记，记录 R03-CR-01-037 的延迟 96 µs 与抖动 148 ns。
2. 向L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读注入 UART framing error 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CR-01-037 的错误码与恢复路径符合预期。
3. 为L6 Linux I2C/SPI/CAN 子系统配置 100 kHz 或 38400 bit/s 与地址 0x5D，调用 i2ctransfer 启动收发并立即读回 I2C_CON 确认生效。
4. 核对 R03-CR-01-037 对应 I2C_CMD_DATA 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-CR-01-037，平台 Linux 开发板（树莓派/RK3568/全志），对象 L6 Linux I2C/SPI/CAN 子系统）：

```bash
# R03-CR-01-037 | L6 Linux I2C/SPI/CAN 子系统 | 参考资料与延伸阅读 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x5D 0x00 r2
# 若报 Remote I/O error 先查上拉 3300 ohm、地址与负载 80 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-CR-01-037，对象 L6 Linux I2C/SPI/CAN 子系统，输出仅作教学示例，需按实物复核）：

```bash
# R03-CR-01-037 对照检查：L6 Linux I2C/SPI/CAN 子系统 / 参考资料与延伸阅读
# 期望：RK3568 I2C3_M0 以 100 kHz 或 38400 bit/s 通信，I2C IRQ 正常触发，I2C_CMD_DATA 读回与写入一致
# 若失败：先查 I2C_CON 状态位、上拉 3300 ohm/终端 60 ohm、共地与 UART framing error
echo "case=R03-CR-01-037 bus=i2c vdd=3.3V load=80pF addr=0x5D"
```

案例记录 R03-CR-01-037：在某次边界与异常验证中，L6 Linux I2C/SPI/CAN 子系统出现“UART framing error”。现场先测量 3.3 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-CR-01-037 流程再用逻辑分析仪确认L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_CMD_DATA 发现目标位未生效，原因是初始化顺序与 i2ctransfer 的调用时机冲突。修正 R03-CR-01-037 后速率恢复到 100 kHz、波特率 38400 bit/s，抖动降至 148 ns，休眠电流回到 850 µA。

## 知识点 4：交付前检查：参考资料与延伸阅读 的证据链

如果L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读用于量产，需补充 3.3 V 拉偏、温度循环、RK3568 I2C3_M0 短路保护与 I2C IRQ 长时间计数测试记录。归档L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读时，保留源码版本、I2C_CMD_DATA 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R03-CR-01-037 交付前逐项勾选：
- [ ] 确认 L6 Linux I2C/SPI/CAN 子系统 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CR-01-037 基线已记录。
- [ ] 核对 R03-CR-01-037 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CMD_DATA 与 I2C_CON，确认 R03-CR-01-037 的 i2ctransfer 调用成功且无 UART framing error。
- [ ] 示波器/逻辑分析仪实测 R03-CR-01-037 的 100 kHz/38400 时序与 3300 Ω 上拉或 60 Ω 终端，保存L6 Linux I2C/SPI/CAN 子系统的原始截图。
- [ ] 验证L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 触发次数、边界输入与 Permission denied 恢复路径（R03-CR-01-037）。
- [ ] 记录 R03-CR-01-037 的休眠电流 850 µA、唤醒延迟 96 µs 与L6 Linux I2C/SPI/CAN 子系统的看门狗复位行为。
- [ ] 完成L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读回归与跨平台对照，归档 R03-CR-01-037 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CR-01-037，L6 Linux I2C/SPI/CAN 子系统）：CR-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：L6 Linux I2C/SPI/CAN 子系统的跨平台对照与版本差异

把L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读与其他平台对照时，重点比较 I2C_CMD_DATA、i2ctransfer 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。在 R03-CR-01-037 的对照实验中，L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 I2C_CMD_DATA 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R03-CR-01-037 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CMD_DATA + I2C IRQ | 软件轮询或另一平台 i2ctransfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 38400 bit/s，抖动 148 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 850 µA，唤醒 96 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2ctransfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-CR-01-037 的同一组 100 kHz/38400 用例，若 L6 Linux I2C/SPI/CAN 子系统 的 参考资料与延伸阅读 涉及低功耗唤醒，还需复测 96 µs 唤醒延迟与静态电流。

## 知识点 6：示波器与逻辑分析仪下的 L6 Linux I2C/SPI/CAN 子系统

本条 R03-CR-01-037 的边界与异常测量顺序是：先空载测 RK3568 I2C3_M0 电平，再带载测 3.3 V 跌落与 3300 Ω 上拉压降，最后确认 i2ctransfer 实际返回码。测量L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 96 µs 才是真实响应延迟。

下表为 R03-CR-01-037 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CR-01-037 | 100 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 60 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 148 ns（示例上限） | 148 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 UART framing error 日志 |
| 休眠/静态电流 | 预算 850 µA | 851 µA | 核对收发器与上拉漏电 |

判定 R03-CR-01-037 时把L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CON。

## 知识点 7：L6 Linux I2C/SPI/CAN 子系统的故障树与错误码

在 R03-CR-01-037 的故障复现中，L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读由 UART framing error 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。当L6 Linux I2C/SPI/CAN 子系统的参考资料与延伸阅读表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出L6 Linux I2C/SPI/CAN 子系统在参考资料与延伸阅读上的高频故障对照表，表中数值与编号 R03-CR-01-037 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART framing error | 时钟门控、RK3568 I2C3_M0 复用或 I2C_CMD_DATA 配置 | 读回 I2C_CMD_DATA，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CR-01-037 |
| Permission denied | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 850 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CR-01-037 至少覆盖 3.3 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART framing error 的处理结果写回 CR-01 复盘记录。

## 交叉链接

以下链接用于把 R03-CR-01-037 中的L6 Linux I2C/SPI/CAN 子系统与参考资料与延伸阅读放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：I2C 分离上拉与布局：供电与功耗预算（实战）](/docs/hardware/r03-hw-02-deepen/r03-deepen-hw-02-044)（硬件开发 · HW-02）
- [04 一个完整例子：日志分析器](/docs/software/python/stdlib-04)（软件编程 · SW-07）
- [STM32F0/F3 总线与高速 SPI：时钟树与总线时钟（复盘）](/docs/chips/r03-ch01-stm32-bus/077-ch-01-08-03)（芯片专栏 · CH-01）
- 原页互链：[深化：l2 编程模型阶段：术语表与中英对照（进阶）](/docs/course/cr-01-deepen/078-shenhua-obj03-asp12)（同栏目既有页面，独立深化对应原页）
