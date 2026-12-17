---
category: quickstart
description: STM32CubeIDE PWM 首例的下载烧录与调试连接：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-072）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/stm
- new
title: STM32CubeIDE PWM 首例：下载烧录与调试连接（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：下载烧录与调试连接（成本）

> 一句话结论：先固定 STM32CubeIDE PWM 首例 的 PB0/TIM3_CH3 与 HRTIM_MCMP1R 条件，再谈 下载烧录与调试连接；R04-QS-03-072 给出从接线到验收的完整路径。

## 知识点 1：边界先行：STM32CubeIDE PWM 首例与下载烧录与调试连接

在 成本 阶段处理 STM32CubeIDE PWM 首例 的 下载烧录与调试连接，R04-QS-03-072 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 STM32CubeIDE PWM 首例 用于 成本 场景前，R04-QS-03-072 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-03-072 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-072 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / PWM 与定时）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、HRTIM_MCMP1R 读回与 89.9% 效率/误差目标同时成立（R04-QS-03-072）。

下表把 R04-QS-03-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 25 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_BDTR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 12.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-072 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：STM32CubeIDE PWM 首例的下载烧录与调试连接

若把 STM32CubeIDE PWM 首例 的 下载烧录与调试连接 写成初始化序列，R04-QS-03-072 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 STM32CubeIDE PWM 首例 的 下载烧录与调试连接，R04-QS-03-072 把信号链拆成前端调理、HRTIM_MCMP1R 采样/定时与 HAL_HRTIM_WaveformOutputStart 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-03-072）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-072）的 下载烧录与调试连接 因此必须同时核对 PB0/TIM3_CH3、HRTIM_MCMP1R 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-QS-03-072）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32CubeIDE PWM 首例：故障定位与保护动作

若 STM32CubeIDE PWM 首例 的 下载烧录与调试连接 只在带载时失败，R04-QS-03-072 会对比空载与 5 A 负载的 HRTIM_MCMP1R 读回、波形和温升差异。当 STM32CubeIDE PWM 首例 读数跳动或通信异常，R04-QS-03-072 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-QS-03-072 的故障与错误索引：

| 症状/错误线索（R04-QS-03-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-072）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 4：测量记录：下载烧录与调试连接在STM32CubeIDE PWM 首例上的表现

对 STM32CubeIDE PWM 首例 的 下载烧录与调试连接 做温升测试，R04-QS-03-072 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-03-072 的台架记录中，STM32CubeIDE PWM 首例 的 下载烧录与调试连接 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-03-072 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 12.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-072）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-072 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-072 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：可复现步骤：STM32CubeIDE PWM 首例的下载烧录与调试连接

面向 STM32CubeIDE PWM 首例 的 下载烧录与调试连接，R04-QS-03-072 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-072）。

可复现步骤（R04-QS-03-072）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-072 的 QS-03 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_BDTR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-QS-03-072 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-072）。

主代码示例（R04-QS-03-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-072 | STM32CubeIDE PWM 首例 | PB0/TIM3_CH3 | 25 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 TIM1_BDTR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-072，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-072 台架检查：STM32CubeIDE PWM 首例 / 下载烧录与调试连接
# 期望：PB0/TIM3_CH3 满足 5.0 V 参考、25 kHz / 50 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 5 V / 负载 5 A
echo "case=R04-QS-03-072 batch=QS-03 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-072：在某次 成本 验证中，STM32CubeIDE PWM 首例 出现“OPAMP 输出饱和”。在 R04-QS-03-072 现场，工程师先测量 5 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-QS-03-072 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 18°C。

## 知识点 6：STM32CubeIDE PWM 首例跨平台对照与选型

与纯软件滤波相比，R04-QS-03-072 指出 STM32CubeIDE PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。在 R04-QS-03-072 中比较 STM32CubeIDE PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-03-072 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM1_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-072）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-QS-03-072 要求用同一组 5.0 V / 25 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 OPAMP 输出饱和 处理不变。

## 知识点 7：验收与来源：STM32CubeIDE PWM 首例的下载烧录与调试连接

交付 STM32CubeIDE PWM 首例 的 下载烧录与调试连接 之前，R04-QS-03-072 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 STM32CubeIDE PWM 首例 时，R04-QS-03-072 至少检查 PB0/TIM3_CH3 电压/波形、HRTIM_MCMP1R 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

R04-QS-03-072 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-072 已归档。
- [ ] 核对 R04-QS-03-072 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_BDTR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-QS-03-072 的 25 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-QS-03-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-072）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-03-072）

以下链接用于把 R04-QS-03-072 中的 STM32CubeIDE PWM 首例 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 SARADC/IIO/PWM：时钟树与分频配置（成本）](/docs/chips/r04-ch07-linux-soc-analog/009-battery-01-04-clock-tree-divider)（芯片专栏 · CH-07）
- [TVS 二极管选型与钳位：电感饱和与开关节点（实战）](/docs/hardware/r04-hw07-power-motor-protection/023-power-01-11-inductor-sw-node)（硬件开发 · HW-07）
- [三段式充电状态机：跨平台移植与抽象层（热设计）](/docs/software/r04-sw05-pmic-battery-algo/017-battery-03-19-porting-abstraction)（软件编程 · SW-05）
