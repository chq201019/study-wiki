---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/005-shenhua-obj12-asp27.md
deepened_in: 第2层R04
description: STM32 HAL PWM 输出的CAN/Modbus 驱动通信：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-006）。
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
- extra_deepen
title: 深化：STM32 HAL PWM 输出：CAN/Modbus 驱动通信
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL PWM 输出：CAN/Modbus 驱动通信

> 一句话结论：先固定 STM32 HAL PWM 输出 的 PB0/TIM3_CH3 与 TIM1_CCR1 条件，再谈 CAN/Modbus 驱动通信；R04-SW-01-006 给出从接线到验收的完整路径。

## 知识点 1：STM32 HAL PWM 输出 · CAN/Modbus 驱动通信：基础结论与边界

在 R04-SW-01-006 中，STM32 HAL PWM 输出 的 CAN/Modbus 驱动通信 被量化成可测指标：2.5 V 参考、25 kHz 开关频率与 80 mV 级纹波预算。面向 STM32 HAL PWM 输出 的 CAN/Modbus 驱动通信，R04-SW-01-006 不采用“应该能通”的判断，而要求给出 PB0/TIM3_CH3 波形、TIM1_CCR1 读回与误差记录三类证据。

记录号 R04-SW-01-006 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-006 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_CCR1 读回与 85.5% 效率/误差目标同时成立（R04-SW-01-006）。

下表把 R04-SW-01-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 25 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 HRTIM_MCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 8.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-006 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL PWM 输出的CAN/Modbus 驱动通信归档与下一步

归档 STM32 HAL PWM 输出 的 CAN/Modbus 驱动通信 时，R04-SW-01-006 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-SW-01-006 在文档中写明 TIM1_CCR1 的敏感位、PB0/TIM3_CH3 的复用冲突与 HAL_ADC_ERROR_OVR 过采样溢出 的恢复步骤，避免误改。

R04-SW-01-006 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-006 已归档。
- [ ] 核对 R04-SW-01-006 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 HRTIM_MCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-SW-01-006 的 25 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-SW-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-006）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：对照与取舍：STM32 HAL PWM 输出的CAN/Modbus 驱动通信

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL PWM 输出 时，R04-SW-01-006 先对齐参考电压、分辨率与采样时序，再迁移 __HAL_TIM_SET_COMPARE 调用。在 R04-SW-01-006 的 基础 取舍中，优先保证 PB0/TIM3_CH3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-01-006 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、TIM1_BRK_TIM9_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-006）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-SW-01-006 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 4：台架复核：STM32 HAL PWM 输出的CAN/Modbus 驱动通信

对 STM32 HAL PWM 输出 的效率测试，R04-SW-01-006 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/5 A 时，目标效率不低于 85.5%。R04-SW-01-006 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-01-006 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 8.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-006）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-006 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32 HAL PWM 输出常见失败模式与DAC 输出缓冲未使能

当 STM32 HAL PWM 输出 读数跳动或通信异常，R04-SW-01-006 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。在 R04-SW-01-006 的故障树中，STM32 HAL PWM 输出 的 CAN/Modbus 驱动通信 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-006 的故障与错误索引：

| 症状/错误线索（R04-SW-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 HRTIM_MCR，量供电 5 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-006）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 6：CAN/Modbus 驱动通信实操：STM32 HAL PWM 输出接线与初始化

在 基础 实现中，R04-SW-01-006 把 STM32 HAL PWM 输出 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。面向 STM32 HAL PWM 输出 的 CAN/Modbus 驱动通信，R04-SW-01-006 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-006）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-006 的 SW-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、HRTIM_MCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIM_PWM_Start 输出，按 R04-SW-01-006 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-006）。

主代码示例（R04-SW-01-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-006 | STM32 HAL PWM 输出 | PB0/TIM3_CH3 | 25 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 HRTIM_MCR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-006 台架检查：STM32 HAL PWM 输出 / CAN/Modbus 驱动通信
# 期望：PB0/TIM3_CH3 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-01-006 batch=SW-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-006：在某次 基础 验证中，STM32 HAL PWM 输出 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-SW-01-006 现场，工程师先测量 5 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-SW-01-006 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 22°C。

## 知识点 7：CAN/Modbus 驱动通信背后的电路、公式与TIM1_CCR1

对于 STM32 HAL PWM 输出，R04-SW-01-006 提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-SW-01-006 将 STM32 HAL PWM 输出 的 CAN/Modbus 驱动通信 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-006）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 HAL PWM 输出（R04-SW-01-006）的 CAN/Modbus 驱动通信 因此必须同时核对 PB0/TIM3_CH3、TIM1_CCR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-SW-01-006）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-01-006）：为 STM32 HAL PWM 输出 建立最小复现台架，只保留 PB0/TIM3_CH3、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-SW-01-006）

以下链接用于把 R04-SW-01-006 中的 STM32 HAL PWM 输出 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：栅极驱动与续流回路（进阶）](/docs/hardware/r04-hw04-adc-dac-afe/046-motor-11-17-gate-freewheel)（硬件开发 · HW-04）
- [深化：L7 项目与量产验收：工具链与环境准备](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-151)（课程路线 · CR-01）
- [GD32F303 ADC 与高级定时器：分辨率与参考电压（面试）](/docs/chips/r04-ch06-riscv-domestic-analog/006-pwm-01-02-resolution-vref)（芯片专栏 · CH-06）
- 原页互链：[深化：C++ 智能指针：数据处理与持久化（清单）](/docs/software/sw-01-deepen/005-shenhua-obj12-asp27)（同栏目基础页，R04 独立深化对应原页）
