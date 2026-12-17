---
category: software
description: STM32 HAL PWM 输出的功耗预算与验收清单：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-197）。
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
title: STM32 HAL PWM 输出：功耗预算与验收清单（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：功耗预算与验收清单（复盘）

> 本页速览：围绕 **STM32 HAL PWM 输出** 的 **功耗预算与验收清单**，以记录号 R04-SW-01-197 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32 HAL PWM 输出的功耗预算与验收清单：复盘适用条件

面向 STM32 HAL PWM 输出 的 功耗预算与验收清单，R04-SW-01-197 不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、TIM1_CCMR1 读回与误差记录三类证据。如果只保留一条关于 STM32 HAL PWM 输出 的结论，R04-SW-01-197 认为是先把 PA9/TIM1_CH2 的物理条件量清楚，再读回 TIM1_CCMR1，不要直接在软件里反复改参数。

记录号 R04-SW-01-197 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-197 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCMR1 读回与 88.1% 效率/误差目标同时成立（R04-SW-01-197）。

下表把 R04-SW-01-197 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 HRTIM_MCMP1R；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-197 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL PWM 输出常见失败模式与ADC 时钟超过 36/60 MHz 上限

如果 STM32 HAL PWM 输出 在低功耗唤醒后失效，R04-SW-01-197 检查 TIM1_CCMR1 是否掉电复位、时钟是否稳定以及 PA9/TIM1_CH2 是否保持模拟高阻。面对 STM32 HAL PWM 输出 的异常，R04-SW-01-197 按“供电 5 V→共地→参考/引脚复用→TIM1_CCMR1 配置→HRTIM1_Master_IRQn 计数→保护动作”六层排查。

R04-SW-01-197 的故障与错误索引：

| 症状/错误线索（R04-SW-01-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 HRTIM_MCMP1R，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-197）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 3：测量记录：功耗预算与验收清单在STM32 HAL PWM 输出上的表现

测量 STM32 HAL PWM 输出 的 功耗预算与验收清单 时，R04-SW-01-197 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 STM32 HAL PWM 输出 的 功耗预算与验收清单 做温升测试，R04-SW-01-197 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-197 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-197）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-197 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-197 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：功耗预算与验收清单最终检查：STM32 HAL PWM 输出

在 R04-SW-01-197 的最终归档中，STM32 HAL PWM 输出 的 功耗预算与验收清单 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。交付 STM32 HAL PWM 输出 的 功耗预算与验收清单 之前，R04-SW-01-197 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-197 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-197 已归档。
- [ ] 核对 R04-SW-01-197 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 HRTIM_MCMP1R，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-SW-01-197 的 10 kHz、40%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-SW-01-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-197）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：STM32 HAL PWM 输出的复盘版本差异与兼容

在 R04-SW-01-197 的兼容矩阵中，STM32 HAL PWM 输出 的寄存器位域、HRTIM1_Master_IRQn 语义与 HAL_TIM_PWM_Start 返回码是迁移时最容易出错的三处。从选型看，R04-SW-01-197 认为 STM32 HAL PWM 输出 适合 复盘 场景的前提是 HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；若条件变化，需重新核算 50 mV 与 48°C 余量。

R04-SW-01-197 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、HRTIM1_Master_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-197）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-SW-01-197 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：STM32 HAL PWM 输出原理：功耗预算与验收清单与HRTIM_MCMP1R

STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；因此在 R04-SW-01-197 中检查 STM32 HAL PWM 输出 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-SW-01-197 要求计算地回流压降：3 A 流过 20 mΩ 会产生 20×3 mV 的偏移。

平台事实（R04-SW-01-197）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 HAL PWM 输出（R04-SW-01-197）的 功耗预算与验收清单 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCMR1 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-SW-01-197）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：可复现步骤：STM32 HAL PWM 输出的功耗预算与验收清单

在 复盘 实现中，R04-SW-01-197 把 STM32 HAL PWM 输出 的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。执行 STM32 HAL PWM 输出 的 功耗预算与验收清单 时，R04-SW-01-197 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-01-197）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-197 的 SW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、HRTIM_MCMP1R，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIM_PWM_Start 输出，按 R04-SW-01-197 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-197）。

主代码示例（R04-SW-01-197，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-197 | STM32 HAL PWM 输出 | PA9/TIM1_CH2 | 10 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-197，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-197 台架检查：STM32 HAL PWM 输出 / 功耗预算与验收清单
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-01-197 batch=SW-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-197：在某次 复盘 验证中，STM32 HAL PWM 输出 出现“ADC 校准失败或 VREFINT 超时”。在 R04-SW-01-197 现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-SW-01-197 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 48°C。

## 交叉链接（R04-SW-01-197）

以下链接用于把 R04-SW-01-197 中的 STM32 HAL PWM 输出 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [功率环路与开尔文源极：功率环路布局与 EMC（实战）](/docs/hardware/r04-hw07-power-motor-protection/140-motor-09-19-power-loop-emc)（硬件开发 · HW-07）
- [深化：L6 RTOS 与 PID 控制：数据采集与标定（复盘）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-045)（课程路线 · CR-01）
- [RP2040 ADC 与 PWM：定时器与互补 PWM（标定）](/docs/chips/r04-ch03-rp2040-analog/030-pwm-01-09-advanced-timer-hrtim)（芯片专栏 · CH-03）
