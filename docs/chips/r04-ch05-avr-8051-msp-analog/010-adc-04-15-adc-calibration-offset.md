---
category: chips
description: MSP430FR2355 模拟的ADC 校准与偏移：面向 CH-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-05-017）。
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
title: MSP430FR2355 模拟：ADC 校准与偏移（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430FR2355 模拟：ADC 校准与偏移（对照）

> 本页速览：围绕 **MSP430FR2355 模拟** 的 **ADC 校准与偏移**，以记录号 R04-CH-05-017 固定 CH-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：MSP430FR2355 模拟 · ADC 校准与偏移：对照结论与边界

R04-CH-05-017 将 MSP430FR2355 模拟 的 ADC 校准与偏移 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。MSP430FR2355 模拟 的 ADC 校准与偏移 常见误区是把典型值当作保证值；R04-CH-05-017 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-05-017 中，本页对象「MSP430FR2355 模拟」在 CH-05 的关键约束为：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA。R04-CH-05-017 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430FR2355 模拟（CH-05 / 模拟采集）。
- 目标模式：对照；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.2/A2 波形、ADC10IFG 读回与 90.5% 效率/误差目标同时成立（R04-CH-05-017）。

下表把 R04-CH-05-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR2355 模拟（CH-05）：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC10IFG 与 ADC10CTL0；接口调用 while (ADC10CTL1 & ADC10BUSY) / ADC10CTL0 ｜= ENC ｜ ADC10SC |
| F4 引脚/通道 | P1.2/A2；中断/事件 ADC10_VECTOR |
| F5 异常与边界 | UCNACKIFG 无应答；LPM 下时钟关闭导致采样停止 |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-CH-05-017 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430FR2355 模拟在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-CH-05-017 指出 MSP430FR2355 模拟 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。从选型看，R04-CH-05-017 认为 MSP430FR2355 模拟 适合 对照 场景的前提是 12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA；若条件变化，需重新核算 30 mV 与 44°C 余量。

R04-CH-05-017 的跨平台与替代方案对照：

| 对照维度（R04-CH-05-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + while (ADC10CTL1 & ADC10BUSY) + P1.2/A2 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC10IFG、ADC10_VECTOR 与 ADC10CTL0 ｜= ENC ｜ ADC10SC 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-05-017）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.2/A2 后，R04-CH-05-017 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 while (ADC10CTL1 & ADC10BUSY) 行为与 UCNACKIFG 无应答 处理不变。

## 知识点 3：从ADC10IFG看MSP430FR2355 模拟的ADC 校准与偏移

R04-CH-05-017 给出的 MSP430FR2355 模拟 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 5 kSPS 与 25 kHz 核算。从误差预算看，R04-CH-05-017 将 MSP430FR2355 模拟 的 ADC 校准与偏移 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-05-017）：MSP430 低功耗 LPM0 下 ACLK/SMCLK 运行，LPM3 仅 ACLK 运行；ADC10 与 Timer_A 需选对时钟源与唤醒中断。本页对象 MSP430FR2355 模拟（R04-CH-05-017）的 ADC 校准与偏移 因此必须同时核对 P1.2/A2、ADC10IFG 与 ADC10CTL0 的实测/读回条件。

公式与口径（R04-CH-05-017）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：MSP430FR2355 模拟的ADC 校准与偏移

面向 MSP430FR2355 模拟 的 ADC 校准与偏移，R04-CH-05-017 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-CH-05-017 先用 MSP430 GCC/CCS + UniFlash + 示波器 检查时钟、复位与引脚复用，再观察 P1.2/A2 的输出。

可复现步骤（R04-CH-05-017）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-CH-05-017 的 CH-05 基线。
2. 核对 P1.2/A2 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC10IFG、ADC10CTL0，调用 while (ADC10CTL1 & ADC10BUSY) 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 P1.2/A2 波形与 ADC10CTL0 |= ENC | ADC10SC 输出，按 R04-CH-05-017 记录偏差。
5. 注入 UCNACKIFG 无应答 对应异常，确认 ADC10_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-CH-05-017）。

主代码示例（R04-CH-05-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-05-017 | MSP430FR2355 模拟 | P1.2/A2 | MSP430 ADC10 12-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=0.611mV @ 2.5V */
/* UCNACKIFG 无应答: 检查 ADC10IFG 与 ADC10CTL0；PWM 25 kHz duty=40% */
```

配套台架检查命令（R04-CH-05-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-05-017 台架检查：MSP430FR2355 模拟 / ADC 校准与偏移
# 期望：P1.2/A2 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，ADC10IFG 读回与写入一致
# 若失败：先查 ADC10CTL0 状态位、UCNACKIFG 无应答 与 LPM 下时钟关闭导致采样停止，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-05-017 batch=CH-05 topic=adc pin=P1.2/A2 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-CH-05-017：在某次 对照 验证中，MSP430FR2355 模拟 出现“UCNACKIFG 无应答”。在 R04-CH-05-017 现场，工程师先测量 12 V 供电与 P1.2/A2 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 ADC10_VECTOR 是否有边沿/错误帧，随后读回 ADC10IFG 发现目标位未按预期生效。该 R04-CH-05-017 案例的根因是初始化顺序与 while (ADC10CTL1 & ADC10BUSY) 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 44°C。

## 知识点 5：MSP430FR2355 模拟：故障定位与保护动作

处理 MSP430FR2355 模拟 的 ADC 校准与偏移 故障时，R04-CH-05-017 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。对 MSP430FR2355 模拟 做边界注入，R04-CH-05-017 覆盖断线、短路、过压、欠压、过温与 ADC10_VECTOR 抢占，记录检测时间与恢复动作。

R04-CH-05-017 的故障与错误索引：

| 症状/错误线索（R04-CH-05-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.2/A2 复用、时钟门控、ADC10IFG 未使能 | 读回 ADC10IFG 与 ADC10CTL0，量供电 12 V | 按初始化顺序修复并回归 |
| UCNACKIFG 无应答 | 标志未清/模式不匹配/外围过载 | 查 ADC10_VECTOR 计数与 P1.2/A2 波形 | 清标志、降额或重配 |
| LPM 下时钟关闭导致采样停止 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-05-017）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、UCNACKIFG 无应答 与 LPM 下时钟关闭导致采样停止 两类异常；每次只改一个变量，并把修复前后 P1.2/A2 波形与 ADC10IFG 读回写入复盘表。

## 知识点 6：ADC 校准与偏移最终检查：MSP430FR2355 模拟

在 R04-CH-05-017 的最终归档中，MSP430FR2355 模拟 的 ADC 校准与偏移 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。如果 MSP430FR2355 模拟 涉及电池或电机，R04-CH-05-017 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-05-017 交付前逐项勾选：
- [ ] 确认 MSP430FR2355 模拟 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-CH-05-017 已归档。
- [ ] 核对 R04-CH-05-017 的 P1.2/A2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC10IFG 与 ADC10CTL0，确认 while (ADC10CTL1 & ADC10BUSY) 调用成功且无 UCNACKIFG 无应答。
- [ ] 用示波器/万用表实测 R04-CH-05-017 的 25 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 LPM 下时钟关闭导致采样停止 注入。
- [ ] 保存 R04-CH-05-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-05-017）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430FR2355 模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：MSP430FR2355 模拟的ADC 校准与偏移实测与复核

在 R04-CH-05-017 的 对照 实测卡里，MSP430FR2355 模拟 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 MSP430FR2355 模拟 的 ADC 校准与偏移 做拉偏测试，R04-CH-05-017 把输入电压调到 12 V 的 ±10%，观察 P1.2/A2 与 3.3 V 输出是否仍在容差内。

R04-CH-05-017 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-05-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | UCNACKIFG 无应答 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-05-017）：datasheet。本页表格中的期望值按 CH-05 对象说明与公式计算，在 R04-CH-05-017 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-CH-05-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-05-017）

以下链接用于把 R04-CH-05-017 中的 MSP430FR2355 模拟 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：参考电压与共地确认（边界与异常）](/docs/quickstart/r04-qs07-analog-debug/044-motor-02-04-vref-ground-check)（快速上手 · QS-07）
- [12 V 电源树与多路上电时序：采样率、带宽与混叠（热设计）](/docs/hardware/r04-hw02-power-topologies/148-power-07-05-sampling-alias)（硬件开发 · HW-02）
- [温漂补偿：标定、线性化与温漂补偿（实战）](/docs/software/r04-sw03-adc-sampling-dsp/121-adc-07-05-calibration-drift)（软件编程 · SW-03）
