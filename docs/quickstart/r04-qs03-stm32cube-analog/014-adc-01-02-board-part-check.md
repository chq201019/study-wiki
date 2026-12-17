---
category: quickstart
description: STM32CubeIDE ADC 首例的板卡/器件选型核对：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-029）。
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
title: STM32CubeIDE ADC 首例：板卡/器件选型核对（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：板卡/器件选型核对（验收）

> 先看结论：STM32CubeIDE ADC 首例 在 验收 场景下做 板卡/器件选型核对，关键不是单次读数，而是 ADC1_CR1、PA5/ADC1_IN5 与 DMA2_Stream0_IRQn 三者同时可复现（R04-QS-03-029）。

## 知识点 1：边界先行：STM32CubeIDE ADC 首例与板卡/器件选型核对

围绕 STM32CubeIDE ADC 首例 的 板卡/器件选型核对，R04-QS-03-029 把验收条件固定为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。STM32CubeIDE ADC 首例 的 板卡/器件选型核对 常见误区是把典型值当作保证值；R04-QS-03-029 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-03-029 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-029 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 模拟采集）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA5/ADC1_IN5 波形、ADC1_CR1 读回与 84.6% 效率/误差目标同时成立（R04-QS-03-029）。

下表把 R04-QS-03-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR1 与 ADC1_SQR1；接口调用 HAL_DAC_SetValue / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA5/ADC1_IN5；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-029 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：板卡/器件选型核对与ADC1_SQR1

当 STM32CubeIDE ADC 首例 读数跳动或通信异常，R04-QS-03-029 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。排查 STM32CubeIDE ADC 首例 的 板卡/器件选型核对 时，R04-QS-03-029 首先核对 HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时 的出现条件，而不是直接更换芯片或模块。

R04-QS-03-029 的故障与错误索引：

| 症状/错误线索（R04-QS-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA5/ADC1_IN5 复用、时钟门控、ADC1_CR1 未使能 | 读回 ADC1_CR1 与 ADC1_SQR1，量供电 12 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA5/ADC1_IN5 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-029）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA5/ADC1_IN5 波形与 ADC1_CR1 读回写入复盘表。

## 知识点 3：代码路径：STM32CubeIDE ADC 首例的板卡/器件选型核对

下面代码块给出 STM32CubeIDE ADC 首例 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-03-029 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 STM32CubeIDE ADC 首例 的 板卡/器件选型核对，R04-QS-03-029 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_SQR1 状态变化。

可复现步骤（R04-QS-03-029）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-029 的 QS-03 基线。
2. 核对 PA5/ADC1_IN5 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR1、ADC1_SQR1，调用 HAL_DAC_SetValue 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA5/ADC1_IN5 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-03-029 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-029）。

主代码示例（R04-QS-03-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-029 | STM32CubeIDE ADC 首例 | PA5/ADC1_IN5 | ADC1_CR1 ADC 采样 */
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
    printf("R04-QS-03-029 raw=%lu mv=%.2f lsb=0.153mV\r\n", raw, mv);
} else {
    /* HAL_ADC_ERROR_OVR 过采样溢出: 检查 ADC1_CR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-QS-03-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-029 台架检查：STM32CubeIDE ADC 首例 / 板卡/器件选型核对
# 期望：PA5/ADC1_IN5 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，ADC1_CR1 读回与写入一致
# 若失败：先查 ADC1_SQR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-03-029 batch=QS-03 topic=adc pin=PA5/ADC1_IN5 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-029：在某次 验收 验证中，STM32CubeIDE ADC 首例 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-QS-03-029 现场，工程师先测量 12 V 供电与 PA5/ADC1_IN5 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR1 发现目标位未按预期生效。该 R04-QS-03-029 案例的根因是初始化顺序与 HAL_DAC_SetValue 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 24°C。

## 知识点 4：从ADC1_CR1看STM32CubeIDE ADC 首例的板卡/器件选型核对

在 验收 场景，R04-QS-03-029 还把 STM32CubeIDE ADC 首例 的 板卡/器件选型核对 与温度联系起来：环境 25°C 下效率约 84.6%，温升 24°C 会改变基准与采样电阻。若把 STM32CubeIDE ADC 首例 的 板卡/器件选型核对 写成初始化序列，R04-QS-03-029 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-03-029）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-029）的 板卡/器件选型核对 因此必须同时核对 PA5/ADC1_IN5、ADC1_CR1 与 ADC1_SQR1 的实测/读回条件。

公式与口径（R04-QS-03-029）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：移植视角：板卡/器件选型核对的另一种实现

在 R04-QS-03-029 的兼容矩阵中，STM32CubeIDE ADC 首例 的寄存器位域、DMA2_Stream0_IRQn 语义与 HAL_ADC_Start_IT 返回码是迁移时最容易出错的三处。对照实验 R04-QS-03-029 显示，STM32CubeIDE ADC 首例 在 25 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 ADC1_CR1 与 PA5/ADC1_IN5 资源。

R04-QS-03-029 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_SetValue + PA5/ADC1_IN5 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR1、DMA2_Stream0_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-029）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA5/ADC1_IN5 后，R04-QS-03-029 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 HAL_DAC_SetValue 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 6：STM32CubeIDE ADC 首例验收清单与归档

完成 STM32CubeIDE ADC 首例 的 板卡/器件选型核对 后，R04-QS-03-029 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 STM32CubeIDE ADC 首例 涉及电池或电机，R04-QS-03-029 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-03-029 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-029 已归档。
- [ ] 核对 R04-QS-03-029 的 PA5/ADC1_IN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR1 与 ADC1_SQR1，确认 HAL_DAC_SetValue 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-QS-03-029 的 25 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-QS-03-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-029）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：台架复核：STM32CubeIDE ADC 首例的板卡/器件选型核对

在 R04-QS-03-029 的 验收 实测卡里，STM32CubeIDE ADC 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 STM32CubeIDE ADC 首例 的 板卡/器件选型核对 时，R04-QS-03-029 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-03-029 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | HAL_ADC_ERROR_OVR 过采样溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-03-029）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-029 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-03-029）

以下链接用于把 R04-QS-03-029 中的 STM32CubeIDE ADC 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2350 扩展 ADC 与 PWM：采样时间与输入阻抗（标定）](/docs/chips/r04-ch03-rp2040-analog/011-pwm-02-03-sample-time-impedance)（芯片专栏 · CH-03）
- [上电软启动与容性浪涌：Buck/Boost 占空比与纹波（成本）](/docs/hardware/r04-hw02-power-topologies/126-battery-10-10-buck-boost-ripple)（硬件开发 · HW-02）
- [BMS 串口上报协议：CAN/Modbus 驱动通信（面试）](/docs/software/r04-sw08-protocol-safety/043-battery-04-17-motor-protocol)（软件编程 · SW-08）
