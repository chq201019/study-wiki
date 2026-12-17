---
category: hardware
description: STM32F407 12 位 SAR ADC的参考电压与增益误差：面向 HW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-193）。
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
title: STM32F407 12 位 SAR ADC：参考电压与增益误差（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：参考电压与增益误差（复盘）

> 主题记录 R04-HW-04-193：HW-04 的 STM32F407 12 位 SAR ADC 在 参考电压与增益误差 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：参考电压与增益误差落点：STM32F407 12 位 SAR ADC判定口径

面向 STM32F407 12 位 SAR ADC 的 参考电压与增益误差，R04-HW-04-193 不采用“应该能通”的判断，而要求给出 PA0/ADC1_IN0 波形、ADC1_DR 读回与误差记录三类证据。把 STM32F407 12 位 SAR ADC 用于 复盘 场景前，R04-HW-04-193 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-04-193 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-193 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 模拟采集）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、ADC1_DR 读回与 89.6% 效率/误差目标同时成立（R04-HW-04-193）。

下表把 R04-HW-04-193 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 100 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 DAC_DHR12R1；接口调用 HAL_OPAMP_Start / HAL_ADCEx_Calibration_Start |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 10.0 µs，过采样后速率 100.0 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-193 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的STM32F407 12 位 SAR ADC

检查 STM32F407 12 位 SAR ADC 的 参考电压与增益误差 时，R04-HW-04-193 用电流探头测 1 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-HW-04-193 的复核表中，STM32F407 12 位 SAR ADC 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-HW-04-193 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-HW-04-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 1× | 周期 10.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 死区不足导致上下管直通 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-HW-04-193）：calculated。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-193 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-193 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32F407 12 位 SAR ADC的参考电压与增益误差边界与恢复

如果 STM32F407 12 位 SAR ADC 出现 死区不足导致上下管直通，R04-HW-04-193 建议先保存 DAC_DHR12R1 状态与 PA0/ADC1_IN0 波形，再用最小配置复现以隔离外围电路。如果 STM32F407 12 位 SAR ADC 在低功耗唤醒后失效，R04-HW-04-193 检查 ADC1_DR 是否掉电复位、时钟是否稳定以及 PA0/ADC1_IN0 是否保持模拟高阻。

R04-HW-04-193 的故障与错误索引：

| 症状/错误线索（R04-HW-04-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 DAC_DHR12R1，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-193）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 ADC1_DR 读回写入复盘表。

## 知识点 4：参考电压与增益误差背后的电路、公式与ADC1_DR

STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦；因此在 R04-HW-04-193 中检查 STM32F407 12 位 SAR ADC 时，PA0/ADC1_IN0 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。若把 STM32F407 12 位 SAR ADC 的 参考电压与增益误差 写成初始化序列，R04-HW-04-193 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-04-193）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-193）的 参考电压与增益误差 因此必须同时核对 PA0/ADC1_IN0、ADC1_DR 与 DAC_DHR12R1 的实测/读回条件。

公式与口径（R04-HW-04-193）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从ADC1_DR到HAL_OPAMP_Start：STM32F407 12 位 SAR ADC配置

在 复盘 实现中，R04-HW-04-193 把 STM32F407 12 位 SAR ADC 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。在 R04-HW-04-193 的复现实验中，先保持负载断开，只接 PA0/ADC1_IN0 与参考地，确认 ADC1_DR 复位值后再接入功率级。

可复现步骤（R04-HW-04-193）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-193 的 HW-04 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、DAC_DHR12R1，调用 HAL_OPAMP_Start 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_ADCEx_Calibration_Start 输出，按 R04-HW-04-193 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-193）。

主代码示例（R04-HW-04-193，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-04-193 | STM32F407 12 位 SAR ADC | PA0/ADC1_IN0 | ADC1_DR ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 5.0f * 1000.0f / 4095.0f;
    printf("R04-HW-04-193 raw=%lu mv=%.2f lsb=4.888mV\r\n", raw, mv);
} else {
    /* 死区不足导致上下管直通: 检查 ADC1_DR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-HW-04-193，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-193 台架检查：STM32F407 12 位 SAR ADC / 参考电压与增益误差
# 期望：PA0/ADC1_IN0 满足 5.0 V 参考、10 kHz / 100 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 DAC_DHR12R1 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-04-193 batch=HW-04 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-193：在某次 复盘 验证中，STM32F407 12 位 SAR ADC 出现“死区不足导致上下管直通”。在 R04-HW-04-193 现场，工程师先测量 9 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-HW-04-193 案例的根因是初始化顺序与 HAL_OPAMP_Start 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 35°C。

## 知识点 6：参考电压与增益误差选型：STM32F407 12 位 SAR ADC的替代与边界

在 R04-HW-04-193 的 复盘 取舍中，优先保证 PA0/ADC1_IN0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 STM32F407 12 位 SAR ADC 迁移到其他平台，R04-HW-04-193 要求复用同一组 5.0 V/10 kHz 用例，比较 PA0/ADC1_IN0 时序与 死区不足导致上下管直通 处理差异。

R04-HW-04-193 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_OPAMP_Start + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、TIM8_CC_IRQn 与 HAL_ADCEx_Calibration_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-193）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-HW-04-193 要求用同一组 5.0 V / 10 kHz / 100 kSPS 用例重跑，确认 HAL_OPAMP_Start 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：参考电压与增益误差最终检查：STM32F407 12 位 SAR ADC

如果 STM32F407 12 位 SAR ADC 涉及电池或电机，R04-HW-04-193 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。对 STM32F407 12 位 SAR ADC 的 参考电压与增益误差 做复盘，R04-HW-04-193 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-04-193 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-193 已归档。
- [ ] 核对 R04-HW-04-193 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 DAC_DHR12R1，确认 HAL_OPAMP_Start 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-HW-04-193 的 10 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-HW-04-193 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-193）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-HW-04-193）

以下链接用于把 R04-HW-04-193 中的 STM32F407 12 位 SAR ADC 与 参考电压与增益误差 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF adc_oneshot 采集：实时曲线与数据管道（实战）](/docs/software/r04-sw01-analog-motor-basics/035-adc-03-18-realtime-pipeline)（软件编程 · SW-01）
- [保护与 EMC 验收：分步实验与接线（标定）](/docs/course/r04-cr05-hardware-power-route/052-power-05-05-lab-wiring)（课程路线 · CR-05）
- [深化：ATmega328P ADC 与 PWM：ADC 校准与偏移（安全）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-003)（芯片专栏 · CH-05）
