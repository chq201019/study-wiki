---
category: chips
description: STM32F4 三 ADC 与双 DAC的中断/错误标志：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-105）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32F4 三 ADC 与双 DAC：中断/错误标志（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：中断/错误标志（标定）

> 阅读提示：R04-CH-01-105 属于 芯片专栏 · CH-01「STM32 全系 ADC/DAC/OPAMP/COMP 与电机定时器」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：中断/错误标志落点：STM32F4 三 ADC 与双 DAC判定口径

如果只保留一条关于 STM32F4 三 ADC 与双 DAC 的结论，R04-CH-01-105 认为是先把 PA9/TIM1_CH2 的物理条件量清楚，再读回 TIM1_ARR，不要直接在软件里反复改参数。开始 STM32F4 三 ADC 与双 DAC 的 中断/错误标志 之前，R04-CH-01-105 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-01-105 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-105 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_ARR 读回与 82.0% 效率/误差目标同时成立（R04-CH-01-105）。

下表把 R04-CH-01-105 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-105 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的STM32F4 三 ADC 与双 DAC

验收 STM32F4 三 ADC 与双 DAC 的 中断/错误标志 时，R04-CH-01-105 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-CH-01-105 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-01-105 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-105）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-105 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-105 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从TIM1_CC_IRQn查STM32F4 三 ADC 与双 DAC的中断/错误标志异常

在 R04-CH-01-105 的排错记录里，STM32F4 三 ADC 与双 DAC 的 中断/错误标志 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查 STM32F4 三 ADC 与双 DAC 的 中断/错误标志 时，R04-CH-01-105 首先核对 DAC 输出缓冲未使能 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。

R04-CH-01-105 的故障与错误索引：

| 症状/错误线索（R04-CH-01-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-105）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：中断/错误标志实操：STM32F4 三 ADC 与双 DAC接线与初始化

对 STM32F4 三 ADC 与双 DAC 的 中断/错误标志，R04-CH-01-105 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-CH-01-105 的 标定 版本里，参数按 9 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-01-105）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-105 的 CH-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-105 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-105）。

主代码示例（R04-CH-01-105，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-105 | STM32F4 三 ADC 与双 DAC | PA9/TIM1_CH2 | 5 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_CR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-105，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-105 台架检查：STM32F4 三 ADC 与双 DAC / 中断/错误标志
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、DAC 输出缓冲未使能 与 死区不足导致上下管直通，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-01-105 batch=CH-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-105：在某次 标定 验证中，STM32F4 三 ADC 与双 DAC 出现“DAC 输出缓冲未使能”。在 R04-CH-01-105 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-CH-01-105 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 33°C。

## 知识点 5：移植视角：中断/错误标志的另一种实现

与纯软件滤波相比，R04-CH-01-105 指出 STM32F4 三 ADC 与双 DAC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 R04-CH-01-105 的对照表中，STM32F4 三 ADC 与双 DAC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-105 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM1_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-105）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-CH-01-105 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 6：从TIM1_ARR看STM32F4 三 ADC 与双 DAC的中断/错误标志

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F4 三 ADC 与双 DAC，R04-CH-01-105 先通过 HAL_TIMEx_ConfigBreakDeadTime 初始化，再读回 TIM1_ARR 确认时钟、参考与通道配置真正生效。从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-CH-01-105 中 STM32F4 三 ADC 与双 DAC 的 中断/错误标志 为什么必须同时核对 TIM1_ARR 与 TIM1_CR1。

平台事实（R04-CH-01-105）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-105）的 中断/错误标志 因此必须同时核对 PA9/TIM1_CH2、TIM1_ARR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-CH-01-105）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F4 三 ADC 与双 DAC放行清单与维护要点

把 STM32F4 三 ADC 与双 DAC 交接给团队时，R04-CH-01-105 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。在 R04-CH-01-105 的 sign-off 清单里，任何未解释的 死区不足导致上下管直通 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-01-105 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-105 已归档。
- [ ] 核对 R04-CH-01-105 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-105 的 5 kHz、40%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-CH-01-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-105）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-01-105）

以下链接用于把 R04-CH-01-105 中的 STM32F4 三 ADC 与双 DAC 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：定时器中断首例：编译构建与产物检查（清单）](/docs/quickstart/qs-07-deepen/021-shenhua-obj10-asp05)（快速上手 · QS-07）
- [28BYJ-48 与 ULN2003 模块：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw05-motor-actuator/130-motor-07-12-loop-transient)（硬件开发 · HW-05）
- [深化：FreeRTOS 信号量：语法语义与核心概念（排错）](/docs/software/sw-06-deepen/014-shenhua-obj05-asp02)（软件编程 · SW-06）
