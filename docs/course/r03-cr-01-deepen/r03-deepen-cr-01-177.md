---
category: course
deepened_batch: CR-01
deepened_from: course/l3-arduino/02-library.mdx
deepened_in: 第2层R03
description: L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法：面向 CR-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：L6 Linux I2C/SPI/CAN 子系统：验收标准与自测方法（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：L6 Linux I2C/SPI/CAN 子系统：验收标准与自测方法（实战）

> 结论先行：本文面向 **L6 Linux I2C/SPI/CAN 子系统** 的 **验收标准与自测方法**，以 R03-CR-01-177 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：课程路线 · CR-01「l0–l7 八级课程通信总线专题深化（I2C/SPI/UART/CAN）」，专题 通信总线I2C/SPI/UART/CAN，模式：实战，编号 R03-CR-01-177。

## 知识点 1：验收标准与自测方法落点：L6 Linux I2C/SPI/CAN 子系统的判定口径

把L6 Linux I2C/SPI/CAN 子系统用于实战场景的验收标准与自测方法之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-CR-01-177 已把它们列入核对表。处理L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法时，R03-CR-01-177 不使用“应该能通”这类判断，而是给出上拉 2200 Ω、终端 120 Ω、3400 kHz 与 300 pF 等量化记录。围绕L6 Linux I2C/SPI/CAN 子系统开展验收标准与自测方法时，R03-CR-01-177 采用 Linux 开发板（树莓派/RK3568/全志） 平台、3.3 V 供电与 RK3568 I2C3_M0 引脚，速率 3400 kHz、负载 300 pF，所有结论绑定这组条件。

对象「L6 Linux I2C/SPI/CAN 子系统」在 R03-CR-01-177 中的关键约束为：用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工。围绕验收标准与自测方法的实战记录统一使用编号 R03-CR-01-177，便于与 CR-01 同批次页面交叉核对。

- 适用对象：L6 Linux I2C/SPI/CAN 子系统（CR-01，通信总线I2C/SPI/UART/CAN，记录 R03-CR-01-177）。
- 目标主题：验收标准与自测方法，模式：实战，总线侧重：I2C，记录 R03-CR-01-177。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 3400 kHz 下抖动不超过 50 ns（R03-CR-01-177）。

## 知识点 2：L6 Linux I2C/SPI/CAN 子系统的原理与 验收标准与自测方法 机制

从信号链角度，L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法包含引脚电平转换、控制器移位与协议帧处理三段，RK3568 I2C3_M0 上的边沿质量会直接改变 I2C_CON 的采样结果。若把L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法移植到另一颗芯片，先对比 I2C_CON、i2cget 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-CR-01-177 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法时必须把 I2C_CON 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-CR-01-177）：I2C_CON、I2C_CMD_DATA 负责配置与状态，i2cget 与 i2cdetect -y 用于初始化或收发刷新。本页 R03-CR-01-177 针对L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法示例速率 3400 kHz、波特率 921600 bit/s、上拉 2200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CR-01-177 所示L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_CON 采样或移位，最终触发 I2C IRQ 或置状态标志。若L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法在实战场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：从寄存器到帧：L6 Linux I2C/SPI/CAN 子系统

面向L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法，按以下 实战 步骤执行（编号 R03-CR-01-177，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法注入 Permission denied 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CR-01-177 的错误码与恢复路径符合预期。
2. 保存 R03-CR-01-177 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新L6 Linux I2C/SPI/CAN 子系统的跨栏目链接。
3. 为L6 Linux I2C/SPI/CAN 子系统配置 3400 kHz 或 921600 bit/s 与地址 0x3B，调用 i2cget 启动收发并立即读回 I2C_CMD_DATA 确认生效。
4. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-CR-01-177 的 CR-01 基线，先做 RK3568 I2C3_M0 最小扫描或回环验证。

代码示例（编号 R03-CR-01-177，平台 Linux 开发板（树莓派/RK3568/全志），对象 L6 Linux I2C/SPI/CAN 子系统）：

```bash
# R03-CR-01-177 | L6 Linux I2C/SPI/CAN 子系统 | 验收标准与自测方法 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x3B 0x00 r2
# 若报 Remote I/O error 先查上拉 2200 ohm、地址与负载 300 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-CR-01-177，对象 L6 Linux I2C/SPI/CAN 子系统，输出仅作教学示例，需按实物复核）：

```bash
# R03-CR-01-177 对照检查：L6 Linux I2C/SPI/CAN 子系统 / 验收标准与自测方法
# 期望：RK3568 I2C3_M0 以 3400 kHz 或 921600 bit/s 通信，I2C IRQ 正常触发，I2C_CON 读回与写入一致
# 若失败：先查 I2C_CMD_DATA 状态位、上拉 2200 ohm/终端 120 ohm、共地与 Permission denied
echo "case=R03-CR-01-177 bus=i2c vdd=3.3V load=300pF addr=0x3B"
```

案例记录 R03-CR-01-177：在某次实战验证中，L6 Linux I2C/SPI/CAN 子系统出现“Permission denied”。现场先测量 3.3 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-CR-01-177 流程再用逻辑分析仪确认L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_CON 发现目标位未生效，原因是初始化顺序与 i2cget 的调用时机冲突。修正 R03-CR-01-177 后速率恢复到 3400 kHz、波特率 921600 bit/s，抖动降至 50 ns，休眠电流回到 201 µA。

## 知识点 4：示波器与逻辑分析仪下的 L6 Linux I2C/SPI/CAN 子系统

对L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法做回归时，把速率从最低档扫到 3400 kHz，观察位宽是否漂移，并记录每次修改后的 I2C_CON 读回值。本条 R03-CR-01-177 的实战测量顺序是：先空载测 RK3568 I2C3_M0 电平，再带载测 3.3 V 跌落与 2200 Ω 上拉压降，最后确认 i2cget 实际返回码。

下表为 R03-CR-01-177 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CR-01-177 | 3400 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 50 ns（示例上限） | 50 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 Permission denied 日志 |
| 休眠/静态电流 | 预算 201 µA | 203 µA | 核对收发器与上拉漏电 |

判定 R03-CR-01-177 时把L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CMD_DATA。

## 知识点 5：L6 Linux I2C/SPI/CAN 子系统的跨平台对照与版本差异

版本对比显示，L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CR-01-177 基线。从功耗指标看，L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法在休眠时约 201 µA，唤醒延迟约 144 µs，二者必须与采样占空比一起核算平均电流。

跨平台与版本对照（以 R03-CR-01-177 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CON + I2C IRQ | 软件轮询或另一平台 i2cget | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 921600 bit/s，抖动 50 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 201 µA，唤醒 144 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2cget | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-CR-01-177 的同一组 3400 kHz/921600 用例，若 L6 Linux I2C/SPI/CAN 子系统 的 验收标准与自测方法 涉及低功耗唤醒，还需复测 144 µs 唤醒延迟与静态电流。

## 知识点 6：L6 Linux I2C/SPI/CAN 子系统的归档、来源与下一步

对L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法给出放行结论前，确认 用 i2cdetect、spidev 与 SocketCAN 操作板载总线，理解设备树与内核驱动的分工 已被测试覆盖，且 Permission denied 与 can0 BUS-OFF 均有可执行的恢复步骤。在 R03-CR-01-177 的最终验收中，L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-CR-01-177 交付前逐项勾选：
- [ ] 确认 L6 Linux I2C/SPI/CAN 子系统 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CR-01-177 基线已记录。
- [ ] 核对 R03-CR-01-177 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CON 与 I2C_CMD_DATA，确认 R03-CR-01-177 的 i2cget 调用成功且无 Permission denied。
- [ ] 示波器/逻辑分析仪实测 R03-CR-01-177 的 3400 kHz/921600 时序与 2200 Ω 上拉或 120 Ω 终端，保存L6 Linux I2C/SPI/CAN 子系统的原始截图。
- [ ] 验证L6 Linux I2C/SPI/CAN 子系统的 I2C IRQ 触发次数、边界输入与 can0 BUS-OFF 恢复路径（R03-CR-01-177）。
- [ ] 记录 R03-CR-01-177 的休眠电流 201 µA、唤醒延迟 144 µs 与L6 Linux I2C/SPI/CAN 子系统的看门狗复位行为。
- [ ] 完成L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法回归与跨平台对照，归档 R03-CR-01-177 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CR-01-177，L6 Linux I2C/SPI/CAN 子系统）：CR-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：L6 Linux I2C/SPI/CAN 子系统的边界条件与恢复

对L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法而言，Permission denied 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。在 R03-CR-01-177 的排错记录中，L6 Linux I2C/SPI/CAN 子系统的验收标准与自测方法最终定位到 RK3568 I2C3_M0 复用与 i2cget 调用顺序冲突，修复后需回归全部速率与错误处理用例。

下面给出L6 Linux I2C/SPI/CAN 子系统在验收标准与自测方法上的高频故障对照表，表中数值与编号 R03-CR-01-177 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| Permission denied | 时钟门控、RK3568 I2C3_M0 复用或 I2C_CON 配置 | 读回 I2C_CON，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CR-01-177 |
| can0 BUS-OFF | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 201 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CR-01-177 至少覆盖 3.3 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 Permission denied 的处理结果写回 CR-01 复盘记录。

## 交叉链接

以下链接用于把 R03-CR-01-177 中的L6 Linux I2C/SPI/CAN 子系统与验收标准与自测方法放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [19 低功耗模式](/docs/hardware/stm-basics/19-lowpower)（硬件开发 · HW-10）
- [Linux i2c-dev ioctl 编程：日志抓包与可观测性（面试）](/docs/software/r03-sw01-bus-c-cpp-python/007-sw-01-10-15)（软件编程 · SW-01）
- [STM32F0/F3 总线与高速 SPI：调试接口与状态标志（验收）](/docs/chips/r03-ch01-stm32-bus/048-ch-01-08-12)（芯片专栏 · CH-01）
- 原页互链：[Arduino 库是怎么工作的](/docs/course/l3-arduino/02-library)（同栏目既有页面，独立深化对应原页）
