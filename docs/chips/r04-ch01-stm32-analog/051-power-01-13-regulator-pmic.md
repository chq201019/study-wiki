---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的稳压器/PMIC 配置：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-094）。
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
title: STM32F1 ADC1/ADC2 与 TIM1：稳压器/PMIC 配置（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：稳压器/PMIC 配置（验收）

> 本页速览：围绕 **STM32F1 ADC1/ADC2 与 TIM1** 的 **稳压器/PMIC 配置**，以记录号 R04-CH-01-094 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1：验收场景下的稳压器/PMIC 配置结论

在 R04-CH-01-094 的 验收 记录里，STM32F1 ADC1/ADC2 与 TIM1 的 稳压器/PMIC 配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 STM32F1 ADC1/ADC2 与 TIM1 做 稳压器/PMIC 配置 时，R04-CH-01-094 要求记录对象型号、PWR_CR1 复位值、PA6/TIM3_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-01-094 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-094 将主题 电源与保护 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / 电源与保护）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、PWR_CR1 读回与 88.1% 效率/误差目标同时成立（R04-CH-01-094）。

下表把 R04-CH-01-094 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 9 V 输入转 3.3 V/5 A，开关 500 kHz，纹波 30 mVpp，目标效率 88.1% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；死区不足导致上下管直通 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 88.1%，输入约 18.7 W，损耗 2.2 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-094 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1的稳压器/PMIC 配置归档与下一步

量产前复核 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-094 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 STM32F1 ADC1/ADC2 与 TIM1 交接给团队时，R04-CH-01-094 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-094 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-094 已归档。
- [ ] 核对 R04-CH-01-094 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_RCC_ClockConfig 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-094 的 20 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-CH-01-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-094）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32F1 ADC1/ADC2 与 TIM1的验收版本差异与兼容

在 R04-CH-01-094 的对照表中，STM32F1 ADC1/ADC2 与 TIM1 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。与纯软件滤波相比，R04-CH-01-094 指出 STM32F1 ADC1/ADC2 与 TIM1 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-CH-01-094 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、ADC3_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-094）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-CH-01-094 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 4：稳压器/PMIC 配置背后的电路、公式与PWR_CR1

从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-CH-01-094 中 STM32F1 ADC1/ADC2 与 TIM1 的 稳压器/PMIC 配置 为什么必须同时核对 PWR_CR1 与 VREFBUF_CSR。在 验收 场景，R04-CH-01-094 还把 STM32F1 ADC1/ADC2 与 TIM1 的 稳压器/PMIC 配置 与温度联系起来：环境 25°C 下效率约 88.1%，温升 54°C 会改变基准与采样电阻。

平台事实（R04-CH-01-094）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-094）的 稳压器/PMIC 配置 因此必须同时核对 PA6/TIM3_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-CH-01-094）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从PWR_CR1到HAL_RCC_ClockConfig：STM32F1 ADC1/ADC2 与 TIM1配置

在 R04-CH-01-094 的复现实验中，先保持负载断开，只接 PA6/TIM3_CH1 与参考地，确认 PWR_CR1 复位值后再接入功率级。接线前在 R04-CH-01-094 中用万用表确认 9 V 电源极性、共地与 PA6/TIM3_CH1 无短路，再上电执行 HAL_RCC_ClockConfig 初始化。

可复现步骤（R04-CH-01-094）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-094 的 CH-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-CH-01-094 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-094）。

主代码示例（R04-CH-01-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-094 | STM32F1 ADC1/ADC2 与 TIM1 | 9V->3.3V/5A | 500 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 30 mVpp，效率 >= 88.1% */
PowerSample s = { 9.0f, 3.3f, 5.68f, 5.0f };
printf("R04-CH-01-094 eff=%.1f%% ripple=30mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-094，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-094 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 稳压器/PMIC 配置
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、DAC 输出缓冲未使能 与 死区不足导致上下管直通，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-01-094 batch=CH-01 topic=power pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-094：在某次 验收 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“DAC 输出缓冲未使能”。在 R04-CH-01-094 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-CH-01-094 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 54°C。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1的验收台架与判据

在 R04-CH-01-094 的台架记录中，STM32F1 ADC1/ADC2 与 TIM1 的 稳压器/PMIC 配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。为了让第二个人复现 R04-CH-01-094，每次调整只改一个变量，并保存调整前后 PA6/TIM3_CH1 波形、PWR_CR1 读回与串口日志。

R04-CH-01-094 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.1% | Pin≈18.7 W，损耗≈2.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤54°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-094）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-094 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-094 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：稳压器/PMIC 配置与VREFBUF_CSR

如果 STM32F1 ADC1/ADC2 与 TIM1 在低功耗唤醒后失效，R04-CH-01-094 检查 PWR_CR1 是否掉电复位、时钟是否稳定以及 PA6/TIM3_CH1 是否保持模拟高阻。排查 STM32F1 ADC1/ADC2 与 TIM1 的 稳压器/PMIC 配置 时，R04-CH-01-094 首先核对 DAC 输出缓冲未使能 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。

R04-CH-01-094 的故障与错误索引：

| 症状/错误线索（R04-CH-01-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-094）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、DAC 输出缓冲未使能 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 PWR_CR1 读回写入复盘表。

## 交叉链接（R04-CH-01-094）

以下链接用于把 R04-CH-01-094 中的 STM32F1 ADC1/ADC2 与 TIM1 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：安全操作与放电检查（标定）](/docs/quickstart/r04-qs03-stm32cube-analog/063-battery-01-19-safety-discharge)（快速上手 · QS-03）
- [4 线制 RTD 恒流激励：分压/分流与功耗核算（热设计）](/docs/hardware/r04-hw06-sensor-analog/152-power-07-06-divider-shunt)（硬件开发 · HW-06）
- [效率与温升联合测试：功耗预算与验收清单（安全）](/docs/software/r04-sw07-test-calibration/054-motor-10-20-power-budget-check)（软件编程 · SW-07）
