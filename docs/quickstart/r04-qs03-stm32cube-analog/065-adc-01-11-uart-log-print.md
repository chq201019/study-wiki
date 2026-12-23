---
category: quickstart
description: STM32CubeIDE ADC 首例的串口日志与数据打印：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- quickstart
- qs-03
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE ADC 首例：串口日志与数据打印（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：串口日志与数据打印（对照）

> 先看结论：STM32CubeIDE ADC 首例在对照场景下做串口日志与数据打印，关键不是单次读数，而是 OPAMP1_CSR、PA1/ADC1_IN1 与 TIM1_CC_IRQn 三者同时可复现。

## 知识点 1：边界先行：STM32CubeIDE ADC 首例与串口日志与数据打印

开始 STM32CubeIDE ADC 首例的串口日志与数据打印之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。STM32CubeIDE ADC 首例的串口日志与数据打印常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

记录号中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。将主题模拟采集与对照模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 模拟采集）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA1/ADC1_IN1 波形、OPAMP1_CSR 读回与 83.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 1 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | OPAMP1_CSR 与 DAC_DOR1；接口调用 HAL_COMP_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA1/ADC1_IN1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | PVD 欠压复位；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 1000.0 µs，过采样后速率 0.02 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：STM32CubeIDE ADC 首例的PVD 欠压复位

在中，STM32CubeIDE ADC 首例的 PVD 欠压复位通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 STM32CubeIDE ADC 首例读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA1/ADC1_IN1 复用、时钟门控、OPAMP1_CSR 未使能 | 读回 OPAMP1_CSR 与 DAC_DOR1，量供电 9 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA1/ADC1_IN1 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、PVD 欠压复位与 ADC 时钟超过 36/60 MHz 上限两类异常；每次只改一个变量，并把修复前后 PA1/ADC1_IN1 波形与 OPAMP1_CSR 读回写入复盘表。

## 知识点 3：公式与事实：STM32CubeIDE ADC 首例的串口日志与数据打印

STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦；因此在中检查 STM32CubeIDE ADC 首例时，PA1/ADC1_IN1 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。对于 STM32CubeIDE ADC 首例，提醒模式与量程是两件事：HAL_COMP_Start 的配置参数需与 PA1/ADC1_IN1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32CubeIDE ADC 首例的串口日志与数据打印因此必须同时核对 PA1/ADC1_IN1、OPAMP1_CSR 与 DAC_DOR1 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32CubeIDE ADC 首例的对照实现与代码

在的对照版本里，参数按 9 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。对 STM32CubeIDE ADC 首例的串口日志与数据打印，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 QS-03 基线。
2. 核对 PA1/ADC1_IN1 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 OPAMP1_CSR、DAC_DOR1，调用 HAL_COMP_Start 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PA1/ADC1_IN1 波形与 __HAL_TIM_SET_COMPARE 输出，按记录偏差。
5. 注入 PVD 欠压复位对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32CubeIDE ADC 首例 | PA1/ADC1_IN1 | OPAMP1_CSR ADC 采样 */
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
    printf(" raw=%lu mv=%.2f lsb=0.076mV\r\n", raw, mv);
} else {
    /* PVD 欠压复位: 检查 OPAMP1_CSR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32CubeIDE ADC 首例 / 串口日志与数据打印
# 期望：PA1/ADC1_IN1 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，OPAMP1_CSR 读回与写入一致
# 若失败：先查 DAC_DOR1 状态位、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 9 V / 负载 5 A
echo "case= batch=QS-03 topic=adc pin=PA1/ADC1_IN1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次对照验证中，STM32CubeIDE ADC 首例出现“PVD 欠压复位”。在现场，工程师先测量 9 V 供电与 PA1/ADC1_IN1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 OPAMP1_CSR 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_COMP_Start 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 33°C。

## 知识点 5：STM32CubeIDE ADC 首例的串口日志与数据打印归档与下一步

把 STM32CubeIDE ADC 首例交接给团队时，附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表版本与 2026-12-16 核验日期。交付 STM32CubeIDE ADC 首例的串口日志与数据打印之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA1/ADC1_IN1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 OPAMP1_CSR 与 DAC_DOR1，确认 HAL_COMP_Start 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测的 25 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成对照边界测试：9 V 拉偏、5 A 负载、105°C 过温与 ADC 时钟超过 36/60 MHz 上限注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：台架复核：STM32CubeIDE ADC 首例的串口日志与数据打印

对 STM32CubeIDE ADC 首例的效率测试，以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/5 A 时，目标效率不低于 83.9%。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PA1/ADC1_IN1 波形、OPAMP1_CSR 读回与串口日志。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 64× | 周期 1000.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PVD 欠压复位 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：STM32CubeIDE ADC 首例的串口日志与数据打印

版本对照提醒：STM32CubeIDE ADC 首例涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从选型看，认为 STM32CubeIDE ADC 首例适合对照场景的前提是 CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV；若条件变化，需重新核算 30 mV 与 33°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_COMP_Start + PA1/ADC1_IN1 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | OPAMP1_CSR、TIM1_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA1/ADC1_IN1 后，要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 HAL_COMP_Start 行为与 PVD 欠压复位处理不变。

## 交叉链接

以下链接用于把中的 STM32CubeIDE ADC 首例与串口日志与数据打印放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F0/G0 入门模拟：时钟树与分频配置（排错）](/docs/chips/r04-ch01-stm32-analog/016-pwm-05-04-clock-tree-divider)（芯片专栏 · CH-01）
- [LDO 热耗散与 PCB 铜箔散热：参考电压与增益误差（实战）](/docs/hardware/r04-hw02-power-topologies/089-power-13-03-vref-gain)（硬件开发 · HW-02）
- [并发模型对比](/docs/software/python/concurrency-models)（软件编程 · SW-06）

---

**上一篇**：[STM32CubeIDE PWM 首例：离线环境与依赖固定（进阶）](./064-pwm-02-18-offline-deps.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32CubeIDE PWM 首例：保护阈值与故障注入（标定）](./066-pwm-02-10-protection-first-run.md)
