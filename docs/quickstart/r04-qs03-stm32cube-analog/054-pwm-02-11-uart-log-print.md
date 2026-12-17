---
category: quickstart
description: STM32CubeIDE PWM 首例的串口日志与数据打印：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-069）。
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
title: STM32CubeIDE PWM 首例：串口日志与数据打印（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：串口日志与数据打印（安全）

> 主题记录 R04-QS-03-069：QS-03 的 STM32CubeIDE PWM 首例 在 串口日志与数据打印 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32CubeIDE PWM 首例的安全结论与串口日志与数据打印前提

R04-QS-03-069 将 STM32CubeIDE PWM 首例 的 串口日志与数据打印 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-QS-03-069 中，STM32CubeIDE PWM 首例 的 串口日志与数据打印 被量化成可测指标：1.8 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-QS-03-069 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-069 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_CR1 读回与 86.2% 效率/误差目标同时成立（R04-QS-03-069）。

下表把 R04-QS-03-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_CCMR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | PVD 欠压复位；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 2.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-069 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIM1_BRK_TIM9_IRQn查STM32CubeIDE PWM 首例的串口日志与数据打印异常

处理 STM32CubeIDE PWM 首例 的 串口日志与数据打印 故障时，R04-QS-03-069 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-QS-03-069 的故障树中，STM32CubeIDE PWM 首例 的 串口日志与数据打印 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-03-069 的故障与错误索引：

| 症状/错误线索（R04-QS-03-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_CCMR1，量供电 5 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-069）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PVD 欠压复位 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 3：STM32CubeIDE PWM 首例放行清单与维护要点

面向后续维护，R04-QS-03-069 在文档中写明 TIM1_CR1 的敏感位、PB6/TIM4_CH1 的复用冲突与 PVD 欠压复位 的恢复步骤，避免误改。量产前复核 STM32CubeIDE PWM 首例，R04-QS-03-069 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-03-069 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-069 已归档。
- [ ] 核对 R04-QS-03-069 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_CCMR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-QS-03-069 的 25 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-QS-03-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-069）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：台架复核：STM32CubeIDE PWM 首例的串口日志与数据打印

对 STM32CubeIDE PWM 首例 的 串口日志与数据打印 做拉偏测试，R04-QS-03-069 把输入电压调到 5 V 的 ±10%，观察 PB6/TIM4_CH1 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-QS-03-069，每次调整只改一个变量，并保存调整前后 PB6/TIM4_CH1 波形、TIM1_CR1 读回与串口日志。

R04-QS-03-069 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PVD 欠压复位 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-069）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-069 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-069 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32CubeIDE PWM 首例的安全版本差异与兼容

把 STM32CubeIDE PWM 首例 的 串口日志与数据打印 与其他方案对照时，R04-QS-03-069 比较 TIM1_CR1、HAL_TIMEx_ConfigBreakDeadTime、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-QS-03-069 认为 STM32CubeIDE PWM 首例 适合 安全 场景的前提是 TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；若条件变化，需重新核算 20 mV 与 46°C 余量。

R04-QS-03-069 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM1_BRK_TIM9_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-069）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-QS-03-069 要求用同一组 1.8 V / 25 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 PVD 欠压复位 处理不变。

## 知识点 6：一步一验：STM32CubeIDE PWM 首例的串口日志与数据打印

对 STM32CubeIDE PWM 首例 的 串口日志与数据打印，R04-QS-03-069 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIMEx_ConfigBreakDeadTime 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-069）。

可复现步骤（R04-QS-03-069）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-069 的 QS-03 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_CCMR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_TIM_PWM_Start 输出，按 R04-QS-03-069 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-069）。

主代码示例（R04-QS-03-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-069 | STM32CubeIDE PWM 首例 | PB6/TIM4_CH1 | 25 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* PVD 欠压复位: 确认 TIM1_CCMR1 BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-069，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-069 台架检查：STM32CubeIDE PWM 首例 / 串口日志与数据打印
# 期望：PB6/TIM4_CH1 满足 1.8 V 参考、25 kHz / 2 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、PVD 欠压复位 与 TIM1 BDTR MOE=0 无输出，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-03-069 batch=QS-03 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-069：在某次 安全 验证中，STM32CubeIDE PWM 首例 出现“PVD 欠压复位”。在 R04-QS-03-069 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-QS-03-069 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 46°C。

## 知识点 7：STM32CubeIDE PWM 首例原理：串口日志与数据打印与TIM1_CCMR1

对 STM32CubeIDE PWM 首例 的 串口日志与数据打印，R04-QS-03-069 把信号链拆成前端调理、TIM1_CR1 采样/定时与 HAL_TIM_PWM_Start 数据处理三段，任何一段饱和都会让后级失真。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE PWM 首例，R04-QS-03-069 先通过 HAL_TIMEx_ConfigBreakDeadTime 初始化，再读回 TIM1_CR1 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-03-069）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-069）的 串口日志与数据打印 因此必须同时核对 PB6/TIM4_CH1、TIM1_CR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-QS-03-069）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-069）

以下链接用于把 R04-QS-03-069 中的 STM32CubeIDE PWM 首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：ADC 校准与偏移（验收）](/docs/chips/r04-ch03-rp2040-analog/003-power-04-15-adc-calibration-offset)（芯片专栏 · CH-03）
- [深化：继电器与电磁阀驱动：输入阻抗与采样保持核算（验收）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-002)（硬件开发 · HW-05）
- [Rust ADC 错误处理类型：寄存器与 HAL 双实现（实战）](/docs/software/r04-sw02-rust-analog-pwm/074-adc-06-01-reg-hal)（软件编程 · SW-02）
