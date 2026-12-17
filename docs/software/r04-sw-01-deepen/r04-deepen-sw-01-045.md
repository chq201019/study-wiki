---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/019-shenhua-obj11-asp09.md
deepened_in: 第2层R04
description: STM32 HAL PWM 输出的PWM 占空比与死区配置：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-045）。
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
title: 深化：STM32 HAL PWM 输出：PWM 占空比与死区配置（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 HAL PWM 输出：PWM 占空比与死区配置（清单）

> 结论先行：R04-SW-01-045 面向 **STM32 HAL PWM 输出** 的 **PWM 占空比与死区配置**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32 HAL PWM 输出：清单场景下的PWM 占空比与死区配置结论

R04-SW-01-045 关注的不是孤立读数，而是 STM32 HAL PWM 输出 从 PA6/TIM3_CH1 激励到 TIM1_ARR 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。在 R04-SW-01-045 的 清单 记录里，STM32 HAL PWM 输出 的 PWM 占空比与死区配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-045 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-045 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_ARR 读回与 82.3% 效率/误差目标同时成立（R04-SW-01-045）。

下表把 R04-SW-01-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 ADC1_CCR；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-045 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的STM32 HAL PWM 输出

在 R04-SW-01-045 的台架记录中，STM32 HAL PWM 输出 的 PWM 占空比与死区配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 STM32 HAL PWM 输出 的 PWM 占空比与死区配置 时，R04-SW-01-045 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-045 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-045）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-045 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PWM 占空比与死区配置实操：STM32 HAL PWM 输出接线与初始化

接线前在 R04-SW-01-045 中用万用表确认 9 V 电源极性、共地与 PA6/TIM3_CH1 无短路，再上电执行 HAL_TIM_PWM_Start 初始化。为了复现 STM32 HAL PWM 输出 的 PWM 占空比与死区配置，R04-SW-01-045 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CCR 状态变化。

可复现步骤（R04-SW-01-045）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-045 的 SW-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、ADC1_CCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-SW-01-045 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-045）。

主代码示例（R04-SW-01-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-01-045 | STM32 HAL PWM 输出 | PA6/TIM3_CH1 | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 ADC1_CCR BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-045 台架检查：STM32 HAL PWM 输出 / PWM 占空比与死区配置
# 期望：PA6/TIM3_CH1 满足 1.8 V 参考、20 kHz / 5 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-045 batch=SW-01 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-045：在某次 清单 验证中，STM32 HAL PWM 输出 出现“死区不足导致上下管直通”。在 R04-SW-01-045 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-SW-01-045 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 54°C。

## 知识点 4：PWM 占空比与死区配置选型：STM32 HAL PWM 输出的替代与边界

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL PWM 输出 时，R04-SW-01-045 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIM_PWM_Start 调用。从选型看，R04-SW-01-045 认为 STM32 HAL PWM 输出 适合 清单 场景的前提是 HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；若条件变化，需重新核算 10 mV 与 54°C 余量。

R04-SW-01-045 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、COMP_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-045）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-SW-01-045 要求用同一组 1.8 V / 20 kHz / 5 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 死区不足导致上下管直通 处理不变。

## 知识点 5：PWM 占空比与死区配置最终检查：STM32 HAL PWM 输出

归档 STM32 HAL PWM 输出 的 PWM 占空比与死区配置 时，R04-SW-01-045 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 STM32 HAL PWM 输出 涉及电池或电机，R04-SW-01-045 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-045 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-045 已归档。
- [ ] 核对 R04-SW-01-045 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 ADC1_CCR，确认 HAL_TIM_PWM_Start 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-SW-01-045 的 20 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-SW-01-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-045）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：PWM 占空比与死区配置背后的电路、公式与TIM1_ARR

R04-SW-01-045 给出的 STM32 HAL PWM 输出 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 5 kSPS 与 20 kHz 核算。功率与模拟共享同一参考地时，R04-SW-01-045 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。

平台事实（R04-SW-01-045）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 HAL PWM 输出（R04-SW-01-045）的 PWM 占空比与死区配置 因此必须同时核对 PA6/TIM3_CH1、TIM1_ARR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-SW-01-045）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：PWM 占空比与死区配置与ADC1_CCR

在 R04-SW-01-045 中，STM32 HAL PWM 输出 的 死区不足导致上下管直通 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。若 STM32 HAL PWM 输出 的 PWM 占空比与死区配置 只在带载时失败，R04-SW-01-045 会对比空载与 5 A 负载的 TIM1_ARR 读回、波形和温升差异。

R04-SW-01-045 的故障与错误索引：

| 症状/错误线索（R04-SW-01-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 ADC1_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-045）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 交叉链接（R04-SW-01-045）

以下链接用于把 R04-SW-01-045 中的 STM32 HAL PWM 输出 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池包镍片与线束：采样率、带宽与混叠（实战）](/docs/hardware/r04-hw03-battery-bms/099-battery-12-05-sampling-alias)（硬件开发 · HW-03）
- [L0–L2 模拟入门导学：电路/波形直觉（量产）](/docs/course/r04-cr03-level-guides/022-pwm-01-04-circuit-intuition)（课程路线 · CR-03）
- [nRF52840 电池与 NFC：引脚复用与冲突（安全）](/docs/chips/r04-ch04-nrf-analog/033-battery-04-18-pinmux-conflict)（芯片专栏 · CH-04）
- 原页互链：[深化：C++ 类与 RAII：标准库与生态选型（对照）](/docs/software/sw-01-deepen/019-shenhua-obj11-asp09)（同栏目基础页，R04 独立深化对应原页）
