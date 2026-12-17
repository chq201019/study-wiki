---
category: software
description: STM32 HAL ADC 轮询采集的CAN/Modbus 驱动通信：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-066）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 HAL ADC 轮询采集：CAN/Modbus 驱动通信
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：CAN/Modbus 驱动通信

> 本页速览：围绕 **STM32 HAL ADC 轮询采集** 的 **CAN/Modbus 驱动通信**，以记录号 R04-SW-01-066 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32 HAL ADC 轮询采集的CAN/Modbus 驱动通信：基础适用条件

对 STM32 HAL ADC 轮询采集 做 CAN/Modbus 驱动通信 时，R04-SW-01-066 要求记录对象型号、TIM1_CCR1 复位值、PA9/TIM1_CH2 外部网络与负载条件，否则结论不可复核。STM32 HAL ADC 轮询采集 的 CAN/Modbus 驱动通信 常见误区是把典型值当作保证值；R04-SW-01-066 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-066 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-066 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 93.1% 效率/误差目标同时成立（R04-SW-01-066）。

下表把 R04-SW-01-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_CCMR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-066 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL ADC 轮询采集在速率、功耗与成本间的权衡

若把 STM32 HAL ADC 轮询采集 迁移到其他平台，R04-SW-01-066 要求复用同一组 3.3 V/20 kHz 用例，比较 PA9/TIM1_CH2 时序与 TIM1 BDTR MOE=0 无输出 处理差异。在 R04-SW-01-066 的对照表中，STM32 HAL ADC 轮询采集 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-01-066 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、HRTIM1_Master_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-066）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-SW-01-066 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 3：STM32 HAL ADC 轮询采集原理：CAN/Modbus 驱动通信与TIM1_CCMR1

对于 STM32 HAL ADC 轮询采集，R04-SW-01-066 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PA9/TIM1_CH2 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，STM32 HAL ADC 轮询采集 的 CAN/Modbus 驱动通信 对应 TIM1_CCR1、TIM1_CCMR1 与 HRTIM1_Master_IRQn 三组资源，R04-SW-01-066 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-066）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-066）的 CAN/Modbus 驱动通信 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-SW-01-066）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从HRTIM1_Master_IRQn查STM32 HAL ADC 轮询采集的CAN/Modbus 驱动通信异常

面对 STM32 HAL ADC 轮询采集 的异常，R04-SW-01-066 按“供电 12 V→共地→参考/引脚复用→TIM1_CCR1 配置→HRTIM1_Master_IRQn 计数→保护动作”六层排查。对 STM32 HAL ADC 轮询采集 做边界注入，R04-SW-01-066 覆盖断线、短路、过压、欠压、过温与 HRTIM1_Master_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-01-066 的故障与错误索引：

| 症状/错误线索（R04-SW-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_CCMR1，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-066）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 5：CAN/Modbus 驱动通信最终检查：STM32 HAL ADC 轮询采集

量产前复核 STM32 HAL ADC 轮询采集，R04-SW-01-066 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。对 STM32 HAL ADC 轮询采集 的 CAN/Modbus 驱动通信 做复盘，R04-SW-01-066 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-066 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-066 已归档。
- [ ] 核对 R04-SW-01-066 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_CCMR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-SW-01-066 的 20 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-SW-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-066）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32 HAL ADC 轮询采集的基础台架与判据

为了让第二个人复现 R04-SW-01-066，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、TIM1_CCR1 读回与串口日志。在 R04-SW-01-066 的复核表中，STM32 HAL ADC 轮询采集 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-01-066 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-066）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-066 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：一步一验：STM32 HAL ADC 轮询采集的CAN/Modbus 驱动通信

对 STM32 HAL ADC 轮询采集 的 CAN/Modbus 驱动通信，R04-SW-01-066 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R04-SW-01-066 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-066）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-066 的 SW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_CCMR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-SW-01-066 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-066）。

主代码示例（R04-SW-01-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-066 | STM32 HAL ADC 轮询采集 | PA9/TIM1_CH2 | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_CCMR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-066 台架检查：STM32 HAL ADC 轮询采集 / CAN/Modbus 驱动通信
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-01-066 batch=SW-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-066：在某次 基础 验证中，STM32 HAL ADC 轮询采集 出现“TIM1 BDTR MOE=0 无输出”。在 R04-SW-01-066 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-SW-01-066 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 47°C。

复核补充 1（R04-SW-01-066）：把 STM32 HAL ADC 轮询采集 放到 基础 场景，用 12 V 输入与 2 A 负载拉偏，观察 TIM1 BDTR MOE=0 无输出 是否出现并记录恢复动作。

## 交叉链接（R04-SW-01-066）

以下链接用于把 R04-SW-01-066 中的 STM32 HAL ADC 轮询采集 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS63020 Buck-Boost 四开关：分辨率、LSB 与量化噪声（成本）](/docs/hardware/r04-hw02-power-topologies/025-battery-05-04-lsb-noise)（硬件开发 · HW-02）
- [深化：l0 起步阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/022-shenhua-obj01-asp17)（课程路线 · CR-01）
- [STM32G4 混合信号与 HRTIM：电源域与低功耗（量产）](/docs/chips/r04-ch01-stm32-analog/055-power-03-12-power-domain-lowpower)（芯片专栏 · CH-01）
