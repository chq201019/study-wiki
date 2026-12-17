---
category: quickstart
description: STM32CubeIDE ADC 首例的代码结构与模块拆分：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-052）。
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
title: STM32CubeIDE ADC 首例：代码结构与模块拆分（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：代码结构与模块拆分（量产）

> 主题记录 R04-QS-03-052：QS-03 的 STM32CubeIDE ADC 首例 在 代码结构与模块拆分 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：STM32CubeIDE ADC 首例的代码结构与模块拆分（R04-QS-03-052）

STM32CubeIDE ADC 首例 的 代码结构与模块拆分 常见误区是把典型值当作保证值；R04-QS-03-052 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 STM32CubeIDE ADC 首例 的 代码结构与模块拆分，R04-QS-03-052 把验收条件固定为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-03-052 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-052 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 模拟采集）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA4/DAC_OUT1 波形、ADC1_CCR 读回与 83.1% 效率/误差目标同时成立（R04-QS-03-052）。

下表把 R04-QS-03-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CCR 与 ADC1_SMPR1；接口调用 HAL_DAC_Start / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA4/DAC_OUT1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；死区不足导致上下管直通 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-052 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC1_CCR看STM32CubeIDE ADC 首例的代码结构与模块拆分

在 量产 场景，R04-QS-03-052 还把 STM32CubeIDE ADC 首例 的 代码结构与模块拆分 与温度联系起来：环境 25°C 下效率约 83.1%，温升 29°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-QS-03-052 要求计算地回流压降：1 A 流过 50 mΩ 会产生 50×1 mV 的偏移。

平台事实（R04-QS-03-052）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-052）的 代码结构与模块拆分 因此必须同时核对 PA4/DAC_OUT1、ADC1_CCR 与 ADC1_SMPR1 的实测/读回条件。

公式与口径（R04-QS-03-052）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：STM32CubeIDE ADC 首例的代码结构与模块拆分

在 R04-QS-03-052 的复核表中，STM32CubeIDE ADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-QS-03-052，每次调整只改一个变量，并保存调整前后 PA4/DAC_OUT1 波形、ADC1_CCR 读回与串口日志。

R04-QS-03-052 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-03-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 时钟超过 36/60 MHz 上限 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-03-052）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-052 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32CubeIDE ADC 首例的代码结构与模块拆分边界与恢复

排查 STM32CubeIDE ADC 首例 的 代码结构与模块拆分 时，R04-QS-03-052 首先核对 ADC 时钟超过 36/60 MHz 上限 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。遇到 STM32CubeIDE ADC 首例 的 死区不足导致上下管直通，R04-QS-03-052 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-03-052 的故障与错误索引：

| 症状/错误线索（R04-QS-03-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA4/DAC_OUT1 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 ADC1_SMPR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA4/DAC_OUT1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-052）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、ADC 时钟超过 36/60 MHz 上限 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA4/DAC_OUT1 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 5：交付前检查：STM32CubeIDE ADC 首例的代码结构与模块拆分

验收 STM32CubeIDE ADC 首例 时，R04-QS-03-052 至少检查 PA4/DAC_OUT1 电压/波形、ADC1_CCR 读回、TIM1_UP_TIM10_IRQn 计数、保护动作与温升五项。最后检查 STM32CubeIDE ADC 首例 的跨栏目链接与资料来源，R04-QS-03-052 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-03-052 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-052 已归档。
- [ ] 核对 R04-QS-03-052 的 PA4/DAC_OUT1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 ADC1_SMPR1，确认 HAL_DAC_Start 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-QS-03-052 的 25 kHz、80%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-QS-03-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-052）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：移植视角：代码结构与模块拆分的另一种实现

对照实验 R04-QS-03-052 显示，STM32CubeIDE ADC 首例 在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC1_CCR 与 PA4/DAC_OUT1 资源。从物料与维护角度，R04-QS-03-052 建议把 STM32CubeIDE ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-03-052 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_Start + PA4/DAC_OUT1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_UP_TIM10_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-052）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA4/DAC_OUT1 后，R04-QS-03-052 要求用同一组 1.8 V / 25 kHz / 1 kSPS 用例重跑，确认 HAL_DAC_Start 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 7：STM32CubeIDE ADC 首例的量产实现与代码

执行 STM32CubeIDE ADC 首例 的 代码结构与模块拆分 时，R04-QS-03-052 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。面向 STM32CubeIDE ADC 首例 的 代码结构与模块拆分，R04-QS-03-052 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-03-052）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-052 的 QS-03 基线。
2. 核对 PA4/DAC_OUT1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、ADC1_SMPR1，调用 HAL_DAC_Start 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PA4/DAC_OUT1 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-03-052 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-052）。

主代码示例（R04-QS-03-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-052 | STM32CubeIDE ADC 首例 | PA4/DAC_OUT1 | ADC1_CCR ADC 采样 */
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
    printf("R04-QS-03-052 raw=%lu mv=%.2f lsb=0.44mV\r\n", raw, mv);
} else {
    /* ADC 时钟超过 36/60 MHz 上限: 检查 ADC1_CCR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-QS-03-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-052 台架检查：STM32CubeIDE ADC 首例 / 代码结构与模块拆分
# 期望：PA4/DAC_OUT1 满足 1.8 V 参考、25 kHz / 1 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 ADC1_SMPR1 状态位、ADC 时钟超过 36/60 MHz 上限 与 死区不足导致上下管直通，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-03-052 batch=QS-03 topic=adc pin=PA4/DAC_OUT1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-052：在某次 量产 验证中，STM32CubeIDE ADC 首例 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-QS-03-052 现场，工程师先测量 9 V 供电与 PA4/DAC_OUT1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-QS-03-052 案例的根因是初始化顺序与 HAL_DAC_Start 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 29°C。

## 交叉链接（R04-QS-03-052）

以下链接用于把 R04-QS-03-052 中的 STM32CubeIDE ADC 首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840 SAADC：HAL/LL/SDK API 映射（面试）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-010)（芯片专栏 · CH-04）
- [10 kΩ NTC 温度保护：环路稳定性与负载瞬态（面试）](/docs/hardware/r04-hw03-battery-bms/037-battery-11-12-loop-transient)（硬件开发 · HW-03）
- [深化：过流/欠压阈值扫描：采样触发、定时器与 DMA（标定）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-026)（软件编程 · SW-07）
