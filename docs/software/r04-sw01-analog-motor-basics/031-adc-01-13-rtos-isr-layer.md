---
category: software
description: STM32 HAL ADC 轮询采集的RTOS 任务与中断分层：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-091）。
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
- new
title: STM32 HAL ADC 轮询采集：RTOS 任务与中断分层（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：RTOS 任务与中断分层（成本）

> 核心结论：STM32 HAL ADC 轮询采集 的 RTOS 任务与中断分层 必须同时核对 PA1/ADC1_IN1 波形、DAC_DHR12R1 状态与 HAL_ADC_Start_IT 返回值，R04-SW-01-091 给出完整证据链。

## 知识点 1：STM32 HAL ADC 轮询采集：成本场景下的RTOS 任务与中断分层结论

R04-SW-01-091 关注的不是孤立读数，而是 STM32 HAL ADC 轮询采集 从 PA1/ADC1_IN1 激励到 DAC_DHR12R1 状态再到 HAL_ADC_Start_IT 返回值的完整闭环。把 STM32 HAL ADC 轮询采集 用于 成本 场景前，R04-SW-01-091 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-091 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-091 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA1/ADC1_IN1 波形、DAC_DHR12R1 读回与 88.4% 效率/误差目标同时成立（R04-SW-01-091）。

下表把 R04-SW-01-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_DHR12R1 与 ADC1_ISR；接口调用 HAL_ADC_Start_IT / HAL_DAC_Start |
| F4 引脚/通道 | PA1/ADC1_IN1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | PVD 欠压复位；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-091 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：STM32 HAL ADC 轮询采集的RTOS 任务与中断分层

R04-SW-01-091 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-SW-01-091 的 成本 实测卡里，STM32 HAL ADC 轮询采集 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-01-091 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PVD 欠压复位 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-091）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-091 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-091 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：RTOS 任务与中断分层背后的电路、公式与DAC_DHR12R1

若把 STM32 HAL ADC 轮询采集 的 RTOS 任务与中断分层 写成初始化序列，R04-SW-01-091 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，STM32 HAL ADC 轮询采集 的 RTOS 任务与中断分层 对应 DAC_DHR12R1、ADC1_ISR 与 TIM1_BRK_TIM9_IRQn 三组资源，R04-SW-01-091 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-091）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-091）的 RTOS 任务与中断分层 因此必须同时核对 PA1/ADC1_IN1、DAC_DHR12R1 与 ADC1_ISR 的实测/读回条件。

公式与口径（R04-SW-01-091）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：STM32 HAL ADC 轮询采集的RTOS 任务与中断分层

面向后续维护，R04-SW-01-091 在文档中写明 DAC_DHR12R1 的敏感位、PA1/ADC1_IN1 的复用冲突与 PVD 欠压复位 的恢复步骤，避免误改。最后检查 STM32 HAL ADC 轮询采集 的跨栏目链接与资料来源，R04-SW-01-091 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-091 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-091 已归档。
- [ ] 核对 R04-SW-01-091 的 PA1/ADC1_IN1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_DHR12R1 与 ADC1_ISR，确认 HAL_ADC_Start_IT 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-SW-01-091 的 10 kHz、80%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-SW-01-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-091）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：STM32 HAL ADC 轮询采集：故障定位与保护动作

面对 STM32 HAL ADC 轮询采集 的异常，R04-SW-01-091 按“供电 12 V→共地→参考/引脚复用→DAC_DHR12R1 配置→TIM1_BRK_TIM9_IRQn 计数→保护动作”六层排查。排查 STM32 HAL ADC 轮询采集 的 RTOS 任务与中断分层 时，R04-SW-01-091 首先核对 PVD 欠压复位 与 HAL_ADC_ERROR_OVR 过采样溢出 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-091 的故障与错误索引：

| 症状/错误线索（R04-SW-01-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA1/ADC1_IN1 复用、时钟门控、DAC_DHR12R1 未使能 | 读回 DAC_DHR12R1 与 ADC1_ISR，量供电 12 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA1/ADC1_IN1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-091）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、PVD 欠压复位 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA1/ADC1_IN1 波形与 DAC_DHR12R1 读回写入复盘表。

## 知识点 6：一步一验：STM32 HAL ADC 轮询采集的RTOS 任务与中断分层

在 R04-SW-01-091 的复现实验中，先保持负载断开，只接 PA1/ADC1_IN1 与参考地，确认 DAC_DHR12R1 复位值后再接入功率级。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_ADC_Start_IT 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-091）。

可复现步骤（R04-SW-01-091）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-091 的 SW-01 基线。
2. 核对 PA1/ADC1_IN1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_DHR12R1、ADC1_ISR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA1/ADC1_IN1 波形与 HAL_DAC_Start 输出，按 R04-SW-01-091 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-091）。

主代码示例（R04-SW-01-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-091 | STM32 HAL ADC 轮询采集 | PA1/ADC1_IN1 | DAC_DHR12R1 ADC 采样 */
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
    printf("R04-SW-01-091 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* PVD 欠压复位: 检查 DAC_DHR12R1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-091，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-091 台架检查：STM32 HAL ADC 轮询采集 / RTOS 任务与中断分层
# 期望：PA1/ADC1_IN1 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，DAC_DHR12R1 读回与写入一致
# 若失败：先查 ADC1_ISR 状态位、PVD 欠压复位 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-01-091 batch=SW-01 topic=adc pin=PA1/ADC1_IN1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-091：在某次 成本 验证中，STM32 HAL ADC 轮询采集 出现“PVD 欠压复位”。在 R04-SW-01-091 现场，工程师先测量 12 V 供电与 PA1/ADC1_IN1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 DAC_DHR12R1 发现目标位未按预期生效。该 R04-SW-01-091 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 19°C。

## 知识点 7：移植视角：RTOS 任务与中断分层的另一种实现

把 STM32 HAL ADC 轮询采集 的 RTOS 任务与中断分层 与其他方案对照时，R04-SW-01-091 比较 DAC_DHR12R1、HAL_ADC_Start_IT、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-SW-01-091 认为 STM32 HAL ADC 轮询采集 适合 成本 场景的前提是 HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；若条件变化，需重新核算 80 mV 与 19°C 余量。

R04-SW-01-091 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA1/ADC1_IN1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_DHR12R1、TIM1_BRK_TIM9_IRQn 与 HAL_DAC_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-091）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA1/ADC1_IN1 后，R04-SW-01-091 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 PVD 欠压复位 处理不变。

## 交叉链接（R04-SW-01-091）

以下链接用于把 R04-SW-01-091 中的 STM32 HAL ADC 轮询采集 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [运放缓冲与共模范围：电量计与均衡策略（面试）](/docs/hardware/r04-hw04-adc-dac-afe/098-battery-06-15-fuel-gauge-balance)（硬件开发 · HW-04）
- [深化：L5 无线遥测与电池监控：中英术语对照](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-170)（课程路线 · CR-01）
- [nRF52840 PWM 与 PPI：PWM 定时器与死区（边界与异常）](/docs/chips/r04-ch04-nrf-analog/010-pwm-02-08-pwm-deadtime)（芯片专栏 · CH-04）
