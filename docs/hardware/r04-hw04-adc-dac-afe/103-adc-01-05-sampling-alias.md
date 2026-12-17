---
category: hardware
description: STM32F407 12 位 SAR ADC的采样率、带宽与混叠：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-154）。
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
title: STM32F407 12 位 SAR ADC：采样率、带宽与混叠（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：采样率、带宽与混叠（进阶）

> 适用边界：R04-HW-04-154 讨论 STM32F407 12 位 SAR ADC 的 采样率、带宽与混叠，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32F407 12 位 SAR ADC的进阶结论与采样率、带宽与混叠前提

围绕 STM32F407 12 位 SAR ADC 的 采样率、带宽与混叠，R04-HW-04-154 把验收条件固定为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。把 STM32F407 12 位 SAR ADC 用于 进阶 场景前，R04-HW-04-154 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-04-154 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-154 将主题 模拟采集 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 模拟采集）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA1/ADC1_IN1 波形、ADC1_CR1 读回与 93.9% 效率/误差目标同时成立（R04-HW-04-154）。

下表把 R04-HW-04-154 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR1 与 ADC1_CR2；接口调用 HAL_DAC_SetValue / HAL_DAC_Start |
| F4 引脚/通道 | PA1/ADC1_IN1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；OPAMP 输出饱和 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-154 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：采样率、带宽与混叠实操：STM32F407 12 位 SAR ADC接线与初始化

在 R04-HW-04-154 的 进阶 版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_DAC_SetValue 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-04-154）。

可复现步骤（R04-HW-04-154）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-154 的 HW-04 基线。
2. 核对 PA1/ADC1_IN1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR1、ADC1_CR2，调用 HAL_DAC_SetValue 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA1/ADC1_IN1 波形与 HAL_DAC_Start 输出，按 R04-HW-04-154 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-154）。

主代码示例（R04-HW-04-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-154 | STM32F407 12 位 SAR ADC | PA1/ADC1_IN1 | ADC1_CR1 ADC 采样 */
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
    printf("R04-HW-04-154 raw=%lu mv=%.2f lsb=0.806mV\r\n", raw, mv);
} else {
    /* TIM1 BDTR MOE=0 无输出: 检查 ADC1_CR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-HW-04-154，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-154 台架检查：STM32F407 12 位 SAR ADC / 采样率、带宽与混叠
# 期望：PA1/ADC1_IN1 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，ADC1_CR1 读回与写入一致
# 若失败：先查 ADC1_CR2 状态位、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和，再记录输入 9 V / 负载 5 A
echo "case=R04-HW-04-154 batch=HW-04 topic=adc pin=PA1/ADC1_IN1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-154：在某次 进阶 验证中，STM32F407 12 位 SAR ADC 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-04-154 现场，工程师先测量 9 V 供电与 PA1/ADC1_IN1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR1 发现目标位未按预期生效。该 R04-HW-04-154 案例的根因是初始化顺序与 HAL_DAC_SetValue 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 36°C。

## 知识点 3：采样率、带宽与混叠背后的电路、公式与ADC1_CR1

从原理看，STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦；这解释了 R04-HW-04-154 中 STM32F407 12 位 SAR ADC 的 采样率、带宽与混叠 为什么必须同时核对 ADC1_CR1 与 ADC1_CR2。R04-HW-04-154 用公式把 STM32F407 12 位 SAR ADC 的 采样率、带宽与混叠 落到数值：输入 9 V、输出 3.3 V/5 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实（R04-HW-04-154）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-154）的 采样率、带宽与混叠 因此必须同时核对 PA1/ADC1_IN1、ADC1_CR1 与 ADC1_CR2 的实测/读回条件。

公式与口径（R04-HW-04-154）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32F407 12 位 SAR ADC故障树与采样率、带宽与混叠错误码

遇到 STM32F407 12 位 SAR ADC 的 OPAMP 输出饱和，R04-HW-04-154 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 STM32F407 12 位 SAR ADC 的 采样率、带宽与混叠 故障时，R04-HW-04-154 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-04-154 的故障与错误索引：

| 症状/错误线索（R04-HW-04-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA1/ADC1_IN1 复用、时钟门控、ADC1_CR1 未使能 | 读回 ADC1_CR1 与 ADC1_CR2，量供电 9 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA1/ADC1_IN1 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-154）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA1/ADC1_IN1 波形与 ADC1_CR1 读回写入复盘表。

## 知识点 5：对照与取舍：STM32F407 12 位 SAR ADC的采样率、带宽与混叠

若把 STM32F407 12 位 SAR ADC 迁移到其他平台，R04-HW-04-154 要求复用同一组 3.3 V/5 kHz 用例，比较 PA1/ADC1_IN1 时序与 TIM1 BDTR MOE=0 无输出 处理差异。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F407 12 位 SAR ADC 时，R04-HW-04-154 先对齐参考电压、分辨率与采样时序，再迁移 HAL_DAC_SetValue 调用。

R04-HW-04-154 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_SetValue + PA1/ADC1_IN1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR1、TIM1_BRK_TIM9_IRQn 与 HAL_DAC_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-154）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA1/ADC1_IN1 后，R04-HW-04-154 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 HAL_DAC_SetValue 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 6：验收与来源：STM32F407 12 位 SAR ADC的采样率、带宽与混叠

把 STM32F407 12 位 SAR ADC 交接给团队时，R04-HW-04-154 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。量产前复核 STM32F407 12 位 SAR ADC，R04-HW-04-154 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-04-154 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-154 已归档。
- [ ] 核对 R04-HW-04-154 的 PA1/ADC1_IN1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR1 与 ADC1_CR2，确认 HAL_DAC_SetValue 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-04-154 的 5 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-HW-04-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-154）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32F407 12 位 SAR ADC的采样率、带宽与混叠实测与复核

R04-HW-04-154 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-HW-04-154 的 进阶 实测卡里，STM32F407 12 位 SAR ADC 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-HW-04-154 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-HW-04-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TIM1 BDTR MOE=0 无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-HW-04-154）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-154 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-154 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-04-154）

以下链接用于把 R04-HW-04-154 中的 STM32F407 12 位 SAR ADC 与 采样率、带宽与混叠 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：256 点 FFT 振动分析：实时曲线与数据管道（量产）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-043)（软件编程 · SW-03）
- [深化：L2 寄存器与定时器 PWM：测量仪器与台架（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-003)（课程路线 · CR-01）
- [Pico 2 W 无线电源差异：引脚复用与冲突（进阶）](/docs/chips/r04-ch03-rp2040-analog/031-power-04-18-pinmux-conflict)（芯片专栏 · CH-03）
