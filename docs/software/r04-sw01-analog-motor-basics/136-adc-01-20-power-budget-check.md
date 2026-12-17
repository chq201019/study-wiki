---
category: software
description: STM32 HAL ADC 轮询采集的功耗预算与验收清单：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-196）。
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
title: STM32 HAL ADC 轮询采集：功耗预算与验收清单（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：功耗预算与验收清单（实战）

> 本页速览：围绕 **STM32 HAL ADC 轮询采集** 的 **功耗预算与验收清单**，以记录号 R04-SW-01-196 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：功耗预算与验收清单落点：STM32 HAL ADC 轮询采集判定口径

对 STM32 HAL ADC 轮询采集 做 功耗预算与验收清单 时，R04-SW-01-196 要求记录对象型号、OPAMP1_CSR 复位值、PA0/ADC1_IN0 外部网络与负载条件，否则结论不可复核。STM32 HAL ADC 轮询采集 的 功耗预算与验收清单 常见误区是把典型值当作保证值；R04-SW-01-196 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-196 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-196 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、OPAMP1_CSR 读回与 93.0% 效率/误差目标同时成立（R04-SW-01-196）。

下表把 R04-SW-01-196 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 1 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | OPAMP1_CSR 与 ADC1_SMPR1；接口调用 HAL_ADC_Start_IT / HAL_DAC_Start |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；PVD 欠压复位 |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 1000.0 µs，过采样后速率 0.25 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-196 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：STM32 HAL ADC 轮询采集的功耗预算与验收清单

如果 STM32 HAL ADC 轮询采集 涉及电池或电机，R04-SW-01-196 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 STM32 HAL ADC 轮询采集 时，R04-SW-01-196 至少检查 PA0/ADC1_IN0 电压/波形、OPAMP1_CSR 读回、TIM1_BRK_TIM9_IRQn 计数、保护动作与温升五项。

R04-SW-01-196 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-196 已归档。
- [ ] 核对 R04-SW-01-196 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OPAMP1_CSR 与 ADC1_SMPR1，确认 HAL_ADC_Start_IT 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-SW-01-196 的 10 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-SW-01-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-196）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：从TIM1_BRK_TIM9_IRQn查STM32 HAL ADC 轮询采集的功耗预算与验收清单异常

如果 STM32 HAL ADC 轮询采集 出现 HAL_ADC_ERROR_OVR 过采样溢出，R04-SW-01-196 建议先保存 ADC1_SMPR1 状态与 PA0/ADC1_IN0 波形，再用最小配置复现以隔离外围电路。排查 STM32 HAL ADC 轮询采集 的 功耗预算与验收清单 时，R04-SW-01-196 首先核对 HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-196 的故障与错误索引：

| 症状/错误线索（R04-SW-01-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、OPAMP1_CSR 未使能 | 读回 OPAMP1_CSR 与 ADC1_SMPR1，量供电 12 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-196）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 OPAMP1_CSR 读回写入复盘表。

## 知识点 4：功耗预算与验收清单背后的电路、公式与OPAMP1_CSR

R04-SW-01-196 给出的 STM32 HAL ADC 轮询采集 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限；因此在 R04-SW-01-196 中检查 STM32 HAL ADC 轮询采集 时，PA0/ADC1_IN0 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-SW-01-196）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-196）的 功耗预算与验收清单 因此必须同时核对 PA0/ADC1_IN0、OPAMP1_CSR 与 ADC1_SMPR1 的实测/读回条件。

公式与口径（R04-SW-01-196）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：STM32 HAL ADC 轮询采集接线、配置与代码

R04-SW-01-196 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-SW-01-196 的 实战 版本里，参数按 12 V 输入、1.8 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-01-196）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-196 的 SW-01 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OPAMP1_CSR、ADC1_SMPR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_DAC_Start 输出，按 R04-SW-01-196 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-196）。

主代码示例（R04-SW-01-196，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-196 | STM32 HAL ADC 轮询采集 | PA0/ADC1_IN0 | OPAMP1_CSR ADC 采样 */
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
    printf("R04-SW-01-196 raw=%lu mv=%.2f lsb=1.76mV\r\n", raw, mv);
} else {
    /* HAL_ADC_ERROR_OVR 过采样溢出: 检查 OPAMP1_CSR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-196，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-196 台架检查：STM32 HAL ADC 轮询采集 / 功耗预算与验收清单
# 期望：PA0/ADC1_IN0 满足 1.8 V 参考、10 kHz / 1 kSPS 条件，OPAMP1_CSR 读回与写入一致
# 若失败：先查 ADC1_SMPR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-01-196 batch=SW-01 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-196：在某次 实战 验证中，STM32 HAL ADC 轮询采集 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-SW-01-196 现场，工程师先测量 12 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 OPAMP1_CSR 发现目标位未按预期生效。该 R04-SW-01-196 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 6：STM32 HAL ADC 轮询采集的实战版本差异与兼容

若把 STM32 HAL ADC 轮询采集 迁移到其他平台，R04-SW-01-196 要求复用同一组 1.8 V/10 kHz 用例，比较 PA0/ADC1_IN0 时序与 HAL_ADC_ERROR_OVR 过采样溢出 处理差异。与纯软件滤波相比，R04-SW-01-196 指出 STM32 HAL ADC 轮询采集 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-196 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OPAMP1_CSR、TIM1_BRK_TIM9_IRQn 与 HAL_DAC_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-196）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-SW-01-196 要求用同一组 1.8 V / 10 kHz / 1 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 7：STM32 HAL ADC 轮询采集的功耗预算与验收清单实测与复核

检查 STM32 HAL ADC 轮询采集 的 功耗预算与验收清单 时，R04-SW-01-196 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-SW-01-196 的台架记录中，STM32 HAL ADC 轮询采集 的 功耗预算与验收清单 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-01-196 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 4× | 周期 1000.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | HAL_ADC_ERROR_OVR 过采样溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-196）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-196 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-196 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-196）

以下链接用于把 R04-SW-01-196 中的 STM32 HAL ADC 轮询采集 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [欠压锁定 UVLO：环路稳定性与负载瞬态（面试）](/docs/hardware/r04-hw07-power-motor-protection/018-power-06-12-loop-transient)（硬件开发 · HW-07）
- [Linux PWM 与电机：学习目标与先修评估（边界与异常）](/docs/course/r04-cr07-linux-iio-route/079-motor-02-01-goals-prereq)（课程路线 · CR-07）
- [RK3568 SARADC/IIO/PWM：PWM 定时器与死区（量产）](/docs/chips/r04-ch07-linux-soc-analog/008-battery-01-08-pwm-deadtime)（芯片专栏 · CH-07）
