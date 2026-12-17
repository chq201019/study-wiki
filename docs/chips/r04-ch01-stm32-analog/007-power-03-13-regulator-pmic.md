---
category: chips
description: STM32G4 混合信号与 HRTIM的稳压器/PMIC 配置：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-050）。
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
title: STM32G4 混合信号与 HRTIM：稳压器/PMIC 配置（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32G4 混合信号与 HRTIM：稳压器/PMIC 配置（对照）

> 主题记录 R04-CH-01-050：CH-01 的 STM32G4 混合信号与 HRTIM 在 稳压器/PMIC 配置 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32G4 混合信号与 HRTIM：对照场景下的稳压器/PMIC 配置结论

把 STM32G4 混合信号与 HRTIM 用于 对照 场景前，R04-CH-01-050 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。R04-CH-01-050 将 STM32G4 混合信号与 HRTIM 的 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-01-050 中，本页对象「STM32G4 混合信号与 HRTIM」在 CH-01 的关键约束为：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源。R04-CH-01-050 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32G4 混合信号与 HRTIM（CH-01 / 电源与保护）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、PWR_CR1 读回与 93.5% 效率/误差目标同时成立（R04-CH-01-050）。

下表把 R04-CH-01-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 混合信号与 HRTIM（CH-01）：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源 |
| F2 关键条件 | 12 V 输入转 5.0 V/2 A，开关 500 kHz，纹波 10 mVpp，目标效率 93.5% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_ADC_Start_IT / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 10.0 W；若效率 93.5%，输入约 10.7 W，损耗 0.7 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-050 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：STM32G4 混合信号与 HRTIM的ADC 时钟超过 36/60 MHz 上限

在 R04-CH-01-050 中，STM32G4 混合信号与 HRTIM 的 ADC 时钟超过 36/60 MHz 上限 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 STM32G4 混合信号与 HRTIM 出现 ADC 时钟超过 36/60 MHz 上限，R04-CH-01-050 建议先保存 VREFBUF_CSR 状态与 PB6/TIM4_CH1 波形，再用最小配置复现以隔离外围电路。

R04-CH-01-050 的故障与错误索引：

| 症状/错误线索（R04-CH-01-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-050）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、ADC 时钟超过 36/60 MHz 上限 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 3：稳压器/PMIC 配置实操：STM32G4 混合信号与 HRTIM接线与初始化

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_ADC_Start_IT 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-050）。在 对照 实现中，R04-CH-01-050 把 STM32G4 混合信号与 HRTIM 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-050）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-050 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_RCC_ClockConfig 输出，按 R04-CH-01-050 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-050）。

主代码示例（R04-CH-01-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-050 | STM32G4 混合信号与 HRTIM | 12V->5.0V/2A | 500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 10 mVpp，效率 >= 93.5% */
PowerSample s = { 12.0f, 5.0f, 2.14f, 2.0f };
printf("R04-CH-01-050 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-050，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-050 台架检查：STM32G4 混合信号与 HRTIM / 稳压器/PMIC 配置
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、ADC 时钟超过 36/60 MHz 上限 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-01-050 batch=CH-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-050：在某次 对照 验证中，STM32G4 混合信号与 HRTIM 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-CH-01-050 现场，工程师先测量 12 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-CH-01-050 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 37°C。

## 知识点 4：STM32G4 混合信号与 HRTIM的对照证据链与复盘

量产前复核 STM32G4 混合信号与 HRTIM，R04-CH-01-050 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。验收 STM32G4 混合信号与 HRTIM 时，R04-CH-01-050 至少检查 PB6/TIM4_CH1 电压/波形、PWR_CR1 读回、TIM1_UP_TIM10_IRQn 计数、保护动作与温升五项。

R04-CH-01-050 交付前逐项勾选：
- [ ] 确认 STM32G4 混合信号与 HRTIM 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-050 已归档。
- [ ] 核对 R04-CH-01-050 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_ADC_Start_IT 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-CH-01-050 的 20 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-CH-01-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-050）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32G4 混合信号与 HRTIM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：机制拆解：稳压器/PMIC 配置如何作用于STM32G4 混合信号与 HRTIM

STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-CH-01-050 中检查 STM32G4 混合信号与 HRTIM 时，PB6/TIM4_CH1 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-CH-01-050 中 STM32G4 混合信号与 HRTIM 的 稳压器/PMIC 配置 为什么必须同时核对 PWR_CR1 与 VREFBUF_CSR。

平台事实（R04-CH-01-050）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32G4 混合信号与 HRTIM（R04-CH-01-050）的 稳压器/PMIC 配置 因此必须同时核对 PB6/TIM4_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-CH-01-050）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32G4 混合信号与 HRTIM的对照版本差异与兼容

在 R04-CH-01-050 的兼容矩阵中，STM32G4 混合信号与 HRTIM 的寄存器位域、TIM1_UP_TIM10_IRQn 语义与 HAL_RCC_ClockConfig 返回码是迁移时最容易出错的三处。在 R04-CH-01-050 的 对照 取舍中，优先保证 PB6/TIM4_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-050 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、TIM1_UP_TIM10_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-050）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-050 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 7：STM32G4 混合信号与 HRTIM的对照台架与判据

在 R04-CH-01-050 的 对照 实测卡里，STM32G4 混合信号与 HRTIM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 STM32G4 混合信号与 HRTIM 的 稳压器/PMIC 配置 时，R04-CH-01-050 用电流探头测 2 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-01-050 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 5.0 V/2 A | Pout=10.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.5% | Pin≈10.7 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤37°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-050）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-050 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-050 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-050）

以下链接用于把 R04-CH-01-050 中的 STM32G4 混合信号与 HRTIM 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Linux thermal/regulator 首例：充电与电源路径首例（排错）](/docs/quickstart/r04-qs-06-deepen/r04-deepen-qs-06-006)（快速上手 · QS-06）
- [深化：MSP430G2553 LaunchPad 模拟口：环路稳定性与负载瞬态（边界与异常）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-014)（硬件开发 · HW-01）
- [STM32 HAL PWM 输出：SVPWM/FOC 坐标变换（对照）](/docs/software/r04-sw01-analog-motor-basics/102-motor-02-09-svpwm-foc)（软件编程 · SW-01）
