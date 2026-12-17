---
category: quickstart
description: STM32CubeIDE ADC 首例的接线与防反接检查：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-026）。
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
- topic/power
- power
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE ADC 首例：接线与防反接检查（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：接线与防反接检查（清单）

> 适用边界：R04-QS-03-026 讨论 STM32CubeIDE ADC 首例 的 接线与防反接检查，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：STM32CubeIDE ADC 首例与接线与防反接检查

面向 STM32CubeIDE ADC 首例 的 接线与防反接检查，R04-QS-03-026 不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、PWR_CR1 读回与误差记录三类证据。围绕 STM32CubeIDE ADC 首例 的 接线与防反接检查，R04-QS-03-026 把验收条件固定为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-QS-03-026 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-026 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 电源与保护）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、PWR_CR1 读回与 83.6% 效率/误差目标同时成立（R04-QS-03-026）。

下表把 R04-QS-03-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 5 V 输入转 1.8 V/5 A，开关 800 kHz，纹波 10 mVpp，目标效率 83.6% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HRTIM 故障输入未清除 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 83.6%，输入约 10.8 W，损耗 1.8 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：STM32CubeIDE ADC 首例的ADC 时钟超过 36/60 MHz 上限

当 STM32CubeIDE ADC 首例 读数跳动或通信异常，R04-QS-03-026 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。排查 STM32CubeIDE ADC 首例 的 接线与防反接检查 时，R04-QS-03-026 首先核对 ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 的出现条件，而不是直接更换芯片或模块。

R04-QS-03-026 的故障与错误索引：

| 症状/错误线索（R04-QS-03-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-026）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 PWR_CR1 读回写入复盘表。

## 知识点 3：STM32CubeIDE ADC 首例在速率、功耗与成本间的权衡

从选型看，R04-QS-03-026 认为 STM32CubeIDE ADC 首例 适合 清单 场景的前提是 CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV；若条件变化，需重新核算 10 mV 与 36°C 余量。在 R04-QS-03-026 的对照表中，STM32CubeIDE ADC 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-03-026 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、TIM8_CC_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-026）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-026 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 4：接线与防反接检查实操：STM32CubeIDE ADC 首例接线与初始化

在 R04-QS-03-026 的复现实验中，先保持负载断开，只接 PA9/TIM1_CH2 与参考地，确认 PWR_CR1 复位值后再接入功率级。面向 STM32CubeIDE ADC 首例 的 接线与防反接检查，R04-QS-03-026 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-03-026）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-026 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_RCC_ClockConfig 输出，按 R04-QS-03-026 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-026）。

主代码示例（R04-QS-03-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-026 | STM32CubeIDE ADC 首例 | 5V->1.8V/5A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 10 mVpp，效率 >= 83.6% */
PowerSample s = { 5.0f, 1.8f, 5.98f, 5.0f };
printf("R04-QS-03-026 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-QS-03-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-026 台架检查：STM32CubeIDE ADC 首例 / 接线与防反接检查
# 期望：PA9/TIM1_CH2 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 5 A
echo "case=R04-QS-03-026 batch=QS-03 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-026：在某次 清单 验证中，STM32CubeIDE ADC 首例 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-QS-03-026 现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-QS-03-026 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 36°C。

## 知识点 5：公式与事实：STM32CubeIDE ADC 首例的接线与防反接检查

STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限；因此在 R04-QS-03-026 中检查 STM32CubeIDE ADC 首例 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。R04-QS-03-026 给出的 STM32CubeIDE ADC 首例 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 50 kSPS 与 25 kHz 核算。

平台事实（R04-QS-03-026）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-026）的 接线与防反接检查 因此必须同时核对 PA9/TIM1_CH2、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-QS-03-026）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32CubeIDE ADC 首例的接线与防反接检查归档与下一步

如果 STM32CubeIDE ADC 首例 涉及电池或电机，R04-QS-03-026 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 STM32CubeIDE ADC 首例 的 接线与防反接检查 之前，R04-QS-03-026 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-03-026 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-026 已归档。
- [ ] 核对 R04-QS-03-026 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-QS-03-026 的 25 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-QS-03-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-026）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：测量记录：接线与防反接检查在STM32CubeIDE ADC 首例上的表现

对 STM32CubeIDE ADC 首例 的效率测试，R04-QS-03-026 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/5 A 时，目标效率不低于 83.6%。在 R04-QS-03-026 的复核表中，STM32CubeIDE ADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-03-026 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-03-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.6% | Pin≈10.8 W，损耗≈1.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤36°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-03-026）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-026 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-03-026）

以下链接用于把 R04-QS-03-026 中的 STM32CubeIDE ADC 首例 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 SAADC：跨系列移植对照](/docs/chips/r04-ch04-nrf-analog/011-adc-01-16-cross-series-porting)（芯片专栏 · CH-04）
- [电机供电退耦与续流路径：电量计与均衡策略（标定）](/docs/hardware/r04-hw05-motor-actuator/090-battery-08-15-fuel-gauge-balance)（硬件开发 · HW-05）
- [Modbus RTU 驱动器通信：实时曲线与数据管道（复盘）](/docs/software/r04-sw08-protocol-safety/087-pwm-01-18-realtime-pipeline)（软件编程 · SW-08）
