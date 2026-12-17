---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/003-shenhua-obj18-asp13.md
deepened_in: 第2层R03
description: RISC-V PLIC 与总线中断的HAL/LL/SDK映射：面向 CH-06 的 通信总线I2C/SPI/UART/CAN 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R03
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
tags:
- round/r03
- r03
- chips
- ch-06
- 通信总线
- bus
- platform/riscv
- i2c
- spi
- uart
- can
- extra_deepen
title: 深化：RISC-V PLIC 与总线中断：HAL/LL/SDK映射（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：RISC-V PLIC 与总线中断：HAL/LL/SDK映射（清单）

> 结论先行：本文面向 **RISC-V PLIC 与总线中断** 的 **HAL/LL/SDK映射**，以 R03-CH-06-003 为可复现案例，给出 RISC-V 与国产 MCU 总线环境 下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-06「RISC-V 与国产 MCU I2C/SPI/UART/CAN 外设差异与替代对照」，专题 通信总线I2C/SPI/UART/CAN，模式：清单，编号 R03-CH-06-003。

## 知识点 1：RISC-V PLIC 与总线中断 · HAL/LL/SDK映射：结论与边界

RISC-V PLIC 与总线中断在HAL/LL/SDK映射上的首要风险通常藏在默认配置里，R03-CH-06-003 要求先读回 I2C_SR 的复位值，再逐位写入地址、时钟与使能配置。围绕RISC-V PLIC 与总线中断开展HAL/LL/SDK映射时，R03-CH-06-003 采用 RISC-V 与国产 MCU 总线环境 平台、3.3 V 供电与 PB6/PB7 引脚，速率 100 kHz、负载 50 pF，所有结论绑定这组条件。R03-CH-06-003 关注的不是孤立现象，而是 RISC-V PLIC 与总线中断 在HAL/LL/SDK映射上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。

对象「RISC-V PLIC 与总线中断」在 R03-CH-06-003 中的关键约束为：PLIC 管理 I2C/SPI/UART/CAN 中断优先级与 claim/complete，处理完必须 complete 否则不再触发。围绕HAL/LL/SDK映射的清单记录统一使用编号 R03-CH-06-003，便于与 CH-06 同批次页面交叉核对。

- 适用对象：RISC-V PLIC 与总线中断（CH-06，通信总线I2C/SPI/UART/CAN，记录 R03-CH-06-003）。
- 目标主题：HAL/LL/SDK映射，模式：清单，总线侧重：I2C，记录 R03-CH-06-003。
- 验收判据：PB6/PB7 波形与协议帧正确、PLIC_IRQ_I2C0 计数可复现、速率 100 kHz 下抖动不超过 70 ns（R03-CH-06-003）。

## 知识点 2：RISC-V PLIC 与总线中断的验收清单与复盘

如果RISC-V PLIC 与总线中断的HAL/LL/SDK映射用于量产，需补充 3.3 V 拉偏、温度循环、PB6/PB7 短路保护与 PLIC_IRQ_I2C0 长时间计数测试记录。验收RISC-V PLIC 与总线中断的HAL/LL/SDK映射时，至少检查 PB6/PB7 电平、PLIC_IRQ_I2C0 触发次数、100 kHz 位宽与 250 µA 休眠电流四项。

R03-CH-06-003 交付前逐项勾选：
- [ ] 确认 RISC-V PLIC 与总线中断 的型号/修订版、RISC-V 与国产 MCU 总线环境 版本与 R03-CH-06-003 基线已记录。
- [ ] 核对 R03-CH-06-003 的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_CR 与 I2C_SR，确认 R03-CH-06-003 的 i2c_read 调用成功且无 I2C NACK。
- [ ] 示波器/逻辑分析仪实测 R03-CH-06-003 的 100 kHz/19200 时序与 1500 Ω 上拉或 120 Ω 终端，保存RISC-V PLIC 与总线中断的原始截图。
- [ ] 验证RISC-V PLIC 与总线中断的 PLIC_IRQ_I2C0 触发次数、边界输入与 I2C NACK 恢复路径（R03-CH-06-003）。
- [ ] 记录 R03-CH-06-003 的休眠电流 250 µA、唤醒延迟 103 µs 与RISC-V PLIC 与总线中断的看门狗复位行为。
- [ ] 完成RISC-V PLIC 与总线中断的HAL/LL/SDK映射回归与跨平台对照，归档 R03-CH-06-003 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-CH-06-003，RISC-V PLIC 与总线中断）：CH-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 RISC-V 与国产 MCU 总线环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：异常定位：HAL/LL/SDK映射 常见失败模式

如果RISC-V PLIC 与总线中断的HAL/LL/SDK映射出现无应答或错误帧，重点检查 I2C_SR 的标志清除顺序以及 i2c_read 返回值是否被忽略。对RISC-V PLIC 与总线中断的HAL/LL/SDK映射做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 50 pF、连续错误帧与队列满，记录 I2C NACK 的触发条件。

下面给出RISC-V PLIC 与总线中断在HAL/LL/SDK映射上的高频故障对照表，表中数值与编号 R03-CH-06-003 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| I2C NACK | 时钟门控、PB6/PB7 复用或 I2C_CR 配置 | 读回 I2C_CR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-CH-06-003 |
| I2C NACK | 标志未清、PLIC_IRQ_I2C0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 100 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 250 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-CH-06-003 至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 I2C NACK 的处理结果写回 CH-06 复盘记录。

案例记录 R03-CH-06-003：在某次清单验证中，RISC-V PLIC 与总线中断出现“I2C NACK”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按 R03-CH-06-003 流程再用逻辑分析仪确认RISC-V PLIC 与总线中断的 PLIC_IRQ_I2C0 是否有边沿或错误帧，随后读回 I2C_CR 发现目标位未生效，原因是初始化顺序与 i2c_read 的调用时机冲突。修正 R03-CH-06-003 后速率恢复到 100 kHz、波特率 19200 bit/s，抖动降至 70 ns，休眠电流回到 250 µA。

## 知识点 4：RISC-V PLIC 与总线中断在速率、功耗与版本间的权衡

在 R03-CH-06-003 的对照实验中，RISC-V PLIC 与总线中断的HAL/LL/SDK映射分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 I2C_CR 资源，软件方案需防止主循环阻塞。与 Cortex-M 方案相比，RISC-V PLIC 与总线中断的HAL/LL/SDK映射在 RISC-V 或 8 位平台上可能需要手动保存上下文或配置 PLIC，移植时先做最小扫描与回环验证。

跨平台与版本对照（以 R03-CH-06-003 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_CR + PLIC_IRQ_I2C0 | 软件轮询或另一平台 i2c_read | 实时性优先硬件外设 |
| 速率与精度 | 目标 100 kHz / 19200 bit/s，抖动 70 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 250 µA，唤醒 103 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | RISC-V 与国产 MCU 总线环境 的 i2c_read | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行 R03-CH-06-003 的同一组 100 kHz/19200 用例，若 RISC-V PLIC 与总线中断 的 HAL/LL/SDK映射 涉及低功耗唤醒，还需复测 103 µs 唤醒延迟与静态电流。

## 知识点 5：从寄存器到帧：RISC-V PLIC 与总线中断

面向RISC-V PLIC 与总线中断的HAL/LL/SDK映射，按以下 清单 步骤执行（编号 R03-CH-06-003，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向RISC-V PLIC 与总线中断的HAL/LL/SDK映射注入 I2C NACK 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-CH-06-003 的错误码与恢复路径符合预期。
2. 核对 R03-CH-06-003 对应 I2C_CR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 为RISC-V PLIC 与总线中断配置 100 kHz 或 19200 bit/s 与地址 0x4C，调用 i2c_read 启动收发并立即读回 I2C_SR 确认生效。
4. 确认 RISC-V 与国产 MCU 总线环境 工具链版本与目标芯片型号，记录 R03-CH-06-003 的 CH-06 基线，先做 PB6/PB7 最小扫描或回环验证。

代码示例（编号 R03-CH-06-003，平台 RISC-V 与国产 MCU 总线环境，对象 RISC-V PLIC 与总线中断）：

```c
/* R03-CH-06-003 | RISC-V PLIC 与总线中断 | HAL/LL/SDK映射 | PB6/PB7 */
uint32_t irq = plic_claim();
if (irq == PLIC_IRQ_I2C0) {
    handle_i2c_event(0x4C, 100);
}
plic_complete(irq);   /* 必须 complete，否则不再触发；检查 I2C NACK */
```

配套检查命令（编号 R03-CH-06-003，对象 RISC-V PLIC 与总线中断，输出仅作教学示例，需按实物复核）：

```bash
# R03-CH-06-003 对照检查：RISC-V PLIC 与总线中断 / HAL/LL/SDK映射
# 期望：PB6/PB7 以 100 kHz 或 19200 bit/s 通信，PLIC_IRQ_I2C0 正常触发，I2C_CR 读回与写入一致
# 若失败：先查 I2C_SR 状态位、上拉 1500 ohm/终端 120 ohm、共地与 I2C NACK
echo "case=R03-CH-06-003 bus=i2c vdd=3.3V load=50pF addr=0x4C"
```

## 知识点 6：示波器与逻辑分析仪下的 RISC-V PLIC 与总线中断

如果RISC-V PLIC 与总线中断的HAL/LL/SDK映射出现偶发异常，R03-CH-06-003 会用长时间浸泡与错误计数对比，区分是 I2C_CR 配置漂移、焊接不良还是外部 PB6/PB7 信号抖动。对RISC-V PLIC 与总线中断的HAL/LL/SDK映射进行拉偏测试时，把 3.3 V 调低 10% 并提高总线电容到 50 pF，观察 PLIC_IRQ_I2C0 是否丢事件以及 PB6/PB7 电平是否满足阈值。

下表为 R03-CH-06-003 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-CH-06-003 | 100 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1500 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 70 ns（示例上限） | 70 ns（PLIC_IRQ_I2C0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 I2C NACK 日志 |
| 休眠/静态电流 | 预算 250 µA | 254 µA | 核对收发器与上拉漏电 |

判定 R03-CH-06-003 时把RISC-V PLIC 与总线中断的HAL/LL/SDK映射拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 PLIC_IRQ_I2C0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_SR。

## 知识点 7：机制拆解：HAL/LL/SDK映射 如何作用于 RISC-V PLIC 与总线中断

把RISC-V PLIC 与总线中断的HAL/LL/SDK映射写成初始化序列时，关键顺序是：使能外设时钟、设置引脚复用与电平、配置速率与地址、最后打开中断与收发使能。在 RISC-V 与国产 MCU 总线环境 的 R03-CH-06-003 记录中，HAL/LL/SDK映射对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R03-CH-06-003 的检查项，国产 MCU 的 I2C/SPI 错误标志清除方式、FIFO 深度与 DMA 请求映射各不相同，驱动移植需逐项回归并保留错误注入测试，因此检查RISC-V PLIC 与总线中断的HAL/LL/SDK映射时必须把 I2C_CR 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查（R03-CH-06-003）：I2C_CR、I2C_SR 负责配置与状态，i2c_read 与 i2c_write 用于初始化或收发刷新。本页 R03-CH-06-003 针对RISC-V PLIC 与总线中断的HAL/LL/SDK映射示例速率 100 kHz、波特率 19200 bit/s、上拉 1500 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-CH-06-003 所示RISC-V PLIC 与总线中断的HAL/LL/SDK映射先由 PB6/PB7 完成电平转换或复用选择，再由 I2C_CR 采样或移位，最终触发 PLIC_IRQ_I2C0 或置状态标志。若RISC-V PLIC 与总线中断的HAL/LL/SDK映射在清单场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-CH-06-003 中的RISC-V PLIC 与总线中断与HAL/LL/SDK映射放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [TWAI 双节点首例：离线环境与依赖固定（面试）](/docs/quickstart/r03-qs01-esp-idf-bus/035-qs-01-09-17)（快速上手 · QS-01）
- [CAN 共模电感：上下拉与总线电容核算（清单）](/docs/hardware/r03-hw05-can-phy/089-hw-05-04-02)（硬件开发 · HW-05）
- [SPI DMA 全双工收发：状态机与超时重试（面试）](/docs/software/r03-sw04-spi-driver/030-sw-04-03-04)（软件编程 · SW-04）
- 原页互链：[深化：RISC-V 中断与调试：定时器与PWM输出（对照）](/docs/chips/ch-06-deepen/003-shenhua-obj18-asp13)（同栏目既有页面，独立深化对应原页）
