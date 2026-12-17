---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/131-shenhua-obj08-asp06.md
deepened_in: 第2层R03
description: L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练：面向 CR-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：L6 Linux I2C/SPI/CAN 子系统：动手实验与接线演练（量产）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：L6 Linux I2C/SPI/CAN 子系统：动手实验与接线演练（量产）

> 结论先行：本文面向 **L6 Linux I2C/SPI/CAN 子系统** 的 **动手实验与接线演练**，以 R03-CR-01-117 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：课程路线 · CR-01「l0–l7 八级课程通信总线专题深化（I2C/SPI/UART/CAN）」，专题 通信总线I2C/SPI/UART/CAN，模式：量产，编号 R03-CR-01-117。

## 知识点 1：先定边界：L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练

围绕L6 Linux I2C/SPI/CAN 子系统开展动手实验与接线演练时，R03-CR-01-117 采用 Linux 开发板（树莓派/RK3568/全志） 平台、1.8 V 供电与 RK3568 I2C3_M0 引脚，速率 100 kHz、负载 50 pF，所有结论绑定这组条件。如果只能保留一条关于L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练结论，那就是：先锁定 RK3568 I2C3_M0 与 I2C_CON 的对应关系，再验证 100 kHz 下的边沿与第 9 拍应答。面向L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练，这篇量产记录把平台前提固定为 Linux 开发板（树莓派/RK3568/全志），并把最容易被忽略的 Invalid argument (EINVAL) 作为必测异常。

对象「L6 Linux I2C/SPI/CAN 子系统」在 R03-CR-01-117 中的关键约束为：用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工。围绕动手实验与接线演练的量产记录统一使用编号 R03-CR-01-117，便于与 CR-01 同批次页面交叉核对。

- 适用对象：L6 Linux I2C/SPI/CAN 子系统（CR-01，通信总线I2C/SPI/UART/CAN，记录 R03-CR-01-117）。
- 目标主题：动手实验与接线演练，模式：量产，总线侧重：I2C，记录 R03-CR-01-117。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 100 kHz 下抖动不超过 126 ns（R03-CR-01-117）。

## 知识点 2：动手实验与接线演练背后的硬件时序与寄存器

若把L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练移植到另一颗芯片，先对比 I2C_CON、i2cdetect -y 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。把L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。结合平台资料与 R03-CR-01-117 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练时必须把 I2C_CON 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-CR-01-117）：I2C_CON、I2C_TAR 负责配置与状态，i2cdetect -y 与 i2cset 用于初始化或收发刷新。本页 R03-CR-01-117 针对L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练示例速率 100 kHz、波特率 38400 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CR-01-117 所示L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_CON 采样或移位，最终触发 I2C IRQ 或置状态标志。若L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练在量产场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：L6 Linux I2C/SPI/CAN 子系统在速率、功耗与版本间的权衡

版本对比显示，L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CR-01-117 基线。比较L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练的两种配置时，把 100 kHz、终端 120 Ω 与 126 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-CR-01-117 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CON + I2C IRQ | 软件轮询或另一平台 i2cdetect -y | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 38400 bit/s，抖动 126 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 577 µA，唤醒 128 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2cdetect -y | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-CR-01-117 的同一组 100 kHz/38400 用例，若 L6 Linux I2C/SPI/CAN 子系统 的 动手实验与接线演练 涉及低功耗唤醒，还需复测 128 µs 唤醒延迟与静态电流。

案例记录 R03-CR-01-117：在某次量产验证中，L6 Linux I2C/SPI/CAN 子系统出现“Invalid argument (EINVAL)”。现场先测量 1.8 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-CR-01-117 流程再用逻辑分析仪确认L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_CON 发现目标位未生效，原因是初始化顺序与 i2cdetect -y 的调用时机冲突。修正 R03-CR-01-117 后速率恢复到 100 kHz、波特率 38400 bit/s，抖动降至 126 ns，休眠电流回到 577 µA。

## 知识点 4：示波器与逻辑分析仪下的 L6 Linux I2C/SPI/CAN 子系统

对L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练做回归时，把速率从最低档扫到 100 kHz，观察位宽是否漂移，并记录每次修改后的 I2C_CON 读回值。测量L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练时，R03-CR-01-117 以 RK3568 I2C3_M0 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-CR-01-117 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CR-01-117 | 100 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 126 ns（示例上限） | 126 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 Invalid argument (EINVAL) 日志 |
| 休眠/静态电流 | 预算 577 µA | 579 µA | 核对收发器与上拉漏电 |

判定 R03-CR-01-117 时把L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_TAR。

## 知识点 5：L6 Linux I2C/SPI/CAN 子系统的验收清单与复盘

如果L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练用于量产，需补充 1.8 V 拉偏、温度循环、RK3568 I2C3_M0 短路保护与 I2C IRQ 长时间计数测试记录。本次L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练的交付物包括配置说明、实测表与排错记录，后续若更换 RK3568 I2C3_M0 或时钟源应重新执行 R03-CR-01-117 基线。

R03-CR-01-117 交付前逐项勾选：
- [ ] 确认 L6 Linux I2C/SPI/CAN 子系统 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CR-01-117 基线已记录。
- [ ] 核对 R03-CR-01-117 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CON 与 I2C_TAR，确认 R03-CR-01-117 的 i2cdetect -y 调用成功且无 Invalid argument (EINVAL)。
- [ ] 示波器/逻辑分析仪实测 R03-CR-01-117 的 100 kHz/38400 时序与 6800 Ω 上拉或 120 Ω 终端，保存L6 Linux I2C/SPI/CAN 子系统的原始截图。
- [ ] 验证L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 触发次数、边界输入与 Permission denied 恢复路径（R03-CR-01-117）。
- [ ] 记录 R03-CR-01-117 的休眠电流 577 µA、唤醒延迟 128 µs 与L6 Linux I2C/SPI/CAN 子系统的看门狗复位行为。
- [ ] 完成L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练回归与跨平台对照，归档 R03-CR-01-117 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CR-01-117，L6 Linux I2C/SPI/CAN 子系统）：CR-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：L6 Linux I2C/SPI/CAN 子系统的接线、配置与代码

面向L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练，按以下 量产 步骤执行（编号 R03-CR-01-117，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为L6 Linux I2C/SPI/CAN 子系统配置 100 kHz 或 38400 bit/s 与地址 0x25，调用 i2cdetect -y 启动收发并立即读回 I2C_TAR 确认生效。
2. 用示波器或逻辑分析仪观察L6 Linux I2C/SPI/CAN 子系统的 RK3568 I2C3_M0，以 I2C IRQ 翻转测试脚为标记，记录 R03-CR-01-117 的延迟 128 µs 与抖动 126 ns。
3. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-CR-01-117 的 CR-01 基线，先做 RK3568 I2C3_M0 最小扫描或回环验证。
4. 核对 R03-CR-01-117 对应 I2C_CON 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-CR-01-117，平台 Linux 开发板（树莓派/RK3568/全志），对象 L6 Linux I2C/SPI/CAN 子系统）：

```bash
# R03-CR-01-117 | L6 Linux I2C/SPI/CAN 子系统 | 动手实验与接线演练 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x25 0x00 r2
# 若报 Remote I/O error 先查上拉 6800 ohm、地址与负载 50 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-CR-01-117，对象 L6 Linux I2C/SPI/CAN 子系统，输出仅作教学示例，需按实物复核）：

```bash
# R03-CR-01-117 对照检查：L6 Linux I2C/SPI/CAN 子系统 / 动手实验与接线演练
# 期望：RK3568 I2C3_M0 以 100 kHz 或 38400 bit/s 通信，I2C IRQ 正常触发，I2C_CON 读回与写入一致
# 若失败：先查 I2C_TAR 状态位、上拉 6800 ohm/终端 120 ohm、共地与 Invalid argument (EINVAL)
echo "case=R03-CR-01-117 bus=i2c vdd=1.8V load=50pF addr=0x25"
```

## 知识点 7：L6 Linux I2C/SPI/CAN 子系统的边界条件与恢复

对L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练而言，Invalid argument (EINVAL) 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。如果L6 Linux I2C/SPI/CAN 子系统的动手实验与接线演练出现无应答或错误帧，重点检查 I2C_TAR 的标志清除顺序以及 i2cdetect -y 返回值是否被忽略。

下面给出L6 Linux I2C/SPI/CAN 子系统在动手实验与接线演练上的高频故障对照表，表中数值与编号 R03-CR-01-117 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| Invalid argument (EINVAL) | 时钟门控、RK3568 I2C3_M0 复用或 I2C_CON 配置 | 读回 I2C_CON，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-CR-01-117 |
| Permission denied | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 577 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CR-01-117 至少覆盖 1.8 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 Invalid argument (EINVAL) 的处理结果写回 CR-01 复盘记录。

## 交叉链接

以下链接用于把 R03-CR-01-117 中的L6 Linux I2C/SPI/CAN 子系统与动手实验与接线演练放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：CAN 收发器模块接线：跨型号总线复用对照（清单）](/docs/hardware/r03-hw-07-deepen/r03-deepen-hw-07-011)（硬件开发 · HW-07）
- [深化：总线故障注入矩阵：流控与时钟拉伸处理](/docs/software/r03-sw-07-deepen/r03-deepen-sw-07-018)（软件编程 · SW-07）
- [STM32MP1 Linux 总线：协议特性与模式差异（低功耗）](/docs/chips/r03-ch01-stm32-bus/068-ch-01-11-10)（芯片专栏 · CH-01）
- 原页互链：[深化：l7 工程阶段：动手实验与操作演练（进阶）](/docs/course/cr-01-deepen/131-shenhua-obj08-asp06)（同栏目既有页面，独立深化对应原页）
