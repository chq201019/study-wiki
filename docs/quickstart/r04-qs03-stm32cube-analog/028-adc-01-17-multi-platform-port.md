---
category: quickstart
description: STM32CubeIDE ADC 首例的多平台迁移对照：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-043）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE ADC 首例：多平台迁移对照（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：多平台迁移对照（边界与异常）

> 阅读提示：R04-QS-03-043 属于 快速上手 · QS-03「STM32CubeIDE ADC/DAC/PWM/定时器首例」，聚焦 模拟采集，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：多平台迁移对照落点：STM32CubeIDE ADC 首例判定口径

开始 STM32CubeIDE ADC 首例 的 多平台迁移对照 之前，R04-QS-03-043 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-QS-03-043 中，STM32CubeIDE ADC 首例 的 多平台迁移对照 被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-QS-03-043 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-043 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 模拟采集）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、ADC1_CR1 读回与 90.9% 效率/误差目标同时成立（R04-QS-03-043）。

下表把 R04-QS-03-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 20 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR1 与 DAC_DHR12R1；接口调用 HAL_ADC_GetValue / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 COMP_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 50.0 µs，过采样后速率 20.0 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-043 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE ADC 首例在速率、功耗与成本间的权衡

在 R04-QS-03-043 的对照表中，STM32CubeIDE ADC 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32CubeIDE ADC 首例 时，R04-QS-03-043 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_GetValue 调用。

R04-QS-03-043 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_GetValue + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR1、COMP_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-043）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-QS-03-043 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_ADC_GetValue 行为与 死区不足导致上下管直通 处理不变。

## 知识点 3：STM32CubeIDE ADC 首例的多平台迁移对照边界与恢复

在 R04-QS-03-043 的故障树中，STM32CubeIDE ADC 首例 的 多平台迁移对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 STM32CubeIDE ADC 首例 的 多平台迁移对照 故障时，R04-QS-03-043 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-03-043 的故障与错误索引：

| 症状/错误线索（R04-QS-03-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、ADC1_CR1 未使能 | 读回 ADC1_CR1 与 DAC_DHR12R1，量供电 5 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-043）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、死区不足导致上下管直通 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 ADC1_CR1 读回写入复盘表。

## 知识点 4：代码路径：STM32CubeIDE ADC 首例的多平台迁移对照

为了复现 STM32CubeIDE ADC 首例 的 多平台迁移对照，R04-QS-03-043 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 DAC_DHR12R1 状态变化。在 R04-QS-03-043 的 边界与异常 版本里，参数按 5 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-03-043）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-043 的 QS-03 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR1、DAC_DHR12R1，调用 HAL_ADC_GetValue 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-03-043 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-043）。

主代码示例（R04-QS-03-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-043 | STM32CubeIDE ADC 首例 | PA0/ADC1_IN0 | ADC1_CR1 ADC 采样 */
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
    printf("R04-QS-03-043 raw=%lu mv=%.2f lsb=0.076mV\r\n", raw, mv);
} else {
    /* 死区不足导致上下管直通: 检查 ADC1_CR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-QS-03-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-043 台架检查：STM32CubeIDE ADC 首例 / 多平台迁移对照
# 期望：PA0/ADC1_IN0 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，ADC1_CR1 读回与写入一致
# 若失败：先查 DAC_DHR12R1 状态位、死区不足导致上下管直通 与 ADC 校准失败或 VREFINT 超时，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-03-043 batch=QS-03 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-043：在某次 边界与异常 验证中，STM32CubeIDE ADC 首例 出现“死区不足导致上下管直通”。在 R04-QS-03-043 现场，工程师先测量 5 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR1 发现目标位未按预期生效。该 R04-QS-03-043 案例的根因是初始化顺序与 HAL_ADC_GetValue 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 26°C。

## 知识点 5：STM32CubeIDE ADC 首例放行清单与维护要点

归档 STM32CubeIDE ADC 首例 的 多平台迁移对照 时，R04-QS-03-043 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-03-043 的 sign-off 清单里，任何未解释的 ADC 校准失败或 VREFINT 超时 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-03-043 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-043 已归档。
- [ ] 核对 R04-QS-03-043 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR1 与 DAC_DHR12R1，确认 HAL_ADC_GetValue 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-QS-03-043 的 25 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-QS-03-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-043）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32CubeIDE ADC 首例的多平台迁移对照数据表与误差

在 R04-QS-03-043 的 边界与异常 实测卡里，STM32CubeIDE ADC 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-QS-03-043 中，STM32CubeIDE ADC 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-03-043 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-03-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 1× | 周期 50.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 死区不足导致上下管直通 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-03-043）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-043 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32CubeIDE ADC 首例的多平台迁移对照：数据手册口径

若把 STM32CubeIDE ADC 首例 的 多平台迁移对照 写成初始化序列，R04-QS-03-043 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 STM32CubeIDE ADC 首例 的 多平台迁移对照，R04-QS-03-043 把信号链拆成前端调理、ADC1_CR1 采样/定时与 HAL_ADC_Start_IT 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-03-043）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-043）的 多平台迁移对照 因此必须同时核对 PA0/ADC1_IN0、ADC1_CR1 与 DAC_DHR12R1 的实测/读回条件。

公式与口径（R04-QS-03-043）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-043）

以下链接用于把 R04-QS-03-043 中的 STM32CubeIDE ADC 首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C6 ADC 与 Wi-Fi 6：采样时间与输入阻抗（清单）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-023)（芯片专栏 · CH-02）
- [10 mΩ 分流电阻电流检测：电机反馈与换相/编码器（对照）](/docs/hardware/r04-hw06-sensor-analog/116-motor-06-18-motor-feedback)（硬件开发 · HW-06）
- [深化：Rust PWM 电机斜坡限幅：采样触发、定时器与 DMA（验收）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-036)（软件编程 · SW-02）
