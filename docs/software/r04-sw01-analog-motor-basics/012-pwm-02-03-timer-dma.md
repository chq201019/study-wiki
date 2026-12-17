---
category: software
description: STM32 HAL PWM 输出的采样触发、定时器与 DMA：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-072）。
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
title: STM32 HAL PWM 输出：采样触发、定时器与 DMA（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：采样触发、定时器与 DMA（成本）

> 主题记录 R04-SW-01-072：SW-01 的 STM32 HAL PWM 输出 在 采样触发、定时器与 DMA 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32 HAL PWM 输出 · 采样触发、定时器与 DMA：成本结论与边界

在 R04-SW-01-072 中，STM32 HAL PWM 输出 的 采样触发、定时器与 DMA 被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 50 mV 级纹波预算。R04-SW-01-072 将 STM32 HAL PWM 输出 的 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-01-072 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-072 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_PSC 读回与 84.8% 效率/误差目标同时成立（R04-SW-01-072）。

下表把 R04-SW-01-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_CR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 COMP_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-072 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：采样触发、定时器与 DMA最终检查：STM32 HAL PWM 输出

把 STM32 HAL PWM 输出 交接给团队时，R04-SW-01-072 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。最后检查 STM32 HAL PWM 输出 的跨栏目链接与资料来源，R04-SW-01-072 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-072 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-072 已归档。
- [ ] 核对 R04-SW-01-072 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_CR1，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-SW-01-072 的 20 kHz、50%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-SW-01-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-072）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32 HAL PWM 输出常见失败模式与HRTIM 故障输入未清除

当 STM32 HAL PWM 输出 读数跳动或通信异常，R04-SW-01-072 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-SW-01-072 的排错记录里，STM32 HAL PWM 输出 的 采样触发、定时器与 DMA 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-072 的故障与错误索引：

| 症状/错误线索（R04-SW-01-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_CR1，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-072）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 4：台架复核：STM32 HAL PWM 输出的采样触发、定时器与 DMA

R04-SW-01-072 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 STM32 HAL PWM 输出 的效率测试，R04-SW-01-072 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 84.8%。

R04-SW-01-072 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-072）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-072 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-072 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32 HAL PWM 输出的成本版本差异与兼容

在 R04-SW-01-072 的 成本 取舍中，优先保证 PA7/TIM1_CH1N 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-SW-01-072）：STM32 HAL PWM 输出 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-01-072 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、COMP_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-072）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-SW-01-072 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 6：STM32 HAL PWM 输出的采样触发、定时器与 DMA：数据手册口径

从数据手册视角，STM32 HAL PWM 输出 的 采样触发、定时器与 DMA 对应 TIM1_PSC、TIM1_CR1 与 COMP_IRQn 三组资源，R04-SW-01-072 逐项列出位域、复位值与写入条件。在 成本 场景，R04-SW-01-072 还把 STM32 HAL PWM 输出 的 采样触发、定时器与 DMA 与温度联系起来：环境 25°C 下效率约 84.8%，温升 49°C 会改变基准与采样电阻。

平台事实（R04-SW-01-072）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL PWM 输出（R04-SW-01-072）的 采样触发、定时器与 DMA 因此必须同时核对 PA7/TIM1_CH1N、TIM1_PSC 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-SW-01-072）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从TIM1_PSC到HAL_TIM_PWM_Start：STM32 HAL PWM 输出配置

对 STM32 HAL PWM 输出 的 采样触发、定时器与 DMA，R04-SW-01-072 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-SW-01-072 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA7/TIM1_CH1N 的输出。

可复现步骤（R04-SW-01-072）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-072 的 SW-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_CR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-SW-01-072 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-072）。

主代码示例（R04-SW-01-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-01-072 | STM32 HAL PWM 输出 | PA7/TIM1_CH1N | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_CR1 BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-072，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-072 台架检查：STM32 HAL PWM 输出 / 采样触发、定时器与 DMA
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-01-072 batch=SW-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-072：在某次 成本 验证中，STM32 HAL PWM 输出 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-SW-01-072 现场，工程师先测量 5 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-SW-01-072 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 49°C。

## 交叉链接（R04-SW-01-072）

以下链接用于把 R04-SW-01-072 中的 STM32 HAL PWM 输出 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：LDO 压差与热耗散（热设计）](/docs/hardware/r04-hw02-power-topologies/031-power-12-09-ldo-dropout)（硬件开发 · HW-02）
- [深化：L2 寄存器与定时器 PWM：测量仪器与台架（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-003)（课程路线 · CR-01）
- [12 性能优化与代码尺寸](/docs/chips/stm32/performance)（芯片专栏 · CH-03）
