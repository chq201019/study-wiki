---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/025-shenhua-obj16-asp15.md
deepened_in: 第2层R03
description: Linux i2c-dev ioctl 编程的并发互斥与线程安全：面向 SW-01 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- ISO/IEC 14882 C++ Standard 与 cppreference.com
- Python 3 Official Documentation 与 smbus2/pyserial/python-can/spidev 官方文档
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
tags:
- round/r03
- r03
- software
- sw-01
- 通信总线
- bus
- platform/linux
- i2c
- uart
- extra_deepen
title: 深化：Linux i2c-dev ioctl 编程：并发互斥与线程安全（排错）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Linux i2c-dev ioctl 编程：并发互斥与线程安全（排错）

> 结论先行：本文面向 **Linux i2c-dev ioctl 编程** 的 **并发互斥与线程安全**，以 R03-SW-01-040 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-01「C/C++/Python 总线编程入门：寄存器、库与错误边界」，专题 通信总线I2C/SPI/UART/CAN，模式：排错，编号 R03-SW-01-040。

## 知识点 1：并发互斥与线程安全落点：Linux i2c-dev ioctl 编程的判定口径

对Linux i2c-dev ioctl 编程的并发互斥与线程安全来说，排错工作的起点是核对适用范围：I2C_SLAVE 设置地址，I2C_RDWR 一次提交多段 i2c_msg 实现重复 START，errno 区分 ENXIO 与 EREMOTEIO，超出 1.8 V 电平与手册时序条件的数据只能作为线索。针对Linux i2c-dev ioctl 编程的并发互斥与线程安全，本文把排错验收标准写成“I2C_SLAVE 设置地址，I2C_RDWR 一次提交多段 i2c_msg 实现重复 START，errno 区分 ENXIO 与 EREMOTEIO”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。把Linux i2c-dev ioctl 编程用于排错场景的并发互斥与线程安全之前，先明确哪些引脚可复用为 I2C、哪些被调试口或启动配置占用，R03-SW-01-040 已把它们列入核对表。

对象「Linux i2c-dev ioctl 编程」在 R03-SW-01-040 中的关键约束为：I2C_SLAVE 设置地址，I2C_RDWR 一次提交多段 i2c_msg 实现重复 START，errno 区分 ENXIO 与 EREMOTEIO。围绕并发互斥与线程安全的排错记录统一使用编号 R03-SW-01-040，便于与 SW-01 同批次页面交叉核对。

- 适用对象：Linux i2c-dev ioctl 编程（SW-01，通信总线I2C/SPI/UART/CAN，记录 R03-SW-01-040）。
- 目标主题：并发互斥与线程安全，模式：排错，总线侧重：I2C，记录 R03-SW-01-040。
- 验收判据：RK3568 I2C3_M0 波形与协议帧正确、I2C IRQ 计数可复现、速率 400 kHz 下抖动不超过 52 ns（R03-SW-01-040）。

## 知识点 2：Linux i2c-dev ioctl 编程在速率、功耗与版本间的权衡

从量产角度，Linux i2c-dev ioctl 编程的并发互斥与线程安全的 Device or resource busy (EBUSY) 与 Remote I/O error (ENXIO) 应纳入产测脚本，配合 RK3568 I2C3_M0 回环与 I2C IRQ 计数判定，避免不良品流入下一工位。把Linux i2c-dev ioctl 编程的并发互斥与线程安全迁移到新平台后，用同一组 400 kHz 事务与 115200 波特率用例回归，比较 I2C IRQ 延迟与 I2C_CMD_DATA 初始化差异。

跨平台与版本对照（以 R03-SW-01-040 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CMD_DATA + I2C IRQ | 软件轮询或另一平台 i2cdetect -y | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 115200 bit/s，抖动 52 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 386 µA，唤醒 52 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2cdetect -y | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 RK3568 I2C3_M0 后，重新执行 R03-SW-01-040 的同一组 400 kHz/115200 用例，若 Linux i2c-dev ioctl 编程 的 并发互斥与线程安全 涉及低功耗唤醒，还需复测 52 µs 唤醒延迟与静态电流。

## 知识点 3：Linux i2c-dev ioctl 编程的验收清单与复盘

完成Linux i2c-dev ioctl 编程的并发互斥与线程安全后，按清单检查资料版本、i2cdetect -y 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。对Linux i2c-dev ioctl 编程的并发互斥与线程安全给出放行结论前，确认 I2C_SLAVE 设置地址，I2C_RDWR 一次提交多段 i2c_msg 实现重复 START，errno 区分 ENXIO 与 EREMOTEIO 已被测试覆盖，且 Device or resource busy (EBUSY) 与 Remote I/O error (ENXIO) 均有可执行的恢复步骤。

R03-SW-01-040 交付前逐项勾选：
- [ ] 确认 Linux i2c-dev ioctl 编程 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-SW-01-040 基线已记录。
- [ ] 核对 R03-SW-01-040 的 RK3568 I2C3_M0 复用、上下拉/终端、电平与 1.8 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CMD_DATA 与 I2C_TAR，确认 R03-SW-01-040 的 i2cdetect -y 调用成功且无 Device or resource busy (EBUSY)。
- [ ] 示波器/逻辑分析仪实测 R03-SW-01-040 的 400 kHz/115200 时序与 6800 Ω 上拉或 120 Ω 终端，保存Linux i2c-dev ioctl 编程的原始截图。
- [ ] 验证Linux i2c-dev ioctl 编程的 I2C IRQ 触发次数、边界输入与 Remote I/O error (ENXIO) 恢复路径（R03-SW-01-040）。
- [ ] 记录 R03-SW-01-040 的休眠电流 386 µA、唤醒延迟 52 µs 与Linux i2c-dev ioctl 编程的看门狗复位行为。
- [ ] 完成Linux i2c-dev ioctl 编程的并发互斥与线程安全回归与跨平台对照，归档 R03-SW-01-040 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-01-040，Linux i2c-dev ioctl 编程）：SW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-SW-01-040：在某次排错验证中，Linux i2c-dev ioctl 编程出现“Device or resource busy (EBUSY)”。现场先测量 1.8 V 供电与 RK3568 I2C3_M0 对地阻抗，按 R03-SW-01-040 流程再用逻辑分析仪确认Linux i2c-dev ioctl 编程的 I2C IRQ 是否有边沿或错误帧，随后读回 I2C_CMD_DATA 发现目标位未生效，原因是初始化顺序与 i2cdetect -y 的调用时机冲突。修正 R03-SW-01-040 后速率恢复到 400 kHz、波特率 115200 bit/s，抖动降至 52 ns，休眠电流回到 386 µA。

## 知识点 4：并发互斥与线程安全背后的硬件时序与寄存器

把Linux i2c-dev ioctl 编程的并发互斥与线程安全写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。在 Linux 开发板（树莓派/RK3568/全志） 上配置Linux i2c-dev ioctl 编程的并发互斥与线程安全，通常先通过 i2cdetect -y 完成初始化，再读回 I2C_CMD_DATA 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-SW-01-040 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查Linux i2c-dev ioctl 编程的并发互斥与线程安全时必须把 I2C_CMD_DATA 读回值与外部 RK3568 I2C3_M0 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-01-040）：I2C_CMD_DATA、I2C_TAR 负责配置与状态，i2cdetect -y 与 i2ctransfer 用于初始化或收发刷新。本页 R03-SW-01-040 针对Linux i2c-dev ioctl 编程的并发互斥与线程安全示例速率 400 kHz、波特率 115200 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-01-040 所示Linux i2c-dev ioctl 编程的并发互斥与线程安全先由 RK3568 I2C3_M0 完成电平转换或复用选择，再由 I2C_CMD_DATA 采样或移位，最终触发 I2C IRQ 或置状态标志。若Linux i2c-dev ioctl 编程的并发互斥与线程安全在排错场景遇到长线或高阻节点，应在 RK3568 I2C3_M0 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：Linux i2c-dev ioctl 编程的边界条件与恢复

为Linux i2c-dev ioctl 编程的并发互斥与线程安全建立故障树时，把 Device or resource busy (EBUSY)、Remote I/O error (ENXIO) 与 I2C IRQ 计数并列观察，能快速区分硬件无信号与软件未清除标志。处理Linux i2c-dev ioctl 编程的并发互斥与线程安全故障时，最常见线索是 Device or resource busy (EBUSY)，先核对 RK3568 I2C3_M0 电平与 I2C_CMD_DATA 读回值，再判断是否进入 I2C IRQ。

下面给出Linux i2c-dev ioctl 编程在并发互斥与线程安全上的高频故障对照表，表中数值与编号 R03-SW-01-040 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| Device or resource busy (EBUSY) | 时钟门控、RK3568 I2C3_M0 复用或 I2C_CMD_DATA 配置 | 读回 I2C_CMD_DATA，量 1.8 V 与共地 | 修正初始化顺序并回归 R03-SW-01-040 |
| Remote I/O error (ENXIO) | 标志未清、I2C IRQ 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 115200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 386 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-01-040 至少覆盖 1.8 V 的 ±10%、总线电容 80 pF、连续错误帧与重复上电，每次只改变一个变量，并把 Device or resource busy (EBUSY) 的处理结果写回 SW-01 复盘记录。

## 知识点 6：从寄存器到帧：Linux i2c-dev ioctl 编程

面向Linux i2c-dev ioctl 编程的并发互斥与线程安全，按以下 排错 步骤执行（编号 R03-SW-01-040，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察Linux i2c-dev ioctl 编程的 RK3568 I2C3_M0，以 I2C IRQ 翻转测试脚为标记，记录 R03-SW-01-040 的延迟 52 µs 与抖动 52 ns。
2. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-SW-01-040 的 SW-01 基线，先做 RK3568 I2C3_M0 最小扫描或回环验证。
3. 为Linux i2c-dev ioctl 编程配置 400 kHz 或 115200 bit/s 与地址 0x26，调用 i2cdetect -y 启动收发并立即读回 I2C_TAR 确认生效。
4. 向Linux i2c-dev ioctl 编程的并发互斥与线程安全注入 Device or resource busy (EBUSY) 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-01-040 的错误码与恢复路径符合预期。

代码示例（编号 R03-SW-01-040，平台 Linux 开发板（树莓派/RK3568/全志），对象 Linux i2c-dev ioctl 编程）：

```bash
# R03-SW-01-040 | Linux i2c-dev ioctl 编程 | 并发互斥与线程安全 | RK3568 I2C3_M0
i2cdetect -y 1
i2ctransfer -y 1 w1@0x26 0x00 r2
# 若报 Remote I/O error 先查上拉 6800 ohm、地址与负载 80 pF
dmesg | tail -n 20
```

配套检查命令（编号 R03-SW-01-040，对象 Linux i2c-dev ioctl 编程，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-01-040 对照检查：Linux i2c-dev ioctl 编程 / 并发互斥与线程安全
# 期望：RK3568 I2C3_M0 以 400 kHz 或 115200 bit/s 通信，I2C IRQ 正常触发，I2C_CMD_DATA 读回与写入一致
# 若失败：先查 I2C_TAR 状态位、上拉 6800 ohm/终端 120 ohm、共地与 Device or resource busy (EBUSY)
echo "case=R03-SW-01-040 bus=i2c vdd=1.8V load=80pF addr=0x26"
```

## 知识点 7：Linux i2c-dev ioctl 编程的实测与 并发互斥与线程安全 验证

本条 R03-SW-01-040 的排错测量顺序是：先空载测 RK3568 I2C3_M0 电平，再带载测 1.8 V 跌落与 6800 Ω 上拉压降，最后确认 i2cdetect -y 实际返回码。验收Linux i2c-dev ioctl 编程的并发互斥与线程安全时，将理论速率 400 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-SW-01-040 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-01-040 | 400 kHz / 115200 bit/s（位宽约 8680 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 80 pF |
| 响应/抖动 | ≤ 52 ns（示例上限） | 52 ns（I2C IRQ 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 Device or resource busy (EBUSY) 日志 |
| 休眠/静态电流 | 预算 386 µA | 389 µA | 核对收发器与上拉漏电 |

判定 R03-SW-01-040 时把Linux i2c-dev ioctl 编程的并发互斥与线程安全拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 RK3568 I2C3_M0 波形正常但 I2C IRQ 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_TAR。

## 交叉链接

以下链接用于把 R03-SW-01-040 中的Linux i2c-dev ioctl 编程与并发互斥与线程安全放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：RP2040 Pico W 总线引脚：上电复位与默认状态（面试）](/docs/hardware/r03-hw-01-deepen/r03-deepen-hw-01-007)（硬件开发 · HW-01）
- [EMI 干扰与屏蔽整改：学习步骤与练习节奏（边界与异常）](/docs/course/r03-cr09-bus-project-troubleshoot/084-cr-09-09-05)（课程路线 · CR-09）
- [ESP32 RS485 模式：电气特性与电平阈值（进阶）](/docs/chips/r03-ch02-esp-bus/020-ch-02-07-19)（芯片专栏 · CH-02）
- 原页互链：[深化：基础单元测试：网络协议与通信](/docs/software/sw-01-deepen/025-shenhua-obj16-asp15)（同栏目既有页面，独立深化对应原页）
