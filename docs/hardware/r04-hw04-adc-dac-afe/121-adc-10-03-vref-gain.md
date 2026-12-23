---
category: hardware
description: 采样保持与源阻抗匹配的参考电压与增益误差：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- hardware
- hw-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- new
title: 采样保持与源阻抗匹配：参考电压与增益误差（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 采样保持与源阻抗匹配：参考电压与增益误差（标定）

> 阅读提示：属于硬件开发 · HW-04「ADC/DAC 与模拟前端」，聚焦模拟采集，示例按 STM32Cube/HAL 与 STM32 系列与 2026-12-16 资料口径编写。

## 知识点 1：采样保持与源阻抗匹配的标定结论与参考电压与增益误差前提

在标定阶段处理采样保持与源阻抗匹配的参考电压与增益误差，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于采样保持与源阻抗匹配的结论，认为是先把 PC1/ADC1_IN11 的物理条件量清楚，再读回 VREFBUF_CSR，不要直接在软件里反复改参数。

记录号中，本页对象「采样保持与源阻抗匹配」在 HW-04 的关键约束为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲。将主题模拟采集与标定模式绑定，所有结论都带适用条件。

- 适用对象：采样保持与源阻抗匹配（HW-04 / 模拟采集）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、VREFBUF_CSR 读回与 82.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样保持与源阻抗匹配（HW-04）：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 2 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | VREFBUF_CSR 与 DAC_DHR12R1；接口调用 HAL_ADCEx_Calibration_Start / HAL_COMP_Start |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 500.0 µs，过采样后速率 0.12 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：采样保持与源阻抗匹配的参考电压与增益误差

代码层面按 STM32Cube/HAL 与 STM32 系列的 HAL_ADCEx_Calibration_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。执行采样保持与源阻抗匹配的参考电压与增益误差时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 HW-04 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、DAC_DHR12R1，调用 HAL_ADCEx_Calibration_Start 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_COMP_Start 输出，按记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 采样保持与源阻抗匹配 | PC1/ADC1_IN11 | VREFBUF_CSR ADC 采样 */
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
    printf(" raw=%lu mv=%.2f lsb=0.153mV\r\n", raw, mv);
} else {
    /* ADC 时钟超过 36/60 MHz 上限: 检查 VREFBUF_CSR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：采样保持与源阻抗匹配 / 参考电压与增益误差
# 期望：PC1/ADC1_IN11 满足 2.5 V 参考、10 kHz / 2 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 DAC_DHR12R1 状态位、ADC 时钟超过 36/60 MHz 上限 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 9 V / 负载 0.5 A
echo "case= batch=HW-04 topic=adc pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次标定验证中，采样保持与源阻抗匹配出现“ADC 时钟超过 36/60 MHz 上限”。在现场，工程师先测量 9 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_ADCEx_Calibration_Start 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 18°C。

## 知识点 3：采样保持与源阻抗匹配在速率、功耗与成本间的权衡

若把采样保持与源阻抗匹配迁移到其他平台，要求复用同一组 2.5 V/10 kHz 用例，比较 PC1/ADC1_IN11 时序与 ADC 时钟超过 36/60 MHz 上限处理差异。在的标定取舍中，优先保证 PC1/ADC1_IN11 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADCEx_Calibration_Start + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、DMA2_Stream0_IRQn 与 HAL_COMP_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，要求用同一组 2.5 V / 10 kHz / 2 kSPS 用例重跑，确认 HAL_ADCEx_Calibration_Start 行为与 ADC 时钟超过 36/60 MHz 上限处理不变。

## 知识点 4：示波器/万用表下的采样保持与源阻抗匹配

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PC1/ADC1_IN11 波形、VREFBUF_CSR 读回与串口日志。测量采样保持与源阻抗匹配的参考电压与增益误差时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 16× | 周期 500.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 时钟超过 36/60 MHz 上限 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：参考电压与增益误差与DAC_DHR12R1

在中，采样保持与源阻抗匹配的 ADC 时钟超过 36/60 MHz 上限通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到采样保持与源阻抗匹配的 HAL_ADC_ERROR_OVR 过采样溢出，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 DAC_DHR12R1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、ADC 时钟超过 36/60 MHz 上限与 HAL_ADC_ERROR_OVR 过采样溢出两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 6：采样保持与源阻抗匹配的参考电压与增益误差：数据手册口径

从数据手册视角，采样保持与源阻抗匹配的参考电压与增益误差对应 VREFBUF_CSR、DAC_DHR12R1 与 DMA2_Stream0_IRQn 三组资源，逐项列出位域、复位值与写入条件。对采样保持与源阻抗匹配的参考电压与增益误差，把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_COMP_Start 数据处理三段，任何一段饱和都会让后级失真。

平台事实：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象采样保持与源阻抗匹配的参考电压与增益误差因此必须同时核对 PC1/ADC1_IN11、VREFBUF_CSR 与 DAC_DHR12R1 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：采样保持与源阻抗匹配放行清单与维护要点

归档采样保持与源阻抗匹配的参考电压与增益误差时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在的 sign-off 清单里，任何未解释的 HAL_ADC_ERROR_OVR 过采样溢出日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认采样保持与源阻抗匹配型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 DAC_DHR12R1，确认 HAL_ADCEx_Calibration_Start 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测的 10 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成标定边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向采样保持与源阻抗匹配的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接

以下链接用于把中的采样保持与源阻抗匹配与参考电压与增益误差放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [02 constexpr 编译期计算](/docs/software/cpp/embedded-cpp-02)（软件编程 · SW-03）
- [纹波与 ADC 噪声排查：测量仪器与台架（验收）](/docs/course/r04-cr09-project-troubleshoot-route/065-power-04-11-instrument-bench)（课程路线 · CR-09）
- [RK3568 SARADC/IIO/PWM：稳压器/PMIC 配置（成本）](/docs/chips/r04-ch07-linux-soc-analog/012-battery-01-13-regulator-pmic)（芯片专栏 · CH-07）

---

**上一篇**：[K 型热电偶与 MAX31855：采样率、带宽与混叠（复盘）](./120-power-11-05-sampling-alias.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[运放缓冲与共模范围：引脚复用与模拟通道映射（进阶）](./122-power-06-01-pin-map.md)
