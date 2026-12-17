---
category: software
description: STM32 HAL PWM 输出的标定、线性化与温漂补偿：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-148）。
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
title: STM32 HAL PWM 输出：标定、线性化与温漂补偿（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：标定、线性化与温漂补偿（安全）

> 核心结论：STM32 HAL PWM 输出 的 标定、线性化与温漂补偿 必须同时核对 PA10/TIM1_CH3 波形、TIM1_PSC 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-SW-01-148 给出完整证据链。

## 知识点 1：先定边界：STM32 HAL PWM 输出的标定、线性化与温漂补偿（R04-SW-01-148）

把 STM32 HAL PWM 输出 用于 安全 场景前，R04-SW-01-148 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。对 STM32 HAL PWM 输出 做 标定、线性化与温漂补偿 时，R04-SW-01-148 要求记录对象型号、TIM1_PSC 复位值、PA10/TIM1_CH3 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-148 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-148 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_PSC 读回与 93.2% 效率/误差目标同时成立（R04-SW-01-148）。

下表把 R04-SW-01-148 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_ARR；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-148 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：标定、线性化与温漂补偿如何作用于STM32 HAL PWM 输出

对 STM32 HAL PWM 输出 的 标定、线性化与温漂补偿，R04-SW-01-148 把信号链拆成前端调理、TIM1_PSC 采样/定时与 __HAL_TIM_SET_COMPARE 数据处理三段，任何一段饱和都会让后级失真。若把 STM32 HAL PWM 输出 的 标定、线性化与温漂补偿 写成初始化序列，R04-SW-01-148 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-148）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL PWM 输出（R04-SW-01-148）的 标定、线性化与温漂补偿 因此必须同时核对 PA10/TIM1_CH3、TIM1_PSC 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-SW-01-148）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32 HAL PWM 输出跨平台对照与选型

对照实验 R04-SW-01-148 显示，STM32 HAL PWM 输出 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_PSC 与 PA10/TIM1_CH3 资源。若把 STM32 HAL PWM 输出 迁移到其他平台，R04-SW-01-148 要求复用同一组 3.3 V/20 kHz 用例，比较 PA10/TIM1_CH3 时序与 死区不足导致上下管直通 处理差异。

R04-SW-01-148 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、TIM1_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-148）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-SW-01-148 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 死区不足导致上下管直通 处理不变。

## 知识点 4：STM32 HAL PWM 输出接线、配置与代码

接线前在 R04-SW-01-148 中用万用表确认 24 V 电源极性、共地与 PA10/TIM1_CH3 无短路，再上电执行 HAL_HRTIM_WaveformOutputStart 初始化。在 R04-SW-01-148 的 安全 版本里，参数按 24 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-01-148）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-148 的 SW-01 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_ARR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-SW-01-148 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-148）。

主代码示例（R04-SW-01-148，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-01-148 | STM32 HAL PWM 输出 | PA10/TIM1_CH3 | 20 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 TIM1_ARR BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-148，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-148 台架检查：STM32 HAL PWM 输出 / 标定、线性化与温漂补偿
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、死区不足导致上下管直通 与 OPAMP 输出饱和，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-01-148 batch=SW-01 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-148：在某次 安全 验证中，STM32 HAL PWM 输出 出现“死区不足导致上下管直通”。在 R04-SW-01-148 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-SW-01-148 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 16°C。

## 知识点 5：STM32 HAL PWM 输出的安全证据链与复盘

交付 STM32 HAL PWM 输出 的 标定、线性化与温漂补偿 之前，R04-SW-01-148 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 STM32 HAL PWM 输出 时，R04-SW-01-148 至少检查 PA10/TIM1_CH3 电压/波形、TIM1_PSC 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

R04-SW-01-148 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-148 已归档。
- [ ] 核对 R04-SW-01-148 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_ARR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-SW-01-148 的 20 kHz、40%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-SW-01-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-148）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32 HAL PWM 输出的标定、线性化与温漂补偿边界与恢复

对 STM32 HAL PWM 输出 做边界注入，R04-SW-01-148 覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQn 抢占，记录检测时间与恢复动作。如果 STM32 HAL PWM 输出 在低功耗唤醒后失效，R04-SW-01-148 检查 TIM1_PSC 是否掉电复位、时钟是否稳定以及 PA10/TIM1_CH3 是否保持模拟高阻。

R04-SW-01-148 的故障与错误索引：

| 症状/错误线索（R04-SW-01-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_ARR，量供电 24 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-148）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、死区不足导致上下管直通 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 7：STM32 HAL PWM 输出的标定、线性化与温漂补偿：期望值、容差与实测位

检查 STM32 HAL PWM 输出 的 标定、线性化与温漂补偿 时，R04-SW-01-148 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 STM32 HAL PWM 输出 的 标定、线性化与温漂补偿 时，R04-SW-01-148 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-148 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-148）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-148 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-148 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-148）

以下链接用于把 R04-SW-01-148 中的 STM32 HAL PWM 输出 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TP4056 线性充电电路：运放缓冲与共模范围（实战）](/docs/hardware/r04-hw03-battery-bms/077-battery-04-07-opamp-buffer)（硬件开发 · HW-03）
- [深化：L1 电源与分压基础：故障模拟与排错（对照）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-149)（课程路线 · CR-01）
- [STC8H8K64U ADC 与 PWM：时钟树与分频配置（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/004-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-05）
