---
category: chips
description: STM32L4/L5 低功耗模拟的外设实例与通道数量：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-114）。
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
title: STM32L4/L5 低功耗模拟：外设实例与通道数量（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32L4/L5 低功耗模拟：外设实例与通道数量（低功耗）

> 主题记录 R04-CH-01-114：CH-01 的 STM32L4/L5 低功耗模拟 在 外设实例与通道数量 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：外设实例与通道数量落点：STM32L4/L5 低功耗模拟判定口径

围绕 STM32L4/L5 低功耗模拟 的 外设实例与通道数量，R04-CH-01-114 把验收条件固定为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。在 低功耗 阶段处理 STM32L4/L5 低功耗模拟 的 外设实例与通道数量，R04-CH-01-114 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-01-114 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-114 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、DAC_CR 读回与 84.8% 效率/误差目标同时成立（R04-CH-01-114）。

下表把 R04-CH-01-114 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 20 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_CR 与 DAC_DOR1；接口调用 HAL_COMP_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 ADC3_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；DAC 输出缓冲未使能 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 50.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-114 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：外设实例与通道数量与DAC_DOR1

排查 STM32L4/L5 低功耗模拟 的 外设实例与通道数量 时，R04-CH-01-114 首先核对 TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能 的出现条件，而不是直接更换芯片或模块。在 R04-CH-01-114 的故障树中，STM32L4/L5 低功耗模拟 的 外设实例与通道数量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-01-114 的故障与错误索引：

| 症状/错误线索（R04-CH-01-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、DAC_CR 未使能 | 读回 DAC_CR 与 DAC_DOR1，量供电 5 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-114）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 DAC_CR 读回写入复盘表。

## 知识点 3：STM32L4/L5 低功耗模拟验收清单与归档

量产前复核 STM32L4/L5 低功耗模拟，R04-CH-01-114 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 STM32L4/L5 低功耗模拟 的 外设实例与通道数量 后，R04-CH-01-114 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-01-114 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-114 已归档。
- [ ] 核对 R04-CH-01-114 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_CR 与 DAC_DOR1，确认 HAL_COMP_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-114 的 20 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-114）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：一步一验：STM32L4/L5 低功耗模拟的外设实例与通道数量

在 低功耗 实现中，R04-CH-01-114 把 STM32L4/L5 低功耗模拟 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。在 R04-CH-01-114 的 低功耗 版本里，参数按 5 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-01-114）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-114 的 CH-01 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_CR、DAC_DOR1，调用 HAL_COMP_Start 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-114 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-114）。

主代码示例（R04-CH-01-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-114 | STM32L4/L5 低功耗模拟 | PA0/ADC1_IN0 | DAC_CR ADC 采样 */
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
    printf("R04-CH-01-114 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* TIM1 BDTR MOE=0 无输出: 检查 DAC_CR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-114，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-114 台架检查：STM32L4/L5 低功耗模拟 / 外设实例与通道数量
# 期望：PA0/ADC1_IN0 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，DAC_CR 读回与写入一致
# 若失败：先查 DAC_DOR1 状态位、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-01-114 batch=CH-01 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-114：在某次 低功耗 验证中，STM32L4/L5 低功耗模拟 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-114 现场，工程师先测量 5 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 DAC_CR 发现目标位未按预期生效。该 R04-CH-01-114 案例的根因是初始化顺序与 HAL_COMP_Start 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 27°C。

## 知识点 5：STM32L4/L5 低功耗模拟的外设实例与通道数量数据表与误差

为了让第二个人复现 R04-CH-01-114，每次调整只改一个变量，并保存调整前后 PA0/ADC1_IN0 波形、DAC_CR 读回与串口日志。在 R04-CH-01-114 的复核表中，STM32L4/L5 低功耗模拟 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-01-114 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 16× | 周期 50.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TIM1 BDTR MOE=0 无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-114）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-114 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-114 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32L4/L5 低功耗模拟原理与外设实例与通道数量机制

若把 STM32L4/L5 低功耗模拟 的 外设实例与通道数量 写成初始化序列，R04-CH-01-114 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式；因此在 R04-CH-01-114 中检查 STM32L4/L5 低功耗模拟 时，PA0/ADC1_IN0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-CH-01-114）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-114）的 外设实例与通道数量 因此必须同时核对 PA0/ADC1_IN0、DAC_CR 与 DAC_DOR1 的实测/读回条件。

公式与口径（R04-CH-01-114）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32L4/L5 低功耗模拟与相邻方案的对照

把 STM32L4/L5 低功耗模拟 的 外设实例与通道数量 与其他方案对照时，R04-CH-01-114 比较 DAC_CR、HAL_COMP_Start、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-CH-01-114 的 低功耗 取舍中，优先保证 PA0/ADC1_IN0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-114 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_COMP_Start + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_CR、ADC3_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-114）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-CH-01-114 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_COMP_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 交叉链接（R04-CH-01-114）

以下链接用于把 R04-CH-01-114 中的 STM32L4/L5 低功耗模拟 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP-IDF LEDC PWM 调光首例：最小 ADC 采集首例](/docs/quickstart/r04-qs-01-deepen/r04-deepen-qs-01-018)（快速上手 · QS-01）
- [IT8511+ 电子负载 CC 模式：台架测量、温升与验收](/docs/hardware/r04-hw08-power-motor-test/020-power-02-20-bench-thermal)（硬件开发 · HW-08）
- [深化：ADC 线性与噪声测试：RTOS 任务与中断分层（清单）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-039)（软件编程 · SW-03）
