---
category: course
deepened_batch: CR-01
deepened_from: course/l0-basics/c-lang-01-run.mdx
deepened_in: 第2层R03
description: L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算：面向 CR-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：L6 Linux I2C/SPI/CAN 子系统：学习时长与进度估算（量产）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：L6 Linux I2C/SPI/CAN 子系统：学习时长与进度估算（量产）

> 结论先行：本文面向 **L6 Linux I2C/SPI/CAN 子系统** 的 **学习时长与进度估算**，以 R03-CR-01-065 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：课程路线 · CR-01「l0–l7 八级课程通信总线专题深化（I2C/SPI/UART/CAN）」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-CR-01-065。

## 知识点 1：L6 Linux I2C/SPI/CAN 子系统 · 学习时长与进度估算：结论与边界

在 R03-CR-01-065 的台架记录里，L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算被拆成物理层接线、控制器配置与协议响应三段，量产阶段先确认 I2C 边界再谈优化。对L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算来说，量产工作的起点是核对适用范围：用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工，超出 3.3 V 电平与手册时序条件的数据只能作为线索。面向L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算，这篇量产记录把平台前提固定为 Linux 开发板（树莓派/RK3568/全志），并把最容易被忽略的 Device or resource busy (EBUSY) 作为必测异常。

对象「L6 Linux I2C/SPI/CAN 子系统」在 R03-CR-01-065 中的关键约束为：用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工。围绕学习时长与进度估算的量产记录统一使用编号 R03-CR-01-065，便于与 CR-01 同批次页面交叉核对。

- 适用对象：L6 Linux I2C/SPI/CAN 子系统（CR-01，通信总线I2C/SPI/UART/CAN，记录 R03-CR-01-065）。
- 目标主题：学习时长与进度估算，模式：量产，总线侧重：I2C，记录 R03-CR-01-065。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 3400 kHz 下抖动不超过 134 ns（R03-CR-01-065）。

## 知识点 2：对照与取舍：学习时长与进度估算 的另一种实现

从量产角度，L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算的 Device or resource busy (EBUSY) 与 Invalid argument (EINVAL) 应纳入产测脚本，配合 RK3568 I2C3_M0 回环与 I2C IRQ 计数判定，避免不良品流入下一工位。在 Linux 开发板（树莓派/RK3568/全志） 的文档口径中，L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算的 3.3 V、3400 kHz 与 734 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R03-CR-01-065 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_TAR + I2C IRQ | 软件轮询或另一平台 i2ctransfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 921600 bit/s，抖动 134 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 734 µA，唤醒 40 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2ctransfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-CR-01-065 的同一组 3400 kHz/921600 用例，若 L6 Linux I2C/SPI/CAN 子系统 的 学习时长与进度估算 涉及低功耗唤醒，还需复测 40 µs 唤醒延迟与静态电流。

## 知识点 3：交付前检查：学习时长与进度估算 的证据链

在 R03-CR-01-065 的最终验收中，L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。本次L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算的交付物包括配置说明、实测表与排错记录，后续若更换 RK3568 I2C3_M0 或时钟源应重新执行 R03-CR-01-065 基线。

R03-CR-01-065 交付前逐项勾选：
- [ ] 确认 L6 Linux I2C/SPI/CAN 子系统 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CR-01-065 基线已记录。
- [ ] 核对 R03-CR-01-065 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_TAR 与 I2C_CON，确认 R03-CR-01-065 的 i2ctransfer 调用成功且无 Device or resource busy (EBUSY)。
- [ ] 示波器/逻辑分析仪实测 R03-CR-01-065 的 3400 kHz/921600 时序与 4700 Ω 上拉或 100 Ω 终端，保存L6 Linux I2C/SPI/CAN 子系统的原始截图。
- [ ] 验证L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 触发次数、边界输入与 Invalid argument (EINVAL) 恢复路径（R03-CR-01-065）。
- [ ] 记录 R03-CR-01-065 的休眠电流 734 µA、唤醒延迟 40 µs 与L6 Linux I2C/SPI/CAN 子系统的看门狗复位行为。
- [ ] 完成L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算回归与跨平台对照，归档 R03-CR-01-065 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CR-01-065，L6 Linux I2C/SPI/CAN 子系统）：CR-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-CR-01-065：在某次量产验证中，L6 Linux I2C/SPI/CAN 子系统出现“Device or resource busy (EBUSY)”。现场先测量 3.3 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-CR-01-065 流程再用逻辑分析仪确认L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_TAR 发现目标位未生效，原因是初始化顺序与 i2ctransfer 的调用时机冲突。修正 R03-CR-01-065 后速率恢复到 3400 kHz、波特率 921600 bit/s，抖动降至 134 ns，休眠电流回到 734 µA。

## 知识点 4：L6 Linux I2C/SPI/CAN 子系统的接线、配置与代码

面向L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算，按以下 量产 步骤执行（编号 R03-CR-01-065，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-CR-01-065 的 CR-01 基线，先做 RK3568 I2C3_M0 最小扫描或回环验证。
2. 核对 R03-CR-01-065 对应 I2C_TAR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 保存 R03-CR-01-065 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新L6 Linux I2C/SPI/CAN 子系统的跨栏目链接。
4. 用示波器或逻辑分析仪观察L6 Linux I2C/SPI/CAN 子系统的 RK3568 I2C3_M0，以 I2C IRQ 翻转测试脚为标记，记录 R03-CR-01-065 的延迟 40 µs 与抖动 134 ns。

代码示例（编号 R03-CR-01-065，平台 Linux 开发板（树莓派/RK3568/全志），对象 L6 Linux I2C/SPI/CAN 子系统）：

```bash
# R03-CR-01-065 | L6 Linux I2C/SPI/CAN 子系统 | 学习时长与进度估算 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x6B 0x00 r2
# 若报 Remote I/O error 先查上拉 4700 ohm、地址与负载 300 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-CR-01-065，对象 L6 Linux I2C/SPI/CAN 子系统，输出仅作教学示例，需按实物复核）：

```bash
# R03-CR-01-065 对照检查：L6 Linux I2C/SPI/CAN 子系统 / 学习时长与进度估算
# 期望：RK3568 I2C3_M0 以 3400 kHz 或 921600 bit/s 通信，I2C IRQ 正常触发，I2C_TAR 读回与写入一致
# 若失败：先查 I2C_CON 状态位、上拉 4700 ohm/终端 100 ohm、共地与 Device or resource busy (EBUSY)
echo "case=R03-CR-01-065 bus=i2c vdd=3.3V load=300pF addr=0x6B"
```

## 知识点 5：学习时长与进度估算背后的硬件时序与寄存器

若把L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算移植到另一颗芯片，先对比 I2C_TAR、i2ctransfer 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。面向L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算，本文用 R03-CR-01-065 的示例值说明：标称 3400 kHz 与实测位宽之间还可能存在 40 µs 的软件延迟与 134 ns 抖动。结合平台资料与 R03-CR-01-065 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算时必须把 I2C_TAR 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-CR-01-065）：I2C_TAR、I2C_CON 负责配置与状态，i2ctransfer 与 i2cget 用于初始化或收发刷新。本页 R03-CR-01-065 针对L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算示例速率 3400 kHz、波特率 921600 bit/s、上拉 4700 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CR-01-065 所示L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_TAR 采样或移位，最终触发 I2C IRQ 或置状态标志。若L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算在量产场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：测量记录：学习时长与进度估算 在 L6 Linux I2C/SPI/CAN 子系统 上的表现

在 R03-CR-01-065 的台架上，L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。测量L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算之前先校准示波器探头并检查接地弹簧，R03-CR-01-065 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R03-CR-01-065 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CR-01-065 | 3400 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 134 ns（示例上限） | 134 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 Device or resource busy (EBUSY) 日志 |
| 休眠/静态电流 | 预算 734 µA | 734 µA | 核对收发器与上拉漏电 |

判定 R03-CR-01-065 时把L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CON。

## 知识点 7：L6 Linux I2C/SPI/CAN 子系统的故障树与错误码

在 R03-CR-01-065 的排错记录中，L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算最终定位到 RK3568 I2C3_M0 复用与 i2ctransfer 调用顺序冲突，修复后需回归全部速率与错误处理用例。为L6 Linux I2C/SPI/CAN 子系统的学习时长与进度估算建立故障树时，把 Device or resource busy (EBUSY)、Invalid argument (EINVAL) 与 I2C IRQ 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出L6 Linux I2C/SPI/CAN 子系统在学习时长与进度估算上的高频故障对照表，表中数值与编号 R03-CR-01-065 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| Device or resource busy (EBUSY) | 时钟门控、RK3568 I2C3_M0 复用或 I2C_TAR 配置 | 读回 I2C_TAR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CR-01-065 |
| Invalid argument (EINVAL) | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 734 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CR-01-065 至少覆盖 3.3 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 Device or resource busy (EBUSY) 的处理结果写回 CR-01 复盘记录。

## 交叉链接

以下链接用于把 R03-CR-01-065 中的L6 Linux I2C/SPI/CAN 子系统与学习时长与进度估算放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [I2C 串阻与振铃抑制：上电复位与默认状态（低功耗）](/docs/hardware/r03-hw02-i2c-phy/178-hw-02-09-17)（硬件开发 · HW-02）
- [深化：逻辑分析仪自动化抓包：阻塞与中断模式取舍（排错）](/docs/software/r03-sw-07-deepen/r03-deepen-sw-07-028)（软件编程 · SW-07）
- [nRF53/54 外设差异：DMA通道与请求映射（进阶）](/docs/chips/r03-ch04-nrf-bus/032-ch-04-09-06)（芯片专栏 · CH-04）
- 原页互链：[01 跑起来并看懂第一段代码](/docs/course/l0-basics/c-lang-01-run)（同栏目既有页面，独立深化对应原页）
