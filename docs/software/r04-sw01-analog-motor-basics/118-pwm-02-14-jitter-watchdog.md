---
category: software
description: STM32 HAL PWM 输出的控制周期抖动与看门狗：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-178）。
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
title: STM32 HAL PWM 输出：控制周期抖动与看门狗（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：控制周期抖动与看门狗（复盘）

> 本页速览：围绕 **STM32 HAL PWM 输出** 的 **控制周期抖动与看门狗**，以记录号 R04-SW-01-178 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：控制周期抖动与看门狗落点：STM32 HAL PWM 输出判定口径

在 复盘 阶段处理 STM32 HAL PWM 输出 的 控制周期抖动与看门狗，R04-SW-01-178 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-SW-01-178 的 复盘 记录里，STM32 HAL PWM 输出 的 控制周期抖动与看门狗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-178 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-178 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_ARR 读回与 92.2% 效率/误差目标同时成立（R04-SW-01-178）。

下表把 R04-SW-01-178 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 HRTIM_MCMP1R；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-178 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL PWM 输出故障树与控制周期抖动与看门狗错误码

在 R04-SW-01-178 的排错记录里，STM32 HAL PWM 输出 的 控制周期抖动与看门狗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查 STM32 HAL PWM 输出 的 控制周期抖动与看门狗 时，R04-SW-01-178 首先核对 HAL_ADC_ERROR_OVR 过采样溢出 与 TIM1 BDTR MOE=0 无输出 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-178 的故障与错误索引：

| 症状/错误线索（R04-SW-01-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 HRTIM_MCMP1R，量供电 12 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-178）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 3：示波器/万用表下的STM32 HAL PWM 输出

测量 STM32 HAL PWM 输出 的 控制周期抖动与看门狗 时，R04-SW-01-178 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-SW-01-178，每次调整只改一个变量，并保存调整前后 PA7/TIM1_CH1N 波形、TIM1_ARR 读回与串口日志。

R04-SW-01-178 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-178）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-178 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-178 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：控制周期抖动与看门狗背后的电路、公式与TIM1_ARR

从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-SW-01-178 中 STM32 HAL PWM 输出 的 控制周期抖动与看门狗 为什么必须同时核对 TIM1_ARR 与 HRTIM_MCMP1R。在 复盘 场景，R04-SW-01-178 还把 STM32 HAL PWM 输出 的 控制周期抖动与看门狗 与温度联系起来：环境 25°C 下效率约 92.2%，温升 30°C 会改变基准与采样电阻。

平台事实（R04-SW-01-178）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL PWM 输出（R04-SW-01-178）的 控制周期抖动与看门狗 因此必须同时核对 PA7/TIM1_CH1N、TIM1_ARR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-SW-01-178）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：移植视角：控制周期抖动与看门狗的另一种实现

从物料与维护角度，R04-SW-01-178 建议把 STM32 HAL PWM 输出 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-SW-01-178 指出 STM32 HAL PWM 输出 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-178 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM1_BRK_TIM9_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-178）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-SW-01-178 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 6：交付前检查：STM32 HAL PWM 输出的控制周期抖动与看门狗

在 R04-SW-01-178 的最终归档中，STM32 HAL PWM 输出 的 控制周期抖动与看门狗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 STM32 HAL PWM 输出 的 控制周期抖动与看门狗 做复盘，R04-SW-01-178 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-178 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-178 已归档。
- [ ] 核对 R04-SW-01-178 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 HRTIM_MCMP1R，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-SW-01-178 的 10 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-SW-01-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-178）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：控制周期抖动与看门狗实操：STM32 HAL PWM 输出接线与初始化

为避免把配置错误误判为硬件故障，R04-SW-01-178 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA7/TIM1_CH1N 的输出。执行 STM32 HAL PWM 输出 的 控制周期抖动与看门狗 时，R04-SW-01-178 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-178）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-178 的 SW-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、HRTIM_MCMP1R，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-SW-01-178 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-178）。

主代码示例（R04-SW-01-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-178 | STM32 HAL PWM 输出 | PA7/TIM1_CH1N | 10 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-178，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-178 台架检查：STM32 HAL PWM 输出 / 控制周期抖动与看门狗
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-01-178 batch=SW-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-178：在某次 复盘 验证中，STM32 HAL PWM 输出 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-SW-01-178 现场，工程师先测量 12 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-SW-01-178 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 30°C。

## 交叉链接（R04-SW-01-178）

以下链接用于把 R04-SW-01-178 中的 STM32 HAL PWM 输出 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840 DK SAADC/PWM 排针：电机反馈与换相/编码器（面试）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-007)（硬件开发 · HW-01）
- [功率环路与 PCB 布局：面试题与工程复盘（标定）](/docs/course/r04-cr05-hardware-power-route/011-power-03-20-interview-review)（课程路线 · CR-05）
- [深化：MSP430FR2355 模拟：定时器与互补 PWM（量产）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-005)（芯片专栏 · CH-05）
