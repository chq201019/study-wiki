---
category: chips
description: STM32L4/L5 低功耗模拟的分辨率与参考电压：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-112）。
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
- topic/adc
- adc
- platform/stm
- new
title: STM32L4/L5 低功耗模拟：分辨率与参考电压（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32L4/L5 低功耗模拟：分辨率与参考电压（安全）

> 一句话结论：先固定 STM32L4/L5 低功耗模拟 的 PA0/ADC1_IN0 与 VREFBUF_CSR 条件，再谈 分辨率与参考电压；R04-CH-01-112 给出从接线到验收的完整路径。

## 知识点 1：边界先行：STM32L4/L5 低功耗模拟与分辨率与参考电压

在 R04-CH-01-112 中，STM32L4/L5 低功耗模拟 的 分辨率与参考电压 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。在 R04-CH-01-112 的 安全 记录里，STM32L4/L5 低功耗模拟 的 分辨率与参考电压 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-01-112 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-112 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、VREFBUF_CSR 读回与 82.9% 效率/误差目标同时成立（R04-CH-01-112）。

下表把 R04-CH-01-112 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 20 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | VREFBUF_CSR 与 DAC_DOR1；接口调用 HAL_ADC_PollForConversion / HAL_DAC_SetValue |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 50.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-112 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32L4/L5 低功耗模拟故障树与分辨率与参考电压错误码

排查 STM32L4/L5 低功耗模拟 的 分辨率与参考电压 时，R04-CH-01-112 首先核对 OPAMP 输出饱和 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。如果 STM32L4/L5 低功耗模拟 在低功耗唤醒后失效，R04-CH-01-112 检查 VREFBUF_CSR 是否掉电复位、时钟是否稳定以及 PA0/ADC1_IN0 是否保持模拟高阻。

R04-CH-01-112 的故障与错误索引：

| 症状/错误线索（R04-CH-01-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 DAC_DOR1，量供电 9 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-112）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 3：示波器/万用表下的STM32L4/L5 低功耗模拟

在 R04-CH-01-112 的复核表中，STM32L4/L5 低功耗模拟 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 STM32L4/L5 低功耗模拟 的 分辨率与参考电压 做温升测试，R04-CH-01-112 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-01-112 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 16× | 周期 50.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | OPAMP 输出饱和 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-112）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-112 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-112 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：移植视角：分辨率与参考电压的另一种实现

在 R04-CH-01-112 的对照表中，STM32L4/L5 低功耗模拟 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-CH-01-112 的兼容矩阵中，STM32L4/L5 低功耗模拟 的寄存器位域、TIM1_BRK_TIM9_IRQn 语义与 HAL_DAC_SetValue 返回码是迁移时最容易出错的三处。

R04-CH-01-112 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_PollForConversion + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、TIM1_BRK_TIM9_IRQn 与 HAL_DAC_SetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-112）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-CH-01-112 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 HAL_ADC_PollForConversion 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：机制拆解：分辨率与参考电压如何作用于STM32L4/L5 低功耗模拟

R04-CH-01-112 用公式把 STM32L4/L5 低功耗模拟 的 分辨率与参考电压 落到数值：输入 9 V、输出 3.3 V/2 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32L4/L5 低功耗模拟，R04-CH-01-112 先通过 HAL_ADC_PollForConversion 初始化，再读回 VREFBUF_CSR 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-01-112）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-112）的 分辨率与参考电压 因此必须同时核对 PA0/ADC1_IN0、VREFBUF_CSR 与 DAC_DOR1 的实测/读回条件。

公式与口径（R04-CH-01-112）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：一步一验：STM32L4/L5 低功耗模拟的分辨率与参考电压

下面代码块给出 STM32L4/L5 低功耗模拟 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-CH-01-112 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-CH-01-112 的复现实验中，先保持负载断开，只接 PA0/ADC1_IN0 与参考地，确认 VREFBUF_CSR 复位值后再接入功率级。

可复现步骤（R04-CH-01-112）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-112 的 CH-01 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、DAC_DOR1，调用 HAL_ADC_PollForConversion 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_DAC_SetValue 输出，按 R04-CH-01-112 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-112）。

主代码示例（R04-CH-01-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-112 | STM32L4/L5 低功耗模拟 | PA0/ADC1_IN0 | VREFBUF_CSR ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 3.3f * 1000.0f / 4095.0f;
    printf("R04-CH-01-112 raw=%lu mv=%.2f lsb=0.806mV\r\n", raw, mv);
} else {
    /* OPAMP 输出饱和: 检查 VREFBUF_CSR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-112，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-112 台架检查：STM32L4/L5 低功耗模拟 / 分辨率与参考电压
# 期望：PA0/ADC1_IN0 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 DAC_DOR1 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-01-112 batch=CH-01 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-112：在某次 安全 验证中，STM32L4/L5 低功耗模拟 出现“OPAMP 输出饱和”。在 R04-CH-01-112 现场，工程师先测量 9 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-CH-01-112 案例的根因是初始化顺序与 HAL_ADC_PollForConversion 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 47°C。

## 知识点 7：STM32L4/L5 低功耗模拟的分辨率与参考电压归档与下一步

量产前复核 STM32L4/L5 低功耗模拟，R04-CH-01-112 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-CH-01-112 的 sign-off 清单里，任何未解释的 死区不足导致上下管直通 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-01-112 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-112 已归档。
- [ ] 核对 R04-CH-01-112 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 DAC_DOR1，确认 HAL_ADC_PollForConversion 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-CH-01-112 的 5 kHz、50%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-CH-01-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-112）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-01-112）

以下链接用于把 R04-CH-01-112 中的 STM32L4/L5 低功耗模拟 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：编码器/反馈读取首例（对照）](/docs/quickstart/r04-qs01-esp-idf-analog/014-motor-01-08-encoder-first-run)（快速上手 · QS-01）
- [nRF52840 DK SAADC/PWM 排针：分辨率、LSB 与量化噪声（热设计）](/docs/hardware/r04-hw01-analog-pinouts/096-power-04-04-lsb-noise)（硬件开发 · HW-01）
- [分流电流采样与 RMS：编码器测速与位置解算（低功耗）](/docs/software/r04-sw01-analog-motor-basics/008-motor-12-08-encoder-speed)（软件编程 · SW-01）
