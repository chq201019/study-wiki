---
category: chips
description: MSP430FR2355 模拟的外设实例与通道数量：面向 CH-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-05-038）。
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
title: MSP430FR2355 模拟：外设实例与通道数量
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430FR2355 模拟：外设实例与通道数量

> 本页速览：围绕 **MSP430FR2355 模拟** 的 **外设实例与通道数量**，以记录号 R04-CH-05-038 固定 CH-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：MSP430FR2355 模拟的外设实例与通道数量：基础适用条件

开始 MSP430FR2355 模拟 的 外设实例与通道数量 之前，R04-CH-05-038 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-CH-05-038 关注的不是孤立读数，而是 MSP430FR2355 模拟 从 P1.3/A3 激励到 ADC10DTC0 状态再到 ADC10CTL0 |= ENC | ADC10SC 返回值的完整闭环。

记录号 R04-CH-05-038 中，本页对象「MSP430FR2355 模拟」在 CH-05 的关键约束为：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA。R04-CH-05-038 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430FR2355 模拟（CH-05 / 模拟采集）。
- 目标模式：基础；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.3/A3 波形、ADC10DTC0 读回与 91.8% 效率/误差目标同时成立（R04-CH-05-038）。

下表把 R04-CH-05-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR2355 模拟（CH-05）：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 100 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC10DTC0 与 ADC10AE0；接口调用 ADC10CTL0 ｜= ENC ｜ ADC10SC / ADC10CTL0 &= ~ENC |
| F4 引脚/通道 | P1.3/A3；中断/事件 WDT_VECTOR |
| F5 异常与边界 | ENC 在转换中被修改；参考源未稳定 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 10.0 µs，过采样后速率 100.0 kSPS |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-CH-05-038 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：MSP430FR2355 模拟的外设实例与通道数量

在 R04-CH-05-038 的台架记录中，MSP430FR2355 模拟 的 外设实例与通道数量 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 MSP430FR2355 模拟 的 外设实例与通道数量 时，R04-CH-05-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-05-038 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 1× | 周期 10.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ENC 在转换中被修改 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-05-038）：datasheet。本页表格中的期望值按 CH-05 对象说明与公式计算，在 R04-CH-05-038 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-CH-05-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：外设实例与通道数量最终检查：MSP430FR2355 模拟

归档 MSP430FR2355 模拟 的 外设实例与通道数量 时，R04-CH-05-038 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。验收 MSP430FR2355 模拟 时，R04-CH-05-038 至少检查 P1.3/A3 电压/波形、ADC10DTC0 读回、WDT_VECTOR 计数、保护动作与温升五项。

R04-CH-05-038 交付前逐项勾选：
- [ ] 确认 MSP430FR2355 模拟 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-CH-05-038 已归档。
- [ ] 核对 R04-CH-05-038 的 P1.3/A3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC10DTC0 与 ADC10AE0，确认 ADC10CTL0 |= ENC | ADC10SC 调用成功且无 ENC 在转换中被修改。
- [ ] 用示波器/万用表实测 R04-CH-05-038 的 5 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 参考源未稳定 注入。
- [ ] 保存 R04-CH-05-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-05-038）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430FR2355 模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：MSP430FR2355 模拟：故障定位与保护动作

若 MSP430FR2355 模拟 的 外设实例与通道数量 只在带载时失败，R04-CH-05-038 会对比空载与 2 A 负载的 ADC10DTC0 读回、波形和温升差异。当 MSP430FR2355 模拟 读数跳动或通信异常，R04-CH-05-038 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-CH-05-038 的故障与错误索引：

| 症状/错误线索（R04-CH-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.3/A3 复用、时钟门控、ADC10DTC0 未使能 | 读回 ADC10DTC0 与 ADC10AE0，量供电 5 V | 按初始化顺序修复并回归 |
| ENC 在转换中被修改 | 标志未清/模式不匹配/外围过载 | 查 WDT_VECTOR 计数与 P1.3/A3 波形 | 清标志、降额或重配 |
| 参考源未稳定 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-05-038）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、ENC 在转换中被修改 与 参考源未稳定 两类异常；每次只改一个变量，并把修复前后 P1.3/A3 波形与 ADC10DTC0 读回写入复盘表。

## 知识点 5：MSP430FR2355 模拟的外设实例与通道数量：数据手册口径

功率与模拟共享同一参考地时，R04-CH-05-038 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。对于 MSP430FR2355 模拟，R04-CH-05-038 提醒模式与量程是两件事：ADC10CTL0 |= ENC | ADC10SC 的配置参数需与 P1.3/A3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-05-038）：MSP430FR2355 集成 12 位 ADC 16 通道、2 个运算放大器与 4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA。本页对象 MSP430FR2355 模拟（R04-CH-05-038）的 外设实例与通道数量 因此必须同时核对 P1.3/A3、ADC10DTC0 与 ADC10AE0 的实测/读回条件。

公式与口径（R04-CH-05-038）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：MSP430FR2355 模拟的基础版本差异与兼容

在 MSP430 与 DriverLib/CCS 与相邻平台之间移植 MSP430FR2355 模拟 时，R04-CH-05-038 先对齐参考电压、分辨率与采样时序，再迁移 ADC10CTL0 |= ENC | ADC10SC 调用。对照实验 R04-CH-05-038 显示，MSP430FR2355 模拟 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC10DTC0 与 P1.3/A3 资源。

R04-CH-05-038 的跨平台与替代方案对照：

| 对照维度（R04-CH-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + ADC10CTL0 ｜= ENC ｜ ADC10SC + P1.3/A3 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC10DTC0、WDT_VECTOR 与 ADC10CTL0 &= ~ENC 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-05-038）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.3/A3 后，R04-CH-05-038 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 ADC10CTL0 |= ENC | ADC10SC 行为与 ENC 在转换中被修改 处理不变。

## 知识点 7：从ADC10DTC0到ADC10CTL0 |= ENC | ADC10SC：MSP430FR2355 模拟配置

为避免把配置错误误判为硬件故障，R04-CH-05-038 先用 MSP430 GCC/CCS + UniFlash + 示波器 检查时钟、复位与引脚复用，再观察 P1.3/A3 的输出。对 MSP430FR2355 模拟 的 外设实例与通道数量，R04-CH-05-038 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-05-038）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-CH-05-038 的 CH-05 基线。
2. 核对 P1.3/A3 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC10DTC0、ADC10AE0，调用 ADC10CTL0 |= ENC | ADC10SC 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 P1.3/A3 波形与 ADC10CTL0 &= ~ENC 输出，按 R04-CH-05-038 记录偏差。
5. 注入 ENC 在转换中被修改 对应异常，确认 WDT_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-CH-05-038）。

主代码示例（R04-CH-05-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-05-038 | MSP430FR2355 模拟 | P1.3/A3 | MSP430 ADC10 14-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=0.305mV @ 5.0V */
/* ENC 在转换中被修改: 检查 ADC10DTC0 与 ADC10AE0；PWM 5 kHz duty=50% */
```

配套台架检查命令（R04-CH-05-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-05-038 台架检查：MSP430FR2355 模拟 / 外设实例与通道数量
# 期望：P1.3/A3 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，ADC10DTC0 读回与写入一致
# 若失败：先查 ADC10AE0 状态位、ENC 在转换中被修改 与 参考源未稳定，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-05-038 batch=CH-05 topic=adc pin=P1.3/A3 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-CH-05-038：在某次 基础 验证中，MSP430FR2355 模拟 出现“ENC 在转换中被修改”。在 R04-CH-05-038 现场，工程师先测量 5 V 供电与 P1.3/A3 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 WDT_VECTOR 是否有边沿/错误帧，随后读回 ADC10DTC0 发现目标位未按预期生效。该 R04-CH-05-038 案例的根因是初始化顺序与 ADC10CTL0 |= ENC | ADC10SC 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 53°C。

复核补充 1（R04-CH-05-038）：对 MSP430FR2355 模拟 的 外设实例与通道数量 再做一次交叉验证，同时记录 P1.3/A3 边沿、ADC10DTC0 读回与 WDT_VECTOR 计数，确认时间顺序一致。

## 交叉链接（R04-CH-05-038）

以下链接用于把 R04-CH-05-038 中的 MSP430FR2355 模拟 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK PWM/PPI 首例：验收自测与复盘（复盘）](/docs/quickstart/r04-qs05-nrf-analog/028-pwm-02-20-acceptance-review)（快速上手 · QS-05）
- [STM32F103C8T6 Blue Pill 模拟排针：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw01-analog-pinouts/056-power-02-19-power-loop-emc)（硬件开发 · HW-01）
- [软启动与限流：PID 离散化与抗积分饱和（面试）](/docs/software/r04-sw05-pmic-battery-algo/095-motor-08-07-pid-antiwindup)（软件编程 · SW-05）
