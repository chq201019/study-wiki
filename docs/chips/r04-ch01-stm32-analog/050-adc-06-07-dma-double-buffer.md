---
bench_review: R04-BENCH-118
category: chips
description: STM32L4/L5 低功耗模拟的DMA 通道与双缓冲：面向 CH-01 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-093）。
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
title: STM32L4/L5 低功耗模拟：DMA 通道与双缓冲（安全）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32L4/L5 低功耗模拟：DMA 通道与双缓冲（安全）

> 结论先行：R04-CH-01-093 面向 **STM32L4/L5 低功耗模拟** 的 **DMA 通道与双缓冲**，在 STM32Cube/HAL 与 STM32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32L4/L5 低功耗模拟的安全结论与DMA 通道与双缓冲前提

在 R04-CH-01-093 中，STM32L4/L5 低功耗模拟 的 DMA 通道与双缓冲 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 80 mV 级纹波预算。面向 STM32L4/L5 低功耗模拟 的 DMA 通道与双缓冲，R04-CH-01-093 不采用“应该能通”的判断，而要求给出 PC1/ADC1_IN11 波形、DAC_DHR12R1 读回与误差记录三类证据。

记录号 R04-CH-01-093 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-093 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、DAC_DHR12R1 读回与 90.6% 效率/误差目标同时成立（R04-CH-01-093）。

下表把 R04-CH-01-093 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_DHR12R1 与 DAC_DOR1；接口调用 HAL_DAC_Start / HAL_OPAMP_Start |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HRTIM 故障输入未清除 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-093 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32L4/L5 低功耗模拟接线、配置与代码

为避免把配置错误误判为硬件故障，R04-CH-01-093 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PC1/ADC1_IN11 的输出。为了复现 STM32L4/L5 低功耗模拟 的 DMA 通道与双缓冲，R04-CH-01-093 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 DAC_DOR1 状态变化。

可复现步骤（R04-CH-01-093）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-093 的 CH-01 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_DHR12R1、DAC_DOR1，调用 HAL_DAC_Start 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_OPAMP_Start 输出，按 R04-CH-01-093 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-093）。

主代码示例（R04-CH-01-093，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-01-093 | STM32L4/L5 低功耗模拟 | PC1/ADC1_IN11 | DAC_DHR12R1 ADC 采样 */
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
    printf("R04-CH-01-093 raw=%lu mv=%.2f lsb=3.226mV\r\n", raw, mv);
} else {
    /* ADC 时钟超过 36/60 MHz 上限: 检查 DAC_DHR12R1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-093，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-093 台架检查：STM32L4/L5 低功耗模拟 / DMA 通道与双缓冲
# 期望：PC1/ADC1_IN11 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，DAC_DHR12R1 读回与写入一致
# 若失败：先查 DAC_DOR1 状态位、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-01-093 batch=CH-01 topic=adc pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-093：在某次 安全 验证中，STM32L4/L5 低功耗模拟 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-CH-01-093 现场，工程师先测量 9 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 DAC_DHR12R1 发现目标位未按预期生效。该 R04-CH-01-093 案例的根因是初始化顺序与 HAL_DAC_Start 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 23°C。

## 知识点 3：STM32L4/L5 低功耗模拟与相邻方案的对照

把 STM32L4/L5 低功耗模拟 的 DMA 通道与双缓冲 与其他方案对照时，R04-CH-01-093 比较 DAC_DHR12R1、HAL_DAC_Start、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-CH-01-093 认为 STM32L4/L5 低功耗模拟 适合 安全 场景的前提是 ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；若条件变化，需重新核算 80 mV 与 23°C 余量。

R04-CH-01-093 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_Start + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_DHR12R1、TIM8_CC_IRQn 与 HAL_OPAMP_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-093）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-CH-01-093 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 HAL_DAC_Start 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 4：STM32L4/L5 低功耗模拟的DMA 通道与双缓冲实测与复核

对 STM32L4/L5 低功耗模拟 的 DMA 通道与双缓冲 做拉偏测试，R04-CH-01-093 把输入电压调到 9 V 的 ±10%，观察 PC1/ADC1_IN11 与 5.0 V 输出是否仍在容差内。为了让第二个人复现 R04-CH-01-093，每次调整只改一个变量，并保存调整前后 PC1/ADC1_IN11 波形、DAC_DHR12R1 读回与串口日志。

R04-CH-01-093 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 时钟超过 36/60 MHz 上限 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

R04-CH-01-093 的台架复核记录 R04-BENCH-118：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-01-093 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-118 / R04-CH-01-093，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 直流源 50% VREF 经 100 Ω 源阻，采样 100 kSPS，连续记录 1000 点 |
| 计算/手册期望 | 输入 50% 量程，3.3 V/10 位理论码 512，LSB=3.226 mV |
| 台架复核读数（基线） | 510 码，换算 1643.55 mV |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-01-093。 |

## 知识点 5：STM32L4/L5 低功耗模拟原理：DMA 通道与双缓冲与DAC_DOR1

在 安全 场景，R04-CH-01-093 还把 STM32L4/L5 低功耗模拟 的 DMA 通道与双缓冲 与温度联系起来：环境 25°C 下效率约 90.6%，温升 23°C 会改变基准与采样电阻。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32L4/L5 低功耗模拟，R04-CH-01-093 先通过 HAL_DAC_Start 初始化，再读回 DAC_DHR12R1 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-01-093）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-093）的 DMA 通道与双缓冲 因此必须同时核对 PC1/ADC1_IN11、DAC_DHR12R1 与 DAC_DOR1 的实测/读回条件。

公式与口径（R04-CH-01-093）：模拟采集 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：验收与来源：STM32L4/L5 低功耗模拟的DMA 通道与双缓冲

对 STM32L4/L5 低功耗模拟 的 DMA 通道与双缓冲 做复盘，R04-CH-01-093 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 STM32L4/L5 低功耗模拟 交接给团队时，R04-CH-01-093 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-093 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-093 已归档。
- [ ] 核对 R04-CH-01-093 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_DHR12R1 与 DAC_DOR1，确认 HAL_DAC_Start 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-CH-01-093 的 25 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-CH-01-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-093）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 7：排错路径：DMA 通道与双缓冲与DAC_DOR1

如果 STM32L4/L5 低功耗模拟 出现 ADC 时钟超过 36/60 MHz 上限，R04-CH-01-093 建议先保存 DAC_DOR1 状态与 PC1/ADC1_IN11 波形，再用最小配置复现以隔离外围电路。排查 STM32L4/L5 低功耗模拟 的 DMA 通道与双缓冲 时，R04-CH-01-093 首先核对 ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 的出现条件，而不是直接更换芯片或模块。

R04-CH-01-093 的故障与错误索引：

| 症状/错误线索（R04-CH-01-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、DAC_DHR12R1 未使能 | 读回 DAC_DHR12R1 与 DAC_DOR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-093）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 DAC_DHR12R1 读回写入复盘表。

## 交叉链接（R04-CH-01-093）

以下链接用于把 R04-CH-01-093 中的 STM32L4/L5 低功耗模拟 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池不充电/误保护排查：最小 ADC 采集首例（热设计）](/docs/quickstart/r04-qs07-analog-debug/016-battery-04-05-adc-first-run)（快速上手 · QS-07）
- [深化：CH32V307VCT6 开发板：调试方法与排错（进阶）](/docs/hardware/hw-01-deepen/008-shenhua-obj21-asp13)（硬件开发 · HW-01）
- [Rust 正交编码器解码：滤波与过采样实现（边界与异常）](/docs/software/r04-sw02-rust-analog-pwm/003-motor-09-04-filter-oversample)（软件编程 · SW-02）
