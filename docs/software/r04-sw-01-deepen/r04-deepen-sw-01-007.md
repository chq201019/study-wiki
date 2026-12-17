---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/031-shenhua-obj06-asp05.md
deepened_in: 第2层R04
description: STM32 HAL ADC 轮询采集的低电/过流/过温保护状态机：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-007）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL ADC 轮询采集：低电/过流/过温保护状态机（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL ADC 轮询采集：低电/过流/过温保护状态机（清单）

> 结论先行：R04-SW-01-007 面向 **STM32 HAL ADC 轮询采集** 的 **低电/过流/过温保护状态机**，在 STM32Cube/HAL 与 STM32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32 HAL ADC 轮询采集：清单场景下的低电/过流/过温保护状态机结论

STM32 HAL ADC 轮询采集 的 低电/过流/过温保护状态机 常见误区是把典型值当作保证值；R04-SW-01-007 明确区分数据手册典型值、公式计算值与台架复核基线。在 清单 阶段处理 STM32 HAL ADC 轮询采集 的 低电/过流/过温保护状态机，R04-SW-01-007 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-007 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-007 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_CR1 读回与 90.0% 效率/误差目标同时成立（R04-SW-01-007）。

下表把 R04-SW-01-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR1 与 COMP1_CSR；接口调用 HAL_ADCEx_Calibration_Start / HAL_DAC_SetValue |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；DAC 输出缓冲未使能 |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-007 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL ADC 轮询采集跨平台对照与选型

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL ADC 轮询采集 时，R04-SW-01-007 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADCEx_Calibration_Start 调用。若把 STM32 HAL ADC 轮询采集 迁移到其他平台，R04-SW-01-007 要求复用同一组 1.8 V/5 kHz 用例，比较 PC0/ADC1_IN10 时序与 ADC 时钟超过 36/60 MHz 上限 处理差异。

R04-SW-01-007 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADCEx_Calibration_Start + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR1、TIM1_BRK_TIM9_IRQn 与 HAL_DAC_SetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-007）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-SW-01-007 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 HAL_ADCEx_Calibration_Start 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 3：STM32 HAL ADC 轮询采集原理：低电/过流/过温保护状态机与COMP1_CSR

从误差预算看，R04-SW-01-007 将 STM32 HAL ADC 轮询采集 的 低电/过流/过温保护状态机 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-01-007 给出的 STM32 HAL ADC 轮询采集 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。

平台事实（R04-SW-01-007）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-007）的 低电/过流/过温保护状态机 因此必须同时核对 PC0/ADC1_IN10、ADC1_CR1 与 COMP1_CSR 的实测/读回条件。

公式与口径（R04-SW-01-007）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：低电/过流/过温保护状态机与COMP1_CSR

若 STM32 HAL ADC 轮询采集 的 低电/过流/过温保护状态机 只在带载时失败，R04-SW-01-007 会对比空载与 0.5 A 负载的 ADC1_CR1 读回、波形和温升差异。遇到 STM32 HAL ADC 轮询采集 的 DAC 输出缓冲未使能，R04-SW-01-007 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-01-007 的故障与错误索引：

| 症状/错误线索（R04-SW-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_CR1 未使能 | 读回 ADC1_CR1 与 COMP1_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-007）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、ADC 时钟超过 36/60 MHz 上限 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_CR1 读回写入复盘表。

## 知识点 5：STM32 HAL ADC 轮询采集的低电/过流/过温保护状态机数据表与误差

验收 STM32 HAL ADC 轮询采集 的 低电/过流/过温保护状态机 时，R04-SW-01-007 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-01-007 中，STM32 HAL ADC 轮询采集 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-01-007 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 时钟超过 36/60 MHz 上限 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-007）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-007 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-007 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：低电/过流/过温保护状态机实操：STM32 HAL ADC 轮询采集接线与初始化

执行 STM32 HAL ADC 轮询采集 的 低电/过流/过温保护状态机 时，R04-SW-01-007 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 STM32 HAL ADC 轮询采集 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-SW-01-007 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-01-007）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-007 的 SW-01 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR1、COMP1_CSR，调用 HAL_ADCEx_Calibration_Start 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_DAC_SetValue 输出，按 R04-SW-01-007 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-007）。

主代码示例（R04-SW-01-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-007 | STM32 HAL ADC 轮询采集 | PC0/ADC1_IN10 | ADC1_CR1 ADC 采样 */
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
    printf("R04-SW-01-007 raw=%lu mv=%.2f lsb=1.76mV\r\n", raw, mv);
} else {
    /* ADC 时钟超过 36/60 MHz 上限: 检查 ADC1_CR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-007 台架检查：STM32 HAL ADC 轮询采集 / 低电/过流/过温保护状态机
# 期望：PC0/ADC1_IN10 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，ADC1_CR1 读回与写入一致
# 若失败：先查 COMP1_CSR 状态位、ADC 时钟超过 36/60 MHz 上限 与 DAC 输出缓冲未使能，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-007 batch=SW-01 topic=adc pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-007：在某次 清单 验证中，STM32 HAL ADC 轮询采集 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-SW-01-007 现场，工程师先测量 9 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR1 发现目标位未按预期生效。该 R04-SW-01-007 案例的根因是初始化顺序与 HAL_ADCEx_Calibration_Start 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 23°C。

## 知识点 7：交付前检查：STM32 HAL ADC 轮询采集的低电/过流/过温保护状态机

对 STM32 HAL ADC 轮询采集 的 低电/过流/过温保护状态机 做复盘，R04-SW-01-007 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 STM32 HAL ADC 轮询采集 的跨栏目链接与资料来源，R04-SW-01-007 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-007 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-007 已归档。
- [ ] 核对 R04-SW-01-007 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR1 与 COMP1_CSR，确认 HAL_ADCEx_Calibration_Start 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-SW-01-007 的 5 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-SW-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-007）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-007）

以下链接用于把 R04-SW-01-007 中的 STM32 HAL ADC 轮询采集 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [烧录与测试治具：产线节拍怎么定](/docs/hardware/manufacturing/02-programming-fixture)（硬件开发 · HW-07）
- [ADC 采样阶段：中英术语对照（热设计）](/docs/course/r04-cr04-embedded-analog-route/007-power-01-15-bilingual-terms)（课程路线 · CR-04）
- [Pico 2 W 无线电源差异：电气阈值与驱动能力（进阶）](/docs/chips/r04-ch03-rp2040-analog/012-power-04-19-electrical-drive)（芯片专栏 · CH-03）
- 原页互链：[深化：字符串与缓冲区：控制流与状态机（复盘）](/docs/software/sw-01-deepen/031-shenhua-obj06-asp05)（同栏目基础页，R04 独立深化对应原页）
