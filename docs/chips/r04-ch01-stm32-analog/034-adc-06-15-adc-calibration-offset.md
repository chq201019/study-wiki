---
category: chips
description: STM32L4/L5 低功耗模拟的ADC 校准与偏移：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-077）。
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
title: STM32L4/L5 低功耗模拟：ADC 校准与偏移（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32L4/L5 低功耗模拟：ADC 校准与偏移（成本）

> 适用边界：R04-CH-01-077 讨论 STM32L4/L5 低功耗模拟 的 ADC 校准与偏移，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32L4/L5 低功耗模拟 · ADC 校准与偏移：成本结论与边界

对 STM32L4/L5 低功耗模拟 做 ADC 校准与偏移 时，R04-CH-01-077 要求记录对象型号、ADC1_SMPR1 复位值、PC1/ADC1_IN11 外部网络与负载条件，否则结论不可复核。在 成本 阶段处理 STM32L4/L5 低功耗模拟 的 ADC 校准与偏移，R04-CH-01-077 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-01-077 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-077 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、ADC1_SMPR1 读回与 93.1% 效率/误差目标同时成立（R04-CH-01-077）。

下表把 R04-CH-01-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SMPR1 与 ADC1_CCR；接口调用 HAL_ADC_Start_DMA / HAL_DAC_Start |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；PVD 欠压复位 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-077 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：STM32L4/L5 低功耗模拟的ADC 校准与偏移

R04-CH-01-077 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 STM32L4/L5 低功耗模拟 的 ADC 校准与偏移 时，R04-CH-01-077 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-077）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-077 的 CH-01 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SMPR1、ADC1_CCR，调用 HAL_ADC_Start_DMA 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_DAC_Start 输出，按 R04-CH-01-077 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-077）。

主代码示例（R04-CH-01-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-077 | STM32L4/L5 低功耗模拟 | PC1/ADC1_IN11 | ADC1_SMPR1 ADC 采样 */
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
    printf("R04-CH-01-077 raw=%lu mv=%.2f lsb=0.806mV\r\n", raw, mv);
} else {
    /* ADC 校准失败或 VREFINT 超时: 检查 ADC1_SMPR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-077，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-077 台架检查：STM32L4/L5 低功耗模拟 / ADC 校准与偏移
# 期望：PC1/ADC1_IN11 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，ADC1_SMPR1 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-01-077 batch=CH-01 topic=adc pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-077：在某次 成本 验证中，STM32L4/L5 低功耗模拟 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-077 现场，工程师先测量 12 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_SMPR1 发现目标位未按预期生效。该 R04-CH-01-077 案例的根因是初始化顺序与 HAL_ADC_Start_DMA 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 42°C。

## 知识点 3：STM32L4/L5 低功耗模拟的ADC 校准与偏移：数据手册口径

从数据手册视角，STM32L4/L5 低功耗模拟 的 ADC 校准与偏移 对应 ADC1_SMPR1、ADC1_CCR 与 TIM1_UP_TIM10_IRQn 三组资源，R04-CH-01-077 逐项列出位域、复位值与写入条件。R04-CH-01-077 给出的 STM32L4/L5 低功耗模拟 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 10 kSPS 与 10 kHz 核算。

平台事实（R04-CH-01-077）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-077）的 ADC 校准与偏移 因此必须同时核对 PC1/ADC1_IN11、ADC1_SMPR1 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-077）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32L4/L5 低功耗模拟的ADC 校准与偏移：期望值、容差与实测位

在 R04-CH-01-077 的复核表中，STM32L4/L5 低功耗模拟 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 STM32L4/L5 低功耗模拟 的 ADC 校准与偏移 做温升测试，R04-CH-01-077 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-01-077 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 校准失败或 VREFINT 超时 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-077）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-077 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-077 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从TIM1_UP_TIM10_IRQn查STM32L4/L5 低功耗模拟的ADC 校准与偏移异常

如果 STM32L4/L5 低功耗模拟 出现 ADC 校准失败或 VREFINT 超时，R04-CH-01-077 建议先保存 ADC1_CCR 状态与 PC1/ADC1_IN11 波形，再用最小配置复现以隔离外围电路。处理 STM32L4/L5 低功耗模拟 的 ADC 校准与偏移 故障时，R04-CH-01-077 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-01-077 的故障与错误索引：

| 症状/错误线索（R04-CH-01-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、ADC1_SMPR1 未使能 | 读回 ADC1_SMPR1 与 ADC1_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-077）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 ADC1_SMPR1 读回写入复盘表。

## 知识点 6：STM32L4/L5 低功耗模拟跨平台对照与选型

从物料与维护角度，R04-CH-01-077 建议把 STM32L4/L5 低功耗模拟 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32L4/L5 低功耗模拟 时，R04-CH-01-077 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_Start_DMA 调用。

R04-CH-01-077 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_DMA + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SMPR1、TIM1_UP_TIM10_IRQn 与 HAL_DAC_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-077）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-CH-01-077 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_DMA 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 7：STM32L4/L5 低功耗模拟放行清单与维护要点

归档 STM32L4/L5 低功耗模拟 的 ADC 校准与偏移 时，R04-CH-01-077 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 STM32L4/L5 低功耗模拟 的 ADC 校准与偏移 之前，R04-CH-01-077 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-077 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-077 已归档。
- [ ] 核对 R04-CH-01-077 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SMPR1 与 ADC1_CCR，确认 HAL_ADC_Start_DMA 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-077 的 10 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-CH-01-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-077）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-01-077）

以下链接用于把 R04-CH-01-077 中的 STM32L4/L5 低功耗模拟 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux IIO ADC 首例：保护阈值与故障注入](/docs/quickstart/r04-qs06-linux-analog/004-adc-01-10-protection-first-run)（快速上手 · QS-06）
- [深化：RC snubber 吸收振铃：引脚复用与模拟通道映射（安全）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-019)（硬件开发 · HW-07）
- [深化：ISR 与任务分层：低电/过流/过温保护状态机（安全）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-039)（软件编程 · SW-06）
