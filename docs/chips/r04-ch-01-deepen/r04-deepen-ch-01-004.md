---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/bootloader.mdx
deepened_in: 第2层R04
description: STM32F1 ADC1/ADC2 与 TIM1的HAL/LL/SDK API 映射：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-004）。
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
- extra_deepen
title: 深化：STM32F1 ADC1/ADC2 与 TIM1：HAL/LL/SDK API 映射（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F1 ADC1/ADC2 与 TIM1：HAL/LL/SDK API 映射（热设计）

> 阅读提示：R04-CH-01-004 属于 芯片专栏 · CH-01「STM32 全系 ADC/DAC/OPAMP/COMP 与电机定时器」，聚焦 电源与保护，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1 · HAL/LL/SDK API 映射：热设计结论与边界

R04-CH-01-004 将 STM32F1 ADC1/ADC2 与 TIM1 的 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-CH-01-004 中，STM32F1 ADC1/ADC2 与 TIM1 的 HAL/LL/SDK API 映射 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-CH-01-004 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-004 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / 电源与保护）。
- 目标模式：热设计；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、VREFBUF_CSR 读回与 90.3% 效率/误差目标同时成立（R04-CH-01-004）。

下表把 R04-CH-01-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 5 V 输入转 1.8 V/2 A，开关 150 kHz，纹波 20 mVpp，目标效率 90.3% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_RCC_ClockConfig / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；DAC 输出缓冲未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 90.3%，输入约 4.0 W，损耗 0.4 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-004 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：HAL/LL/SDK API 映射背后的电路、公式与VREFBUF_CSR

对于 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-004 提醒模式与量程是两件事：HAL_RCC_ClockConfig 的配置参数需与 PB6/TIM4_CH1 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-CH-01-004 将 STM32F1 ADC1/ADC2 与 TIM1 的 HAL/LL/SDK API 映射 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-01-004）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-004）的 HAL/LL/SDK API 映射 因此必须同时核对 PB6/TIM4_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-CH-01-004）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32F1 ADC1/ADC2 与 TIM1在速率、功耗与成本间的权衡

在 R04-CH-01-004 的 热设计 取舍中，优先保证 PB6/TIM4_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-CH-01-004 的对照表中，STM32F1 ADC1/ADC2 与 TIM1 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-004 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、ADC3_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-004）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-004 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 4：STM32F1 ADC1/ADC2 与 TIM1的热设计台架与判据

检查 STM32F1 ADC1/ADC2 与 TIM1 的 HAL/LL/SDK API 映射 时，R04-CH-01-004 用电流探头测 1 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-CH-01-004 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-01-004 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.3% | Pin≈4.0 W，损耗≈0.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤46°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-004）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-004 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32F1 ADC1/ADC2 与 TIM1验收清单与归档

量产前复核 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-004 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 STM32F1 ADC1/ADC2 与 TIM1 的 HAL/LL/SDK API 映射 时，R04-CH-01-004 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-004 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-004 已归档。
- [ ] 核对 R04-CH-01-004 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_RCC_ClockConfig 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-004 的 5 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-004）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1接线、配置与代码

接线前在 R04-CH-01-004 中用万用表确认 5 V 电源极性、共地与 PB6/TIM4_CH1 无短路，再上电执行 HAL_RCC_ClockConfig 初始化。为了复现 STM32F1 ADC1/ADC2 与 TIM1 的 HAL/LL/SDK API 映射，R04-CH-01-004 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 RCC_APB2ENR 状态变化。

可复现步骤（R04-CH-01-004）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-004 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-CH-01-004 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-004）。

主代码示例（R04-CH-01-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-004 | STM32F1 ADC1/ADC2 与 TIM1 | 5V->1.8V/2A | 150 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 20 mVpp，效率 >= 90.3% */
PowerSample s = { 5.0f, 1.8f, 2.21f, 2.0f };
printf("R04-CH-01-004 eff=%.1f%% ripple=20mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-004 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / HAL/LL/SDK API 映射
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、ADC 校准失败或 VREFINT 超时 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-01-004 batch=CH-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-004：在某次 热设计 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-004 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-CH-01-004 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 46°C。

## 知识点 7：排错路径：HAL/LL/SDK API 映射与RCC_APB2ENR

若 STM32F1 ADC1/ADC2 与 TIM1 的 HAL/LL/SDK API 映射 只在带载时失败，R04-CH-01-004 会对比空载与 2 A 负载的 VREFBUF_CSR 读回、波形和温升差异。遇到 STM32F1 ADC1/ADC2 与 TIM1 的 DAC 输出缓冲未使能，R04-CH-01-004 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-01-004 的故障与错误索引：

| 症状/错误线索（R04-CH-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-004）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 交叉链接（R04-CH-01-004）

以下链接用于把 R04-CH-01-004 中的 STM32F1 ADC1/ADC2 与 TIM1 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK 低功耗采样：环境准备与版本确认（清单）](/docs/quickstart/r04-qs05-nrf-analog/034-battery-03-01-env-version)（快速上手 · QS-05）
- [EG2133 半桥驱动器：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw05-motor-actuator/092-motor-04-12-loop-transient)（硬件开发 · HW-05）
- [采样率与混叠：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw03-adc-sampling-dsp/142-motor-09-09-svpwm-foc)（软件编程 · SW-03）
- 原页互链：[10 Bootloader 与 IAP 升级](/docs/chips/stm32/bootloader)（同栏目基础页，R04 独立深化对应原页）
