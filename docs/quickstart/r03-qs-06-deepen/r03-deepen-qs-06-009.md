---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/005-shenhua-obj15-asp25.md
deepened_in: 第2层R03
description: 串口 stty 与 pyserial 首例的吞吐与延迟测量：面向 QS-06 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- uart
- extra_deepen
title: 深化：串口 stty 与 pyserial 首例：吞吐与延迟测量（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：串口 stty 与 pyserial 首例：吞吐与延迟测量（对照）

> 结论先行：本文面向 **串口 stty 与 pyserial 首例** 的 **吞吐与延迟测量**，以 R03-QS-06-009 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-06「Linux 开发板：i2c-tools、spidev、串口与 SocketCAN 首例」，专题 通信总线I2C/SPI/UART/CAN，模式：对照，编号 R03-QS-06-009。

## 知识点 1：吞吐与延迟测量落点：串口 stty 与 pyserial 首例的判定口径

R03-QS-06-009 关注的不是孤立现象，而是 串口 stty 与 pyserial 首例 在吞吐与延迟测量上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。串口 stty 与 pyserial 首例的吞吐与延迟测量常被误认为单纯软件问题，R03-QS-06-009 却要求同步检查 40-pin 排针 电平、UART_DLL 状态位与 candump 返回码三类证据。面向串口 stty 与 pyserial 首例的吞吐与延迟测量，这篇对照记录把平台前提固定为 Linux 开发板（树莓派/RK3568/全志），并把最容易被忽略的 UART framing error 作为必测异常。

对象「串口 stty 与 pyserial 首例」在 R03-QS-06-009 中的关键约束为：stty 设置 115200 raw 模式，pyserial 打开端口收发回显，核对 TX/RX 交叉与流控设置。围绕吞吐与延迟测量的对照记录统一使用编号 R03-QS-06-009，便于与 QS-06 同批次页面交叉核对。

- 适用对象：串口 stty 与 pyserial 首例（QS-06，通信总线I2C/SPI/UART/CAN，记录 R03-QS-06-009）。
- 目标主题：吞吐与延迟测量，模式：对照，总线侧重：UART，记录 R03-QS-06-009。
- 验收判据：40-pin 排针 波形与协议帧正确、INTx/MSI 计数可复现、速率 1000 kHz 下抖动不超过 35 ns（R03-QS-06-009）。

## 知识点 2：串口 stty 与 pyserial 首例的归档、来源与下一步

本次串口 stty 与 pyserial 首例的吞吐与延迟测量的交付物包括配置说明、实测表与排错记录，后续若更换 40-pin 排针 或时钟源应重新执行 R03-QS-06-009 基线。最后复核串口 stty 与 pyserial 首例的吞吐与延迟测量的跨栏目链接与资料来源，确认 QS-06 主题下的寄存器名称、速率和版本说明没有过期。

R03-QS-06-009 交付前逐项勾选：
- [ ] 确认 串口 stty 与 pyserial 首例 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-QS-06-009 基线已记录。
- [ ] 核对 R03-QS-06-009 的 40-pin 排针 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_DLL 与 UART_LSR，确认 R03-QS-06-009 的 candump 调用成功且无 UART framing error。
- [ ] 示波器/逻辑分析仪实测 R03-QS-06-009 的 1000 kHz/38400 时序与 6800 Ω 上拉或 120 Ω 终端，保存串口 stty 与 pyserial 首例的原始截图。
- [ ] 验证串口 stty 与 pyserial 首例的 INTx/MSI 触发次数、边界输入与 UART framing error 恢复路径（R03-QS-06-009）。
- [ ] 记录 R03-QS-06-009 的休眠电流 788 µA、唤醒延迟 45 µs 与串口 stty 与 pyserial 首例的看门狗复位行为。
- [ ] 完成串口 stty 与 pyserial 首例的吞吐与延迟测量回归与跨平台对照，归档 R03-QS-06-009 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-06-009，串口 stty 与 pyserial 首例）：QS-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：串口 stty 与 pyserial 首例的实测与 吞吐与延迟测量 验证

在 R03-QS-06-009 的台架上，串口 stty 与 pyserial 首例的吞吐与延迟测量通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。测量串口 stty 与 pyserial 首例的吞吐与延迟测量的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 45 µs 才是真实响应延迟。

下表为 R03-QS-06-009 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-06-009 | 1000 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 35 ns（示例上限） | 35 ns（INTx/MSI 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 UART framing error 日志 |
| 休眠/静态电流 | 预算 788 µA | 789 µA | 核对收发器与上拉漏电 |

判定 R03-QS-06-009 时把串口 stty 与 pyserial 首例的吞吐与延迟测量拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 40-pin 排针 波形正常但 INTx/MSI 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_LSR。

案例记录 R03-QS-06-009：在某次对照验证中，串口 stty 与 pyserial 首例出现“UART framing error”。现场先测量 3.3 V 供电与 40-pin 排针 对地阻抗，按 R03-QS-06-009 流程再用逻辑分析仪确认串口 stty 与 pyserial 首例的 INTx/MSI 是否有边沿或错误帧，随后读回 UART_DLL 发现目标位未生效，原因是初始化顺序与 candump 的调用时机冲突。修正 R03-QS-06-009 后速率恢复到 1000 kHz、波特率 38400 bit/s，抖动降至 35 ns，休眠电流回到 788 µA。

## 知识点 4：异常定位：吞吐与延迟测量 常见失败模式

对串口 stty 与 pyserial 首例的吞吐与延迟测量而言，UART framing error 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。为串口 stty 与 pyserial 首例的吞吐与延迟测量建立故障树时，把 UART framing error、UART framing error 与 INTx/MSI 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出串口 stty 与 pyserial 首例在吞吐与延迟测量上的高频故障对照表，表中数值与编号 R03-QS-06-009 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART framing error | 时钟门控、40-pin 排针 复用或 UART_DLL 配置 | 读回 UART_DLL，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-QS-06-009 |
| UART framing error | 标志未清、INTx/MSI 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 1000 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 788 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-06-009 至少覆盖 3.3 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART framing error 的处理结果写回 QS-06 复盘记录。

## 知识点 5：可复现步骤：吞吐与延迟测量 的 串口 stty 与 pyserial 首例 配置

面向串口 stty 与 pyserial 首例的吞吐与延迟测量，按以下 对照 步骤执行（编号 R03-QS-06-009，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察串口 stty 与 pyserial 首例的 40-pin 排针，以 INTx/MSI 翻转测试脚为标记，记录 R03-QS-06-009 的延迟 45 µs 与抖动 35 ns。
2. 向串口 stty 与 pyserial 首例的吞吐与延迟测量注入 UART framing error 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-QS-06-009 的错误码与恢复路径符合预期。
3. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-QS-06-009 的 QS-06 基线，先做 40-pin 排针 最小扫描或回环验证。
4. 保存 R03-QS-06-009 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新串口 stty 与 pyserial 首例的跨栏目链接。

代码示例（编号 R03-QS-06-009，平台 Linux 开发板（树莓派/RK3568/全志），对象 串口 stty 与 pyserial 首例）：

```bash
# R03-QS-06-009 | 串口 stty 与 pyserial 首例 | 吞吐与延迟测量 | 40-pin 排针
stty -F /dev/ttyS3 38400 raw -echo -crtscts
printf 'AT+PING\r\n' > /dev/ttyS3 &
timeout 1 cat /dev/ttyS3 | head -c 64 | xxd
# RS485 需在设备树或 ioctl TIOCSRS485 配置方向脚，检查 UART framing error
```

配套检查命令（编号 R03-QS-06-009，对象 串口 stty 与 pyserial 首例，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-06-009 对照检查：串口 stty 与 pyserial 首例 / 吞吐与延迟测量
# 期望：40-pin 排针 以 1000 kHz 或 38400 bit/s 通信，INTx/MSI 正常触发，UART_DLL 读回与写入一致
# 若失败：先查 UART_LSR 状态位、上拉 6800 ohm/终端 120 ohm、共地与 UART framing error
echo "case=R03-QS-06-009 bus=uart vdd=3.3V load=400pF addr=0x49"
```

## 知识点 6：机制拆解：吞吐与延迟测量 如何作用于 串口 stty 与 pyserial 首例

把串口 stty 与 pyserial 首例的吞吐与延迟测量写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。在 Linux 开发板（树莓派/RK3568/全志） 上配置串口 stty 与 pyserial 首例的吞吐与延迟测量，通常先通过 candump 完成初始化，再读回 UART_DLL 确认时钟、位定时与引脚复用已生效。结合平台资料与 R03-QS-06-009 的检查项，Linux 下 I2C 设备通过 /dev/i2c-N 与 i2c-dev 访问，地址为 7 位，i2cget/i2cset 报 Remote I/O error 通常表示地址无应答或寄存器读失败，因此检查串口 stty 与 pyserial 首例的吞吐与延迟测量时必须把 UART_DLL 读回值与外部 40-pin 排针 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-06-009）：UART_DLL、UART_LSR 负责配置与状态，candump 与 spidev SPI_IOC_MESSAGE 用于初始化或收发刷新。本页 R03-QS-06-009 针对串口 stty 与 pyserial 首例的吞吐与延迟测量示例速率 1000 kHz、波特率 38400 bit/s、上拉 6800 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-06-009 所示串口 stty 与 pyserial 首例的吞吐与延迟测量先由 40-pin 排针 完成电平转换或复用选择，再由 UART_DLL 采样或移位，最终触发 INTx/MSI 或置状态标志。若串口 stty 与 pyserial 首例的吞吐与延迟测量在对照场景遇到长线或高阻节点，应在 40-pin 排针 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：对照与取舍：吞吐与延迟测量 的另一种实现

把串口 stty 与 pyserial 首例的吞吐与延迟测量迁移到新平台后，用同一组 1000 kHz 事务与 38400 波特率用例回归，比较 INTx/MSI 延迟与 UART_DLL 初始化差异。在 Linux 开发板（树莓派/RK3568/全志） 的文档口径中，串口 stty 与 pyserial 首例的吞吐与延迟测量的 3.3 V、1000 kHz 与 788 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R03-QS-06-009 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_DLL + INTx/MSI | 软件轮询或另一平台 candump | 实时性优先硬件外设 |
| 速率与精度 | 目标 1000 kHz / 38400 bit/s，抖动 35 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 788 µA，唤醒 45 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 candump | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 40-pin 排针 后，重新执行 R03-QS-06-009 的同一组 1000 kHz/38400 用例，若 串口 stty 与 pyserial 首例 的 吞吐与延迟测量 涉及低功耗唤醒，还需复测 45 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R03-QS-06-009 中的串口 stty 与 pyserial 首例与吞吐与延迟测量放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [国产 MCU 总线移植清单：FIFO深度与缓冲策略（进阶）](/docs/chips/r03-ch06-riscv-domestic-bus/030-ch-06-10-07)（芯片专栏 · CH-06）
- [I2C 时钟拉伸处理：上电复位与默认状态（清单）](/docs/hardware/r03-hw02-i2c-phy/007-hw-02-08-17)（硬件开发 · HW-02）
- [Modbus RTU 从机实现：总线仲裁与多主处理](/docs/software/r03-sw05-uart-protocols/017-sw-05-06-09)（软件编程 · SW-05）
- 原页互链：[深化：网络启动与 TFTP：团队协作与提交规范（验收）](/docs/quickstart/qs-06-deepen/005-shenhua-obj15-asp25)（同栏目既有页面，独立深化对应原页）
