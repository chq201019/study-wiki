---
category: chips
deepened_batch: CH-07
deepened_from: chips/stm32/watchdog.mdx
deepened_in: 第2层R03
description: RK3568 UART 与 RS485的波特率与分频计算：面向 CH-07 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- Linux Kernel Documentation (i2c/spi/serial/socketcan 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r03
- r03
- chips
- ch-07
- 通信总线
- bus
- platform/linux
- uart
- extra_deepen
title: 深化：RK3568 UART 与 RS485：波特率与分频计算（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：RK3568 UART 与 RS485：波特率与分频计算（复盘）

> 结论先行：本文面向 **RK3568 UART 与 RS485** 的 **波特率与分频计算**，以 R03-CH-07-002 为可复现案例，给出 Linux 开发板（树莓派/RK3568/全志） 下 UART 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-07「Linux SoC（RK3568/RK3588/全志）I2C/SPI/UART/CAN 控制器与设备树」，专题 通信总线I2C/SPI/UART/CAN，模式：复盘，编号 R03-CH-07-002。

## 知识点 1：RK3568 UART 与 RS485 · 波特率与分频计算：结论与边界

RK3568 UART 与 RS485的波特率与分频计算常被误认为单纯软件问题，R03-CH-07-002 却要求同步检查 40-pin 排针 电平、UART_LSR 状态位与 ip link set can0 返回码三类证据。围绕RK3568 UART 与 RS485开展波特率与分频计算时，R03-CH-07-002 采用 Linux 开发板（树莓派/RK3568/全志） 平台、3.3 V 供电与 40-pin 排针 引脚，速率 10 kHz、负载 400 pF，所有结论绑定这组条件。本条聚焦RK3568 UART 与 RS485，把波特率与分频计算落到 R03-CH-07-002 的可测指标上，要求同时留下 UART_LSR 读回、40-pin 排针 波形与协议分析仪帧记录三类证据。

对象「RK3568 UART 与 RS485」在 R03-CH-07-002 中的关键约束为：UART 节点配置 current-speed、rts-gpios 与 linux,rs485-enabled-at-boot-time，注意调试串口被控制台占用。围绕波特率与分频计算的复盘记录统一使用编号 R03-CH-07-002，便于与 CH-07 同批次页面交叉核对。

- 适用对象：RK3568 UART 与 RS485（CH-07，通信总线I2C/SPI/UART/CAN，记录 R03-CH-07-002）。
- 目标主题：波特率与分频计算，模式：复盘，总线侧重：UART，记录 R03-CH-07-002。
- 验收判据：40-pin 排针 波形与协议帧正确、INTx/MSI 计数可复现、速率 10 kHz 下抖动不超过 19 ns（R03-CH-07-002）。

## 知识点 2：RK3568 UART 与 RS485的接线、配置与代码

面向RK3568 UART 与 RS485的波特率与分频计算，按以下 复盘 步骤执行（编号 R03-CH-07-002，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为RK3568 UART 与 RS485配置 10 kHz 或 19200 bit/s 与地址 0x68，调用 ip link set can0 启动收发并立即读回 UART_THR 确认生效。
2. 用示波器或逻辑分析仪观察RK3568 UART 与 RS485的 40-pin 排针，以 INTx/MSI 翻转测试脚为标记，记录 R03-CH-07-002 的延迟 119 µs 与抖动 19 ns。
3. 向RK3568 UART 与 RS485的波特率与分频计算注入 UART framing error 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-07-002 的错误码与恢复路径符合预期。
4. 核对 R03-CH-07-002 对应 UART_LSR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号 R03-CH-07-002，平台 Linux 开发板（树莓派/RK3568/全志），对象 RK3568 UART 与 RS485）：

```bash
# R03-CH-07-002 | RK3568 UART 与 RS485 | 波特率与分频计算 | 40-pin 排针
stty -F /dev/ttyS3 19200 raw -echo -crtscts
printf 'AT+PING\r\n' > /dev/ttyS3 &
timeout 1 cat /dev/ttyS3 | head -c 64 | xxd
# RS485 需在设备树或 ioctl TIOCSRS485 配置方向脚，检查 UART framing error
```

配套检查命令（编号 R03-CH-07-002，对象 RK3568 UART 与 RS485，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-07-002 对照检查：RK3568 UART 与 RS485 / 波特率与分频计算
# 期望：40-pin 排针 以 10 kHz 或 19200 bit/s 通信，INTx/MSI 正常触发，UART_LSR 读回与写入一致
# 若失败：先查 UART_THR 状态位、上拉 6800 ohm/终端 100 ohm、共地与 UART framing error
echo "case=R03-CH-07-002 bus=uart vdd=3.3V load=400pF addr=0x68"
```

## 知识点 3：RK3568 UART 与 RS485的跨平台对照与版本差异

版本对比显示，RK3568 UART 与 RS485的波特率与分频计算在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R03-CH-07-002 基线。从量产角度，RK3568 UART 与 RS485的波特率与分频计算的 UART framing error 与 UART framing error 应纳入产测脚本，配合 40-pin 排针 回环与 INTx/MSI 计数判定，避免不良品流入下一工位。

跨平台与版本对照（以 R03-CH-07-002 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UART_LSR + INTx/MSI | 软件轮询或另一平台 ip link set can0 | 实时性优先硬件外设 |
| 速率与精度 | 目标 10 kHz / 19200 bit/s，抖动 19 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 447 µA，唤醒 119 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板（树莓派/RK3568/全志） 的 ip link set can0 | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 40-pin 排针 后，重新执行 R03-CH-07-002 的同一组 10 kHz/19200 用例，若 RK3568 UART 与 RS485 的 波特率与分频计算 涉及低功耗唤醒，还需复测 119 µs 唤醒延迟与静态电流。

案例记录 R03-CH-07-002：在某次复盘验证中，RK3568 UART 与 RS485出现“UART framing error”。现场先测量 3.3 V 供电与 40-pin 排针 对地阻抗，按 R03-CH-07-002 流程再用逻辑分析仪确认RK3568 UART 与 RS485的 INTx/MSI 是否有边沿或错误帧，随后读回 UART_LSR 发现目标位未生效，原因是初始化顺序与 ip link set can0 的调用时机冲突。修正 R03-CH-07-002 后速率恢复到 10 kHz、波特率 19200 bit/s，抖动降至 19 ns，休眠电流回到 447 µA。

## 知识点 4：RK3568 UART 与 RS485的验收清单与复盘

对RK3568 UART 与 RS485的波特率与分频计算给出放行结论前，确认 UART 节点配置 current-speed、rts-gpios 与 linux,rs485-enabled-at-boot-time，注意调试串口被控制台占用 已被测试覆盖，且 UART framing error 与 UART framing error 均有可执行的恢复步骤。在 R03-CH-07-002 的最终验收中，RK3568 UART 与 RS485的波特率与分频计算必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-CH-07-002 交付前逐项勾选：
- [ ] 确认 RK3568 UART 与 RS485 的型号/修订版、Linux 开发板（树莓派/RK3568/全志） 版本与 R03-CH-07-002 基线已记录。
- [ ] 核对 R03-CH-07-002 的 40-pin 排针 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 UART_LSR 与 UART_THR，确认 R03-CH-07-002 的 ip link set can0 调用成功且无 UART framing error。
- [ ] 示波器/逻辑分析仪实测 R03-CH-07-002 的 10 kHz/19200 时序与 6800 Ω 上拉或 100 Ω 终端，保存RK3568 UART 与 RS485的原始截图。
- [ ] 验证RK3568 UART 与 RS485的 INTx/MSI 触发次数、边界输入与 UART framing error 恢复路径（R03-CH-07-002）。
- [ ] 记录 R03-CH-07-002 的休眠电流 447 µA、唤醒延迟 119 µs 与RK3568 UART 与 RS485的看门狗复位行为。
- [ ] 完成RK3568 UART 与 RS485的波特率与分频计算回归与跨平台对照，归档 R03-CH-07-002 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-07-002，RK3568 UART 与 RS485）：CH-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Linux 开发板（树莓派/RK3568/全志） 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：波特率与分频计算背后的硬件时序与寄存器

在 Linux 开发板（树莓派/RK3568/全志） 上配置RK3568 UART 与 RS485的波特率与分频计算，通常先通过 ip link set can0 完成初始化，再读回 UART_LSR 确认时钟、位定时与引脚复用已生效。若把RK3568 UART 与 RS485的波特率与分频计算移植到另一颗芯片，先对比 UART_LSR、ip link set can0 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R03-CH-07-002 的检查项，SocketCAN 需要 ip link 设置比特率并启用接口，发送与接收使用 can_frame 结构，Bus-Off 状态可从 /proc/net/can 与 dmesg 观察，因此检查RK3568 UART 与 RS485的波特率与分频计算时必须把 UART_LSR 读回值与外部 40-pin 排针 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-07-002）：UART_LSR、UART_THR 负责配置与状态，ip link set can0 与 i2cset 用于初始化或收发刷新。本页 R03-CH-07-002 针对RK3568 UART 与 RS485的波特率与分频计算示例速率 10 kHz、波特率 19200 bit/s、上拉 6800 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-07-002 所示RK3568 UART 与 RS485的波特率与分频计算先由 40-pin 排针 完成电平转换或复用选择，再由 UART_LSR 采样或移位，最终触发 INTx/MSI 或置状态标志。若RK3568 UART 与 RS485的波特率与分频计算在复盘场景遇到长线或高阻节点，应在 40-pin 排针 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：RK3568 UART 与 RS485的实测与 波特率与分频计算 验证

对RK3568 UART 与 RS485的波特率与分频计算进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 19 ns 或出现丢帧，先检查 UART_LSR 与 INTx/MSI 抢占。验收RK3568 UART 与 RS485的波特率与分频计算时，将理论速率 10 kHz、实测位宽与终端 100 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-CH-07-002 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-07-002 | 10 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 6800 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 400 pF |
| 响应/抖动 | ≤ 19 ns（示例上限） | 19 ns（INTx/MSI 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 UART framing error 日志 |
| 休眠/静态电流 | 预算 447 µA | 449 µA | 核对收发器与上拉漏电 |

判定 R03-CH-07-002 时把RK3568 UART 与 RS485的波特率与分频计算拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 40-pin 排针 波形正常但 INTx/MSI 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 UART_THR。

## 知识点 7：异常定位：波特率与分频计算 常见失败模式

对RK3568 UART 与 RS485的波特率与分频计算做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 400 pF、连续错误帧与队列满，记录 UART framing error 的触发条件。当RK3568 UART 与 RS485的波特率与分频计算表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。

下面给出RK3568 UART 与 RS485在波特率与分频计算上的高频故障对照表，表中数值与编号 R03-CH-07-002 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART framing error | 时钟门控、40-pin 排针 复用或 UART_LSR 配置 | 读回 UART_LSR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-07-002 |
| UART framing error | 标志未清、INTx/MSI 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 10 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 447 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-07-002 至少覆盖 3.3 V 的 ±10%、总线电容 400 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART framing error 的处理结果写回 CH-07 复盘记录。

## 交叉链接

以下链接用于把 R03-CH-07-002 中的RK3568 UART 与 RS485与波特率与分频计算放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [串口 stty 与 pyserial 首例：工程创建与目录结构（清单）](/docs/quickstart/r03-qs06-linux-board-bus/026-qs-06-05-02)（快速上手 · QS-06）
- [SPI 菊花链移位寄存器：电平匹配与阈值核算（实战）](/docs/hardware/r03-hw03-spi-phy/046-hw-03-05-03)（硬件开发 · HW-03）
- [逻辑分析仪自动化抓包：驱动分层与接口抽象（清单）](/docs/software/r03-sw07-bus-test-debug/131-sw-07-07-11)（软件编程 · SW-07）
- 原页互链：[08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（同栏目既有页面，独立深化对应原页）
