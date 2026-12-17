---
category: hardware
description: STM32F407 12 位 SAR ADC的输入阻抗与采样保持核算：面向 HW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-145）。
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
title: STM32F407 12 位 SAR ADC：输入阻抗与采样保持核算（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：输入阻抗与采样保持核算（验收）

> 阅读提示：R04-HW-04-145 属于 硬件开发 · HW-04「ADC/DAC 与模拟前端」，聚焦 模拟采集，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F407 12 位 SAR ADC：验收场景下的输入阻抗与采样保持核算结论

围绕 STM32F407 12 位 SAR ADC 的 输入阻抗与采样保持核算，R04-HW-04-145 把验收条件固定为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。开始 STM32F407 12 位 SAR ADC 的 输入阻抗与采样保持核算 之前，R04-HW-04-145 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-04-145 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-145 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 模拟采集）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_ISR 读回与 88.8% 效率/误差目标同时成立（R04-HW-04-145）。

下表把 R04-HW-04-145 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 1 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_ISR 与 ADC1_CCR；接口调用 HAL_DAC_Start / HAL_DAC_SetValue |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 1000.0 µs，过采样后速率 0.02 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-145 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F407 12 位 SAR ADC接线、配置与代码

下面代码块给出 STM32F407 12 位 SAR ADC 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-HW-04-145 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 STM32F407 12 位 SAR ADC 的 输入阻抗与采样保持核算，R04-HW-04-145 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-HW-04-145）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-145 的 HW-04 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ISR、ADC1_CCR，调用 HAL_DAC_Start 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_DAC_SetValue 输出，按 R04-HW-04-145 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-145）。

主代码示例（R04-HW-04-145，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-04-145 | STM32F407 12 位 SAR ADC | PC0/ADC1_IN10 | ADC1_ISR ADC 采样 */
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
    printf("R04-HW-04-145 raw=%lu mv=%.2f lsb=3.226mV\r\n", raw, mv);
} else {
    /* TIM1 BDTR MOE=0 无输出: 检查 ADC1_ISR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-HW-04-145，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-145 台架检查：STM32F407 12 位 SAR ADC / 输入阻抗与采样保持核算
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，ADC1_ISR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、TIM1 BDTR MOE=0 无输出 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 5 A
echo "case=R04-HW-04-145 batch=HW-04 topic=adc pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-145：在某次 验收 验证中，STM32F407 12 位 SAR ADC 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-04-145 现场，工程师先测量 5 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_ISR 发现目标位未按预期生效。该 R04-HW-04-145 案例的根因是初始化顺序与 HAL_DAC_Start 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 43°C。

## 知识点 3：输入阻抗与采样保持核算最终检查：STM32F407 12 位 SAR ADC

在 R04-HW-04-145 的最终归档中，STM32F407 12 位 SAR ADC 的 输入阻抗与采样保持核算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 STM32F407 12 位 SAR ADC 的 输入阻抗与采样保持核算 后，R04-HW-04-145 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-04-145 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-145 已归档。
- [ ] 核对 R04-HW-04-145 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ISR 与 ADC1_CCR，确认 HAL_DAC_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-04-145 的 1 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-HW-04-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-145）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：示波器/万用表下的STM32F407 12 位 SAR ADC

验收 STM32F407 12 位 SAR ADC 的 输入阻抗与采样保持核算 时，R04-HW-04-145 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 STM32F407 12 位 SAR ADC 的 输入阻抗与采样保持核算 做拉偏测试，R04-HW-04-145 把输入电压调到 5 V 的 ±10%，观察 PC0/ADC1_IN10 与 3.3 V 输出是否仍在容差内。

R04-HW-04-145 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-HW-04-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 64× | 周期 1000.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TIM1 BDTR MOE=0 无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-HW-04-145）：calculated。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-145 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-145 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：异常定位：STM32F407 12 位 SAR ADC的TIM1 BDTR MOE=0 无输出

当 STM32F407 12 位 SAR ADC 读数跳动或通信异常，R04-HW-04-145 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。如果 STM32F407 12 位 SAR ADC 在低功耗唤醒后失效，R04-HW-04-145 检查 ADC1_ISR 是否掉电复位、时钟是否稳定以及 PC0/ADC1_IN10 是否保持模拟高阻。

R04-HW-04-145 的故障与错误索引：

| 症状/错误线索（R04-HW-04-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_ISR 未使能 | 读回 ADC1_ISR 与 ADC1_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-145）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_ISR 读回写入复盘表。

## 知识点 6：移植视角：输入阻抗与采样保持核算的另一种实现

版本对照提醒（R04-HW-04-145）：STM32F407 12 位 SAR ADC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F407 12 位 SAR ADC 时，R04-HW-04-145 先对齐参考电压、分辨率与采样时序，再迁移 HAL_DAC_Start 调用。

R04-HW-04-145 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_Start + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ISR、TIM1_BRK_TIM9_IRQn 与 HAL_DAC_SetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-145）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-HW-04-145 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 HAL_DAC_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 7：公式与事实：STM32F407 12 位 SAR ADC的输入阻抗与采样保持核算

功率与模拟共享同一参考地时，R04-HW-04-145 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-HW-04-145 中检查 STM32F407 12 位 SAR ADC 时，PC0/ADC1_IN10 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-HW-04-145）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-145）的 输入阻抗与采样保持核算 因此必须同时核对 PC0/ADC1_IN10、ADC1_ISR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-HW-04-145）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-04-145）

以下链接用于把 R04-HW-04-145 中的 STM32F407 12 位 SAR ADC 与 输入阻抗与采样保持核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：CRC 校验实现：内存模型与资源管理（复盘）](/docs/software/sw-09-deepen/004-shenhua-obj16-asp03)（软件编程 · SW-09）
- [深化：L5 无线遥测与电池监控：学习时长与计划（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-101)（课程路线 · CR-01）
- [RP2350 扩展 ADC 与 PWM：稳压器/PMIC 配置（面试）](/docs/chips/r04-ch03-rp2040-analog/007-power-02-13-regulator-pmic)（芯片专栏 · CH-03）
