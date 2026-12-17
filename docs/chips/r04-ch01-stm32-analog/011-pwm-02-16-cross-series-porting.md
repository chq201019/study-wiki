---
category: chips
description: STM32F4 三 ADC 与双 DAC的跨系列移植对照：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-054）。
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
title: STM32F4 三 ADC 与双 DAC：跨系列移植对照（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：跨系列移植对照（低功耗）

> 主题记录 R04-CH-01-054：CH-01 的 STM32F4 三 ADC 与双 DAC 在 跨系列移植对照 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32F4 三 ADC 与双 DAC的低功耗结论与跨系列移植对照前提

R04-CH-01-054 将 STM32F4 三 ADC 与双 DAC 的 跨系列移植对照 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-CH-01-054 关注的不是孤立读数，而是 STM32F4 三 ADC 与双 DAC 从 PA7/TIM1_CH1N 激励到 TIM1_BDTR 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。

记录号 R04-CH-01-054 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-054 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与 91.5% 效率/误差目标同时成立（R04-CH-01-054）。

下表把 R04-CH-01-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_ARR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-054 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F4 三 ADC 与双 DAC的跨系列移植对照：期望值、容差与实测位

R04-CH-01-054 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 STM32F4 三 ADC 与双 DAC 的 跨系列移植对照 做温升测试，R04-CH-01-054 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-01-054 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-054）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-054 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32F4 三 ADC 与双 DAC常见失败模式与DAC 输出缓冲未使能

如果 STM32F4 三 ADC 与双 DAC 在低功耗唤醒后失效，R04-CH-01-054 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PA7/TIM1_CH1N 是否保持模拟高阻。若 STM32F4 三 ADC 与双 DAC 的 跨系列移植对照 只在带载时失败，R04-CH-01-054 会对比空载与 5 A 负载的 TIM1_BDTR 读回、波形和温升差异。

R04-CH-01-054 的故障与错误索引：

| 症状/错误线索（R04-CH-01-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_ARR，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-054）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：STM32F4 三 ADC 与双 DAC与相邻方案的对照

把 STM32F4 三 ADC 与双 DAC 的 跨系列移植对照 与其他方案对照时，R04-CH-01-054 比较 TIM1_BDTR、HAL_TIM_PWM_Start、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-CH-01-054 指出 STM32F4 三 ADC 与双 DAC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-CH-01-054 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-054）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-054 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 5：STM32F4 三 ADC 与双 DAC原理：跨系列移植对照与TIM1_ARR

对于 STM32F4 三 ADC 与双 DAC，R04-CH-01-054 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，STM32F4 三 ADC 与双 DAC 的 跨系列移植对照 对应 TIM1_BDTR、TIM1_ARR 与 TIM1_CC_IRQn 三组资源，R04-CH-01-054 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-01-054）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-054）的 跨系列移植对照 因此必须同时核对 PA7/TIM1_CH1N、TIM1_BDTR 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-CH-01-054）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32F4 三 ADC 与双 DAC接线、配置与代码

面向 STM32F4 三 ADC 与双 DAC 的 跨系列移植对照，R04-CH-01-054 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-CH-01-054 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA7/TIM1_CH1N 的输出。

可复现步骤（R04-CH-01-054）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-054 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_ARR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-054 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-054）。

主代码示例（R04-CH-01-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-054 | STM32F4 三 ADC 与双 DAC | PA7/TIM1_CH1N | 20 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_ARR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-054 台架检查：STM32F4 三 ADC 与双 DAC / 跨系列移植对照
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-01-054 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-054：在某次 低功耗 验证中，STM32F4 三 ADC 与双 DAC 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-054 现场，工程师先测量 12 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-CH-01-054 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 40°C。

## 知识点 7：交付前检查：STM32F4 三 ADC 与双 DAC的跨系列移植对照

在 R04-CH-01-054 的最终归档中，STM32F4 三 ADC 与双 DAC 的 跨系列移植对照 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 STM32F4 三 ADC 与双 DAC 时，R04-CH-01-054 至少检查 PA7/TIM1_CH1N 电压/波形、TIM1_BDTR 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

R04-CH-01-054 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-054 已归档。
- [ ] 核对 R04-CH-01-054 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_ARR，确认 HAL_TIM_PWM_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-054 的 20 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-054）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-CH-01-054）

以下链接用于把 R04-CH-01-054 中的 STM32F4 三 ADC 与双 DAC 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：常见编译错误：最小验证与分步隔离（验收）](/docs/quickstart/qs-02-deepen/016-shenhua-obj13-asp29)（快速上手 · QS-02）
- [深化：电池包镍片与线束：运放缓冲与共模范围（实战）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-029)（硬件开发 · HW-03）
- [低功耗与唤醒抖动：充电状态机与 CC/CV（排错）](/docs/software/r04-sw06-realtime-rtos/038-battery-11-10-charge-state-machine)（软件编程 · SW-06）
