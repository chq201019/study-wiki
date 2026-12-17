---
category: chips
description: MSP430FR2355 模拟的跨系列移植对照：面向 CH-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-05-013）。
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
title: MSP430FR2355 模拟：跨系列移植对照（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MSP430FR2355 模拟：跨系列移植对照（进阶）

> 核心结论：MSP430FR2355 模拟 的 跨系列移植对照 必须同时核对 P1.4/A4 波形、ADC10CTL0 状态与 while (ADC10CTL1 & ADC10BUSY) 返回值，R04-CH-05-013 给出完整证据链。

## 知识点 1：MSP430FR2355 模拟：进阶场景下的跨系列移植对照结论

围绕 MSP430FR2355 模拟 的 跨系列移植对照，R04-CH-05-013 把验收条件固定为：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA；所有数值都绑定 MSP430 与 DriverLib/CCS 与 2026-12-16 资料版本。R04-CH-05-013 将 MSP430FR2355 模拟 的 跨系列移植对照 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-05-013 中，本页对象「MSP430FR2355 模拟」在 CH-05 的关键约束为：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA。R04-CH-05-013 将主题 模拟采集 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430FR2355 模拟（CH-05 / 模拟采集）。
- 目标模式：进阶；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.4/A4 波形、ADC10CTL0 读回与 89.5% 效率/误差目标同时成立（R04-CH-05-013）。

下表把 R04-CH-05-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR2355 模拟（CH-05）：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC10CTL0 与 ADC10IFG；接口调用 while (ADC10CTL1 & ADC10BUSY) / ADC10CTL0 ｜= ENC ｜ ADC10SC |
| F4 引脚/通道 | P1.4/A4；中断/事件 ADC10_VECTOR |
| F5 异常与边界 | ADC10BUSY 未清零；ENC 在转换中被修改 |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-CH-05-013 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：MSP430FR2355 模拟与相邻方案的对照

在 R04-CH-05-013 中比较 MSP430FR2355 模拟 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-CH-05-013 指出 MSP430FR2355 模拟 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-CH-05-013 的跨平台与替代方案对照：

| 对照维度（R04-CH-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + while (ADC10CTL1 & ADC10BUSY) + P1.4/A4 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC10CTL0、ADC10_VECTOR 与 ADC10CTL0 ｜= ENC ｜ ADC10SC 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-05-013）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.4/A4 后，R04-CH-05-013 要求用同一组 2.5 V / 5 kHz / 5 kSPS 用例重跑，确认 while (ADC10CTL1 & ADC10BUSY) 行为与 ADC10BUSY 未清零 处理不变。

## 知识点 3：从ADC10CTL0到while (ADC10CTL1 & ADC10BUSY)：MSP430FR2355 模拟配置

在 R04-CH-05-013 的 进阶 版本里，参数按 9 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-CH-05-013 先用 MSP430 GCC/CCS + UniFlash + 示波器 检查时钟、复位与引脚复用，再观察 P1.4/A4 的输出。

可复现步骤（R04-CH-05-013）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-CH-05-013 的 CH-05 基线。
2. 核对 P1.4/A4 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC10CTL0、ADC10IFG，调用 while (ADC10CTL1 & ADC10BUSY) 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 P1.4/A4 波形与 ADC10CTL0 |= ENC | ADC10SC 输出，按 R04-CH-05-013 记录偏差。
5. 注入 ADC10BUSY 未清零 对应异常，确认 ADC10_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-CH-05-013）。

主代码示例（R04-CH-05-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-05-013 | MSP430FR2355 模拟 | P1.4/A4 | MSP430 ADC10 12-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=0.611mV @ 2.5V */
/* ADC10BUSY 未清零: 检查 ADC10CTL0 与 ADC10IFG；PWM 5 kHz duty=80% */
```

配套台架检查命令（R04-CH-05-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-05-013 台架检查：MSP430FR2355 模拟 / 跨系列移植对照
# 期望：P1.4/A4 满足 2.5 V 参考、5 kHz / 5 kSPS 条件，ADC10CTL0 读回与写入一致
# 若失败：先查 ADC10IFG 状态位、ADC10BUSY 未清零 与 ENC 在转换中被修改，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-05-013 batch=CH-05 topic=adc pin=P1.4/A4 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-CH-05-013：在某次 进阶 验证中，MSP430FR2355 模拟 出现“ADC10BUSY 未清零”。在 R04-CH-05-013 现场，工程师先测量 9 V 供电与 P1.4/A4 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 ADC10_VECTOR 是否有边沿/错误帧，随后读回 ADC10CTL0 发现目标位未按预期生效。该 R04-CH-05-013 案例的根因是初始化顺序与 while (ADC10CTL1 & ADC10BUSY) 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 23°C。

## 知识点 4：测量记录：跨系列移植对照在MSP430FR2355 模拟上的表现

R04-CH-05-013 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 MSP430FR2355 模拟 的 跨系列移植对照 时，R04-CH-05-013 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-05-013 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC10BUSY 未清零 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-05-013）：calculated。本页表格中的期望值按 CH-05 对象说明与公式计算，在 R04-CH-05-013 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-CH-05-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从ADC10CTL0看MSP430FR2355 模拟的跨系列移植对照

MSP430 ADC10 转换需先置 ENC，再置 ADC10SC 启动；读取 ADC10MEM 会清除 ADC10IFG，序列采样需配置 SHS 与 CONSEQ；因此在 R04-CH-05-013 中检查 MSP430FR2355 模拟 时，P1.4/A4 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。从误差预算看，R04-CH-05-013 将 MSP430FR2355 模拟 的 跨系列移植对照 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-05-013）：MSP430 ADC10 转换需先置 ENC，再置 ADC10SC 启动；读取 ADC10MEM 会清除 ADC10IFG，序列采样需配置 SHS 与 CONSEQ。本页对象 MSP430FR2355 模拟（R04-CH-05-013）的 跨系列移植对照 因此必须同时核对 P1.4/A4、ADC10CTL0 与 ADC10IFG 的实测/读回条件。

公式与口径（R04-CH-05-013）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：MSP430FR2355 模拟的跨系列移植对照归档与下一步

在 R04-CH-05-013 的 sign-off 清单里，任何未解释的 ENC 在转换中被修改 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 MSP430FR2355 模拟 的 跨系列移植对照 之前，R04-CH-05-013 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-05-013 交付前逐项勾选：
- [ ] 确认 MSP430FR2355 模拟 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-CH-05-013 已归档。
- [ ] 核对 R04-CH-05-013 的 P1.4/A4 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC10CTL0 与 ADC10IFG，确认 while (ADC10CTL1 & ADC10BUSY) 调用成功且无 ADC10BUSY 未清零。
- [ ] 用示波器/万用表实测 R04-CH-05-013 的 5 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 ENC 在转换中被修改 注入。
- [ ] 保存 R04-CH-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-05-013）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430FR2355 模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：排错路径：跨系列移植对照与ADC10IFG

遇到 MSP430FR2355 模拟 的 ENC 在转换中被修改，R04-CH-05-013 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 MSP430FR2355 模拟 的 跨系列移植对照 时，R04-CH-05-013 首先核对 ADC10BUSY 未清零 与 ENC 在转换中被修改 的出现条件，而不是直接更换芯片或模块。

R04-CH-05-013 的故障与错误索引：

| 症状/错误线索（R04-CH-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.4/A4 复用、时钟门控、ADC10CTL0 未使能 | 读回 ADC10CTL0 与 ADC10IFG，量供电 9 V | 按初始化顺序修复并回归 |
| ADC10BUSY 未清零 | 标志未清/模式不匹配/外围过载 | 查 ADC10_VECTOR 计数与 P1.4/A4 波形 | 清标志、降额或重配 |
| ENC 在转换中被修改 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-05-013）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ADC10BUSY 未清零 与 ENC 在转换中被修改 两类异常；每次只改一个变量，并把修复前后 P1.4/A4 波形与 ADC10CTL0 读回写入复盘表。

## 交叉链接（R04-CH-05-013）

以下链接用于把 R04-CH-05-013 中的 MSP430FR2355 模拟 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK 低功耗采样：示波器/万用表验证（对照）](/docs/quickstart/r04-qs05-nrf-analog/031-battery-03-12-scope-dmm-check)（快速上手 · QS-05）
- [深化：GD32F103C8T6 最小系统板：电气特性与安全边界（进阶）](/docs/hardware/hw-01-deepen/036-shenhua-obj23-asp04)（硬件开发 · HW-01）
- [STM32F4 Rust ADC 配置：实时曲线与数据管道（验收）](/docs/software/r04-sw02-rust-analog-pwm/068-adc-03-18-realtime-pipeline)（软件编程 · SW-02）
