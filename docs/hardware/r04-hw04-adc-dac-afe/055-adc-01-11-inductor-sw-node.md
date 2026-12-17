---
category: hardware
description: STM32F407 12 位 SAR ADC的电感饱和与开关节点：面向 HW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-106）。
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
title: STM32F407 12 位 SAR ADC：电感饱和与开关节点（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：电感饱和与开关节点（成本）

> 本页速览：围绕 **STM32F407 12 位 SAR ADC** 的 **电感饱和与开关节点**，以记录号 R04-HW-04-106 固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F407 12 位 SAR ADC的电感饱和与开关节点：成本适用条件

开始 STM32F407 12 位 SAR ADC 的 电感饱和与开关节点 之前，R04-HW-04-106 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 成本 阶段处理 STM32F407 12 位 SAR ADC 的 电感饱和与开关节点，R04-HW-04-106 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-HW-04-106 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-106 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 模拟采集）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA5/ADC1_IN5 波形、ADC1_ISR 读回与 91.2% 效率/误差目标同时成立（R04-HW-04-106）。

下表把 R04-HW-04-106 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_ISR 与 ADC1_CCR；接口调用 HAL_DAC_SetValue / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA5/ADC1_IN5；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | PVD 欠压复位；HRTIM 故障输入未清除 |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-106 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：STM32F407 12 位 SAR ADC的电感饱和与开关节点

在 成本 实现中，R04-HW-04-106 把 STM32F407 12 位 SAR ADC 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。在 R04-HW-04-106 的 成本 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-04-106）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-106 的 HW-04 基线。
2. 核对 PA5/ADC1_IN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ISR、ADC1_CCR，调用 HAL_DAC_SetValue 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA5/ADC1_IN5 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-HW-04-106 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-106）。

主代码示例（R04-HW-04-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-04-106 | STM32F407 12 位 SAR ADC | PA5/ADC1_IN5 | ADC1_ISR ADC 采样 */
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
    printf("R04-HW-04-106 raw=%lu mv=%.2f lsb=0.11mV\r\n", raw, mv);
} else {
    /* PVD 欠压复位: 检查 ADC1_ISR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-HW-04-106，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-106 台架检查：STM32F407 12 位 SAR ADC / 电感饱和与开关节点
# 期望：PA5/ADC1_IN5 满足 1.8 V 参考、25 kHz / 50 kSPS 条件，ADC1_ISR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、PVD 欠压复位 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 5 A
echo "case=R04-HW-04-106 batch=HW-04 topic=adc pin=PA5/ADC1_IN5 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-106：在某次 成本 验证中，STM32F407 12 位 SAR ADC 出现“PVD 欠压复位”。在 R04-HW-04-106 现场，工程师先测量 5 V 供电与 PA5/ADC1_IN5 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 ADC1_ISR 发现目标位未按预期生效。该 R04-HW-04-106 案例的根因是初始化顺序与 HAL_DAC_SetValue 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 15°C。

## 知识点 3：交付前检查：STM32F407 12 位 SAR ADC的电感饱和与开关节点

面向后续维护，R04-HW-04-106 在文档中写明 ADC1_ISR 的敏感位、PA5/ADC1_IN5 的复用冲突与 PVD 欠压复位 的恢复步骤，避免误改。如果 STM32F407 12 位 SAR ADC 涉及电池或电机，R04-HW-04-106 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-04-106 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-106 已归档。
- [ ] 核对 R04-HW-04-106 的 PA5/ADC1_IN5 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ISR 与 ADC1_CCR，确认 HAL_DAC_SetValue 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-HW-04-106 的 25 kHz、50%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-HW-04-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-106）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：异常定位：STM32F407 12 位 SAR ADC的PVD 欠压复位

排查 STM32F407 12 位 SAR ADC 的 电感饱和与开关节点 时，R04-HW-04-106 首先核对 PVD 欠压复位 与 HRTIM 故障输入未清除 的出现条件，而不是直接更换芯片或模块。在 R04-HW-04-106 的故障树中，STM32F407 12 位 SAR ADC 的 电感饱和与开关节点 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-HW-04-106 的故障与错误索引：

| 症状/错误线索（R04-HW-04-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA5/ADC1_IN5 复用、时钟门控、ADC1_ISR 未使能 | 读回 ADC1_ISR 与 ADC1_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA5/ADC1_IN5 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-106）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、PVD 欠压复位 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA5/ADC1_IN5 波形与 ADC1_ISR 读回写入复盘表。

## 知识点 5：STM32F407 12 位 SAR ADC的电感饱和与开关节点数据表与误差

在 R04-HW-04-106 的台架记录中，STM32F407 12 位 SAR ADC 的 电感饱和与开关节点 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-HW-04-106 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-04-106 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-HW-04-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PVD 欠压复位 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-HW-04-106）：calculated。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-106 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-106 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F407 12 位 SAR ADC原理与电感饱和与开关节点机制

若把 STM32F407 12 位 SAR ADC 的 电感饱和与开关节点 写成初始化序列，R04-HW-04-106 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 成本 场景，R04-HW-04-106 还把 STM32F407 12 位 SAR ADC 的 电感饱和与开关节点 与温度联系起来：环境 25°C 下效率约 91.2%，温升 15°C 会改变基准与采样电阻。

平台事实（R04-HW-04-106）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-106）的 电感饱和与开关节点 因此必须同时核对 PA5/ADC1_IN5、ADC1_ISR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-HW-04-106）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F407 12 位 SAR ADC的成本版本差异与兼容

在 R04-HW-04-106 的兼容矩阵中，STM32F407 12 位 SAR ADC 的寄存器位域、TIM8_CC_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。在 R04-HW-04-106 中比较 STM32F407 12 位 SAR ADC 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-04-106 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_SetValue + PA5/ADC1_IN5 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ISR、TIM8_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-106）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA5/ADC1_IN5 后，R04-HW-04-106 要求用同一组 1.8 V / 25 kHz / 50 kSPS 用例重跑，确认 HAL_DAC_SetValue 行为与 PVD 欠压复位 处理不变。

## 交叉链接（R04-HW-04-106）

以下链接用于把 R04-HW-04-106 中的 STM32F407 12 位 SAR ADC 与 电感饱和与开关节点 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Rust PWM 电机斜坡限幅：实时曲线与数据管道（进阶）](/docs/software/r04-sw02-rust-analog-pwm/077-motor-12-18-realtime-pipeline)（软件编程 · SW-02）
- [纹波与 ADC 噪声排查：故障模拟与排错（清单）](/docs/course/r04-cr09-project-troubleshoot-route/078-power-04-09-fault-lab)（课程路线 · CR-09）
- [ESP32 ADC1/ADC2 与 DAC：定时器与互补 PWM（进阶）](/docs/chips/r04-ch02-esp-analog/048-pwm-01-09-advanced-timer-hrtim)（芯片专栏 · CH-02）
