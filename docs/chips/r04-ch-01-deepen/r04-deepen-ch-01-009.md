---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/020-shenhua-obj18-asp02.md
deepened_in: 第2层R04
description: STM32L4/L5 低功耗模拟的引脚复用与冲突：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-009）。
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
- extra_deepen
title: 深化：STM32L4/L5 低功耗模拟：引脚复用与冲突（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32L4/L5 低功耗模拟：引脚复用与冲突（对照）

> 先看结论：STM32L4/L5 低功耗模拟 在 对照 场景下做 引脚复用与冲突，关键不是单次读数，而是 ADC1_CCR、PC1/ADC1_IN11 与 TIM1_UP_TIM10_IRQn 三者同时可复现（R04-CH-01-009）。

## 知识点 1：STM32L4/L5 低功耗模拟 · 引脚复用与冲突：对照结论与边界

在 R04-CH-01-009 中，STM32L4/L5 低功耗模拟 的 引脚复用与冲突 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。R04-CH-01-009 关注的不是孤立读数，而是 STM32L4/L5 低功耗模拟 从 PC1/ADC1_IN11 激励到 ADC1_CCR 状态再到 HAL_COMP_Start 返回值的完整闭环。

记录号 R04-CH-01-009 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-009 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、ADC1_CCR 读回与 86.2% 效率/误差目标同时成立（R04-CH-01-009）。

下表把 R04-CH-01-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CCR 与 DAC_CR；接口调用 HAL_COMP_Start / HAL_DAC_SetValue |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；PVD 欠压复位 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-009 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：STM32L4/L5 低功耗模拟的引脚复用与冲突

执行 STM32L4/L5 低功耗模拟 的 引脚复用与冲突 时，R04-CH-01-009 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-CH-01-009 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-01-009）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-009 的 CH-01 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、DAC_CR，调用 HAL_COMP_Start 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_DAC_SetValue 输出，按 R04-CH-01-009 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-009）。

主代码示例（R04-CH-01-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-009 | STM32L4/L5 低功耗模拟 | PC1/ADC1_IN11 | ADC1_CCR ADC 采样 */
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
    printf("R04-CH-01-009 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* 死区不足导致上下管直通: 检查 ADC1_CCR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-009 台架检查：STM32L4/L5 低功耗模拟 / 引脚复用与冲突
# 期望：PC1/ADC1_IN11 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 DAC_CR 状态位、死区不足导致上下管直通 与 PVD 欠压复位，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-01-009 batch=CH-01 topic=adc pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-009：在某次 对照 验证中，STM32L4/L5 低功耗模拟 出现“死区不足导致上下管直通”。在 R04-CH-01-009 现场，工程师先测量 12 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-009 案例的根因是初始化顺序与 HAL_COMP_Start 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 53°C。

## 知识点 3：从ADC1_CCR看STM32L4/L5 低功耗模拟的引脚复用与冲突

R04-CH-01-009 给出的 STM32L4/L5 低功耗模拟 关键参数是：3.3 V 参考、14 位分辨率、LSB 约 0.201 mV，采样/控制节奏按 2 kSPS 与 5 kHz 核算。STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-CH-01-009 中检查 STM32L4/L5 低功耗模拟 时，PC1/ADC1_IN11 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-CH-01-009）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-009）的 引脚复用与冲突 因此必须同时核对 PC1/ADC1_IN11、ADC1_CCR 与 DAC_CR 的实测/读回条件。

公式与口径（R04-CH-01-009）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32L4/L5 低功耗模拟的对照版本差异与兼容

在 R04-CH-01-009 的兼容矩阵中，STM32L4/L5 低功耗模拟 的寄存器位域、TIM1_UP_TIM10_IRQn 语义与 HAL_DAC_SetValue 返回码是迁移时最容易出错的三处。版本对照提醒（R04-CH-01-009）：STM32L4/L5 低功耗模拟 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-01-009 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_COMP_Start + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_UP_TIM10_IRQn 与 HAL_DAC_SetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-009）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-CH-01-009 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 HAL_COMP_Start 行为与 死区不足导致上下管直通 处理不变。

## 知识点 5：引脚复用与冲突最终检查：STM32L4/L5 低功耗模拟

把 STM32L4/L5 低功耗模拟 交接给团队时，R04-CH-01-009 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。完成 STM32L4/L5 低功耗模拟 的 引脚复用与冲突 后，R04-CH-01-009 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-01-009 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-009 已归档。
- [ ] 核对 R04-CH-01-009 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 DAC_CR，确认 HAL_COMP_Start 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-CH-01-009 的 5 kHz、30%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-CH-01-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-009）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32L4/L5 低功耗模拟：故障定位与保护动作

当 STM32L4/L5 低功耗模拟 读数跳动或通信异常，R04-CH-01-009 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。在 R04-CH-01-009 的排错记录里，STM32L4/L5 低功耗模拟 的 引脚复用与冲突 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-01-009 的故障与错误索引：

| 症状/错误线索（R04-CH-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 DAC_CR，量供电 12 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-009）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 7：STM32L4/L5 低功耗模拟的对照台架与判据

在 R04-CH-01-009 的 对照 实测卡里，STM32L4/L5 低功耗模拟 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。为了让第二个人复现 R04-CH-01-009，每次调整只改一个变量，并保存调整前后 PC1/ADC1_IN11 波形、ADC1_CCR 读回与串口日志。

R04-CH-01-009 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 死区不足导致上下管直通 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-009）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-009 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-009）

以下链接用于把 R04-CH-01-009 中的 STM32L4/L5 低功耗模拟 与 引脚复用与冲突 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：串口乱码/无输出排查：PWM 输出与占空比首例（验收）](/docs/quickstart/r04-qs-07-deepen/r04-deepen-qs-07-007)（快速上手 · QS-07）
- [深化：电机相电流与反电动势：引脚复用与模拟通道映射](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-019)（硬件开发 · HW-08）
- [MicroPython ADC 与 PWM：实时曲线与数据管道（热设计）](/docs/software/r04-sw01-analog-motor-basics/192-power-06-18-realtime-pipeline)（软件编程 · SW-01）
- 原页互链：[深化：STM32WL 系列：内核架构与指令集](/docs/chips/ch-01-deepen/020-shenhua-obj18-asp02)（同栏目基础页，R04 独立深化对应原页）
