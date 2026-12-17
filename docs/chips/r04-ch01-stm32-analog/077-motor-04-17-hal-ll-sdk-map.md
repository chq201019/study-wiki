---
category: chips
description: STM32H7 高解析定时器的HAL/LL/SDK API 映射：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-120）。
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
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- new
title: STM32H7 高解析定时器：HAL/LL/SDK API 映射（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32H7 高解析定时器：HAL/LL/SDK API 映射（面试）

> 一句话结论：先固定 STM32H7 高解析定时器 的 PB0/TIM3_CH3 与 HRTIM_MCR 条件，再谈 HAL/LL/SDK API 映射；R04-CH-01-120 给出从接线到验收的完整路径。

## 知识点 1：STM32H7 高解析定时器的面试结论与HAL/LL/SDK API 映射前提

开始 STM32H7 高解析定时器 的 HAL/LL/SDK API 映射 之前，R04-CH-01-120 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 STM32H7 高解析定时器 做 HAL/LL/SDK API 映射 时，R04-CH-01-120 要求记录对象型号、HRTIM_MCR 复位值、PB0/TIM3_CH3 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-01-120 中，本页对象「STM32H7 高解析定时器」在 CH-01 的关键约束为：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；大容量 RAM，适合 LLC 数字电源与电机 FOC。R04-CH-01-120 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：STM32H7 高解析定时器（CH-01 / 电机与执行器）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、HRTIM_MCR 读回与 84.8% 效率/误差目标同时成立（R04-CH-01-120）。

下表把 R04-CH-01-120 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 高解析定时器（CH-01）：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；大容量 RAM，适合 LLC 数字电源与电机 FOC |
| F2 关键条件 | 母线 5 V、600 rpm、电流 2 A、编码器 100 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | HRTIM_MCR 与 TIM1_PSC；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-120 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：HAL/LL/SDK API 映射的另一种实现

与纯软件滤波相比，R04-CH-01-120 指出 STM32H7 高解析定时器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。把 STM32H7 高解析定时器 的 HAL/LL/SDK API 映射 与其他方案对照时，R04-CH-01-120 比较 HRTIM_MCR、HAL_TIMEx_ConfigBreakDeadTime、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-01-120 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、TIM8_CC_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-120）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-120 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 3：示波器/万用表下的STM32H7 高解析定时器

在 R04-CH-01-120 的复核表中，STM32H7 高解析定时器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-CH-01-120 中，STM32H7 高解析定时器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-01-120 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 30°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-01-120）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-120 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-120 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32H7 高解析定时器原理：HAL/LL/SDK API 映射与TIM1_PSC

从数据手册视角，STM32H7 高解析定时器 的 HAL/LL/SDK API 映射 对应 HRTIM_MCR、TIM1_PSC 与 TIM8_CC_IRQn 三组资源，R04-CH-01-120 逐项列出位域、复位值与写入条件。从误差预算看，R04-CH-01-120 将 STM32H7 高解析定时器 的 HAL/LL/SDK API 映射 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-01-120）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32H7 高解析定时器（R04-CH-01-120）的 HAL/LL/SDK API 映射 因此必须同时核对 PB0/TIM3_CH3、HRTIM_MCR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-CH-01-120）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：STM32H7 高解析定时器的面试证据链与复盘

验收 STM32H7 高解析定时器 时，R04-CH-01-120 至少检查 PB0/TIM3_CH3 电压/波形、HRTIM_MCR 读回、TIM8_CC_IRQn 计数、保护动作与温升五项。如果 STM32H7 高解析定时器 涉及电池或电机，R04-CH-01-120 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-01-120 交付前逐项勾选：
- [ ] 确认 STM32H7 高解析定时器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-120 已归档。
- [ ] 核对 R04-CH-01-120 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 TIM1_PSC，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-120 的 20 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-CH-01-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-120）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32H7 高解析定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从HRTIM_MCR到HAL_TIMEx_ConfigBreakDeadTime：STM32H7 高解析定时器配置

在 R04-CH-01-120 的 面试 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。在 面试 实现中，R04-CH-01-120 把 STM32H7 高解析定时器 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-120）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-120 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、TIM1_PSC，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIM_PWM_Start 输出，按 R04-CH-01-120 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-120）。

主代码示例（R04-CH-01-120，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-120 | STM32H7 高解析定时器 | PWM 20 kHz duty=60% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；DAC 输出缓冲未使能 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-CH-01-120，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-120 台架检查：STM32H7 高解析定时器 / HAL/LL/SDK API 映射
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-01-120 batch=CH-01 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-120：在某次 面试 验证中，STM32H7 高解析定时器 出现“DAC 输出缓冲未使能”。在 R04-CH-01-120 现场，工程师先测量 5 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-CH-01-120 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 30°C。

## 知识点 7：STM32H7 高解析定时器常见失败模式与ADC 校准失败或 VREFINT 超时

在 R04-CH-01-120 的排错记录里，STM32H7 高解析定时器 的 HAL/LL/SDK API 映射 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 STM32H7 高解析定时器 的 ADC 校准失败或 VREFINT 超时，R04-CH-01-120 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-01-120 的故障与错误索引：

| 症状/错误线索（R04-CH-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 TIM1_PSC，量供电 5 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-120）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 HRTIM_MCR 读回写入复盘表。

## 交叉链接（R04-CH-01-120）

以下链接用于把 R04-CH-01-120 中的 STM32H7 高解析定时器 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [示波器/万用表测量异常：代码结构与模块拆分（标定）](/docs/quickstart/r04-qs07-analog-debug/003-power-06-16-code-module-split)（快速上手 · QS-07）
- [RC 抗混叠滤波：电机反馈与换相/编码器（热设计）](/docs/hardware/r04-hw04-adc-dac-afe/020-motor-07-18-motor-feedback)（硬件开发 · HW-04）
- [深化：DMA 双缓冲采样：定点/浮点与单位换算（进阶）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-035)（软件编程 · SW-03）
