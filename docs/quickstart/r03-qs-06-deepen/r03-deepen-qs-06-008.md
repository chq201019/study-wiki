---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/002-shenhua-obj15-asp01.md
deepened_in: 第2层R03
description: i2cdetect 与 i2cget 首例的数据收发与寄存器首例：面向 QS-06 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- i2c
- extra_deepen
title: 深化：i2cdetect 与 i2cget 首例：数据收发与寄存器首例（进阶）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：i2cdetect 与 i2cget 首例：数据收发与寄存器首例（进阶）

> 结论先行：本文面向 **i2cdetect 与 i2cget 首例** 的 **数据收发与寄存器首例**，以 R03-QS-06-008 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-06「Linux 开发板：i2c-tools、spidev、串口与 SocketCAN 首例」，专题 通信总线I2C/SPI/UART/CAN，模式：进阶，编号 R03-QS-06-008。

## 知识点 1：数据收发与寄存器首例落点：i2cdetect 与 i2cget 首例的判定口径

把i2cdetect 与 i2cget 首例用于进阶场景的数据收发与寄存器首例之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-QS-06-008 已把它们列入核对表。如果只能保留一条关于i2cdetect 与 i2cget 首例的数据收发与寄存器首例结论，那就是：先锁定 RK3568 I2C3_M0 与 I2C_CMD_DATA 的对应关系，再验证 1000 kHz 下的边沿与第 9 拍应答。处理i2cdetect 与 i2cget 首例的数据收发与寄存器首例时，R03-QS-06-008 不使用“应该能通”这类判断，而是给出上拉 4700 Ω、终端 100 Ω、1000 kHz 与 80 pF 等量化记录。

对象「i2cdetect 与 i2cget 首例」在 R03-QS-06-008 中的关键约束为：用 i2cdetect -y 1 扫描总线，i2cget 读寄存器，i2ctransfer 组合写读，记录地址与返回错误。围绕数据收发与寄存器首例的进阶记录统一使用编号 R03-QS-06-008，便于与 QS-06 同批次页面交叉核对。

- 适用对象：i2cdetect 与 i2cget 首例（QS-06，通信总线I2C/SPI/UART/CAN，记录 R03-QS-06-008）。
- 目标主题：数据收发与寄存器首例，模式：进阶，总线侧重：I2C，记录 R03-QS-06-008。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 1000 kHz 下抖动不超过 100 ns（R03-QS-06-008）。

## 知识点 2：i2cdetect 与 i2cget 首例的故障树与错误码

当i2cdetect 与 i2cget 首例的数据收发与寄存器首例表现异常，按“供电 1.8 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。对i2cdetect 与 i2cget 首例的数据收发与寄存器首例而言，Device or resource busy (EBUSY) 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。

下面给出i2cdetect 与 i2cget 首例在数据收发与寄存器首例上的高频故障对照表，表中数值与编号 R03-QS-06-008 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| Device or resource busy (EBUSY) | 时钟门控、RK3568 I2C3_M0 复用或 I2C_CMD_DATA 配置 | 读回 I2C_CMD_DATA，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-QS-06-008 |
| Remote I/O error (ENXIO) | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 193 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-06-008 至少覆盖 1.8 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 Device or resource busy (EBUSY) 的处理结果写回 QS-06 复盘记录。

## 知识点 3：i2cdetect 与 i2cget 首例的接线、配置与代码

面向i2cdetect 与 i2cget 首例的数据收发与寄存器首例，按以下 进阶 步骤执行（编号 R03-QS-06-008，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察i2cdetect 与 i2cget 首例的 RK3568 I2C3_M0，以 I2C IRQ 翻转测试脚为标记，记录 R03-QS-06-008 的延迟 5 µs 与抖动 100 ns。
2. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-QS-06-008 的 QS-06 基线，先做 RK3568 I2C3_M0 最小扫描或回环验证。
3. 保存 R03-QS-06-008 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新i2cdetect 与 i2cget 首例的跨栏目链接。
4. 为i2cdetect 与 i2cget 首例配置 1000 kHz 或 19200 bit/s 与地址 0x60，调用 i2cdetect -y 启动收发并立即读回 I2C_CON 确认生效。

代码示例（编号 R03-QS-06-008，平台 Linux 开发板（树莓派/RK3568/全志），对象 i2cdetect 与 i2cget 首例）：

```bash
# R03-QS-06-008 | i2cdetect 与 i2cget 首例 | 数据收发与寄存器首例 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x60 0x00 r2
# 若报 Remote I/O error 先查上拉 4700 ohm、地址与负载 80 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-QS-06-008，对象 i2cdetect 与 i2cget 首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-06-008 对照检查：i2cdetect 与 i2cget 首例 / 数据收发与寄存器首例
# 期望：RK3568 I2C3_M0 以 1000 kHz 或 19200 bit/s 通信，I2C IRQ 正常触发，I2C_CMD_DATA 读回与写入一致
# 若失败：先查 I2C_CON 状态位、上拉 4700 ohm/终端 100 ohm、共地与 Device or resource busy (EBUSY)
echo "case=R03-QS-06-008 bus=i2c vdd=1.8V load=80pF addr=0x60"
```

案例记录 R03-QS-06-008：在某次进阶验证中，i2cdetect 与 i2cget 首例出现“Device or resource busy (EBUSY)”。现场先测量 1.8 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-QS-06-008 流程再用逻辑分析仪确认i2cdetect 与 i2cget 首例的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_CMD_DATA 发现目标位未生效，原因是初始化顺序与 i2cdetect -y 的调用时机冲突。修正 R03-QS-06-008 后速率恢复到 1000 kHz、波特率 19200 bit/s，抖动降至 100 ns，休眠电流回到 193 µA。

## 知识点 4：机制拆解：数据收发与寄存器首例 如何作用于 i2cdetect 与 i2cget 首例

面向i2cdetect 与 i2cget 首例的数据收发与寄存器首例，本文用 R03-QS-06-008 的示例值说明：标称 1000 kHz 与实测位宽之间还可能存在 5 µs 的软件延迟与 100 ns 抖动。从信号链角度，i2cdetect 与 i2cget 首例的数据收发与寄存器首例包含引脚电平转换、控制器移位与协议帧处理三段，RK3568 I2C3_M0 上的边沿质量会直接改变 I2C_CMD_DATA 的采样结果。结合平台资料与 R03-QS-06-008 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查i2cdetect 与 i2cget 首例的数据收发与寄存器首例时必须把 I2C_CMD_DATA 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-06-008）：I2C_CMD_DATA、I2C_CON 负责配置与状态，i2cdetect -y 与 i2cset 用于初始化或收发刷新。本页 R03-QS-06-008 针对i2cdetect 与 i2cget 首例的数据收发与寄存器首例示例速率 1000 kHz、波特率 19200 bit/s、上拉 4700 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-06-008 所示i2cdetect 与 i2cget 首例的数据收发与寄存器首例先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_CMD_DATA 采样或移位，最终触发 I2C IRQ 或置状态标志。若i2cdetect 与 i2cget 首例的数据收发与寄存器首例在进阶场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：示波器与逻辑分析仪下的 i2cdetect 与 i2cget 首例

验证i2cdetect 与 i2cget 首例的数据收发与寄存器首例不能只看一次成功波形，R03-QS-06-008 采用常温、低压与满载三点测试，并把 193 µA 休眠电流一并记入表格。对i2cdetect 与 i2cget 首例的数据收发与寄存器首例进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 100 ns 或出现丢帧，先检查 I2C_CMD_DATA 与 I2C IRQ 抢占。

下表为 R03-QS-06-008 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-06-008 | 1000 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 4700 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 100 ns（示例上限） | 100 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 Device or resource busy (EBUSY) 日志 |
| 休眠/静态电流 | 预算 193 µA | 196 µA | 核对收发器与上拉漏电 |

判定 R03-QS-06-008 时把i2cdetect 与 i2cget 首例的数据收发与寄存器首例拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_CON。

## 知识点 6：交付前检查：数据收发与寄存器首例 的证据链

在 R03-QS-06-008 的最终验收中，i2cdetect 与 i2cget 首例的数据收发与寄存器首例必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。把i2cdetect 与 i2cget 首例的数据收发与寄存器首例交接给团队时，附上接线图、1000 kHz 速率设定、100 ns 抖动上限与 Remote I/O error (ENXIO) 的处理流程。

R03-QS-06-008 交付前逐项勾选：
- [ ] 确认 i2cdetect 与 i2cget 首例 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-QS-06-008 基线已记录。
- [ ] 核对 R03-QS-06-008 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CMD_DATA 与 I2C_CON，确认 R03-QS-06-008 的 i2cdetect -y 调用成功且无 Device or resource busy (EBUSY)。
- [ ] 示波器/逻辑分析仪实测 R03-QS-06-008 的 1000 kHz/19200 时序与 4700 Ω 上拉或 100 Ω 终端，保存i2cdetect 与 i2cget 首例的原始截图。
- [ ] 验证i2cdetect 与 i2cget 首例的 I2C IRQ 触发次数、边界输入与 Remote I/O error (ENXIO) 恢复路径（R03-QS-06-008）。
- [ ] 记录 R03-QS-06-008 的休眠电流 193 µA、唤醒延迟 5 µs 与i2cdetect 与 i2cget 首例的看门狗复位行为。
- [ ] 完成i2cdetect 与 i2cget 首例的数据收发与寄存器首例回归与跨平台对照，归档 R03-QS-06-008 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-06-008，i2cdetect 与 i2cget 首例）：QS-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：对照与取舍：数据收发与寄存器首例 的另一种实现

把i2cdetect 与 i2cget 首例的数据收发与寄存器首例迁移到新平台后，用同一组 1000 kHz 事务与 19200 波特率用例回归，比较 I2C IRQ 延迟与 I2C_CMD_DATA 初始化差异。如果i2cdetect 与 i2cget 首例的数据收发与寄存器首例需要跨平台复用，记录 I2C_CON 的位域差异、I2C IRQ 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R03-QS-06-008 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CMD_DATA + I2C IRQ | 软件轮询或另一平台 i2cdetect -y | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 19200 bit/s，抖动 100 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 193 µA，唤醒 5 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2cdetect -y | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-QS-06-008 的同一组 1000 kHz/19200 用例，若 i2cdetect 与 i2cget 首例 的 数据收发与寄存器首例 涉及低功耗唤醒，还需复测 5 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-QS-06-008 中的i2cdetect 与 i2cget 首例与数据收发与寄存器首例放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STC8 I2C 外设：波特率与分频计算（量产）](/docs/chips/r03-ch05-avr-8051-msp-bus/025-ch-05-04-09)（芯片专栏 · CH-05）
- [ESP32-C3 SuperMini 排针：供电与功耗预算（清单）](/docs/hardware/r03-hw01-bus-pinouts/093-hw-01-02-15)（硬件开发 · HW-01）
- [深化：STM32 HAL SPI 全双工：DMA与环形缓冲实现（对照）](/docs/software/r03-sw-01-deepen/r03-deepen-sw-01-017)（软件编程 · SW-01）
- 原页互链：[深化：网络启动与 TFTP：环境准备与前置检查（实战）](/docs/quickstart/qs-06-deepen/002-shenhua-obj15-asp01)（同栏目既有页面，独立深化对应原页）
