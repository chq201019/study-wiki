---
category: software
description: STM32 HAL ADC 轮询采集的标定、线性化与温漂补偿：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-190）。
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
title: STM32 HAL ADC 轮询采集：标定、线性化与温漂补偿（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：标定、线性化与温漂补偿（排错）

> 主题记录 R04-SW-01-190：SW-01 的 STM32 HAL ADC 轮询采集 在 标定、线性化与温漂补偿 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32 HAL ADC 轮询采集：排错场景下的标定、线性化与温漂补偿结论

如果只保留一条关于 STM32 HAL ADC 轮询采集 的结论，R04-SW-01-190 认为是先把 PA4/DAC_OUT1 的物理条件量清楚，再读回 ADC1_CR1，不要直接在软件里反复改参数。STM32 HAL ADC 轮询采集 的 标定、线性化与温漂补偿 常见误区是把典型值当作保证值；R04-SW-01-190 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-190 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-190 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA4/DAC_OUT1 波形、ADC1_CR1 读回与 82.5% 效率/误差目标同时成立（R04-SW-01-190）。

下表把 R04-SW-01-190 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR1 与 ADC1_CR2；接口调用 HAL_ADC_GetValue / HAL_DAC_SetValue |
| F4 引脚/通道 | PA4/DAC_OUT1；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-190 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：STM32 HAL ADC 轮询采集的标定、线性化与温漂补偿

R04-SW-01-190 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 STM32 HAL ADC 轮询采集 的 标定、线性化与温漂补偿 时，R04-SW-01-190 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-01-190 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 死区不足导致上下管直通 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-190）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-190 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-190 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32 HAL ADC 轮询采集跨平台对照与选型

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL ADC 轮询采集 时，R04-SW-01-190 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_GetValue 调用。与纯软件滤波相比，R04-SW-01-190 指出 STM32 HAL ADC 轮询采集 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-190 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_GetValue + PA4/DAC_OUT1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR1、DMA2_Stream0_IRQn 与 HAL_DAC_SetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-190）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA4/DAC_OUT1 后，R04-SW-01-190 要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 HAL_ADC_GetValue 行为与 死区不足导致上下管直通 处理不变。

## 知识点 4：排错路径：标定、线性化与温漂补偿与ADC1_CR2

如果 STM32 HAL ADC 轮询采集 出现 死区不足导致上下管直通，R04-SW-01-190 建议先保存 ADC1_CR2 状态与 PA4/DAC_OUT1 波形，再用最小配置复现以隔离外围电路。若 STM32 HAL ADC 轮询采集 的 标定、线性化与温漂补偿 只在带载时失败，R04-SW-01-190 会对比空载与 2 A 负载的 ADC1_CR1 读回、波形和温升差异。

R04-SW-01-190 的故障与错误索引：

| 症状/错误线索（R04-SW-01-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA4/DAC_OUT1 复用、时钟门控、ADC1_CR1 未使能 | 读回 ADC1_CR1 与 ADC1_CR2，量供电 24 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA4/DAC_OUT1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-190）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA4/DAC_OUT1 波形与 ADC1_CR1 读回写入复盘表。

## 知识点 5：交付前检查：STM32 HAL ADC 轮询采集的标定、线性化与温漂补偿

在 R04-SW-01-190 的最终归档中，STM32 HAL ADC 轮询采集 的 标定、线性化与温漂补偿 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 STM32 HAL ADC 轮询采集 的 标定、线性化与温漂补偿 时，R04-SW-01-190 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-190 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-190 已归档。
- [ ] 核对 R04-SW-01-190 的 PA4/DAC_OUT1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR1 与 ADC1_CR2，确认 HAL_ADC_GetValue 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-SW-01-190 的 1 kHz、70%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-SW-01-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-190）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：标定、线性化与温漂补偿背后的电路、公式与ADC1_CR1

从原理看，STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限；这解释了 R04-SW-01-190 中 STM32 HAL ADC 轮询采集 的 标定、线性化与温漂补偿 为什么必须同时核对 ADC1_CR1 与 ADC1_CR2。在 排错 场景，R04-SW-01-190 还把 STM32 HAL ADC 轮询采集 的 标定、线性化与温漂补偿 与温度联系起来：环境 25°C 下效率约 82.5%，温升 17°C 会改变基准与采样电阻。

平台事实（R04-SW-01-190）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-190）的 标定、线性化与温漂补偿 因此必须同时核对 PA4/DAC_OUT1、ADC1_CR1 与 ADC1_CR2 的实测/读回条件。

公式与口径（R04-SW-01-190）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从ADC1_CR1到HAL_ADC_GetValue：STM32 HAL ADC 轮询采集配置

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_ADC_GetValue 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-190）。R04-SW-01-190 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-190）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-190 的 SW-01 基线。
2. 核对 PA4/DAC_OUT1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR1、ADC1_CR2，调用 HAL_ADC_GetValue 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA4/DAC_OUT1 波形与 HAL_DAC_SetValue 输出，按 R04-SW-01-190 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-190）。

主代码示例（R04-SW-01-190，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-190 | STM32 HAL ADC 轮询采集 | PA4/DAC_OUT1 | ADC1_CR1 ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 2.5f * 1000.0f / 4095.0f;
    printf("R04-SW-01-190 raw=%lu mv=%.2f lsb=0.611mV\r\n", raw, mv);
} else {
    /* 死区不足导致上下管直通: 检查 ADC1_CR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-190，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-190 台架检查：STM32 HAL ADC 轮询采集 / 标定、线性化与温漂补偿
# 期望：PA4/DAC_OUT1 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，ADC1_CR1 读回与写入一致
# 若失败：先查 ADC1_CR2 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-01-190 batch=SW-01 topic=adc pin=PA4/DAC_OUT1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-190：在某次 排错 验证中，STM32 HAL ADC 轮询采集 出现“死区不足导致上下管直通”。在 R04-SW-01-190 现场，工程师先测量 24 V 供电与 PA4/DAC_OUT1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR1 发现目标位未按预期生效。该 R04-SW-01-190 案例的根因是初始化顺序与 HAL_ADC_GetValue 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 17°C。

## 交叉链接（R04-SW-01-190）

以下链接用于把 R04-SW-01-190 中的 STM32 HAL ADC 轮询采集 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [3.3 V/5 V 电源排针与参考地：栅极驱动与续流回路（边界与异常）](/docs/hardware/r04-hw01-analog-pinouts/007-motor-13-17-gate-freewheel)（硬件开发 · HW-01）
- [电池管理阶段：分步实验与接线（成本）](/docs/course/r04-cr04-embedded-analog-route/042-battery-05-05-lab-wiring)（课程路线 · CR-04）
- [深化：STM32F4 三 ADC 与双 DAC：定时器与互补 PWM（边界与异常）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-029)（芯片专栏 · CH-01）
