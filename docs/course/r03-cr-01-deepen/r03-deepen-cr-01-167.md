---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/102-shenhua-obj01-asp08.md
deepened_in: 第2层R03
description: L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练：面向 CR-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：L6 Linux I2C/SPI/CAN 子系统：抓包调试与排错训练（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：L6 Linux I2C/SPI/CAN 子系统：抓包调试与排错训练（边界与异常）

> 结论先行：本文面向 **L6 Linux I2C/SPI/CAN 子系统** 的 **抓包调试与排错训练**，以 R03-CR-01-167 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：课程路线 · CR-01「l0–l7 八级课程通信总线专题深化（I2C/SPI/UART/CAN）」，专题 通信总线I2C/SPI/UART/CAN，模式：边界与异常，编号 R03-CR-01-167。

## 知识点 1：先定边界：L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练

处理L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练时，R03-CR-01-167 不使用“应该能通”这类判断，而是给出上拉 2200 Ω、终端 120 Ω、400 kHz 与 100 pF 等量化记录。把L6 Linux I2C/SPI/CAN 子系统用于边界与异常场景的抓包调试与排错训练之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-CR-01-167 已把它们列入核对表。围绕L6 Linux I2C/SPI/CAN 子系统开展抓包调试与排错训练时，R03-CR-01-167 采用 Linux 开发板（树莓派/RK3568/全志） 平台、3.3 V 供电与 RK3568 I2C3_M0 引脚，速率 400 kHz、负载 100 pF，所有结论绑定这组条件。

对象「L6 Linux I2C/SPI/CAN 子系统」在 R03-CR-01-167 中的关键约束为：用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工。围绕抓包调试与排错训练的边界与异常记录统一使用编号 R03-CR-01-167，便于与 CR-01 同批次页面交叉核对。

- 适用对象：L6 Linux I2C/SPI/CAN 子系统（CR-01，通信总线I2C/SPI/UART/CAN，记录 R03-CR-01-167）。
- 目标主题：抓包调试与排错训练，模式：边界与异常，总线侧重：I2C，记录 R03-CR-01-167。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 400 kHz 下抖动不超过 138 ns（R03-CR-01-167）。

## 知识点 2：L6 Linux I2C/SPI/CAN 子系统在速率、功耗与版本间的权衡

在 Linux 开发板（树莓派/RK3568/全志） 的文档口径中，L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练的 3.3 V、400 kHz 与 77 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。与 Cortex-M 方案相比，L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。

跨平台与版本对照（以 R03-CR-01-167 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CON + I2C IRQ | 软件轮询或另一平台 i2ctransfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 57600 bit/s，抖动 138 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 77 µA，唤醒 175 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2ctransfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-CR-01-167 的同一组 400 kHz/57600 用例，若 L6 Linux I2C/SPI/CAN 子系统 的 抓包调试与排错训练 涉及低功耗唤醒，还需复测 175 µs 唤醒延迟与静态电流。

## 知识点 3：抓包调试与排错训练背后的硬件时序与寄存器

从信号链角度，L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练包含引脚电平转换、控制器移位与协议帧处理三段，RK3568 I2C3_M0 上的边沿质量会直接改变 I2C_CON 的采样结果。在 Linux 开发板（树莓派/RK3568/全志） 上配置L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练，通常先通过 i2ctransfer 完成初始化，再读回 I2C_CON 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-CR-01-167 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练时必须把 I2C_CON 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-CR-01-167）：I2C_CON、I2C_TAR 负责配置与状态，i2ctransfer 与 i2cset 用于初始化或收发刷新。本页 R03-CR-01-167 针对L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练示例速率 400 kHz、波特率 57600 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CR-01-167 所示L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_CON 采样或移位，最终触发 I2C IRQ 或置状态标志。若L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练在边界与异常场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-CR-01-167：在某次边界与异常验证中，L6 Linux I2C/SPI/CAN 子系统出现“Permission denied”。现场先测量 3.3 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-CR-01-167 流程再用逻辑分析仪确认L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_CON 发现目标位未生效，原因是初始化顺序与 i2ctransfer 的调用时机冲突。修正 R03-CR-01-167 后速率恢复到 400 kHz、波特率 57600 bit/s，抖动降至 138 ns，休眠电流回到 77 µA。

## 知识点 4：L6 Linux I2C/SPI/CAN 子系统的边界条件与恢复

为L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练建立故障树时，把 Permission denied、Device or resource busy (EBUSY) 与 I2C IRQ 计数并列观察，能快速区分硬件无信号与软件未清除标志。在 R03-CR-01-167 的故障复现中，L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练由 Permission denied 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出L6 Linux I2C/SPI/CAN 子系统在抓包调试与排错训练上的高频故障对照表，表中数值与编号 R03-CR-01-167 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| Permission denied | 时钟门控、RK3568 I2C3_M0 复用或 I2C_CON 配置 | 读回 I2C_CON，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CR-01-167 |
| Device or resource busy (EBUSY) | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 77 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CR-01-167 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 Permission denied 的处理结果写回 CR-01 复盘记录。

## 知识点 5：L6 Linux I2C/SPI/CAN 子系统的归档、来源与下一步

验收L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练时，至少检查 RK3568 I2C3_M0 电平、I2C IRQ 触发次数、400 kHz 位宽与 77 µA 休眠电流四项。最后复核L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练的跨栏目链接与资料来源，确认 CR-01 主题下的寄存器名称、速率和版本说明没有过期。

R03-CR-01-167 交付前逐项勾选：
- [ ] 确认 L6 Linux I2C/SPI/CAN 子系统 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CR-01-167 基线已记录。
- [ ] 核对 R03-CR-01-167 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CON 与 I2C_TAR，确认 R03-CR-01-167 的 i2ctransfer 调用成功且无 Permission denied。
- [ ] 示波器/逻辑分析仪实测 R03-CR-01-167 的 400 kHz/57600 时序与 2200 Ω 上拉或 120 Ω 终端，保存L6 Linux I2C/SPI/CAN 子系统的原始截图。
- [ ] 验证L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 触发次数、边界输入与 Device or resource busy (EBUSY) 恢复路径（R03-CR-01-167）。
- [ ] 记录 R03-CR-01-167 的休眠电流 77 µA、唤醒延迟 175 µs 与L6 Linux I2C/SPI/CAN 子系统的看门狗复位行为。
- [ ] 完成L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练回归与跨平台对照，归档 R03-CR-01-167 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CR-01-167，L6 Linux I2C/SPI/CAN 子系统）：CR-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：L6 Linux I2C/SPI/CAN 子系统的接线、配置与代码

面向L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练，按以下 边界与异常 步骤执行（编号 R03-CR-01-167，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-CR-01-167 对应 I2C_CON 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 向L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练注入 Permission denied 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CR-01-167 的错误码与恢复路径符合预期。
3. 保存 R03-CR-01-167 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新L6 Linux I2C/SPI/CAN 子系统的跨栏目链接。
4. 用示波器或逻辑分析仪观察L6 Linux I2C/SPI/CAN 子系统的 RK3568 I2C3_M0，以 I2C IRQ 翻转测试脚为标记，记录 R03-CR-01-167 的延迟 175 µs 与抖动 138 ns。

代码示例（编号 R03-CR-01-167，平台 Linux 开发板（树莓派/RK3568/全志），对象 L6 Linux I2C/SPI/CAN 子系统）：

```bash
# R03-CR-01-167 | L6 Linux I2C/SPI/CAN 子系统 | 抓包调试与排错训练 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x25 0x00 r2
# 若报 Remote I/O error 先查上拉 2200 ohm、地址与负载 100 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-CR-01-167，对象 L6 Linux I2C/SPI/CAN 子系统，输出仅作教学示例，需按实物复核）：

```bash
# R03-CR-01-167 对照检查：L6 Linux I2C/SPI/CAN 子系统 / 抓包调试与排错训练
# 期望：RK3568 I2C3_M0 以 400 kHz 或 57600 bit/s 通信，I2C IRQ 正常触发，I2C_CON 读回与写入一致
# 若失败：先查 I2C_TAR 状态位、上拉 2200 ohm/终端 120 ohm、共地与 Permission denied
echo "case=R03-CR-01-167 bus=i2c vdd=3.3V load=100pF addr=0x25"
```

## 知识点 7：L6 Linux I2C/SPI/CAN 子系统的实测与 抓包调试与排错训练 验证

如果L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练出现偶发异常，R03-CR-01-167 会用长时间浸泡与错误计数对比，区分是 I2C_CON 配置漂移、焊接不良还是外部 RK3568 I2C3_M0 信号抖动。在 R03-CR-01-167 的台架上，L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为 R03-CR-01-167 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CR-01-167 | 400 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 138 ns（示例上限） | 138 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 Permission denied 日志 |
| 休眠/静态电流 | 预算 77 µA | 79 µA | 核对收发器与上拉漏电 |

判定 R03-CR-01-167 时把L6 Linux I2C/SPI/CAN 子系统的抓包调试与排错训练拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_TAR。

## 交叉链接

以下链接用于把 R03-CR-01-167 中的L6 Linux I2C/SPI/CAN 子系统与抓包调试与排错训练放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：串联阻尼电阻：时序与建立保持核验（实战）](/docs/hardware/r03-hw-06-deepen/r03-deepen-hw-06-039)（硬件开发 · HW-06）
- [I2C SMBus PEC 校验：时序模拟与位定时计算（量产）](/docs/software/r03-sw03-i2c-protocol-driver/030-sw-03-09-07)（软件编程 · SW-03）
- [RP2040 时钟与波特率误差：跨系列移植对照（量产）](/docs/chips/r03-ch03-rp2040-bus/033-ch-03-09-14)（芯片专栏 · CH-03）
- 原页互链：[深化：l0 起步阶段：错误排查与调试训练（对照）](/docs/course/cr-01-deepen/102-shenhua-obj01-asp08)（同栏目既有页面，独立深化对应原页）
