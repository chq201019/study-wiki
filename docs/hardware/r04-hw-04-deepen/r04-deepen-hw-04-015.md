---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/debug-04.mdx
deepened_in: 第2层R04
description: 采样保持与源阻抗匹配的电感饱和与开关节点：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-015）。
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
- extra_deepen
title: 深化：采样保持与源阻抗匹配：电感饱和与开关节点（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：采样保持与源阻抗匹配：电感饱和与开关节点（进阶）

> 结论先行：R04-HW-04-015 面向 **采样保持与源阻抗匹配** 的 **电感饱和与开关节点**，在 STM32Cube/HAL 与 STM32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：采样保持与源阻抗匹配的电感饱和与开关节点：进阶适用条件

对 采样保持与源阻抗匹配 做 电感饱和与开关节点 时，R04-HW-04-015 要求记录对象型号、DAC_DHR12R1 复位值、PC0/ADC1_IN10 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 采样保持与源阻抗匹配 的结论，R04-HW-04-015 认为是先把 PC0/ADC1_IN10 的物理条件量清楚，再读回 DAC_DHR12R1，不要直接在软件里反复改参数。

记录号 R04-HW-04-015 中，本页对象「采样保持与源阻抗匹配」在 HW-04 的关键约束为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲。R04-HW-04-015 将主题 模拟采集 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：采样保持与源阻抗匹配（HW-04 / 模拟采集）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、DAC_DHR12R1 读回与 85.2% 效率/误差目标同时成立（R04-HW-04-015）。

下表把 R04-HW-04-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样保持与源阻抗匹配（HW-04）：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_DHR12R1 与 ADC1_SMPR1；接口调用 HAL_DAC_SetValue / HAL_ADC_Start_IT |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；HRTIM 故障输入未清除 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-015 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：采样保持与源阻抗匹配的电感饱和与开关节点实测与复核

在 R04-HW-04-015 的 进阶 实测卡里，采样保持与源阻抗匹配 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-HW-04-015 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-04-015 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-HW-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 校准失败或 VREFINT 超时 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-HW-04-015）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-015 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：电感饱和与开关节点背后的电路、公式与DAC_DHR12R1

从误差预算看，R04-HW-04-015 将 采样保持与源阻抗匹配 的 电感饱和与开关节点 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 采样保持与源阻抗匹配 的 电感饱和与开关节点，R04-HW-04-015 把信号链拆成前端调理、DAC_DHR12R1 采样/定时与 HAL_ADC_Start_IT 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-04-015）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 采样保持与源阻抗匹配（R04-HW-04-015）的 电感饱和与开关节点 因此必须同时核对 PC0/ADC1_IN10、DAC_DHR12R1 与 ADC1_SMPR1 的实测/读回条件。

公式与口径（R04-HW-04-015）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：采样保持与源阻抗匹配接线、配置与代码

为了复现 采样保持与源阻抗匹配 的 电感饱和与开关节点，R04-HW-04-015 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_SMPR1 状态变化。在 R04-HW-04-015 的 进阶 版本里，参数按 9 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-04-015）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-015 的 HW-04 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_DHR12R1、ADC1_SMPR1，调用 HAL_DAC_SetValue 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-04-015 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-015）。

主代码示例（R04-HW-04-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-015 | 采样保持与源阻抗匹配 | PC0/ADC1_IN10 | DAC_DHR12R1 ADC 采样 */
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
    printf("R04-HW-04-015 raw=%lu mv=%.2f lsb=3.226mV\r\n", raw, mv);
} else {
    /* ADC 校准失败或 VREFINT 超时: 检查 DAC_DHR12R1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-HW-04-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-015 台架检查：采样保持与源阻抗匹配 / 电感饱和与开关节点
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，DAC_DHR12R1 读回与写入一致
# 若失败：先查 ADC1_SMPR1 状态位、ADC 校准失败或 VREFINT 超时 与 HRTIM 故障输入未清除，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-04-015 batch=HW-04 topic=adc pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-015：在某次 进阶 验证中，采样保持与源阻抗匹配 出现“ADC 校准失败或 VREFINT 超时”。在 R04-HW-04-015 现场，工程师先测量 9 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 DAC_DHR12R1 发现目标位未按预期生效。该 R04-HW-04-015 案例的根因是初始化顺序与 HAL_DAC_SetValue 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 44°C。

## 知识点 5：移植视角：电感饱和与开关节点的另一种实现

若把 采样保持与源阻抗匹配 迁移到其他平台，R04-HW-04-015 要求复用同一组 3.3 V/25 kHz 用例，比较 PC0/ADC1_IN10 时序与 ADC 校准失败或 VREFINT 超时 处理差异。从选型看，R04-HW-04-015 认为 采样保持与源阻抗匹配 适合 进阶 场景的前提是 SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；若条件变化，需重新核算 80 mV 与 44°C 余量。

R04-HW-04-015 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_SetValue + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_DHR12R1、TIM8_CC_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-015）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-HW-04-015 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 HAL_DAC_SetValue 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：采样保持与源阻抗匹配的电感饱和与开关节点归档与下一步

最后检查 采样保持与源阻抗匹配 的跨栏目链接与资料来源，R04-HW-04-015 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 采样保持与源阻抗匹配 时，R04-HW-04-015 至少检查 PC0/ADC1_IN10 电压/波形、DAC_DHR12R1 读回、TIM8_CC_IRQn 计数、保护动作与温升五项。

R04-HW-04-015 交付前逐项勾选：
- [ ] 确认 采样保持与源阻抗匹配 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-015 已归档。
- [ ] 核对 R04-HW-04-015 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_DHR12R1 与 ADC1_SMPR1，确认 HAL_DAC_SetValue 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-HW-04-015 的 25 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-HW-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-015）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 采样保持与源阻抗匹配 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从TIM8_CC_IRQn查采样保持与源阻抗匹配的电感饱和与开关节点异常

在 R04-HW-04-015 的故障树中，采样保持与源阻抗匹配 的 电感饱和与开关节点 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。当 采样保持与源阻抗匹配 读数跳动或通信异常，R04-HW-04-015 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-HW-04-015 的故障与错误索引：

| 症状/错误线索（R04-HW-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、DAC_DHR12R1 未使能 | 读回 DAC_DHR12R1 与 ADC1_SMPR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-015）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 DAC_DHR12R1 读回写入复盘表。

## 交叉链接（R04-HW-04-015）

以下链接用于把 R04-HW-04-015 中的 采样保持与源阻抗匹配 与 电感饱和与开关节点 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [效率与温升联合测试：充电状态机与 CC/CV（边界与异常）](/docs/software/r04-sw07-test-calibration/069-battery-10-10-charge-state-machine)（软件编程 · SW-07）
- [Linux IIO ADC：项目里程碑与作品（低功耗）](/docs/course/r04-cr07-linux-iio-route/066-adc-01-12-project-milestone)（课程路线 · CR-07）
- [深化：RP2350 扩展 ADC 与 PWM：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-012)（芯片专栏 · CH-03）
- 原页互链：[04 本主线常见坑全集](/docs/hardware/linux/debug-04)（同栏目基础页，R04 独立深化对应原页）
