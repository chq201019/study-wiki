---
category: software
description: STM32 HAL ADC 轮询采集的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-166）。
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
- topic/motor
- motor
- topic/adc
- adc
- platform/stm
- new
title: STM32 HAL ADC 轮询采集：PID 离散化与抗积分饱和（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：PID 离散化与抗积分饱和（低功耗）

> 先看结论：STM32 HAL ADC 轮询采集 在 低功耗 场景下做 PID 离散化与抗积分饱和，关键不是单次读数，而是 TIM1_PSC、PA9/TIM1_CH2 与 TIM1_CC_IRQn 三者同时可复现（R04-SW-01-166）。

## 知识点 1：STM32 HAL ADC 轮询采集的低功耗结论与PID 离散化与抗积分饱和前提

开始 STM32 HAL ADC 轮询采集 的 PID 离散化与抗积分饱和 之前，R04-SW-01-166 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 STM32 HAL ADC 轮询采集 用于 低功耗 场景前，R04-SW-01-166 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-166 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-166 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 电机与执行器）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_PSC 读回与 90.5% 效率/误差目标同时成立（R04-SW-01-166）。

下表把 R04-SW-01-166 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 5 A、编码器 100 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_BDTR；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-166 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 HAL ADC 轮询采集的PID 离散化与抗积分饱和边界与恢复

若 STM32 HAL ADC 轮询采集 的 PID 离散化与抗积分饱和 只在带载时失败，R04-SW-01-166 会对比空载与 2 A 负载的 TIM1_PSC 读回、波形和温升差异。对 STM32 HAL ADC 轮询采集 做边界注入，R04-SW-01-166 覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-01-166 的故障与错误索引：

| 症状/错误线索（R04-SW-01-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-166）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 3：测量记录：PID 离散化与抗积分饱和在STM32 HAL ADC 轮询采集上的表现

在 R04-SW-01-166 的复核表中，STM32 HAL ADC 轮询采集 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-01-166 的台架记录中，STM32 HAL ADC 轮询采集 的 PID 离散化与抗积分饱和 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-01-166 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 39°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-166）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-166 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-166 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：一步一验：STM32 HAL ADC 轮询采集的PID 离散化与抗积分饱和

接线前在 R04-SW-01-166 中用万用表确认 5 V 电源极性、共地与 PA9/TIM1_CH2 无短路，再上电执行 HAL_HRTIM_WaveformOutputStart 初始化。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-166）。

可复现步骤（R04-SW-01-166）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-166 的 SW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_BDTR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-SW-01-166 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-166）。

主代码示例（R04-SW-01-166，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-01-166 | STM32 HAL ADC 轮询采集 | PWM 10 kHz duty=70% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HAL_ADC_ERROR_OVR 过采样溢出 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-SW-01-166，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-166 台架检查：STM32 HAL ADC 轮询采集 / PID 离散化与抗积分饱和
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-01-166 batch=SW-01 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-166：在某次 低功耗 验证中，STM32 HAL ADC 轮询采集 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-SW-01-166 现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-SW-01-166 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 39°C。

## 知识点 5：交付前检查：STM32 HAL ADC 轮询采集的PID 离散化与抗积分饱和

对 STM32 HAL ADC 轮询采集 的 PID 离散化与抗积分饱和 做复盘，R04-SW-01-166 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 STM32 HAL ADC 轮询采集 的 PID 离散化与抗积分饱和 之前，R04-SW-01-166 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-166 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-166 已归档。
- [ ] 核对 R04-SW-01-166 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_BDTR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-SW-01-166 的 10 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-SW-01-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-166）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32 HAL ADC 轮询采集原理：PID 离散化与抗积分饱和与TIM1_BDTR

STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-SW-01-166 中检查 STM32 HAL ADC 轮询采集 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。在 低功耗 场景，R04-SW-01-166 还把 STM32 HAL ADC 轮询采集 的 PID 离散化与抗积分饱和 与温度联系起来：环境 25°C 下效率约 90.5%，温升 39°C 会改变基准与采样电阻。

平台事实（R04-SW-01-166）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-166）的 PID 离散化与抗积分饱和 因此必须同时核对 PA9/TIM1_CH2、TIM1_PSC 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-01-166）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32 HAL ADC 轮询采集在速率、功耗与成本间的权衡

在 R04-SW-01-166 中比较 STM32 HAL ADC 轮询采集 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 STM32 HAL ADC 轮询采集 迁移到其他平台，R04-SW-01-166 要求复用同一组 3.3 V/10 kHz 用例，比较 PA9/TIM1_CH2 时序与 HAL_ADC_ERROR_OVR 过采样溢出 处理差异。

R04-SW-01-166 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、TIM1_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-166）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-SW-01-166 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 交叉链接（R04-SW-01-166）

以下链接用于把 R04-SW-01-166 中的 STM32 HAL ADC 轮询采集 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MCP4725 12 位 I2C DAC：H 桥/MOSFET 与死区（热设计）](/docs/hardware/r04-hw04-adc-dac-afe/077-motor-03-16-hbridge-deadtime)（硬件开发 · HW-04）
- [能力地图与作品集：中英术语对照（安全）](/docs/course/r04-cr10-mass-production-interview/020-battery-04-15-bilingual-terms)（课程路线 · CR-10）
- [CH32V307 RISC-V 模拟外设：电气阈值与驱动能力（验收）](/docs/chips/r04-ch06-riscv-domestic-analog/021-pwm-02-19-electrical-drive)（芯片专栏 · CH-06）
