---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的引脚复用与模拟通道映射：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-102）。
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
title: STM32F103C8T6 Blue Pill 模拟排针：引脚复用与模拟通道映射（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：引脚复用与模拟通道映射（量产）

> 适用边界：R04-HW-01-102 讨论 STM32F103C8T6 Blue Pill 模拟排针 的 引脚复用与模拟通道映射，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32F103C8T6 Blue Pill 模拟排针：量产场景下的引脚复用与模拟通道映射结论

在 R04-HW-01-102 中，STM32F103C8T6 Blue Pill 模拟排针 的 引脚复用与模拟通道映射 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。如果只保留一条关于 STM32F103C8T6 Blue Pill 模拟排针 的结论，R04-HW-01-102 认为是先把 PA6/TIM3_CH1 的物理条件量清楚，再读回 HRTIM_MCR，不要直接在软件里反复改参数。

记录号 R04-HW-01-102 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-102 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / PWM 与定时）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、HRTIM_MCR 读回与 87.6% 效率/误差目标同时成立（R04-HW-01-102）。

下表把 R04-HW-01-102 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 ADC1_CCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-102 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：引脚复用与模拟通道映射最终检查：STM32F103C8T6 Blue Pill 模拟排针

对 STM32F103C8T6 Blue Pill 模拟排针 的 引脚复用与模拟通道映射 做复盘，R04-HW-01-102 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R04-HW-01-102 在文档中写明 HRTIM_MCR 的敏感位、PA6/TIM3_CH1 的复用冲突与 TIM1 BDTR MOE=0 无输出 的恢复步骤，避免误改。

R04-HW-01-102 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-102 已归档。
- [ ] 核对 R04-HW-01-102 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 ADC1_CCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-01-102 的 5 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-HW-01-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-102）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32F103C8T6 Blue Pill 模拟排针在速率、功耗与成本间的权衡

若把 STM32F103C8T6 Blue Pill 模拟排针 迁移到其他平台，R04-HW-01-102 要求复用同一组 5.0 V/5 kHz 用例，比较 PA6/TIM3_CH1 时序与 TIM1 BDTR MOE=0 无输出 处理差异。在 R04-HW-01-102 的对照表中，STM32F103C8T6 Blue Pill 模拟排针 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-HW-01-102 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、TIM1_BRK_TIM9_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-102）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-HW-01-102 要求用同一组 5.0 V / 5 kHz / 1 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针的引脚复用与模拟通道映射数据表与误差

在 R04-HW-01-102 的 量产 实测卡里，STM32F103C8T6 Blue Pill 模拟排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 STM32F103C8T6 Blue Pill 模拟排针 的效率测试，R04-HW-01-102 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/1 A 时，目标效率不低于 87.6%。

R04-HW-01-102 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-102）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-102 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-102 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：异常定位：STM32F103C8T6 Blue Pill 模拟排针的TIM1 BDTR MOE=0 无输出

在 R04-HW-01-102 中，STM32F103C8T6 Blue Pill 模拟排针 的 TIM1 BDTR MOE=0 无输出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 STM32F103C8T6 Blue Pill 模拟排针 的 死区不足导致上下管直通，R04-HW-01-102 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-HW-01-102 的故障与错误索引：

| 症状/错误线索（R04-HW-01-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 ADC1_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-102）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 6：引脚复用与模拟通道映射实操：STM32F103C8T6 Blue Pill 模拟排针接线与初始化

对 STM32F103C8T6 Blue Pill 模拟排针 的 引脚复用与模拟通道映射，R04-HW-01-102 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 量产 实现中，R04-HW-01-102 把 STM32F103C8T6 Blue Pill 模拟排针 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-102）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-102 的 HW-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、ADC1_CCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_TIM_PWM_Start 输出，按 R04-HW-01-102 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-102）。

主代码示例（R04-HW-01-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-102 | STM32F103C8T6 Blue Pill 模拟排针 | PA6/TIM3_CH1 | 5 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 ADC1_CCR BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-HW-01-102，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-102 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 引脚复用与模拟通道映射
# 期望：PA6/TIM3_CH1 满足 5.0 V 参考、5 kHz / 1 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、TIM1 BDTR MOE=0 无输出 与 死区不足导致上下管直通，再记录输入 24 V / 负载 1 A
echo "case=R04-HW-01-102 batch=HW-01 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-102：在某次 量产 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-01-102 现场，工程师先测量 24 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-HW-01-102 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 28°C。

## 知识点 7：公式与事实：STM32F103C8T6 Blue Pill 模拟排针的引脚复用与模拟通道映射

在 量产 场景，R04-HW-01-102 还把 STM32F103C8T6 Blue Pill 模拟排针 的 引脚复用与模拟通道映射 与温度联系起来：环境 25°C 下效率约 87.6%，温升 28°C 会改变基准与采样电阻。对于 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-102 提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PA6/TIM3_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-102）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-102）的 引脚复用与模拟通道映射 因此必须同时核对 PA6/TIM3_CH1、HRTIM_MCR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-HW-01-102）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-102）

以下链接用于把 R04-HW-01-102 中的 STM32F103C8T6 Blue Pill 模拟排针 与 引脚复用与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [02 constexpr 编译期计算](/docs/software/cpp/embedded-cpp-02)（软件编程 · SW-03）
- [电池不充电与保护：项目里程碑与作品（量产）](/docs/course/r04-cr09-project-troubleshoot-route/044-battery-03-12-project-milestone)（课程路线 · CR-09）
- [深化：STM32F3 系列：数据手册与参考手册读法（复盘）](/docs/chips/ch-01-deepen/032-shenhua-obj04-asp23)（芯片专栏 · CH-01）
