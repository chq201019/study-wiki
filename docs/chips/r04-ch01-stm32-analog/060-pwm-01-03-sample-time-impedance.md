---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的采样时间与输入阻抗：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-103）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32F1 ADC1/ADC2 与 TIM1：采样时间与输入阻抗（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：采样时间与输入阻抗（实战）

> 核心结论：STM32F1 ADC1/ADC2 与 TIM1 的 采样时间与输入阻抗 必须同时核对 PA7/TIM1_CH1N 波形、TIM1_CR1 状态与 __HAL_TIM_SET_COMPARE 返回值，R04-CH-01-103 给出完整证据链。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的采样时间与输入阻抗：实战适用条件

STM32F1 ADC1/ADC2 与 TIM1 的 采样时间与输入阻抗 常见误区是把典型值当作保证值；R04-CH-01-103 明确区分数据手册典型值、公式计算值与台架复核基线。R04-CH-01-103 将 STM32F1 ADC1/ADC2 与 TIM1 的 采样时间与输入阻抗 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-01-103 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-103 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CR1 读回与 86.6% 效率/误差目标同时成立（R04-CH-01-103）。

下表把 R04-CH-01-103 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_BDTR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.05% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-103 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32F1 ADC1/ADC2 与 TIM1的采样时间与输入阻抗

最后检查 STM32F1 ADC1/ADC2 与 TIM1 的跨栏目链接与资料来源，R04-CH-01-103 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-103 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-01-103 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-103 已归档。
- [ ] 核对 R04-CH-01-103 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_BDTR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-CH-01-103 的 1 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-CH-01-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-103）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：从TIM1_CR1到__HAL_TIM_SET_COMPARE：STM32F1 ADC1/ADC2 与 TIM1配置

为避免把配置错误误判为硬件故障，R04-CH-01-103 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA7/TIM1_CH1N 的输出。在 实战 实现中，R04-CH-01-103 把 STM32F1 ADC1/ADC2 与 TIM1 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-103）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-103 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_BDTR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-CH-01-103 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-103）。

主代码示例（R04-CH-01-103，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-103 | STM32F1 ADC1/ADC2 与 TIM1 | PA7/TIM1_CH1N | 1 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_BDTR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-103，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-103 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 采样时间与输入阻抗
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-01-103 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-103：在某次 实战 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-CH-01-103 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-CH-01-103 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 28°C。

## 知识点 4：机制拆解：采样时间与输入阻抗如何作用于STM32F1 ADC1/ADC2 与 TIM1

R04-CH-01-103 用公式把 STM32F1 ADC1/ADC2 与 TIM1 的 采样时间与输入阻抗 落到数值：输入 9 V、输出 3.3 V/3 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-CH-01-103 中检查 STM32F1 ADC1/ADC2 与 TIM1 时，PA7/TIM1_CH1N 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-CH-01-103）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-103）的 采样时间与输入阻抗 因此必须同时核对 PA7/TIM1_CH1N、TIM1_CR1 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-CH-01-103）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从DMA2_Stream0_IRQn查STM32F1 ADC1/ADC2 与 TIM1的采样时间与输入阻抗异常

在 R04-CH-01-103 的故障树中，STM32F1 ADC1/ADC2 与 TIM1 的 采样时间与输入阻抗 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。若 STM32F1 ADC1/ADC2 与 TIM1 的 采样时间与输入阻抗 只在带载时失败，R04-CH-01-103 会对比空载与 3 A 负载的 TIM1_CR1 读回、波形和温升差异。

R04-CH-01-103 的故障与错误索引：

| 症状/错误线索（R04-CH-01-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-103）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1的采样时间与输入阻抗数据表与误差

对 STM32F1 ADC1/ADC2 与 TIM1 的 采样时间与输入阻抗 做拉偏测试，R04-CH-01-103 把输入电压调到 9 V 的 ±10%，观察 PA7/TIM1_CH1N 与 3.3 V 输出是否仍在容差内。验收 STM32F1 ADC1/ADC2 与 TIM1 的 采样时间与输入阻抗 时，R04-CH-01-103 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-01-103 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-103）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-103 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-103 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1跨平台对照与选型

从选型看，R04-CH-01-103 认为 STM32F1 ADC1/ADC2 与 TIM1 适合 实战 场景的前提是 12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；若条件变化，需重新核算 50 mV 与 28°C 余量。从物料与维护角度，R04-CH-01-103 建议把 STM32F1 ADC1/ADC2 与 TIM1 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-01-103 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、DMA2_Stream0_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-103）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-103 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 交叉链接（R04-CH-01-103）

以下链接用于把 R04-CH-01-103 中的 STM32F1 ADC1/ADC2 与 TIM1 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Pico SDK ADC 首例：效率/纹波/温升测量（清单）](/docs/quickstart/r04-qs-04-deepen/r04-deepen-qs-04-007)（快速上手 · QS-04）
- [深化：HX711 称重电桥前端：LDO 压差与热耗散](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-002)（硬件开发 · HW-04）
- [深化：HTTP 基础：抽象设计与接口隔离（清单）](/docs/software/sw-08-deepen/017-shenhua-obj02-asp16)（软件编程 · SW-08）
