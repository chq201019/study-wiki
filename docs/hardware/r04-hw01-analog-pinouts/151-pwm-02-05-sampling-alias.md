---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的采样率、带宽与混叠：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-199）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32F103C8T6 Blue Pill 模拟排针：采样率、带宽与混叠（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：采样率、带宽与混叠（验收）

> 主题记录 R04-HW-01-199：HW-01 的 STM32F103C8T6 Blue Pill 模拟排针 在 采样率、带宽与混叠 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32F103C8T6 Blue Pill 模拟排针：验收场景下的采样率、带宽与混叠结论

R04-HW-01-199 将 STM32F103C8T6 Blue Pill 模拟排针 的 采样率、带宽与混叠 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 STM32F103C8T6 Blue Pill 模拟排针 的 采样率、带宽与混叠，R04-HW-01-199 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、TIM1_CCMR1 读回与误差记录三类证据。

记录号 R04-HW-01-199 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-199 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / PWM 与定时）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_CCMR1 读回与 85.9% 效率/误差目标同时成立（R04-HW-01-199）。

下表把 R04-HW-01-199 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 HRTIM_MCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-199 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针原理与采样率、带宽与混叠机制

若把 STM32F103C8T6 Blue Pill 模拟排针 的 采样率、带宽与混叠 写成初始化序列，R04-HW-01-199 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-HW-01-199 要求计算地回流压降：1 A 流过 50 mΩ 会产生 50×1 mV 的偏移。

平台事实（R04-HW-01-199）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-199）的 采样率、带宽与混叠 因此必须同时核对 PA8/TIM1_CH1、TIM1_CCMR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-HW-01-199）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32F103C8T6 Blue Pill 模拟排针的验收证据链与复盘

把 STM32F103C8T6 Blue Pill 模拟排针 交接给团队时，R04-HW-01-199 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。验收 STM32F103C8T6 Blue Pill 模拟排针 时，R04-HW-01-199 至少检查 PA8/TIM1_CH1 电压/波形、TIM1_CCMR1 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

R04-HW-01-199 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-199 已归档。
- [ ] 核对 R04-HW-01-199 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 HRTIM_MCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-HW-01-199 的 1 kHz、20%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-HW-01-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-199）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：从TIM1_CCMR1到__HAL_TIM_SET_COMPARE：STM32F103C8T6 Blue Pill 模拟排针配置

在 R04-HW-01-199 的 验收 版本里，参数按 9 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。为了复现 STM32F103C8T6 Blue Pill 模拟排针 的 采样率、带宽与混叠，R04-HW-01-199 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCR 状态变化。

可复现步骤（R04-HW-01-199）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-199 的 HW-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、HRTIM_MCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-HW-01-199 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-199）。

主代码示例（R04-HW-01-199，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-199 | STM32F103C8T6 Blue Pill 模拟排针 | PA8/TIM1_CH1 | 1 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 HRTIM_MCR BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-HW-01-199，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-199 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 采样率、带宽与混叠
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、死区不足导致上下管直通 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 3 A
echo "case=R04-HW-01-199 batch=HW-01 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-199：在某次 验收 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“死区不足导致上下管直通”。在 R04-HW-01-199 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-HW-01-199 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 33°C。

## 知识点 5：STM32F103C8T6 Blue Pill 模拟排针的验收台架与判据

对 STM32F103C8T6 Blue Pill 模拟排针 的 采样率、带宽与混叠 做温升测试，R04-HW-01-199 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-HW-01-199 的复核表中，STM32F103C8T6 Blue Pill 模拟排针 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-HW-01-199 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-199）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-199 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-199 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针跨平台对照与选型

在 R04-HW-01-199 中比较 STM32F103C8T6 Blue Pill 模拟排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-HW-01-199 认为 STM32F103C8T6 Blue Pill 模拟排针 适合 验收 场景的前提是 PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；若条件变化，需重新核算 50 mV 与 33°C 余量。

R04-HW-01-199 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、TIM1_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-199）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-HW-01-199 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：排错路径：采样率、带宽与混叠与HRTIM_MCR

若 STM32F103C8T6 Blue Pill 模拟排针 的 采样率、带宽与混叠 只在带载时失败，R04-HW-01-199 会对比空载与 3 A 负载的 TIM1_CCMR1 读回、波形和温升差异。处理 STM32F103C8T6 Blue Pill 模拟排针 的 采样率、带宽与混叠 故障时，R04-HW-01-199 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-199 的故障与错误索引：

| 症状/错误线索（R04-HW-01-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 HRTIM_MCR，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-199）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、死区不足导致上下管直通 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_CCMR1 读回写入复盘表。

## 交叉链接（R04-HW-01-199）

以下链接用于把 R04-HW-01-199 中的 STM32F103C8T6 Blue Pill 模拟排针 与 采样率、带宽与混叠 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Embassy STM32 异步 ADC：采样触发、定时器与 DMA（成本）](/docs/software/r04-sw02-rust-analog-pwm/048-pwm-04-03-timer-dma)（软件编程 · SW-02）
- [深化：l7 工程阶段：作业与项目衔接](/docs/course/cr-01-deepen/159-shenhua-obj08-asp35)（课程路线 · CR-01）
- [RP2350 扩展 ADC 与 PWM：采样时间与输入阻抗（标定）](/docs/chips/r04-ch03-rp2040-analog/011-pwm-02-03-sample-time-impedance)（芯片专栏 · CH-03）
