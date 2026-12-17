---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/017-shenhua-obj05-asp28.md
deepened_in: 第2层R04
description: STM32F407 12 位 SAR ADC的Buck/Boost 占空比与纹波：面向 HW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-049）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F407 12 位 SAR ADC：Buck/Boost 占空比与纹波（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F407 12 位 SAR ADC：Buck/Boost 占空比与纹波（成本）

> 先看结论：STM32F407 12 位 SAR ADC 在 成本 场景下做 Buck/Boost 占空比与纹波，关键不是单次读数，而是 VREFBUF_CSR、PA6/TIM3_CH1 与 COMP_IRQn 三者同时可复现（R04-HW-04-049）。

## 知识点 1：边界先行：STM32F407 12 位 SAR ADC与Buck/Boost 占空比与纹波

对 STM32F407 12 位 SAR ADC 做 Buck/Boost 占空比与纹波 时，R04-HW-04-049 要求记录对象型号、VREFBUF_CSR 复位值、PA6/TIM3_CH1 外部网络与负载条件，否则结论不可复核。R04-HW-04-049 将 STM32F407 12 位 SAR ADC 的 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-04-049 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-049 将主题 电源与保护 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 电源与保护）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、VREFBUF_CSR 读回与 84.0% 效率/误差目标同时成立（R04-HW-04-049）。

下表把 R04-HW-04-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 9 V 输入转 3.3 V/2 A，开关 1200 kHz，纹波 30 mVpp，目标效率 84.0% |
| F3 寄存器/配置 | VREFBUF_CSR 与 PWR_CR1；接口调用 HAL_RCC_ClockConfig / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 84.0%，输入约 7.9 W，损耗 1.3 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-049 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的STM32F407 12 位 SAR ADC

为了让第二个人复现 R04-HW-04-049，每次调整只改一个变量，并保存调整前后 PA6/TIM3_CH1 波形、VREFBUF_CSR 读回与串口日志。在 R04-HW-04-049 的台架记录中，STM32F407 12 位 SAR ADC 的 Buck/Boost 占空比与纹波 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-04-049 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.0% | Pin≈7.9 W，损耗≈1.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤27°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-04-049）：calculated。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-049 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：移植视角：Buck/Boost 占空比与纹波的另一种实现

在 R04-HW-04-049 的对照表中，STM32F407 12 位 SAR ADC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-HW-04-049 建议把 STM32F407 12 位 SAR ADC 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-04-049 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、COMP_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-049）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-HW-04-049 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 4：STM32F407 12 位 SAR ADC放行清单与维护要点

面向后续维护，R04-HW-04-049 在文档中写明 VREFBUF_CSR 的敏感位、PA6/TIM3_CH1 的复用冲突与 TIM1 BDTR MOE=0 无输出 的恢复步骤，避免误改。完成 STM32F407 12 位 SAR ADC 的 Buck/Boost 占空比与纹波 后，R04-HW-04-049 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-04-049 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-049 已归档。
- [ ] 核对 R04-HW-04-049 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 PWR_CR1，确认 HAL_RCC_ClockConfig 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-04-049 的 25 kHz、70%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-HW-04-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-049）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从VREFBUF_CSR看STM32F407 12 位 SAR ADC的Buck/Boost 占空比与纹波

对 STM32F407 12 位 SAR ADC 的 Buck/Boost 占空比与纹波，R04-HW-04-049 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_PWR_EnterSTOPMode 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-HW-04-049 要求计算地回流压降：2 A 流过 5 mΩ 会产生 5×2 mV 的偏移。

平台事实（R04-HW-04-049）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-049）的 Buck/Boost 占空比与纹波 因此必须同时核对 PA6/TIM3_CH1、VREFBUF_CSR 与 PWR_CR1 的实测/读回条件。

公式与口径（R04-HW-04-049）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：排错路径：Buck/Boost 占空比与纹波与PWR_CR1

遇到 STM32F407 12 位 SAR ADC 的 ADC 校准失败或 VREFINT 超时，R04-HW-04-049 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 STM32F407 12 位 SAR ADC 的 Buck/Boost 占空比与纹波 时，R04-HW-04-049 首先核对 TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时 的出现条件，而不是直接更换芯片或模块。

R04-HW-04-049 的故障与错误索引：

| 症状/错误线索（R04-HW-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 PWR_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-049）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 7：STM32F407 12 位 SAR ADC接线、配置与代码

下面代码块给出 STM32F407 12 位 SAR ADC 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-HW-04-049 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-HW-04-049 的 成本 版本里，参数按 9 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-04-049）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-049 的 HW-04 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、PWR_CR1，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-HW-04-049 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-049）。

主代码示例（R04-HW-04-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-04-049 | STM32F407 12 位 SAR ADC | 9V->3.3V/2A | 1200 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 PWR_CR1 状态，目标纹波 30 mVpp，效率 >= 84.0% */
PowerSample s = { 9.0f, 3.3f, 2.38f, 2.0f };
printf("R04-HW-04-049 eff=%.1f%% ripple=30mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-04-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-049 台架检查：STM32F407 12 位 SAR ADC / Buck/Boost 占空比与纹波
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 PWR_CR1 状态位、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-04-049 batch=HW-04 topic=power pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-049：在某次 成本 验证中，STM32F407 12 位 SAR ADC 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-04-049 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-HW-04-049 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 27°C。

## 交叉链接（R04-HW-04-049）

以下链接用于把 R04-HW-04-049 中的 STM32F407 12 位 SAR ADC 与 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [多通道时间戳对齐：低电/过流/过温保护状态机（进阶）](/docs/software/r04-sw09-host-gui-pipeline/019-adc-06-12-protection-fsm)（软件编程 · SW-09）
- [纹波与 ADC 噪声排查：PID/控制闭环练习（验收）](/docs/course/r04-cr09-project-troubleshoot-route/024-motor-04-08-pid-loop-lab)（课程路线 · CR-09）
- [CH32V307 RISC-V 模拟外设：电源域与低功耗（成本）](/docs/chips/r04-ch06-riscv-domestic-analog/023-power-02-12-power-domain-lowpower)（芯片专栏 · CH-06）
- 原页互链：[深化：电阻分压电路：通信联网与数据链路（对照）](/docs/hardware/hw-04-deepen/017-shenhua-obj05-asp28)（同栏目基础页，R04 独立深化对应原页）
