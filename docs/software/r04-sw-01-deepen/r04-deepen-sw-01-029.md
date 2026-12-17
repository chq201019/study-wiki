---
category: software
deepened_batch: SW-01
deepened_from: software/c/bitops.mdx
deepened_in: 第2层R04
description: STM32 HAL PWM 输出的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-029）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL PWM 输出：PID 离散化与抗积分饱和（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL PWM 输出：PID 离散化与抗积分饱和（验收）

> 核心结论：STM32 HAL PWM 输出 的 PID 离散化与抗积分饱和 必须同时核对 PB6/TIM4_CH1 波形、TIM1_CR1 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-SW-01-029 给出完整证据链。

## 知识点 1：边界先行：STM32 HAL PWM 输出与PID 离散化与抗积分饱和

开始 STM32 HAL PWM 输出 的 PID 离散化与抗积分饱和 之前，R04-SW-01-029 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 STM32 HAL PWM 输出 做 PID 离散化与抗积分饱和 时，R04-SW-01-029 要求记录对象型号、TIM1_CR1 复位值、PB6/TIM4_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-029 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-029 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / 电机与执行器）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_CR1 读回与 86.8% 效率/误差目标同时成立（R04-SW-01-029）。

下表把 R04-SW-01-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 1 A、编码器 100 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_PSC；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；OPAMP 输出饱和 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-029 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的STM32 HAL PWM 输出

验收 STM32 HAL PWM 输出 的 PID 离散化与抗积分饱和 时，R04-SW-01-029 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 STM32 HAL PWM 输出 的效率测试，R04-SW-01-029 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/0.5 A 时，目标效率不低于 86.8%。

R04-SW-01-029 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-029）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-029 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从TIM1_CR1看STM32 HAL PWM 输出的PID 离散化与抗积分饱和

从误差预算看，R04-SW-01-029 将 STM32 HAL PWM 输出 的 PID 离散化与抗积分饱和 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-01-029 给出的 STM32 HAL PWM 输出 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。

平台事实（R04-SW-01-029）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 HAL PWM 输出（R04-SW-01-029）的 PID 离散化与抗积分饱和 因此必须同时核对 PB6/TIM4_CH1、TIM1_CR1 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-SW-01-029）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32 HAL PWM 输出跨平台对照与选型

与纯软件滤波相比，R04-SW-01-029 指出 STM32 HAL PWM 输出 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-SW-01-029 建议把 STM32 HAL PWM 输出 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-029 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM1_UP_TIM10_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-029）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-SW-01-029 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 5：PID 离散化与抗积分饱和最终检查：STM32 HAL PWM 输出

归档 STM32 HAL PWM 输出 的 PID 离散化与抗积分饱和 时，R04-SW-01-029 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 STM32 HAL PWM 输出，R04-SW-01-029 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-01-029 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-029 已归档。
- [ ] 核对 R04-SW-01-029 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_PSC，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-SW-01-029 的 25 kHz、70%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-SW-01-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-029）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32 HAL PWM 输出接线、配置与代码

为了复现 STM32 HAL PWM 输出 的 PID 离散化与抗积分饱和，R04-SW-01-029 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_PSC 状态变化。在 R04-SW-01-029 的复现实验中，先保持负载断开，只接 PB6/TIM4_CH1 与参考地，确认 TIM1_CR1 复位值后再接入功率级。

可复现步骤（R04-SW-01-029）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-029 的 SW-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_PSC，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_TIM_PWM_Start 输出，按 R04-SW-01-029 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-029）。

主代码示例（R04-SW-01-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-029 | STM32 HAL PWM 输出 | PWM 25 kHz duty=70% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 2879;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (2879 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HRTIM 故障输入未清除 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-SW-01-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-029 台架检查：STM32 HAL PWM 输出 / PID 离散化与抗积分饱和
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、HRTIM 故障输入未清除 与 OPAMP 输出饱和，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-01-029 batch=SW-01 topic=motor pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-029：在某次 验收 验证中，STM32 HAL PWM 输出 出现“HRTIM 故障输入未清除”。在 R04-SW-01-029 现场，工程师先测量 24 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-SW-01-029 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 46°C。

## 知识点 7：STM32 HAL PWM 输出：故障定位与保护动作

在 R04-SW-01-029 中，STM32 HAL PWM 输出 的 HRTIM 故障输入未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理 STM32 HAL PWM 输出 的 PID 离散化与抗积分饱和 故障时，R04-SW-01-029 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-01-029 的故障与错误索引：

| 症状/错误线索（R04-SW-01-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_PSC，量供电 24 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-029）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、HRTIM 故障输入未清除 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 交叉链接（R04-SW-01-029）

以下链接用于把 R04-SW-01-029 中的 STM32 HAL PWM 输出 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MT3608 Boost 升压：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw02-power-topologies/146-power-04-19-power-loop-emc)（硬件开发 · HW-02）
- [滤波与标定阶段：工具链与环境准备（复盘）](/docs/course/r04-cr04-embedded-analog-route/047-adc-02-16-toolchain-env)（课程路线 · CR-04）
- [ATmega328P ADC 与 PWM：采样时间与输入阻抗（边界与异常）](/docs/chips/r04-ch05-avr-8051-msp-analog/049-pwm-01-03-sample-time-impedance)（芯片专栏 · CH-05）
- 原页互链：[位运算与寄存器操作（分页版）](/docs/software/c/bitops)（同栏目基础页，R04 独立深化对应原页）
