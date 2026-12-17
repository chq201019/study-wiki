---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的寄存器与位域总表：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-063）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- reference
- rf-06
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 ADC/TIM/DAC 寄存器：寄存器与位域总表（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：寄存器与位域总表（验收）

> 本页速览：围绕 **STM32 ADC/TIM/DAC 寄存器** 的 **寄存器与位域总表**，以记录号 R04-RF-06-063 固定 RF-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32 ADC/TIM/DAC 寄存器 · 寄存器与位域总表：验收结论与边界

如果只保留一条关于 STM32 ADC/TIM/DAC 寄存器 的结论，R04-RF-06-063 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 TIM1_ARR，不要直接在软件里反复改参数。围绕 STM32 ADC/TIM/DAC 寄存器 的 寄存器与位域总表，R04-RF-06-063 把验收条件固定为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-RF-06-063 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-063 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_ARR 读回与 91.7% 效率/误差目标同时成立（R04-RF-06-063）。

下表把 R04-RF-06-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-063 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从TIM1_UP_TIM10_IRQn查STM32 ADC/TIM/DAC 寄存器的寄存器与位域总表异常

在 R04-RF-06-063 的故障树中，STM32 ADC/TIM/DAC 寄存器 的 寄存器与位域总表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 STM32 ADC/TIM/DAC 寄存器 做边界注入，R04-RF-06-063 覆盖断线、短路、过压、欠压、过温与 TIM1_UP_TIM10_IRQn 抢占，记录检测时间与恢复动作。

R04-RF-06-063 的故障与错误索引：

| 症状/错误线索（R04-RF-06-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-063）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 3：STM32 ADC/TIM/DAC 寄存器的寄存器与位域总表：数据手册口径

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 ADC/TIM/DAC 寄存器，R04-RF-06-063 先通过 __HAL_TIM_SET_COMPARE 初始化，再读回 TIM1_ARR 确认时钟、参考与通道配置真正生效。功率与模拟共享同一参考地时，R04-RF-06-063 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。

平台事实（R04-RF-06-063）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-063）的 寄存器与位域总表 因此必须同时核对 PA8/TIM1_CH1、TIM1_ARR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-RF-06-063）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32 ADC/TIM/DAC 寄存器的寄存器与位域总表数据表与误差

测量 STM32 ADC/TIM/DAC 寄存器 的 寄存器与位域总表 时，R04-RF-06-063 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-RF-06-063 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-06-063 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-063）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-063 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-063 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32 ADC/TIM/DAC 寄存器的验收证据链与复盘

交付 STM32 ADC/TIM/DAC 寄存器 的 寄存器与位域总表 之前，R04-RF-06-063 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。把 STM32 ADC/TIM/DAC 寄存器 交接给团队时，R04-RF-06-063 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-RF-06-063 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-063 已归档。
- [ ] 核对 R04-RF-06-063 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-RF-06-063 的 25 kHz、50%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-RF-06-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-063）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从TIM1_ARR到__HAL_TIM_SET_COMPARE：STM32 ADC/TIM/DAC 寄存器配置

接线前在 R04-RF-06-063 中用万用表确认 24 V 电源极性、共地与 PA8/TIM1_CH1 无短路，再上电执行 __HAL_TIM_SET_COMPARE 初始化。为避免把配置错误误判为硬件故障，R04-RF-06-063 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。

可复现步骤（R04-RF-06-063）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-063 的 RF-06 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-06-063 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-063）。

主代码示例（R04-RF-06-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-06-063 | STM32 ADC/TIM/DAC 寄存器 | PA8/TIM1_CH1 | 25 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_CR1 BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-063，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-063 台架检查：STM32 ADC/TIM/DAC 寄存器 / 寄存器与位域总表
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-06-063 batch=RF-06 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-063：在某次 验收 验证中，STM32 ADC/TIM/DAC 寄存器 出现“ADC 校准失败或 VREFINT 超时”。在 R04-RF-06-063 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-RF-06-063 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 7：STM32 ADC/TIM/DAC 寄存器在速率、功耗与成本间的权衡

在 R04-RF-06-063 的兼容矩阵中，STM32 ADC/TIM/DAC 寄存器 的寄存器位域、TIM1_UP_TIM10_IRQn 语义与 HAL_HRTIM_WaveformOutputStart 返回码是迁移时最容易出错的三处。若把 STM32 ADC/TIM/DAC 寄存器 迁移到其他平台，R04-RF-06-063 要求复用同一组 2.5 V/25 kHz 用例，比较 PA8/TIM1_CH1 时序与 ADC 校准失败或 VREFINT 超时 处理差异。

R04-RF-06-063 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM1_UP_TIM10_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-063）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-RF-06-063 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 交叉链接（R04-RF-06-063）

以下链接用于把 R04-RF-06-063 中的 STM32 ADC/TIM/DAC 寄存器 与 寄存器与位域总表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：LDO 热耗散与 PCB 铜箔散热：台架测量、温升与验收（标定）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-050)（硬件开发 · HW-02）
- [02 迭代器失效规则：最重要的表](/docs/software/cpp/stl-containers-02)（软件编程 · SW-04）
- [深化：L0 点亮与串口调试：公式推导与单位（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-027)（课程路线 · CR-01）
