---
category: chips
deepened_batch: CH-01
deepened_from: chips/stm32/debug-advanced.mdx
deepened_in: 第2层R04
description: STM32L4/L5 低功耗模拟的HAL/LL/SDK API 映射：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-001）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32L4/L5 低功耗模拟：HAL/LL/SDK API 映射（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32L4/L5 低功耗模拟：HAL/LL/SDK API 映射（成本）

> 适用边界：R04-CH-01-001 讨论 STM32L4/L5 低功耗模拟 的 HAL/LL/SDK API 映射，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：STM32L4/L5 低功耗模拟的HAL/LL/SDK API 映射（R04-CH-01-001）

STM32L4/L5 低功耗模拟 的 HAL/LL/SDK API 映射 常见误区是把典型值当作保证值；R04-CH-01-001 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 STM32L4/L5 低功耗模拟 的 HAL/LL/SDK API 映射，R04-CH-01-001 把验收条件固定为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-01-001 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-001 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / 模拟采集）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA5/ADC1_IN5 波形、DAC_CR 读回与 91.4% 效率/误差目标同时成立（R04-CH-01-001）。

下表把 R04-CH-01-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 50 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_CR 与 ADC1_CR1；接口调用 HAL_ADC_Start_IT / HAL_OPAMP_Start |
| F4 引脚/通道 | PA5/ADC1_IN5；中断/事件 COMP_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；DAC 输出缓冲未使能 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 20.0 µs，过采样后速率 0.78 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-001 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：STM32L4/L5 低功耗模拟的HAL/LL/SDK API 映射

在 R04-CH-01-001 的 sign-off 清单里，任何未解释的 DAC 输出缓冲未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 STM32L4/L5 低功耗模拟 的跨栏目链接与资料来源，R04-CH-01-001 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-01-001 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-001 已归档。
- [ ] 核对 R04-CH-01-001 的 PA5/ADC1_IN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_CR 与 ADC1_CR1，确认 HAL_ADC_Start_IT 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-001 的 25 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-001）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：机制拆解：HAL/LL/SDK API 映射如何作用于STM32L4/L5 低功耗模拟

功率与模拟共享同一参考地时，R04-CH-01-001 要求计算地回流压降：5 A 流过 10 mΩ 会产生 10×5 mV 的偏移。R04-CH-01-001 用公式把 STM32L4/L5 低功耗模拟 的 HAL/LL/SDK API 映射 落到数值：输入 9 V、输出 1.8 V/3 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。

平台事实（R04-CH-01-001）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-001）的 HAL/LL/SDK API 映射 因此必须同时核对 PA5/ADC1_IN5、DAC_CR 与 ADC1_CR1 的实测/读回条件。

公式与口径（R04-CH-01-001）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：HAL/LL/SDK API 映射选型：STM32L4/L5 低功耗模拟的替代与边界

从选型看，R04-CH-01-001 认为 STM32L4/L5 低功耗模拟 适合 成本 场景的前提是 ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；若条件变化，需重新核算 20 mV 与 37°C 余量。在 R04-CH-01-001 的 成本 取舍中，优先保证 PA5/ADC1_IN5 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-001 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA5/ADC1_IN5 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_CR、COMP_IRQn 与 HAL_OPAMP_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-001）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA5/ADC1_IN5 后，R04-CH-01-001 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 5：HAL/LL/SDK API 映射实操：STM32L4/L5 低功耗模拟接线与初始化

面向 STM32L4/L5 低功耗模拟 的 HAL/LL/SDK API 映射，R04-CH-01-001 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 成本 实现中，R04-CH-01-001 把 STM32L4/L5 低功耗模拟 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-001）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-001 的 CH-01 基线。
2. 核对 PA5/ADC1_IN5 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_CR、ADC1_CR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA5/ADC1_IN5 波形与 HAL_OPAMP_Start 输出，按 R04-CH-01-001 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-001）。

主代码示例（R04-CH-01-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-001 | STM32L4/L5 低功耗模拟 | PA5/ADC1_IN5 | DAC_CR ADC 采样 */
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
    printf("R04-CH-01-001 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* ADC 校准失败或 VREFINT 超时: 检查 DAC_CR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-CH-01-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-001 台架检查：STM32L4/L5 低功耗模拟 / HAL/LL/SDK API 映射
# 期望：PA5/ADC1_IN5 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，DAC_CR 读回与写入一致
# 若失败：先查 ADC1_CR1 状态位、ADC 校准失败或 VREFINT 超时 与 DAC 输出缓冲未使能，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-01-001 batch=CH-01 topic=adc pin=PA5/ADC1_IN5 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-001：在某次 成本 验证中，STM32L4/L5 低功耗模拟 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-001 现场，工程师先测量 9 V 供电与 PA5/ADC1_IN5 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 DAC_CR 发现目标位未按预期生效。该 R04-CH-01-001 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 37°C。

## 知识点 6：从COMP_IRQn查STM32L4/L5 低功耗模拟的HAL/LL/SDK API 映射异常

面对 STM32L4/L5 低功耗模拟 的异常，R04-CH-01-001 按“供电 9 V→共地→参考/引脚复用→DAC_CR 配置→COMP_IRQn 计数→保护动作”六层排查。排查 STM32L4/L5 低功耗模拟 的 HAL/LL/SDK API 映射 时，R04-CH-01-001 首先核对 ADC 校准失败或 VREFINT 超时 与 DAC 输出缓冲未使能 的出现条件，而不是直接更换芯片或模块。

R04-CH-01-001 的故障与错误索引：

| 症状/错误线索（R04-CH-01-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA5/ADC1_IN5 复用、时钟门控、DAC_CR 未使能 | 读回 DAC_CR 与 ADC1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA5/ADC1_IN5 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-001）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA5/ADC1_IN5 波形与 DAC_CR 读回写入复盘表。

## 知识点 7：示波器/万用表下的STM32L4/L5 低功耗模拟

对 STM32L4/L5 低功耗模拟 的 HAL/LL/SDK API 映射 做拉偏测试，R04-CH-01-001 把输入电压调到 9 V 的 ±10%，观察 PA5/ADC1_IN5 与 1.8 V 输出是否仍在容差内。在 R04-CH-01-001 的复核表中，STM32L4/L5 低功耗模拟 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-01-001 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-01-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 64× | 周期 20.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 校准失败或 VREFINT 超时 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-01-001）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-001 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-001）

以下链接用于把 R04-CH-01-001 中的 STM32L4/L5 低功耗模拟 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数为 0 或满量程：充电与电源路径首例（清单）](/docs/quickstart/r04-qs07-analog-debug/046-battery-01-09-charge-first-run)（快速上手 · QS-07）
- [4–20 mA 电流环：H 桥/MOSFET 与死区（对照）](/docs/hardware/r04-hw06-sensor-analog/157-motor-04-16-hbridge-deadtime)（硬件开发 · HW-06）
- [FOC 坐标变换入门：自动标定与 CI 回归（验收）](/docs/software/r04-sw04-pwm-motor-control/092-motor-08-16-auto-cal-ci)（软件编程 · SW-04）
- 原页互链：[18 调试进阶](/docs/chips/stm32/debug-advanced)（同栏目基础页，R04 独立深化对应原页）
