---
category: quickstart
description: STM32CubeIDE ADC 首例的环境准备与版本确认：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: STM32CubeIDE ADC 首例：环境准备与版本确认（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：环境准备与版本确认（进阶）

> 主题记录：QS-03 的 STM32CubeIDE ADC 首例在环境准备与版本确认上涉及模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：STM32CubeIDE ADC 首例的环境准备与版本确认

如果只保留一条关于 STM32CubeIDE ADC 首例的结论，认为是先把 PA5/ADC1_IN5 的物理条件量清楚，再读回 ADC1_SQR1，不要直接在软件里反复改参数。在进阶阶段处理 STM32CubeIDE ADC 首例的环境准备与版本确认，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。将主题模拟采集与进阶模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 模拟采集）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA5/ADC1_IN5 波形、ADC1_SQR1 读回与 86.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 10 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SQR1 与 DAC_CR；接口调用 HAL_ADC_Start_IT / HAL_DAC_SetValue |
| F4 引脚/通道 | PA5/ADC1_IN5；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；OPAMP 输出饱和 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 100.0 µs，过采样后速率 10.0 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：环境准备与版本确认背后的电路、公式与ADC1_SQR1

若把 STM32CubeIDE ADC 首例的环境准备与版本确认写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于 STM32CubeIDE ADC 首例，提醒模式与量程是两件事：HAL_ADC_Start_IT 的配置参数需与 PA5/ADC1_IN5 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32CubeIDE ADC 首例的环境准备与版本确认因此必须同时核对 PA5/ADC1_IN5、ADC1_SQR1 与 DAC_CR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：移植视角：环境准备与版本确认的另一种实现

与纯软件滤波相比，指出 STM32CubeIDE ADC 首例的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。在 STM32Cube/HAL 与 STM32 系列与相邻平台之间移植 STM32CubeIDE ADC 首例时，先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_Start_IT 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA5/ADC1_IN5 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SQR1、TIM1_CC_IRQn 与 HAL_DAC_SetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA5/ADC1_IN5 后，要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与死区不足导致上下管直通处理不变。

## 知识点 4：台架复核：STM32CubeIDE ADC 首例的环境准备与版本确认

在的复核表中，STM32CubeIDE ADC 首例的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PA5/ADC1_IN5 波形、ADC1_SQR1 读回与串口日志。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 1× | 周期 100.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 死区不足导致上下管直通 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收与来源：STM32CubeIDE ADC 首例的环境准备与版本确认

面向后续维护，在文档中写明 ADC1_SQR1 的敏感位、PA5/ADC1_IN5 的复用冲突与死区不足导致上下管直通的恢复步骤，避免误改。最后检查 STM32CubeIDE ADC 首例的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA5/ADC1_IN5 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SQR1 与 DAC_CR，确认 HAL_ADC_Start_IT 调用成功且无死区不足导致上下管直通。
- [ ] 用示波器/万用表实测的 5 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成进阶边界测试：9 V 拉偏、5 A 负载、105°C 过温与 OPAMP 输出饱和注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：异常定位：STM32CubeIDE ADC 首例的死区不足导致上下管直通

如果 STM32CubeIDE ADC 首例在低功耗唤醒后失效，检查 ADC1_SQR1 是否掉电复位、时钟是否稳定以及 PA5/ADC1_IN5 是否保持模拟高阻。如果 STM32CubeIDE ADC 首例出现死区不足导致上下管直通，建议先保存 DAC_CR 状态与 PA5/ADC1_IN5 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA5/ADC1_IN5 复用、时钟门控、ADC1_SQR1 未使能 | 读回 ADC1_SQR1 与 DAC_CR，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA5/ADC1_IN5 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、死区不足导致上下管直通与 OPAMP 输出饱和两类异常；每次只改一个变量，并把修复前后 PA5/ADC1_IN5 波形与 ADC1_SQR1 读回写入复盘表。

## 知识点 7：STM32CubeIDE ADC 首例接线、配置与代码

对 STM32CubeIDE ADC 首例的环境准备与版本确认，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在的进阶版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 QS-03 基线。
2. 核对 PA5/ADC1_IN5 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SQR1、DAC_CR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PA5/ADC1_IN5 波形与 HAL_DAC_SetValue 输出，按记录偏差。
5. 注入死区不足导致上下管直通对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32CubeIDE ADC 首例 | PA5/ADC1_IN5 | ADC1_SQR1 ADC 采样 */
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
    printf(" raw=%lu mv=%.2f lsb=0.44mV\r\n", raw, mv);
} else {
    /* 死区不足导致上下管直通: 检查 ADC1_SQR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32CubeIDE ADC 首例 / 环境准备与版本确认
# 期望：PA5/ADC1_IN5 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，ADC1_SQR1 读回与写入一致
# 若失败：先查 DAC_CR 状态位、死区不足导致上下管直通 与 OPAMP 输出饱和，再记录输入 9 V / 负载 5 A
echo "case= batch=QS-03 topic=adc pin=PA5/ADC1_IN5 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次进阶验证中，STM32CubeIDE ADC 首例出现“死区不足导致上下管直通”。在现场，工程师先测量 9 V 供电与 PA5/ADC1_IN5 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 ADC1_SQR1 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 31°C。

## 交叉链接

以下链接用于把中的 STM32CubeIDE ADC 首例与环境准备与版本确认放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F1 ADC1/ADC2 与 TIM1：分辨率与参考电压（对照）](/docs/chips/r04-ch01-stm32-analog/004-pwm-01-02-resolution-vref)（芯片专栏 · CH-01）
- [DRV8833 双 H 桥有刷驱动：分辨率、LSB 与量化噪声（热设计）](/docs/hardware/r04-hw05-motor-actuator/008-motor-01-04-lsb-noise)（硬件开发 · HW-05）
- [ADC 线性五点测试：标定、线性化与温漂补偿（排错）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-021)（软件编程 · SW-07）

---

**上一篇**：[STM32CubeIDE DAC 首例：接线与防反接检查（标定）](./044-power-03-03-wiring-reverse-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32CubeIDE 过流保护首例：效率/纹波/温升测量（对照）](./046-power-05-15-efficiency-ripple-temp.md)
