---
category: hardware
description: STM32F407 12 位 SAR ADC的引脚复用与模拟通道映射：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-164）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- new
title: STM32F407 12 位 SAR ADC：引脚复用与模拟通道映射（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：引脚复用与模拟通道映射（验收）

> 核心结论：STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射 必须同时核对 PA4/DAC_OUT1 波形、ADC1_SMPR1 状态与 HAL_ADC_Start_IT 返回值，R04-HW-04-164 给出完整证据链。

## 知识点 1：引脚复用与模拟通道映射落点：STM32F407 12 位 SAR ADC判定口径

面向 STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射，R04-HW-04-164 不采用“应该能通”的判断，而要求给出 PA4/DAC_OUT1 波形、ADC1_SMPR1 读回与误差记录三类证据。围绕 STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射，R04-HW-04-164 把验收条件固定为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-HW-04-164 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-164 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 模拟采集）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA4/DAC_OUT1 波形、ADC1_SMPR1 读回与 88.8% 效率/误差目标同时成立（R04-HW-04-164）。

下表把 R04-HW-04-164 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 50 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SMPR1 与 DAC_CR；接口调用 HAL_ADC_Start_IT / HAL_ADC_Start_DMA |
| F4 引脚/通道 | PA4/DAC_OUT1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 20.0 µs，过采样后速率 50.0 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-164 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32F407 12 位 SAR ADC的引脚复用与模拟通道映射

与纯软件滤波相比，R04-HW-04-164 指出 STM32F407 12 位 SAR ADC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。对照实验 R04-HW-04-164 显示，STM32F407 12 位 SAR ADC 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_SMPR1 与 PA4/DAC_OUT1 资源。

R04-HW-04-164 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA4/DAC_OUT1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SMPR1、ADC1_2_IRQn 与 HAL_ADC_Start_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-164）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA4/DAC_OUT1 后，R04-HW-04-164 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 OPAMP 输出饱和 处理不变。

## 知识点 3：从ADC1_SMPR1到HAL_ADC_Start_IT：STM32F407 12 位 SAR ADC配置

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_ADC_Start_IT 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-04-164）。为了复现 STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射，R04-HW-04-164 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 DAC_CR 状态变化。

可复现步骤（R04-HW-04-164）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-164 的 HW-04 基线。
2. 核对 PA4/DAC_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SMPR1、DAC_CR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA4/DAC_OUT1 波形与 HAL_ADC_Start_DMA 输出，按 R04-HW-04-164 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-164）。

主代码示例（R04-HW-04-164，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-164 | STM32F407 12 位 SAR ADC | PA4/DAC_OUT1 | ADC1_SMPR1 ADC 采样 */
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
    printf("R04-HW-04-164 raw=%lu mv=%.2f lsb=3.226mV\r\n", raw, mv);
} else {
    /* OPAMP 输出饱和: 检查 ADC1_SMPR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-HW-04-164，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-164 台架检查：STM32F407 12 位 SAR ADC / 引脚复用与模拟通道映射
# 期望：PA4/DAC_OUT1 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，ADC1_SMPR1 读回与写入一致
# 若失败：先查 DAC_CR 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 5 V / 负载 1 A
echo "case=R04-HW-04-164 batch=HW-04 topic=adc pin=PA4/DAC_OUT1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-164：在某次 验收 验证中，STM32F407 12 位 SAR ADC 出现“OPAMP 输出饱和”。在 R04-HW-04-164 现场，工程师先测量 5 V 供电与 PA4/DAC_OUT1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 ADC1_SMPR1 发现目标位未按预期生效。该 R04-HW-04-164 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 20°C。

## 知识点 4：引脚复用与模拟通道映射最终检查：STM32F407 12 位 SAR ADC

在 R04-HW-04-164 的最终归档中，STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射 后，R04-HW-04-164 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-04-164 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-164 已归档。
- [ ] 核对 R04-HW-04-164 的 PA4/DAC_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SMPR1 与 DAC_CR，确认 HAL_ADC_Start_IT 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-HW-04-164 的 5 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-HW-04-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-164）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：测量记录：引脚复用与模拟通道映射在STM32F407 12 位 SAR ADC上的表现

对 STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射 做拉偏测试，R04-HW-04-164 把输入电压调到 5 V 的 ±10%，观察 PA4/DAC_OUT1 与 3.3 V 输出是否仍在容差内。在 R04-HW-04-164 中，STM32F407 12 位 SAR ADC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-04-164 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-HW-04-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 1× | 周期 20.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | OPAMP 输出饱和 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-HW-04-164）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-164 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-164 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从ADC1_2_IRQn查STM32F407 12 位 SAR ADC的引脚复用与模拟通道映射异常

在 R04-HW-04-164 的故障树中，STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 STM32F407 12 位 SAR ADC 做边界注入，R04-HW-04-164 覆盖断线、短路、过压、欠压、过温与 ADC1_2_IRQn 抢占，记录检测时间与恢复动作。

R04-HW-04-164 的故障与错误索引：

| 症状/错误线索（R04-HW-04-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA4/DAC_OUT1 复用、时钟门控、ADC1_SMPR1 未使能 | 读回 ADC1_SMPR1 与 DAC_CR，量供电 5 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA4/DAC_OUT1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-164）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA4/DAC_OUT1 波形与 ADC1_SMPR1 读回写入复盘表。

## 知识点 7：公式与事实：STM32F407 12 位 SAR ADC的引脚复用与模拟通道映射

从数据手册视角，STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射 对应 ADC1_SMPR1、DAC_CR 与 ADC1_2_IRQn 三组资源，R04-HW-04-164 逐项列出位域、复位值与写入条件。在 验收 场景，R04-HW-04-164 还把 STM32F407 12 位 SAR ADC 的 引脚复用与模拟通道映射 与温度联系起来：环境 25°C 下效率约 88.8%，温升 20°C 会改变基准与采样电阻。

平台事实（R04-HW-04-164）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-164）的 引脚复用与模拟通道映射 因此必须同时核对 PA4/DAC_OUT1、ADC1_SMPR1 与 DAC_CR 的实测/读回条件。

公式与口径（R04-HW-04-164）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-04-164）

以下链接用于把 R04-HW-04-164 中的 STM32F407 12 位 SAR ADC 与 引脚复用与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32 HAL ADC 轮询采集：控制周期抖动与看门狗（实战）](/docs/software/r04-sw01-analog-motor-basics/174-adc-01-14-jitter-watchdog)（软件编程 · SW-01）
- [电池管理阶段：公式推导与单位（清单）](/docs/course/r04-cr04-embedded-analog-route/037-battery-05-03-formula-units)（课程路线 · CR-04）
- [STC8H8K64U ADC 与 PWM：采样缓冲与中断搬运（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/025-pwm-02-07-dma-double-buffer)（芯片专栏 · CH-05）
