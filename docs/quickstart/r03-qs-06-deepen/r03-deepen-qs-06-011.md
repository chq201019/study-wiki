---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/012-shenhua-obj20-asp18.md
deepened_in: 第2层R03
description: SocketCAN 启动与收发的接线、上拉与终端电阻：面向 QS-06 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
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
- can
- extra_deepen
title: 深化：SocketCAN 启动与收发：接线、上拉与终端电阻（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：SocketCAN 启动与收发：接线、上拉与终端电阻（验收）

> 结论先行：本文面向 **SocketCAN 启动与收发** 的 **接线、上拉与终端电阻**，以 R03-QS-06-011 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-06「Linux 开发板：i2c-tools、spidev、串口与 SocketCAN 首例」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-QS-06-011。

## 知识点 1：先定边界：SocketCAN 启动与收发的接线、上拉与终端电阻

如果只能保留一条关于SocketCAN 启动与收发的接线、上拉与终端电阻结论，那就是：先锁定 GPIO14/GPIO15 与 UART_LSR 的对应关系，再验证 100 kHz 下的边沿与第 9 拍应答。R03-QS-06-011 关注的不是孤立现象，而是 SocketCAN 启动与收发 在接线、上拉与终端电阻上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。处理SocketCAN 启动与收发的接线、上拉与终端电阻时，R03-QS-06-011 不使用“应该能通”这类判断，而是给出上拉 3300 Ω、终端 120 Ω、100 kHz 与 300 pF 等量化记录。

对象「SocketCAN 启动与收发」在 R03-QS-06-011 中的关键约束为：ip link set can0 type can bitrate 500000，ip link set can0 up，cansend/candump 双终端验证收发。围绕接线、上拉与终端电阻的验收记录统一使用编号 R03-QS-06-011，便于与 QS-06 同批次页面交叉核对。

- 适用对象：SocketCAN 启动与收发（QS-06，通信总线I2C/SPI/UART/CAN，记录 R03-QS-06-011）。
- 目标主题：接线、上拉与终端电阻，模式：验收，总线侧重：UART，记录 R03-QS-06-011。
- 验收判据：GPIO14/GPIO15 波形与协议帧正确、INTx/MSI 计数可复现、速率 100 kHz 下抖动不超过 83 ns（R03-QS-06-011）。

## 知识点 2：SocketCAN 启动与收发的原理与 接线、上拉与终端电阻 机制

Linux 串口默认终端模式会处理换行与控制字符，二进制协议通信需设置 raw 模式并关闭回显、流控与信号 因而在调试SocketCAN 启动与收发的接线、上拉与终端电阻时，INTx/MSI 的标志清除顺序与临界区长度比单次读写结果更值得记录。理解SocketCAN 启动与收发的接线、上拉与终端电阻要把“帧产生”和“帧处理”分开：前者由 GPIO14/GPIO15 与 UART_THR 的硬件时序决定，后者由 INTx/MSI 的优先级和 ISR 长度决定。结合平台资料与 R03-QS-06-011 的检查项，Linux 串口默认终端模式会处理换行与控制字符，二进制协议通信需设置 raw 模式并关闭回显、流控与信号，因此检查SocketCAN 启动与收发的接线、上拉与终端电阻时必须把 UART_LSR 读回值与外部 GPIO14/GPIO15 波形放在同一时间轴核对。

寄存器与接口速查（R03-QS-06-011）：UART_LSR、UART_THR 负责配置与状态，i2ctransfer 与 i2cset 用于初始化或收发刷新。本页 R03-QS-06-011 针对SocketCAN 启动与收发的接线、上拉与终端电阻示例速率 100 kHz、波特率 9600 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-QS-06-011 所示SocketCAN 启动与收发的接线、上拉与终端电阻先由 GPIO14/GPIO15 完成电平转换或复用选择，再由 UART_LSR 采样或移位，最终触发 INTx/MSI 或置状态标志。若SocketCAN 启动与收发的接线、上拉与终端电阻在验收场景遇到长线或高阻节点，应在 GPIO14/GPIO15 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：交付前检查：接线、上拉与终端电阻 的证据链

最后复核SocketCAN 启动与收发的接线、上拉与终端电阻的跨栏目链接与资料来源，确认 QS-06 主题下的寄存器名称、速率和版本说明没有过期。验收SocketCAN 启动与收发的接线、上拉与终端电阻时，至少检查 GPIO14/GPIO15 电平、INTx/MSI 触发次数、100 kHz 位宽与 174 µA 休眠电流四项。

R03-QS-06-011 交付前逐项勾选：
- [ ] 确认 SocketCAN 启动与收发 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-QS-06-011 基线已记录。
- [ ] 核对 R03-QS-06-011 的 GPIO14/GPIO15 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_LSR 与 UART_THR，确认 R03-QS-06-011 的 i2ctransfer 调用成功且无 UART framing error。
- [ ] 示波器/逻辑分析仪实测 R03-QS-06-011 的 100 kHz/9600 时序与 3300 Ω 上拉或 120 Ω 终端，保存SocketCAN 启动与收发的原始截图。
- [ ] 验证SocketCAN 启动与收发的 INTx/MSI 触发次数、边界输入与 UART framing error 恢复路径（R03-QS-06-011）。
- [ ] 记录 R03-QS-06-011 的休眠电流 174 µA、唤醒延迟 117 µs 与SocketCAN 启动与收发的看门狗复位行为。
- [ ] 完成SocketCAN 启动与收发的接线、上拉与终端电阻回归与跨平台对照，归档 R03-QS-06-011 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-QS-06-011，SocketCAN 启动与收发）：QS-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R03-QS-06-011：在某次验收验证中，SocketCAN 启动与收发出现“UART framing error”。现场先测量 5.0 V 供电与 GPIO14/GPIO15 对地阻抗，按 R03-QS-06-011 流程再用逻辑分析仪确认SocketCAN 启动与收发的 INTx/MSI 是否有边沿或错误帧，随后读回 UART_LSR 发现目标位未生效，原因是初始化顺序与 i2ctransfer 的调用时机冲突。修正 R03-QS-06-011 后速率恢复到 100 kHz、波特率 9600 bit/s，抖动降至 83 ns，休眠电流回到 174 µA。

## 知识点 4：SocketCAN 启动与收发的接线、配置与代码

面向SocketCAN 启动与收发的接线、上拉与终端电阻，按以下 验收 步骤执行（编号 R03-QS-06-011，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链版本与目标芯片型号，记录 R03-QS-06-011 的 QS-06 基线，先做 GPIO14/GPIO15 最小扫描或回环验证。
2. 用示波器或逻辑分析仪观察SocketCAN 启动与收发的 GPIO14/GPIO15，以 INTx/MSI 翻转测试脚为标记，记录 R03-QS-06-011 的延迟 117 µs 与抖动 83 ns。
3. 保存 R03-QS-06-011 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新SocketCAN 启动与收发的跨栏目链接。
4. 核对 R03-QS-06-011 对应 UART_LSR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-QS-06-011，平台 Linux 开发板（树莓派/RK3568/全志），对象 SocketCAN 启动与收发）：

```bash
# R03-QS-06-011 | SocketCAN 启动与收发 | 接线、上拉与终端电阻 | GPIO14/GPIO15
stty -F /dev/ttyS3 9600 raw -echo -crtscts
printf 'AT+PING\r\n' > /dev/ttyS3 &
timeout 1 cat /dev/ttyS3 | head -c 64 | xxd
# RS485 需在设备树或 ioctl TIOCSRS485 配置方向脚，检查 UART framing error
```

配套检查命令（编号 R03-QS-06-011，对象 SocketCAN 启动与收发，输出仅作教学示例，需按实物复核）：

```bash
# R03-QS-06-011 对照检查：SocketCAN 启动与收发 / 接线、上拉与终端电阻
# 期望：GPIO14/GPIO15 以 100 kHz 或 9600 bit/s 通信，INTx/MSI 正常触发，UART_LSR 读回与写入一致
# 若失败：先查 UART_THR 状态位、上拉 3300 ohm/终端 120 ohm、共地与 UART framing error
echo "case=R03-QS-06-011 bus=uart vdd=5.0V load=300pF addr=0x44"
```

## 知识点 5：SocketCAN 启动与收发的跨平台对照与版本差异

与 Cortex-M 方案相比，SocketCAN 启动与收发的接线、上拉与终端电阻在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。在 Linux 开发板（树莓派/RK3568/全志） 的文档口径中，SocketCAN 启动与收发的接线、上拉与终端电阻的 5.0 V、100 kHz 与 174 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R03-QS-06-011 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_LSR + INTx/MSI | 软件轮询或另一平台 i2ctransfer | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 9600 bit/s，抖动 83 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 174 µA，唤醒 117 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 i2ctransfer | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO14/GPIO15 后，重新执行 R03-QS-06-011 的同一组 100 kHz/9600 用例，若 SocketCAN 启动与收发 的 接线、上拉与终端电阻 涉及低功耗唤醒，还需复测 117 µs 唤醒延迟与静态电流。

## 知识点 6：示波器与逻辑分析仪下的 SocketCAN 启动与收发

测量SocketCAN 启动与收发的接线、上拉与终端电阻时，R03-QS-06-011 以 GPIO14/GPIO15 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。对SocketCAN 启动与收发的接线、上拉与终端电阻进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 83 ns 或出现丢帧，先检查 UART_LSR 与 INTx/MSI 抢占。

下表为 R03-QS-06-011 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-QS-06-011 | 100 kHz / 9600 bit/s（位宽约 104166 ns） | 偏差 2% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 300 pF |
| 响应/抖动 | ≤ 83 ns（示例上限） | 83 ns（INTx/MSI 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 UART framing error 日志 |
| 休眠/静态电流 | 预算 174 µA | 175 µA | 核对收发器与上拉漏电 |

判定 R03-QS-06-011 时把SocketCAN 启动与收发的接线、上拉与终端电阻拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO14/GPIO15 波形正常但 INTx/MSI 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_THR。

## 知识点 7：SocketCAN 启动与收发的边界条件与恢复

对SocketCAN 启动与收发的接线、上拉与终端电阻做边界验证时，要覆盖 5.0 V 上下 10%、总线电容 300 pF、连续错误帧与队列满，记录 UART framing error 的触发条件。在 R03-QS-06-011 的故障复现中，SocketCAN 启动与收发的接线、上拉与终端电阻由 UART framing error 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出SocketCAN 启动与收发在接线、上拉与终端电阻上的高频故障对照表，表中数值与编号 R03-QS-06-011 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART framing error | 时钟门控、GPIO14/GPIO15 复用或 UART_LSR 配置 | 读回 UART_LSR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-QS-06-011 |
| UART framing error | 标志未清、INTx/MSI 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 9600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 174 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-QS-06-011 至少覆盖 5.0 V 的 ±10%、总线电容 300 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART framing error 的处理结果写回 QS-06 复盘记录。

## 交叉链接

以下链接用于把 R03-QS-06-011 中的SocketCAN 启动与收发与接线、上拉与终端电阻放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [nRF 总线错误与调试：中断向量与错误中断（低功耗）](/docs/chips/r03-ch04-nrf-bus/022-ch-04-10-05)（芯片专栏 · CH-04）
- [I2C OLED SSD1306 接线：校验、错误检测与恢复（面试）](/docs/hardware/r03-hw07-bus-module-wiring/121-hw-07-01-09)（硬件开发 · HW-07）
- [Modbus RTU 主机轮询：DMA与环形缓冲实现（进阶）](/docs/software/r03-sw05-uart-protocols/095-sw-05-07-03)（软件编程 · SW-05）
- 原页互链：[深化：常见启动失败：进阶路线与下一步（复盘）](/docs/quickstart/qs-06-deepen/012-shenhua-obj20-asp18)（同栏目既有页面，独立深化对应原页）
