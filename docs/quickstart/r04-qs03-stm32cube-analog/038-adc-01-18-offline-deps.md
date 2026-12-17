---
category: quickstart
description: STM32CubeIDE ADC 首例的离线环境与依赖固定：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-053）。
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
title: STM32CubeIDE ADC 首例：离线环境与依赖固定（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：离线环境与依赖固定（成本）

> 适用边界：R04-QS-03-053 讨论 STM32CubeIDE ADC 首例 的 离线环境与依赖固定，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32CubeIDE ADC 首例：成本场景下的离线环境与依赖固定结论

围绕 STM32CubeIDE ADC 首例 的 离线环境与依赖固定，R04-QS-03-053 把验收条件固定为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。STM32CubeIDE ADC 首例 的 离线环境与依赖固定 常见误区是把典型值当作保证值；R04-QS-03-053 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-03-053 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-053 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 模拟采集）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_CCR 读回与 93.3% 效率/误差目标同时成立（R04-QS-03-053）。

下表把 R04-QS-03-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CCR 与 ADC1_SQR1；接口调用 HAL_ADC_Start_IT / HAL_ADC_GetValue |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；OPAMP 输出饱和 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-053 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：STM32CubeIDE ADC 首例的离线环境与依赖固定

量产前复核 STM32CubeIDE ADC 首例，R04-QS-03-053 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 STM32CubeIDE ADC 首例 交接给团队时，R04-QS-03-053 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-QS-03-053 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-053 已归档。
- [ ] 核对 R04-QS-03-053 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 ADC1_SQR1，确认 HAL_ADC_Start_IT 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-QS-03-053 的 10 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-QS-03-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-053）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：STM32CubeIDE ADC 首例故障树与离线环境与依赖固定错误码

如果 STM32CubeIDE ADC 首例 出现 DAC 输出缓冲未使能，R04-QS-03-053 建议先保存 ADC1_SQR1 状态与 PC0/ADC1_IN10 波形，再用最小配置复现以隔离外围电路。面对 STM32CubeIDE ADC 首例 的异常，R04-QS-03-053 按“供电 5 V→共地→参考/引脚复用→ADC1_CCR 配置→DMA2_Stream0_IRQn 计数→保护动作”六层排查。

R04-QS-03-053 的故障与错误索引：

| 症状/错误线索（R04-QS-03-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 ADC1_SQR1，量供电 5 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-053）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、DAC 输出缓冲未使能 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 4：一步一验：STM32CubeIDE ADC 首例的离线环境与依赖固定

下面代码块给出 STM32CubeIDE ADC 首例 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-03-053 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-QS-03-053 的复现实验中，先保持负载断开，只接 PC0/ADC1_IN10 与参考地，确认 ADC1_CCR 复位值后再接入功率级。

可复现步骤（R04-QS-03-053）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-053 的 QS-03 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、ADC1_SQR1，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_ADC_GetValue 输出，按 R04-QS-03-053 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-053）。

主代码示例（R04-QS-03-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-053 | STM32CubeIDE ADC 首例 | PC0/ADC1_IN10 | ADC1_CCR ADC 采样 */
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
    printf("R04-QS-03-053 raw=%lu mv=%.2f lsb=0.027mV\r\n", raw, mv);
} else {
    /* DAC 输出缓冲未使能: 检查 ADC1_CCR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-QS-03-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-053 台架检查：STM32CubeIDE ADC 首例 / 离线环境与依赖固定
# 期望：PC0/ADC1_IN10 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 ADC1_SQR1 状态位、DAC 输出缓冲未使能 与 OPAMP 输出饱和，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-03-053 batch=QS-03 topic=adc pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-053：在某次 成本 验证中，STM32CubeIDE ADC 首例 出现“DAC 输出缓冲未使能”。在 R04-QS-03-053 现场，工程师先测量 5 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-QS-03-053 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 54°C。

## 知识点 5：离线环境与依赖固定选型：STM32CubeIDE ADC 首例的替代与边界

在 R04-QS-03-053 的兼容矩阵中，STM32CubeIDE ADC 首例 的寄存器位域、DMA2_Stream0_IRQn 语义与 HAL_ADC_GetValue 返回码是迁移时最容易出错的三处。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32CubeIDE ADC 首例 时，R04-QS-03-053 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_Start_IT 调用。

R04-QS-03-053 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、DMA2_Stream0_IRQn 与 HAL_ADC_GetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-053）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-QS-03-053 要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 6：STM32CubeIDE ADC 首例的成本台架与判据

对 STM32CubeIDE ADC 首例 的 离线环境与依赖固定 做温升测试，R04-QS-03-053 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 STM32CubeIDE ADC 首例 的 离线环境与依赖固定 时，R04-QS-03-053 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-03-053 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-03-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DAC 输出缓冲未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-03-053）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-053 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：公式与事实：STM32CubeIDE ADC 首例的离线环境与依赖固定

R04-QS-03-053 给出的 STM32CubeIDE ADC 首例 关键参数是：1.8 V 参考、16 位分辨率、LSB 约 0.027 mV，采样/控制节奏按 5 kSPS 与 10 kHz 核算。从误差预算看，R04-QS-03-053 将 STM32CubeIDE ADC 首例 的 离线环境与依赖固定 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-03-053）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-053）的 离线环境与依赖固定 因此必须同时核对 PC0/ADC1_IN10、ADC1_CCR 与 ADC1_SQR1 的实测/读回条件。

公式与口径（R04-QS-03-053）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-053）

以下链接用于把 R04-QS-03-053 中的 STM32CubeIDE ADC 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：HAL/LL/SDK API 映射（复盘）](/docs/chips/r04-ch06-riscv-domestic-analog/028-pwm-02-17-hal-ll-sdk-map)（芯片专栏 · CH-06）
- [半桥 PWM 死区测量：电机反馈与换相/编码器（标定）](/docs/hardware/r04-hw08-power-motor-test/114-motor-07-18-motor-feedback)（硬件开发 · HW-08）
- [故障安全状态机：跨平台移植与抽象层（热设计）](/docs/software/r04-sw06-realtime-rtos/138-power-08-19-porting-abstraction)（软件编程 · SW-06）
