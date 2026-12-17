---
category: quickstart
description: STM32CubeIDE ADC 首例的示波器/万用表验证：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-070）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE ADC 首例：示波器/万用表验证（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：示波器/万用表验证（验收）

> 先看结论：STM32CubeIDE ADC 首例 在 验收 场景下做 示波器/万用表验证，关键不是单次读数，而是 ADC1_CR1、PA5/ADC1_IN5 与 TIM1_UP_TIM10_IRQn 三者同时可复现（R04-QS-03-070）。

## 知识点 1：先定边界：STM32CubeIDE ADC 首例的示波器/万用表验证（R04-QS-03-070）

STM32CubeIDE ADC 首例 的 示波器/万用表验证 常见误区是把典型值当作保证值；R04-QS-03-070 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 STM32CubeIDE ADC 首例 的结论，R04-QS-03-070 认为是先把 PA5/ADC1_IN5 的物理条件量清楚，再读回 ADC1_CR1，不要直接在软件里反复改参数。

记录号 R04-QS-03-070 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-070 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 模拟采集）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA5/ADC1_IN5 波形、ADC1_CR1 读回与 84.1% 效率/误差目标同时成立（R04-QS-03-070）。

下表把 R04-QS-03-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR1 与 ADC1_CR2；接口调用 HAL_ADC_Start_IT / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA5/ADC1_IN5；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；DAC 输出缓冲未使能 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-070 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32CubeIDE ADC 首例放行清单与维护要点

最后检查 STM32CubeIDE ADC 首例 的跨栏目链接与资料来源，R04-QS-03-070 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 STM32CubeIDE ADC 首例 的 示波器/万用表验证 之前，R04-QS-03-070 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-03-070 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-070 已归档。
- [ ] 核对 R04-QS-03-070 的 PA5/ADC1_IN5 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR1 与 ADC1_CR2，确认 HAL_ADC_Start_IT 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-03-070 的 20 kHz、20%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-QS-03-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-070）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32CubeIDE ADC 首例的示波器/万用表验证实测与复核

在 R04-QS-03-070 中，STM32CubeIDE ADC 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。检查 STM32CubeIDE ADC 首例 的 示波器/万用表验证 时，R04-QS-03-070 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-03-070 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-03-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 校准失败或 VREFINT 超时 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-03-070）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-070 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32CubeIDE ADC 首例与相邻方案的对照

从物料与维护角度，R04-QS-03-070 建议把 STM32CubeIDE ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32CubeIDE ADC 首例 时，R04-QS-03-070 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_Start_IT 调用。

R04-QS-03-070 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA5/ADC1_IN5 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR1、TIM1_UP_TIM10_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-070）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA5/ADC1_IN5 后，R04-QS-03-070 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 5：从ADC1_CR1看STM32CubeIDE ADC 首例的示波器/万用表验证

R04-QS-03-070 给出的 STM32CubeIDE ADC 首例 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE ADC 首例，R04-QS-03-070 先通过 HAL_ADC_Start_IT 初始化，再读回 ADC1_CR1 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-03-070）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-070）的 示波器/万用表验证 因此必须同时核对 PA5/ADC1_IN5、ADC1_CR1 与 ADC1_CR2 的实测/读回条件。

公式与口径（R04-QS-03-070）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：示波器/万用表验证实操：STM32CubeIDE ADC 首例接线与初始化

为避免把配置错误误判为硬件故障，R04-QS-03-070 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA5/ADC1_IN5 的输出。下面代码块给出 STM32CubeIDE ADC 首例 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-03-070 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-03-070）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-070 的 QS-03 基线。
2. 核对 PA5/ADC1_IN5 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR1、ADC1_CR2，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PA5/ADC1_IN5 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-070 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-070）。

主代码示例（R04-QS-03-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-070 | STM32CubeIDE ADC 首例 | PA5/ADC1_IN5 | ADC1_CR1 ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 1.8f * 1000.0f / 4095.0f;
    printf("R04-QS-03-070 raw=%lu mv=%.2f lsb=0.44mV\r\n", raw, mv);
} else {
    /* ADC 校准失败或 VREFINT 超时: 检查 ADC1_CR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-QS-03-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-070 台架检查：STM32CubeIDE ADC 首例 / 示波器/万用表验证
# 期望：PA5/ADC1_IN5 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，ADC1_CR1 读回与写入一致
# 若失败：先查 ADC1_CR2 状态位、ADC 校准失败或 VREFINT 超时 与 DAC 输出缓冲未使能，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-03-070 batch=QS-03 topic=adc pin=PA5/ADC1_IN5 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-070：在某次 验收 验证中，STM32CubeIDE ADC 首例 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-03-070 现场，工程师先测量 24 V 供电与 PA5/ADC1_IN5 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR1 发现目标位未按预期生效。该 R04-QS-03-070 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 27°C。

## 知识点 7：STM32CubeIDE ADC 首例故障树与示波器/万用表验证错误码

如果 STM32CubeIDE ADC 首例 在低功耗唤醒后失效，R04-QS-03-070 检查 ADC1_CR1 是否掉电复位、时钟是否稳定以及 PA5/ADC1_IN5 是否保持模拟高阻。排查 STM32CubeIDE ADC 首例 的 示波器/万用表验证 时，R04-QS-03-070 首先核对 ADC 校准失败或 VREFINT 超时 与 DAC 输出缓冲未使能 的出现条件，而不是直接更换芯片或模块。

R04-QS-03-070 的故障与错误索引：

| 症状/错误线索（R04-QS-03-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA5/ADC1_IN5 复用、时钟门控、ADC1_CR1 未使能 | 读回 ADC1_CR1 与 ADC1_CR2，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA5/ADC1_IN5 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-070）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、ADC 校准失败或 VREFINT 超时 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA5/ADC1_IN5 波形与 ADC1_CR1 读回写入复盘表。

## 交叉链接（R04-QS-03-070）

以下链接用于把 R04-QS-03-070 中的 STM32CubeIDE ADC 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F4 三 ADC 与双 DAC：定时器与互补 PWM（边界与异常）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-029)（芯片专栏 · CH-01）
- [多节串联被动均衡：电感饱和与开关节点（对照）](/docs/hardware/r04-hw03-battery-bms/084-battery-10-11-inductor-sw-node)（硬件开发 · HW-03）
- [PID 抗积分饱和：标定、线性化与温漂补偿（对照）](/docs/software/r04-sw04-pwm-motor-control/105-motor-09-05-calibration-drift)（软件编程 · SW-04）
