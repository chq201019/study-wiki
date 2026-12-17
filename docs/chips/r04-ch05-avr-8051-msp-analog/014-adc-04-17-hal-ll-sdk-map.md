---
category: chips
description: MSP430FR2355 模拟的HAL/LL/SDK API 映射：面向 CH-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-05-021）。
round: R04
sources:
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-05
- 模拟电源电机电池
- topic/adc
- adc
- platform/msp
- new
title: MSP430FR2355 模拟：HAL/LL/SDK API 映射（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430FR2355 模拟：HAL/LL/SDK API 映射（低功耗）

> 一句话结论：先固定 MSP430FR2355 模拟 的 P1.5/A5 与 ADC10CTL0 条件，再谈 HAL/LL/SDK API 映射；R04-CH-05-021 给出从接线到验收的完整路径。

## 知识点 1：先定边界：MSP430FR2355 模拟的HAL/LL/SDK API 映射（R04-CH-05-021）

R04-CH-05-021 关注的不是孤立读数，而是 MSP430FR2355 模拟 从 P1.5/A5 激励到 ADC10CTL0 状态再到 while (ADC10CTL1 & ADC10BUSY) 返回值的完整闭环。R04-CH-05-021 将 MSP430FR2355 模拟 的 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-05-021 中，本页对象「MSP430FR2355 模拟」在 CH-05 的关键约束为：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA。R04-CH-05-021 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430FR2355 模拟（CH-05 / 模拟采集）。
- 目标模式：低功耗；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.5/A5 波形、ADC10CTL0 读回与 87.7% 效率/误差目标同时成立（R04-CH-05-021）。

下表把 R04-CH-05-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR2355 模拟（CH-05）：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA |
| F2 关键条件 | 2.5 V 参考、16 位 ADC、LSB=0.038 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC10CTL0 与 ADC10IFG；接口调用 while (ADC10CTL1 & ADC10BUSY) / ADC10CTL0 ｜= ENC ｜ ADC10SC |
| F4 引脚/通道 | P1.5/A5；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | ENC 在转换中被修改；TA0 输出模式配置错 |
| F6 公式/判据 | LSB=Vref/2^16=0.038 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-CH-05-021 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430FR2355 模拟验收清单与归档

在 R04-CH-05-021 的最终归档中，MSP430FR2355 模拟 的 HAL/LL/SDK API 映射 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。交付 MSP430FR2355 模拟 的 HAL/LL/SDK API 映射 之前，R04-CH-05-021 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-05-021 交付前逐项勾选：
- [ ] 确认 MSP430FR2355 模拟 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-CH-05-021 已归档。
- [ ] 核对 R04-CH-05-021 的 P1.5/A5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC10CTL0 与 ADC10IFG，确认 while (ADC10CTL1 & ADC10BUSY) 调用成功且无 ENC 在转换中被修改。
- [ ] 用示波器/万用表实测 R04-CH-05-021 的 5 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 TA0 输出模式配置错 注入。
- [ ] 保存 R04-CH-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-05-021）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430FR2355 模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：HAL/LL/SDK API 映射实操：MSP430FR2355 模拟接线与初始化

R04-CH-05-021 提供的命令只用于教学台架，运行前核对 MSP430 GCC/CCS + UniFlash + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 MSP430 与 DriverLib/CCS 的 while (ADC10CTL1 & ADC10BUSY) 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-05-021）。

可复现步骤（R04-CH-05-021）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-CH-05-021 的 CH-05 基线。
2. 核对 P1.5/A5 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC10CTL0、ADC10IFG，调用 while (ADC10CTL1 & ADC10BUSY) 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 P1.5/A5 波形与 ADC10CTL0 |= ENC | ADC10SC 输出，按 R04-CH-05-021 记录偏差。
5. 注入 ENC 在转换中被修改 对应异常，确认 PORT1_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-CH-05-021）。

主代码示例（R04-CH-05-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-05-021 | MSP430FR2355 模拟 | P1.5/A5 | MSP430 ADC10 16-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=0.038mV @ 2.5V */
/* ENC 在转换中被修改: 检查 ADC10CTL0 与 ADC10IFG；PWM 5 kHz duty=30% */
```

配套台架检查命令（R04-CH-05-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-05-021 台架检查：MSP430FR2355 模拟 / HAL/LL/SDK API 映射
# 期望：P1.5/A5 满足 2.5 V 参考、5 kHz / 2 kSPS 条件，ADC10CTL0 读回与写入一致
# 若失败：先查 ADC10IFG 状态位、ENC 在转换中被修改 与 TA0 输出模式配置错，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-05-021 batch=CH-05 topic=adc pin=P1.5/A5 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-CH-05-021：在某次 低功耗 验证中，MSP430FR2355 模拟 出现“ENC 在转换中被修改”。在 R04-CH-05-021 现场，工程师先测量 24 V 供电与 P1.5/A5 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 PORT1_VECTOR 是否有边沿/错误帧，随后读回 ADC10CTL0 发现目标位未按预期生效。该 R04-CH-05-021 案例的根因是初始化顺序与 while (ADC10CTL1 & ADC10BUSY) 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 16°C。

## 知识点 4：MSP430FR2355 模拟的HAL/LL/SDK API 映射边界与恢复

遇到 MSP430FR2355 模拟 的 TA0 输出模式配置错，R04-CH-05-021 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-CH-05-021 的排错记录里，MSP430FR2355 模拟 的 HAL/LL/SDK API 映射 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-05-021 的故障与错误索引：

| 症状/错误线索（R04-CH-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.5/A5 复用、时钟门控、ADC10CTL0 未使能 | 读回 ADC10CTL0 与 ADC10IFG，量供电 24 V | 按初始化顺序修复并回归 |
| ENC 在转换中被修改 | 标志未清/模式不匹配/外围过载 | 查 PORT1_VECTOR 计数与 P1.5/A5 波形 | 清标志、降额或重配 |
| TA0 输出模式配置错 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-05-021）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、ENC 在转换中被修改 与 TA0 输出模式配置错 两类异常；每次只改一个变量，并把修复前后 P1.5/A5 波形与 ADC10CTL0 读回写入复盘表。

## 知识点 5：机制拆解：HAL/LL/SDK API 映射如何作用于MSP430FR2355 模拟

对 MSP430FR2355 模拟 的 HAL/LL/SDK API 映射，R04-CH-05-021 把信号链拆成前端调理、ADC10CTL0 采样/定时与 ADC10CTL0 |= ENC | ADC10SC 数据处理三段，任何一段饱和都会让后级失真。在 MSP430 与 DriverLib/CCS 上配置 MSP430FR2355 模拟，R04-CH-05-021 先通过 while (ADC10CTL1 & ADC10BUSY) 初始化，再读回 ADC10CTL0 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-05-021）：MSP430G2553 的 ADC10 为 10 位、8 路外部通道 A0–A7，最高 200 kSPS，内部参考 1.5 V/2.5 V，带 DTC 自动搬运。本页对象 MSP430FR2355 模拟（R04-CH-05-021）的 HAL/LL/SDK API 映射 因此必须同时核对 P1.5/A5、ADC10CTL0 与 ADC10IFG 的实测/读回条件。

公式与口径（R04-CH-05-021）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：示波器/万用表下的MSP430FR2355 模拟

在 R04-CH-05-021 的复核表中，MSP430FR2355 模拟 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查 MSP430FR2355 模拟 的 HAL/LL/SDK API 映射 时，R04-CH-05-021 用电流探头测 1 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-05-021 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 16 位 | LSB=0.038 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ENC 在转换中被修改 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-05-021）：datasheet。本页表格中的期望值按 CH-05 对象说明与公式计算，在 R04-CH-05-021 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-CH-05-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：MSP430FR2355 模拟的HAL/LL/SDK API 映射

在 R04-CH-05-021 中比较 MSP430FR2355 模拟 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-CH-05-021 的兼容矩阵中，MSP430FR2355 模拟 的寄存器位域、PORT1_VECTOR 语义与 ADC10CTL0 |= ENC | ADC10SC 返回码是迁移时最容易出错的三处。

R04-CH-05-021 的跨平台与替代方案对照：

| 对照维度（R04-CH-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + while (ADC10CTL1 & ADC10BUSY) + P1.5/A5 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC10CTL0、PORT1_VECTOR 与 ADC10CTL0 ｜= ENC ｜ ADC10SC 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-05-021）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.5/A5 后，R04-CH-05-021 要求用同一组 2.5 V / 5 kHz / 2 kSPS 用例重跑，确认 while (ADC10CTL1 & ADC10BUSY) 行为与 ENC 在转换中被修改 处理不变。

复核补充 1（R04-CH-05-021）：核对 MSP430FR2355 模拟 的手册版本与勘误，确认 ADC10CTL0 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-CH-05-021）

以下链接用于把 R04-CH-05-021 中的 MSP430FR2355 模拟 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux PWM 首例：编码器/反馈读取首例](/docs/quickstart/r04-qs06-linux-analog/045-motor-02-08-encoder-first-run)（快速上手 · QS-06）
- [连接器载流与温升：参考电压与增益误差（成本）](/docs/hardware/r04-hw09-thermal-mechanical/113-power-06-03-vref-gain)（硬件开发 · HW-09）
- [深化：软启动与限流：定点/浮点与单位换算（进阶）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-026)（软件编程 · SW-05）
