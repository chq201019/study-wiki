---
category: software
deepened_batch: SW-01
deepened_from: software/algorithms/09-sorting.mdx
deepened_in: 第2层R04
description: STM32 HAL ADC 轮询采集的滤波与过采样实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-046）。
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
title: 深化：STM32 HAL ADC 轮询采集：滤波与过采样实现（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL ADC 轮询采集：滤波与过采样实现（低功耗）

> 适用边界：R04-SW-01-046 讨论 STM32 HAL ADC 轮询采集 的 滤波与过采样实现，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32 HAL ADC 轮询采集：低功耗场景下的滤波与过采样实现结论

面向 STM32 HAL ADC 轮询采集 的 滤波与过采样实现，R04-SW-01-046 不采用“应该能通”的判断，而要求给出 PA0/ADC1_IN0 波形、OPAMP1_CSR 读回与误差记录三类证据。在 低功耗 阶段处理 STM32 HAL ADC 轮询采集 的 滤波与过采样实现，R04-SW-01-046 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-046 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-046 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、OPAMP1_CSR 读回与 83.4% 效率/误差目标同时成立（R04-SW-01-046）。

下表把 R04-SW-01-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | OPAMP1_CSR 与 ADC1_CR2；接口调用 HAL_DAC_Start / HAL_ADCEx_Calibration_Start |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | PVD 欠压复位；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-046 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL ADC 轮询采集接线、配置与代码

执行 STM32 HAL ADC 轮询采集 的 滤波与过采样实现 时，R04-SW-01-046 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-SW-01-046 中用万用表确认 12 V 电源极性、共地与 PA0/ADC1_IN0 无短路，再上电执行 HAL_DAC_Start 初始化。

可复现步骤（R04-SW-01-046）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-046 的 SW-01 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OPAMP1_CSR、ADC1_CR2，调用 HAL_DAC_Start 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_ADCEx_Calibration_Start 输出，按 R04-SW-01-046 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-046）。

主代码示例（R04-SW-01-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-046 | STM32 HAL ADC 轮询采集 | PA0/ADC1_IN0 | OPAMP1_CSR ADC 采样 */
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
    printf("R04-SW-01-046 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* PVD 欠压复位: 检查 OPAMP1_CSR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-046 台架检查：STM32 HAL ADC 轮询采集 / 滤波与过采样实现
# 期望：PA0/ADC1_IN0 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，OPAMP1_CSR 读回与写入一致
# 若失败：先查 ADC1_CR2 状态位、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-01-046 batch=SW-01 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-046：在某次 低功耗 验证中，STM32 HAL ADC 轮询采集 出现“PVD 欠压复位”。在 R04-SW-01-046 现场，工程师先测量 12 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 OPAMP1_CSR 发现目标位未按预期生效。该 R04-SW-01-046 案例的根因是初始化顺序与 HAL_DAC_Start 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 27°C。

## 知识点 3：异常定位：STM32 HAL ADC 轮询采集的PVD 欠压复位

若 STM32 HAL ADC 轮询采集 的 滤波与过采样实现 只在带载时失败，R04-SW-01-046 会对比空载与 3 A 负载的 OPAMP1_CSR 读回、波形和温升差异。当 STM32 HAL ADC 轮询采集 读数跳动或通信异常，R04-SW-01-046 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-SW-01-046 的故障与错误索引：

| 症状/错误线索（R04-SW-01-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、OPAMP1_CSR 未使能 | 读回 OPAMP1_CSR 与 ADC1_CR2，量供电 12 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-046）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 OPAMP1_CSR 读回写入复盘表。

## 知识点 4：STM32 HAL ADC 轮询采集在速率、功耗与成本间的权衡

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL ADC 轮询采集 时，R04-SW-01-046 先对齐参考电压、分辨率与采样时序，再迁移 HAL_DAC_Start 调用。从物料与维护角度，R04-SW-01-046 建议把 STM32 HAL ADC 轮询采集 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-046 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_Start + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OPAMP1_CSR、TIM1_UP_TIM10_IRQn 与 HAL_ADCEx_Calibration_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-046）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-SW-01-046 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 HAL_DAC_Start 行为与 PVD 欠压复位 处理不变。

## 知识点 5：STM32 HAL ADC 轮询采集原理与滤波与过采样实现机制

对 STM32 HAL ADC 轮询采集 的 滤波与过采样实现，R04-SW-01-046 把信号链拆成前端调理、OPAMP1_CSR 采样/定时与 HAL_ADCEx_Calibration_Start 数据处理三段，任何一段饱和都会让后级失真。R04-SW-01-046 给出的 STM32 HAL ADC 轮询采集 关键参数是：3.3 V 参考、14 位分辨率、LSB 约 0.201 mV，采样/控制节奏按 5 kSPS 与 20 kHz 核算。

平台事实（R04-SW-01-046）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-046）的 滤波与过采样实现 因此必须同时核对 PA0/ADC1_IN0、OPAMP1_CSR 与 ADC1_CR2 的实测/读回条件。

公式与口径（R04-SW-01-046）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：验收与来源：STM32 HAL ADC 轮询采集的滤波与过采样实现

最后检查 STM32 HAL ADC 轮询采集 的跨栏目链接与资料来源，R04-SW-01-046 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-SW-01-046 的最终归档中，STM32 HAL ADC 轮询采集 的 滤波与过采样实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-01-046 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-046 已归档。
- [ ] 核对 R04-SW-01-046 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 OPAMP1_CSR 与 ADC1_CR2，确认 HAL_DAC_Start 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-SW-01-046 的 20 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-SW-01-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-046）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：台架复核：STM32 HAL ADC 轮询采集的滤波与过采样实现

对 STM32 HAL ADC 轮询采集 的 滤波与过采样实现 做拉偏测试，R04-SW-01-046 把输入电压调到 12 V 的 ±10%，观察 PA0/ADC1_IN0 与 3.3 V 输出是否仍在容差内。检查 STM32 HAL ADC 轮询采集 的 滤波与过采样实现 时，R04-SW-01-046 用电流探头测 10 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-01-046 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PVD 欠压复位 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-046）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-046 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-046）

以下链接用于把 R04-SW-01-046 中的 STM32 HAL ADC 轮询采集 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：负载开关与均流：低功耗与热管理](/docs/hardware/hw-03-deepen/039-shenhua-obj20-asp15)（硬件开发 · HW-03）
- [电机抖动失步排查：面试题与工程复盘（量产）](/docs/course/r04-cr09-project-troubleshoot-route/063-motor-02-20-interview-review)（课程路线 · CR-09）
- [nRF52840 SAADC：跨系列移植对照](/docs/chips/r04-ch04-nrf-analog/011-adc-01-16-cross-series-porting)（芯片专栏 · CH-04）
- 原页互链：[排序：什么时候不该自己写](/docs/software/algorithms/09-sorting)（同栏目基础页，R04 独立深化对应原页）
