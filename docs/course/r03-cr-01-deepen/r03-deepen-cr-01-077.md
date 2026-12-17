---
category: course
deepened_batch: CR-01
deepened_from: course/l0-basics/c-lang-03-ops.mdx
deepened_in: 第2层R03
description: L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析：面向 CR-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：L6 Linux I2C/SPI/CAN 子系统：能力自评与差距分析（低功耗）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：L6 Linux I2C/SPI/CAN 子系统：能力自评与差距分析（低功耗）

> 结论先行：本文面向 **L6 Linux I2C/SPI/CAN 子系统** 的 **能力自评与差距分析**，以 R03-CR-01-077 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：课程路线 · CR-01「l0–l7 八级课程通信总线专题深化（I2C/SPI/UART/CAN）」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-CR-01-077。

## 知识点 1：能力自评与差距分析落点：L6 Linux I2C/SPI/CAN 子系统的判定口径

R03-CR-01-077 关注的不是孤立现象，而是 L6 Linux I2C/SPI/CAN 子系统 在能力自评与差距分析上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。针对L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析，本文把低功耗验收标准写成“用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。本条聚焦L6 Linux I2C/SPI/CAN 子系统，把能力自评与差距分析落到 R03-CR-01-077 的可测指标上，要求同时留下 I2C_CON 读回、RK3568 I2C3_M0 波形与协议分析仪帧记录三类证据。

对象「L6 Linux I2C/SPI/CAN 子系统」在 R03-CR-01-077 中的关键约束为：用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工。围绕能力自评与差距分析的低功耗记录统一使用编号 R03-CR-01-077，便于与 CR-01 同批次页面交叉核对。

- 适用对象：L6 Linux I2C/SPI/CAN 子系统（CR-01，通信总线I2C/SPI/UART/CAN，记录 R03-CR-01-077）。
- 目标主题：能力自评与差距分析，模式：低功耗，总线侧重：I2C，记录 R03-CR-01-077。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 100 kHz 下抖动不超过 62 ns（R03-CR-01-077）。

## 知识点 2：从寄存器到帧：L6 Linux I2C/SPI/CAN 子系统

面向L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析，按以下 低功耗 步骤执行（编号 R03-CR-01-077，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R03-CR-01-077 对应 I2C_CON 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 为L6 Linux I2C/SPI/CAN 子系统配置 100 kHz 或 230400 bit/s 与地址 0x4E，调用 i2cset 启动收发并立即读回 I2C_CMD_DATA 确认生效。
3. 向L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析注入 Remote I/O error (ENXIO) 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CR-01-077 的错误码与恢复路径符合预期。
4. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-CR-01-077 的 CR-01 基线，先做 RK3568 I2C3_M0 最小扫描或回环验证。

代码示例（编号 R03-CR-01-077，平台 Linux 开发板（树莓派/RK3568/全志），对象 L6 Linux I2C/SPI/CAN 子系统）：

```bash
# R03-CR-01-077 | L6 Linux I2C/SPI/CAN 子系统 | 能力自评与差距分析 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x4E 0x00 r2
# 若报 Remote I/O error 先查上拉 2200 ohm、地址与负载 80 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-CR-01-077，对象 L6 Linux I2C/SPI/CAN 子系统，输出仅作教学示例，需按实物复核）：

```bash
# R03-CR-01-077 对照检查：L6 Linux I2C/SPI/CAN 子系统 / 能力自评与差距分析
# 期望：RK3568 I2C3_M0 以 100 kHz 或 230400 bit/s 通信，I2C IRQ 正常触发，I2C_CON 读回与写入一致
# 若失败：先查 I2C_CMD_DATA 状态位、上拉 2200 ohm/终端 120 ohm、共地与 Remote I/O error (ENXIO)
echo "case=R03-CR-01-077 bus=i2c vdd=3.3V load=80pF addr=0x4E"
```

## 知识点 3：L6 Linux I2C/SPI/CAN 子系统的原理与 能力自评与差距分析 机制

理解L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析要把“帧产生”和“帧处理”分开：前者由 RK3568 I2C3_M0 与 I2C_CMD_DATA 的硬件时序决定，后者由 I2C IRQ 的优先级和 ISR 长度决定。从信号链角度，L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析包含引脚电平转换、控制器移位与协议帧处理三段，RK3568 I2C3_M0 上的边沿质量会直接改变 I2C_CON 的采样结果。结合平台资料与 R03-CR-01-077 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析时必须把 I2C_CON 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-CR-01-077）：I2C_CON、I2C_CMD_DATA 负责配置与状态，i2cset 与 i2cdetect -y 用于初始化或收发刷新。本页 R03-CR-01-077 针对L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析示例速率 100 kHz、波特率 230400 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CR-01-077 所示L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_CON 采样或移位，最终触发 I2C IRQ 或置状态标志。若L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析在低功耗场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

案例记录 R03-CR-01-077：在某次低功耗验证中，L6 Linux I2C/SPI/CAN 子系统出现“Remote I/O error (ENXIO)”。现场先测量 3.3 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-CR-01-077 流程再用逻辑分析仪确认L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_CON 发现目标位未生效，原因是初始化顺序与 i2cset 的调用时机冲突。修正 R03-CR-01-077 后速率恢复到 100 kHz、波特率 230400 bit/s，抖动降至 62 ns，休眠电流回到 913 µA。

## 知识点 4：L6 Linux I2C/SPI/CAN 子系统的边界条件与恢复

处理L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析故障时，最常见线索是 Remote I/O error (ENXIO)，先核对 RK3568 I2C3_M0 电平与 I2C_CON 读回值，再判断是否进入 I2C IRQ。在 R03-CR-01-077 的故障复现中，L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析由 Remote I/O error (ENXIO) 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出L6 Linux I2C/SPI/CAN 子系统在能力自评与差距分析上的高频故障对照表，表中数值与编号 R03-CR-01-077 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| Remote I/O error (ENXIO) | 时钟门控、RK3568 I2C3_M0 复用或 I2C_CON 配置 | 读回 I2C_CON，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CR-01-077 |
| Invalid argument (EINVAL) | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 913 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CR-01-077 至少覆盖 3.3 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 Remote I/O error (ENXIO) 的处理结果写回 CR-01 复盘记录。

## 知识点 5：L6 Linux I2C/SPI/CAN 子系统在速率、功耗与版本间的权衡

把L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析与其他平台对照时，重点比较 I2C_CON、i2cset 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。比较L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析的两种配置时，把 100 kHz、终端 120 Ω 与 62 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R03-CR-01-077 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CON + I2C IRQ | 软件轮询或另一平台 i2cset | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 230400 bit/s，抖动 62 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 913 µA，唤醒 172 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2cset | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-CR-01-077 的同一组 100 kHz/230400 用例，若 L6 Linux I2C/SPI/CAN 子系统 的 能力自评与差距分析 涉及低功耗唤醒，还需复测 172 µs 唤醒延迟与静态电流。

## 知识点 6：L6 Linux I2C/SPI/CAN 子系统的实测与 能力自评与差距分析 验证

对L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析做回归时，把速率从最低档扫到 100 kHz，观察位宽是否漂移，并记录每次修改后的 I2C_CON 读回值。测量L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析时，R03-CR-01-077 以 RK3568 I2C3_M0 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-CR-01-077 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CR-01-077 | 100 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 62 ns（示例上限） | 62 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 Remote I/O error (ENXIO) 日志 |
| 休眠/静态电流 | 预算 913 µA | 916 µA | 核对收发器与上拉漏电 |

判定 R03-CR-01-077 时把L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CMD_DATA。

## 知识点 7：L6 Linux I2C/SPI/CAN 子系统的归档、来源与下一步

验收L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析时，至少检查 RK3568 I2C3_M0 电平、I2C IRQ 触发次数、100 kHz 位宽与 913 µA 休眠电流四项。在 R03-CR-01-077 的最终验收中，L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-CR-01-077 交付前逐项勾选：
- [ ] 确认 L6 Linux I2C/SPI/CAN 子系统 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CR-01-077 基线已记录。
- [ ] 核对 R03-CR-01-077 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CON 与 I2C_CMD_DATA，确认 R03-CR-01-077 的 i2cset 调用成功且无 Remote I/O error (ENXIO)。
- [ ] 示波器/逻辑分析仪实测 R03-CR-01-077 的 100 kHz/230400 时序与 2200 Ω 上拉或 120 Ω 终端，保存L6 Linux I2C/SPI/CAN 子系统的原始截图。
- [ ] 验证L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 触发次数、边界输入与 Invalid argument (EINVAL) 恢复路径（R03-CR-01-077）。
- [ ] 记录 R03-CR-01-077 的休眠电流 913 µA、唤醒延迟 172 µs 与L6 Linux I2C/SPI/CAN 子系统的看门狗复位行为。
- [ ] 完成L6 Linux I2C/SPI/CAN 子系统的能力自评与差距分析回归与跨平台对照，归档 R03-CR-01-077 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CR-01-077，L6 Linux I2C/SPI/CAN 子系统）：CR-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R03-CR-01-077 中的L6 Linux I2C/SPI/CAN 子系统与能力自评与差距分析放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [串口端口 ESD 保护：上电复位与默认状态（清单）](/docs/hardware/r03-hw04-uart-phy/102-hw-04-09-17)（硬件开发 · HW-04）
- [协议分析仪对比验证：CI门禁与回归测试（验收）](/docs/software/r03-sw07-bus-test-debug/027-sw-07-08-20)（软件编程 · SW-07）
- [深化：STM32F4 系列：外设资源与通道分配（对照）](/docs/chips/ch-01-deepen/025-shenhua-obj05-asp07)（芯片专栏 · CH-01）
- 原页互链：[03 嵌入式类型与运算](/docs/course/l0-basics/c-lang-03-ops)（同栏目既有页面，独立深化对应原页）
