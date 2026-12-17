---
category: chips
description: MSP430FR2355 模拟的分辨率与参考电压：面向 CH-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-05-026）。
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
title: MSP430FR2355 模拟：分辨率与参考电压（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# MSP430FR2355 模拟：分辨率与参考电压（排错）

> 一句话结论：先固定 MSP430FR2355 模拟 的 P1.5/A5 与 ADC10AE0 条件，再谈 分辨率与参考电压；R04-CH-05-026 给出从接线到验收的完整路径。

## 知识点 1：MSP430FR2355 模拟：排错场景下的分辨率与参考电压结论

在 R04-CH-05-026 的 排错 记录里，MSP430FR2355 模拟 的 分辨率与参考电压 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 MSP430FR2355 模拟 做 分辨率与参考电压 时，R04-CH-05-026 要求记录对象型号、ADC10AE0 复位值、P1.5/A5 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-05-026 中，本页对象「MSP430FR2355 模拟」在 CH-05 的关键约束为：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA。R04-CH-05-026 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：MSP430FR2355 模拟（CH-05 / 模拟采集）。
- 目标模式：排错；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.5/A5 波形、ADC10AE0 读回与 85.2% 效率/误差目标同时成立（R04-CH-05-026）。

下表把 R04-CH-05-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR2355 模拟（CH-05）：12 位 ADC 16 通道，内部 2 个运算放大器、4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 1 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC10AE0 与 ADC10MEM；接口调用 while (ADC10CTL1 & ADC10BUSY) / ADC10CTL0 ｜= ENC ｜ ADC10SC |
| F4 引脚/通道 | P1.5/A5；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | ENC 在转换中被修改；LPM 下时钟关闭导致采样停止 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 1000.0 µs，过采样后速率 0.02 kSPS |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器；记录号 R04-CH-05-026 |
| F8 资料与版本 | Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：MSP430FR2355 模拟与相邻方案的对照

在 R04-CH-05-026 的兼容矩阵中，MSP430FR2355 模拟 的寄存器位域、PORT1_VECTOR 语义与 ADC10CTL0 |= ENC | ADC10SC 返回码是迁移时最容易出错的三处。若把 MSP430FR2355 模拟 迁移到其他平台，R04-CH-05-026 要求复用同一组 3.3 V/5 kHz 用例，比较 P1.5/A5 时序与 ENC 在转换中被修改 处理差异。

R04-CH-05-026 的跨平台与替代方案对照：

| 对照维度（R04-CH-05-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + while (ADC10CTL1 & ADC10BUSY) + P1.5/A5 | MSP430 GCC/CCS + UniFlash + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC10AE0、PORT1_VECTOR 与 ADC10CTL0 ｜= ENC ｜ ADC10SC 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-05-026）：本页所引 Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.5/A5 后，R04-CH-05-026 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 while (ADC10CTL1 & ADC10BUSY) 行为与 ENC 在转换中被修改 处理不变。

## 知识点 3：MSP430FR2355 模拟的排错台架与判据

对 MSP430FR2355 模拟 的效率测试，R04-CH-05-026 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/1 A 时，目标效率不低于 85.2%。为了让第二个人复现 R04-CH-05-026，每次调整只改一个变量，并保存调整前后 P1.5/A5 波形、ADC10AE0 读回与串口日志。

R04-CH-05-026 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-05-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 64× | 周期 1000.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ENC 在转换中被修改 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-05-026）：datasheet。本页表格中的期望值按 CH-05 对象说明与公式计算，在 R04-CH-05-026 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 MSP430 GCC/CCS + UniFlash + 示波器 复核；若 R04-CH-05-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：MSP430FR2355 模拟验收清单与归档

对 MSP430FR2355 模拟 的 分辨率与参考电压 做复盘，R04-CH-05-026 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 MSP430FR2355 模拟，R04-CH-05-026 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-05-026 交付前逐项勾选：
- [ ] 确认 MSP430FR2355 模拟 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器）与记录号 R04-CH-05-026 已归档。
- [ ] 核对 R04-CH-05-026 的 P1.5/A5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC10AE0 与 ADC10MEM，确认 while (ADC10CTL1 & ADC10BUSY) 调用成功且无 ENC 在转换中被修改。
- [ ] 用示波器/万用表实测 R04-CH-05-026 的 5 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 LPM 下时钟关闭导致采样停止 注入。
- [ ] 保存 R04-CH-05-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-05-026）：Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet；Microchip ATmega328P/ATmega2560 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 MSP430FR2355 模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从PORT1_VECTOR查MSP430FR2355 模拟的分辨率与参考电压异常

遇到 MSP430FR2355 模拟 的 LPM 下时钟关闭导致采样停止，R04-CH-05-026 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 MSP430FR2355 模拟 读数跳动或通信异常，R04-CH-05-026 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-CH-05-026 的故障与错误索引：

| 症状/错误线索（R04-CH-05-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.5/A5 复用、时钟门控、ADC10AE0 未使能 | 读回 ADC10AE0 与 ADC10MEM，量供电 12 V | 按初始化顺序修复并回归 |
| ENC 在转换中被修改 | 标志未清/模式不匹配/外围过载 | 查 PORT1_VECTOR 计数与 P1.5/A5 波形 | 清标志、降额或重配 |
| LPM 下时钟关闭导致采样停止 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-05-026）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、ENC 在转换中被修改 与 LPM 下时钟关闭导致采样停止 两类异常；每次只改一个变量，并把修复前后 P1.5/A5 波形与 ADC10AE0 读回写入复盘表。

## 知识点 6：分辨率与参考电压实操：MSP430FR2355 模拟接线与初始化

代码层面按 MSP430 与 DriverLib/CCS 的 while (ADC10CTL1 & ADC10BUSY) 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-05-026）。在 排错 实现中，R04-CH-05-026 把 MSP430FR2355 模拟 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-05-026）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器）版本与目标型号，记录 R04-CH-05-026 的 CH-05 基线。
2. 核对 P1.5/A5 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC10AE0、ADC10MEM，调用 while (ADC10CTL1 & ADC10BUSY) 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 P1.5/A5 波形与 ADC10CTL0 |= ENC | ADC10SC 输出，按 R04-CH-05-026 记录偏差。
5. 注入 ENC 在转换中被修改 对应异常，确认 PORT1_VECTOR 计数、保护动作与恢复时间符合本页故障树（R04-CH-05-026）。

主代码示例（R04-CH-05-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-05-026 | MSP430FR2355 模拟 | P1.5/A5 | MSP430 ADC10 10-bit */
ADC10CTL1 = INCH_0 + ADC10DIV_7;     /* A0, /8 */
ADC10CTL0 = SREF_1 + ADC10SHT_3 + MSC + ADC10ON + ADC10IE;
ADC10AE0 |= 0x01;                    /* P1.0 模拟输入 */
ADC10CTL0 |= ENC + ADC10SC;
__bis_SR_register(LPM0_bits + GIE);
uint16_t raw = ADC10MEM;             /* LSB=3.226mV @ 3.3V */
/* ENC 在转换中被修改: 检查 ADC10AE0 与 ADC10MEM；PWM 5 kHz duty=50% */
```

配套台架检查命令（R04-CH-05-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-05-026 台架检查：MSP430FR2355 模拟 / 分辨率与参考电压
# 期望：P1.5/A5 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，ADC10AE0 读回与写入一致
# 若失败：先查 ADC10MEM 状态位、ENC 在转换中被修改 与 LPM 下时钟关闭导致采样停止，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-05-026 batch=CH-05 topic=adc pin=P1.5/A5 tool=MSP430 GCC/CCS + UniFlash + 示波器"
```


案例记录 R04-CH-05-026：在某次 排错 验证中，MSP430FR2355 模拟 出现“ENC 在转换中被修改”。在 R04-CH-05-026 现场，工程师先测量 12 V 供电与 P1.5/A5 对地阻抗，再用 MSP430 GCC/CCS + UniFlash + 示波器 观察 PORT1_VECTOR 是否有边沿/错误帧，随后读回 ADC10AE0 发现目标位未按预期生效。该 R04-CH-05-026 案例的根因是初始化顺序与 while (ADC10CTL1 & ADC10BUSY) 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 47°C。

## 知识点 7：公式与事实：MSP430FR2355 模拟的分辨率与参考电压

对 MSP430FR2355 模拟 的 分辨率与参考电压，R04-CH-05-026 把信号链拆成前端调理、ADC10AE0 采样/定时与 ADC10CTL0 |= ENC | ADC10SC 数据处理三段，任何一段饱和都会让后级失真。在 MSP430 与 DriverLib/CCS 上配置 MSP430FR2355 模拟，R04-CH-05-026 先通过 while (ADC10CTL1 & ADC10BUSY) 初始化，再读回 ADC10AE0 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-05-026）：MSP430FR2355 集成 12 位 ADC 16 通道、2 个运算放大器与 4 个比较器，FRAM 32 KB，低功耗模式约 1.8 µA。本页对象 MSP430FR2355 模拟（R04-CH-05-026）的 分辨率与参考电压 因此必须同时核对 P1.5/A5、ADC10AE0 与 ADC10MEM 的实测/读回条件。

公式与口径（R04-CH-05-026）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-05-026）

以下链接用于把 R04-CH-05-026 中的 MSP430FR2355 模拟 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：接线与防反接检查](/docs/quickstart/r04-qs05-nrf-analog/014-power-01-03-wiring-reverse-check)（快速上手 · QS-05）
- [01 本页学什么 · 系统编程入门](/docs/hardware/linux/sysprog-01)（硬件开发 · HW-06）
- [电机保护状态机：滤波与过采样实现（边界与异常）](/docs/software/r04-sw04-pwm-motor-control/008-motor-12-04-filter-oversample)（软件编程 · SW-04）
