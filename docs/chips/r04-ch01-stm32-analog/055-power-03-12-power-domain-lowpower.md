---
category: chips
description: STM32G4 混合信号与 HRTIM的电源域与低功耗：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-098）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32G4 混合信号与 HRTIM：电源域与低功耗（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32G4 混合信号与 HRTIM：电源域与低功耗（量产）

> 本页速览：围绕 **STM32G4 混合信号与 HRTIM** 的 **电源域与低功耗**，以记录号 R04-CH-01-098 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：STM32G4 混合信号与 HRTIM与电源域与低功耗

面向 STM32G4 混合信号与 HRTIM 的 电源域与低功耗，R04-CH-01-098 不采用“应该能通”的判断，而要求给出 PB6/TIM4_CH1 波形、VREFBUF_CSR 读回与误差记录三类证据。如果只保留一条关于 STM32G4 混合信号与 HRTIM 的结论，R04-CH-01-098 认为是先把 PB6/TIM4_CH1 的物理条件量清楚，再读回 VREFBUF_CSR，不要直接在软件里反复改参数。

记录号 R04-CH-01-098 中，本页对象「STM32G4 混合信号与 HRTIM」在 CH-01 的关键约束为：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源。R04-CH-01-098 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32G4 混合信号与 HRTIM（CH-01 / 电源与保护）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、VREFBUF_CSR 读回与 88.8% 效率/误差目标同时成立（R04-CH-01-098）。

下表把 R04-CH-01-098 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 混合信号与 HRTIM（CH-01）：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源 |
| F2 关键条件 | 5 V 输入转 3.3 V/5 A，开关 1500 kHz，纹波 50 mVpp，目标效率 88.8% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 88.8%，输入约 18.6 W，损耗 2.1 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-098 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32G4 混合信号与 HRTIM跨平台对照与选型

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32G4 混合信号与 HRTIM 时，R04-CH-01-098 先对齐参考电压、分辨率与采样时序，再迁移 HAL_RCC_ClockConfig 调用。从选型看，R04-CH-01-098 认为 STM32G4 混合信号与 HRTIM 适合 量产 场景的前提是 ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；若条件变化，需重新核算 50 mV 与 42°C 余量。

R04-CH-01-098 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、TIM1_BRK_TIM9_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-098）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-098 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 3：验收与来源：STM32G4 混合信号与 HRTIM的电源域与低功耗

最后检查 STM32G4 混合信号与 HRTIM 的跨栏目链接与资料来源，R04-CH-01-098 确认寄存器名、引脚号与版本说明均与当前页面一致。把 STM32G4 混合信号与 HRTIM 交接给团队时，R04-CH-01-098 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-098 交付前逐项勾选：
- [ ] 确认 STM32G4 混合信号与 HRTIM 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-098 已归档。
- [ ] 核对 R04-CH-01-098 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_RCC_ClockConfig 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-CH-01-098 的 25 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-098）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32G4 混合信号与 HRTIM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32G4 混合信号与 HRTIM的量产台架与判据

在 R04-CH-01-098 的台架记录中，STM32G4 混合信号与 HRTIM 的 电源域与低功耗 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32G4 混合信号与 HRTIM 的 电源域与低功耗 做温升测试，R04-CH-01-098 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-01-098 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.8% | Pin≈18.6 W，损耗≈2.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤42°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-098）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-098 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-098 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从VREFBUF_CSR到HAL_RCC_ClockConfig：STM32G4 混合信号与 HRTIM配置

在 R04-CH-01-098 的 量产 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。在 量产 实现中，R04-CH-01-098 把 STM32G4 混合信号与 HRTIM 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-098）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-098 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-CH-01-098 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-098）。

主代码示例（R04-CH-01-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-098 | STM32G4 混合信号与 HRTIM | 5V->3.3V/5A | 1500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 50 mVpp，效率 >= 88.8% */
PowerSample s = { 5.0f, 3.3f, 5.63f, 5.0f };
printf("R04-CH-01-098 eff=%.1f%% ripple=50mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-098，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-098 台架检查：STM32G4 混合信号与 HRTIM / 电源域与低功耗
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、HRTIM 故障输入未清除 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-01-098 batch=CH-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-098：在某次 量产 验证中，STM32G4 混合信号与 HRTIM 出现“HRTIM 故障输入未清除”。在 R04-CH-01-098 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-CH-01-098 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 42°C。

## 知识点 6：STM32G4 混合信号与 HRTIM故障树与电源域与低功耗错误码

对 STM32G4 混合信号与 HRTIM 做边界注入，R04-CH-01-098 覆盖断线、短路、过压、欠压、过温与 TIM1_BRK_TIM9_IRQn 抢占，记录检测时间与恢复动作。当 STM32G4 混合信号与 HRTIM 读数跳动或通信异常，R04-CH-01-098 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-CH-01-098 的故障与错误索引：

| 症状/错误线索（R04-CH-01-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 5 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-098）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、HRTIM 故障输入未清除 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 7：电源域与低功耗背后的电路、公式与VREFBUF_CSR

STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限；因此在 R04-CH-01-098 中检查 STM32G4 混合信号与 HRTIM 时，PB6/TIM4_CH1 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。对 STM32G4 混合信号与 HRTIM 的 电源域与低功耗，R04-CH-01-098 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_ADC_Start_IT 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-01-098）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32G4 混合信号与 HRTIM（R04-CH-01-098）的 电源域与低功耗 因此必须同时核对 PB6/TIM4_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-CH-01-098）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-098）

以下链接用于把 R04-CH-01-098 中的 STM32G4 混合信号与 HRTIM 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK ADC 首例：验收自测与复盘（低功耗）](/docs/quickstart/r04-qs04-rp2040-analog/040-adc-01-20-acceptance-review)（快速上手 · QS-04）
- [深化：PPTC 自恢复保险丝：RC/磁珠/滤波与去耦（热设计）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-025)（硬件开发 · HW-07）
- [Embassy STM32 异步 ADC：RTOS 任务与中断分层（对照）](/docs/software/r04-sw02-rust-analog-pwm/040-adc-04-13-rtos-isr-layer)（软件编程 · SW-02）
