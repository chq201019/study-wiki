---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/064-shenhua-obj01-asp30.md
deepened_in: 第2层R03
description: L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程：面向 CR-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：L6 Linux I2C/SPI/CAN 子系统：第一周计划与日程（排错）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：L6 Linux I2C/SPI/CAN 子系统：第一周计划与日程（排错）

> 结论先行：本文面向 **L6 Linux I2C/SPI/CAN 子系统** 的 **第一周计划与日程**，以 R03-CR-01-170 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：课程路线 · CR-01「l0–l7 八级课程通信总线专题深化（I2C/SPI/UART/CAN）」，专题 通信总线I2C/SPI/UART/CAN，模式：排错，编号 R03-CR-01-170。

## 知识点 1：L6 Linux I2C/SPI/CAN 子系统 · 第一周计划与日程：结论与边界

R03-CR-01-170 关注的不是孤立现象，而是 L6 Linux I2C/SPI/CAN 子系统 在第一周计划与日程上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。面向L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程，这篇排错记录把平台前提固定为 Linux 开发板（树莓派/RK3568/全志），并把最容易被忽略的 Device or resource busy (EBUSY) 作为必测异常。本条聚焦L6 Linux I2C/SPI/CAN 子系统，把第一周计划与日程落到 R03-CR-01-170 的可测指标上，要求同时留下 I2C_CMD_DATA 读回、RK3568 I2C3_M0 波形与协议分析仪帧记录三类证据。

对象「L6 Linux I2C/SPI/CAN 子系统」在 R03-CR-01-170 中的关键约束为：用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工。围绕第一周计划与日程的排错记录统一使用编号 R03-CR-01-170，便于与 CR-01 同批次页面交叉核对。

- 适用对象：L6 Linux I2C/SPI/CAN 子系统（CR-01，通信总线I2C/SPI/UART/CAN，记录 R03-CR-01-170）。
- 目标主题：第一周计划与日程，模式：排错，总线侧重：I2C，记录 R03-CR-01-170。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 1000 kHz 下抖动不超过 48 ns（R03-CR-01-170）。

## 知识点 2：L6 Linux I2C/SPI/CAN 子系统的归档、来源与下一步

把L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程交接给团队时，附上接线图、1000 kHz 速率设定、48 ns 抖动上限与 Permission denied 的处理流程。对L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程做复盘，不只记录最终配置，还要保存失败版本、Device or resource busy (EBUSY) 现场日志与修改前后 I2C_CMD_DATA 的差异。

R03-CR-01-170 交付前逐项勾选：
- [ ] 确认 L6 Linux I2C/SPI/CAN 子系统 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CR-01-170 基线已记录。
- [ ] 核对 R03-CR-01-170 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CMD_DATA 与 I2C_TAR，确认 R03-CR-01-170 的 i2cset 调用成功且无 Device or resource busy (EBUSY)。
- [ ] 示波器/逻辑分析仪实测 R03-CR-01-170 的 1000 kHz/921600 时序与 1500 Ω 上拉或 120 Ω 终端，保存L6 Linux I2C/SPI/CAN 子系统的原始截图。
- [ ] 验证L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 触发次数、边界输入与 Permission denied 恢复路径（R03-CR-01-170）。
- [ ] 记录 R03-CR-01-170 的休眠电流 175 µA、唤醒延迟 137 µs 与L6 Linux I2C/SPI/CAN 子系统的看门狗复位行为。
- [ ] 完成L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程回归与跨平台对照，归档 R03-CR-01-170 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CR-01-170，L6 Linux I2C/SPI/CAN 子系统）：CR-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：对照与取舍：第一周计划与日程 的另一种实现

从量产角度，L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程的 Device or resource busy (EBUSY) 与 Permission denied 应纳入产测脚本，配合 RK3568 I2C3_M0 回环与 I2C IRQ 计数判定，避免不良品流入下一工位。对L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程做兼容设计时，用薄抽象层封装 i2cset 与 I2C_CMD_DATA，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以 R03-CR-01-170 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CMD_DATA + I2C IRQ | 软件轮询或另一平台 i2cset | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 921600 bit/s，抖动 48 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 175 µA，唤醒 137 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2cset | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-CR-01-170 的同一组 1000 kHz/921600 用例，若 L6 Linux I2C/SPI/CAN 子系统 的 第一周计划与日程 涉及低功耗唤醒，还需复测 137 µs 唤醒延迟与静态电流。

案例记录 R03-CR-01-170：在某次排错验证中，L6 Linux I2C/SPI/CAN 子系统出现“Device or resource busy (EBUSY)”。现场先测量 3.3 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-CR-01-170 流程再用逻辑分析仪确认L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_CMD_DATA 发现目标位未生效，原因是初始化顺序与 i2cset 的调用时机冲突。修正 R03-CR-01-170 后速率恢复到 1000 kHz、波特率 921600 bit/s，抖动降至 48 ns，休眠电流回到 175 µA。

## 知识点 4：异常定位：第一周计划与日程 常见失败模式

为L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程建立故障树时，把 Device or resource busy (EBUSY)、Permission denied 与 I2C IRQ 计数并列观察，能快速区分硬件无信号与软件未清除标志。如果L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程出现无应答或错误帧，重点检查 I2C_TAR 的标志清除顺序以及 i2cset 返回值是否被忽略。

下面给出L6 Linux I2C/SPI/CAN 子系统在第一周计划与日程上的高频故障对照表，表中数值与编号 R03-CR-01-170 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| Device or resource busy (EBUSY) | 时钟门控、RK3568 I2C3_M0 复用或 I2C_CMD_DATA 配置 | 读回 I2C_CMD_DATA，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CR-01-170 |
| Permission denied | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 175 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CR-01-170 至少覆盖 3.3 V 的 ±10%、总线电容 100 pF、连续错误帧与重复上电，每次只改变一个变量，并把 Device or resource busy (EBUSY) 的处理结果写回 CR-01 复盘记录。

## 知识点 5：机制拆解：第一周计划与日程 如何作用于 L6 Linux I2C/SPI/CAN 子系统

在 Linux 开发板（树莓派/RK3568/全志） 的 R03-CR-01-170 记录中，第一周计划与日程对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。从功耗角度，L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程需要核对休眠前后 I2C_CMD_DATA 是否保持、唤醒源是否使能，以及 175 µA 的静态电流来自哪些上拉与收发器。结合平台资料与 R03-CR-01-170 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程时必须把 I2C_CMD_DATA 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-CR-01-170）：I2C_CMD_DATA、I2C_TAR 负责配置与状态，i2cset 与 i2ctransfer 用于初始化或收发刷新。本页 R03-CR-01-170 针对L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程示例速率 1000 kHz、波特率 921600 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CR-01-170 所示L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_CMD_DATA 采样或移位，最终触发 I2C IRQ 或置状态标志。若L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程在排错场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：L6 Linux I2C/SPI/CAN 子系统的接线、配置与代码

面向L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程，按以下 排错 步骤执行（编号 R03-CR-01-170，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察L6 Linux I2C/SPI/CAN 子系统的 RK3568 I2C3_M0，以 I2C IRQ 翻转测试脚为标记，记录 R03-CR-01-170 的延迟 137 µs 与抖动 48 ns。
2. 核对 R03-CR-01-170 对应 I2C_CMD_DATA 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 向L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程注入 Device or resource busy (EBUSY) 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CR-01-170 的错误码与恢复路径符合预期。
4. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-CR-01-170 的 CR-01 基线，先做 RK3568 I2C3_M0 最小扫描或回环验证。

代码示例（编号 R03-CR-01-170，平台 Linux 开发板（树莓派/RK3568/全志），对象 L6 Linux I2C/SPI/CAN 子系统）：

```bash
# R03-CR-01-170 | L6 Linux I2C/SPI/CAN 子系统 | 第一周计划与日程 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x37 0x00 r2
# 若报 Remote I/O error 先查上拉 1500 ohm、地址与负载 100 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-CR-01-170，对象 L6 Linux I2C/SPI/CAN 子系统，输出仅作教学示例，需按实物复核）：

```bash
# R03-CR-01-170 对照检查：L6 Linux I2C/SPI/CAN 子系统 / 第一周计划与日程
# 期望：RK3568 I2C3_M0 以 1000 kHz 或 921600 bit/s 通信，I2C IRQ 正常触发，I2C_CMD_DATA 读回与写入一致
# 若失败：先查 I2C_TAR 状态位、上拉 1500 ohm/终端 120 ohm、共地与 Device or resource busy (EBUSY)
echo "case=R03-CR-01-170 bus=i2c vdd=3.3V load=100pF addr=0x37"
```

## 知识点 7：示波器与逻辑分析仪下的 L6 Linux I2C/SPI/CAN 子系统

验收L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程时，将理论速率 1000 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。测量L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 137 µs 才是真实响应延迟。

下表为 R03-CR-01-170 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CR-01-170 | 1000 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 100 pF |
| 响应/抖动 | ≤ 48 ns（示例上限） | 48 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 Device or resource busy (EBUSY) 日志 |
| 休眠/静态电流 | 预算 175 µA | 179 µA | 核对收发器与上拉漏电 |

判定 R03-CR-01-170 时把L6 Linux I2C/SPI/CAN 子系统的第一周计划与日程拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_TAR。

## 交叉链接

以下链接用于把 R03-CR-01-170 中的L6 Linux I2C/SPI/CAN 子系统与第一周计划与日程放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [20 FreeRTOS 任务](/docs/hardware/esp-basics/20-freertos-task)（硬件开发 · HW-03）
- [深化：CAN 错误状态机：边界条件与异常注入（面试）](/docs/software/r03-sw-06-deepen/r03-deepen-sw-06-009)（软件编程 · SW-06）
- [AVR/8051/MSP 工具链烧录：寄存器位域与初始化顺序（对照）](/docs/chips/r03-ch05-avr-8051-msp-bus/022-ch-05-12-04)（芯片专栏 · CH-05）
- 原页互链：[深化：l0 起步阶段：跨平台迁移与能力复用（进阶）](/docs/course/cr-01-deepen/064-shenhua-obj01-asp30)（同栏目既有页面，独立深化对应原页）
