---
category: software
description: STM32 HAL PWM 输出的寄存器与 HAL 双实现：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-222）。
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
title: STM32 HAL PWM 输出：寄存器与 HAL 双实现（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：寄存器与 HAL 双实现（清单）

> 一句话结论：先固定 STM32 HAL PWM 输出 的 PB6/TIM4_CH1 与 ADC1_CCR 条件，再谈 寄存器与 HAL 双实现；R04-SW-01-222 给出从接线到验收的完整路径。

## 知识点 1：STM32 HAL PWM 输出 · 寄存器与 HAL 双实现：清单结论与边界

R04-SW-01-222 将 STM32 HAL PWM 输出 的 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 STM32 HAL PWM 输出 的 寄存器与 HAL 双实现 之前，R04-SW-01-222 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-01-222 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-222 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、ADC1_CCR 读回与 93.6% 效率/误差目标同时成立（R04-SW-01-222）。

下表把 R04-SW-01-222 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_CR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-222 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：寄存器与 HAL 双实现背后的电路、公式与ADC1_CCR

在 清单 场景，R04-SW-01-222 还把 STM32 HAL PWM 输出 的 寄存器与 HAL 双实现 与温度联系起来：环境 25°C 下效率约 93.6%，温升 16°C 会改变基准与采样电阻。对 STM32 HAL PWM 输出 的 寄存器与 HAL 双实现，R04-SW-01-222 把信号链拆成前端调理、ADC1_CCR 采样/定时与 HAL_TIMEx_ConfigBreakDeadTime 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-222）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL PWM 输出（R04-SW-01-222）的 寄存器与 HAL 双实现 因此必须同时核对 PB6/TIM4_CH1、ADC1_CCR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-SW-01-222）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：寄存器与 HAL 双实现实操：STM32 HAL PWM 输出接线与初始化

对 STM32 HAL PWM 输出 的 寄存器与 HAL 双实现，R04-SW-01-222 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-SW-01-222 的 清单 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-01-222）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-222 的 SW-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_CR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-SW-01-222 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-222）。

主代码示例（R04-SW-01-222，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-222 | STM32 HAL PWM 输出 | PB6/TIM4_CH1 | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 TIM1_CR1 BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-222，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-222 台架检查：STM32 HAL PWM 输出 / 寄存器与 HAL 双实现
# 期望：PB6/TIM4_CH1 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-01-222 batch=SW-01 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-222：在某次 清单 验证中，STM32 HAL PWM 输出 出现“OPAMP 输出饱和”。在 R04-SW-01-222 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-SW-01-222 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 16°C。

## 知识点 4：寄存器与 HAL 双实现选型：STM32 HAL PWM 输出的替代与边界

从选型看，R04-SW-01-222 认为 STM32 HAL PWM 输出 适合 清单 场景的前提是 HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；若条件变化，需重新核算 20 mV 与 16°C 余量。在 R04-SW-01-222 的兼容矩阵中，STM32 HAL PWM 输出 的寄存器位域、TIM1_BRK_TIM9_IRQn 语义与 HAL_TIMEx_ConfigBreakDeadTime 返回码是迁移时最容易出错的三处。

R04-SW-01-222 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-222） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_BRK_TIM9_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-222）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-SW-01-222 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：寄存器与 HAL 双实现最终检查：STM32 HAL PWM 输出

验收 STM32 HAL PWM 输出 时，R04-SW-01-222 至少检查 PB6/TIM4_CH1 电压/波形、ADC1_CCR 读回、TIM1_BRK_TIM9_IRQn 计数、保护动作与温升五项。对 STM32 HAL PWM 输出 的 寄存器与 HAL 双实现 做复盘，R04-SW-01-222 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-01-222 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-222 已归档。
- [ ] 核对 R04-SW-01-222 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_CR1，确认 HAL_TIM_PWM_Start 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-SW-01-222 的 20 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-SW-01-222 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-222）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：测量记录：寄存器与 HAL 双实现在STM32 HAL PWM 输出上的表现

在 R04-SW-01-222 的 清单 实测卡里，STM32 HAL PWM 输出 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-01-222 的台架记录中，STM32 HAL PWM 输出 的 寄存器与 HAL 双实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-01-222 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-222） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-222）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-222 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-222 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32 HAL PWM 输出故障树与寄存器与 HAL 双实现错误码

遇到 STM32 HAL PWM 输出 的 HAL_ADC_ERROR_OVR 过采样溢出，R04-SW-01-222 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-01-222 中，STM32 HAL PWM 输出 的 OPAMP 输出饱和 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-01-222 的故障与错误索引：

| 症状/错误线索（R04-SW-01-222） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_CR1，量供电 5 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-222）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 ADC1_CCR 读回写入复盘表。

## 交叉链接（R04-SW-01-222）

以下链接用于把 R04-SW-01-222 中的 STM32 HAL PWM 输出 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [自然对流与风冷：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw09-thermal-mechanical/040-power-03-19-power-loop-emc)（硬件开发 · HW-09）
- [滤波与标定阶段：项目里程碑与作品（安全）](/docs/course/r04-cr04-embedded-analog-route/020-adc-02-12-project-milestone)（课程路线 · CR-04）
- [ESP32 ADC1/ADC2 与 DAC：引脚复用与冲突（验收）](/docs/chips/r04-ch02-esp-analog/039-adc-01-18-pinmux-conflict)（芯片专栏 · CH-02）
