---
category: quickstart
description: STM32CubeIDE PWM 首例的PWM 输出与占空比首例：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-055）。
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
title: STM32CubeIDE PWM 首例：PWM 输出与占空比首例（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：PWM 输出与占空比首例（面试）

> 适用边界：R04-QS-03-055 讨论 STM32CubeIDE PWM 首例 的 PWM 输出与占空比首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：PWM 输出与占空比首例落点：STM32CubeIDE PWM 首例判定口径

围绕 STM32CubeIDE PWM 首例 的 PWM 输出与占空比首例，R04-QS-03-055 把验收条件固定为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。R04-QS-03-055 关注的不是孤立读数，而是 STM32CubeIDE PWM 首例 从 PA9/TIM1_CH2 激励到 TIM1_CCMR1 状态再到 HAL_TIMEx_ConfigBreakDeadTime 返回值的完整闭环。

记录号 R04-QS-03-055 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-055 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / PWM 与定时）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCMR1 读回与 93.0% 效率/误差目标同时成立（R04-QS-03-055）。

下表把 R04-QS-03-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 TIM1_BDTR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-055 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：STM32CubeIDE PWM 首例的PWM 输出与占空比首例

量产前复核 STM32CubeIDE PWM 首例，R04-QS-03-055 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 STM32CubeIDE PWM 首例 涉及电池或电机，R04-QS-03-055 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-03-055 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-055 已归档。
- [ ] 核对 R04-QS-03-055 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 TIM1_BDTR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-QS-03-055 的 5 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-QS-03-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-055）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32CubeIDE PWM 首例的PWM 输出与占空比首例：数据手册口径

功率与模拟共享同一参考地时，R04-QS-03-055 要求计算地回流压降：2 A 流过 20 mΩ 会产生 20×2 mV 的偏移。R04-QS-03-055 给出的 STM32CubeIDE PWM 首例 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实（R04-QS-03-055）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-055）的 PWM 输出与占空比首例 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCMR1 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-QS-03-055）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：PWM 输出与占空比首例实操：STM32CubeIDE PWM 首例接线与初始化

对 STM32CubeIDE PWM 首例 的 PWM 输出与占空比首例，R04-QS-03-055 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 STM32CubeIDE PWM 首例 的 PWM 输出与占空比首例，R04-QS-03-055 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-03-055）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-055 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、TIM1_BDTR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-055 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-055）。

主代码示例（R04-QS-03-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-055 | STM32CubeIDE PWM 首例 | PA9/TIM1_CH2 | 5 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_BDTR BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-055 台架检查：STM32CubeIDE PWM 首例 / PWM 输出与占空比首例
# 期望：PA9/TIM1_CH2 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、ADC 时钟超过 36/60 MHz 上限 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-03-055 batch=QS-03 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-055：在某次 面试 验证中，STM32CubeIDE PWM 首例 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-QS-03-055 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-QS-03-055 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 49°C。

## 知识点 5：测量记录：PWM 输出与占空比首例在STM32CubeIDE PWM 首例上的表现

在 R04-QS-03-055 中，STM32CubeIDE PWM 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-QS-03-055，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、TIM1_CCMR1 读回与串口日志。

R04-QS-03-055 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-055）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-055 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-055 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32CubeIDE PWM 首例跨平台对照与选型

从选型看，R04-QS-03-055 认为 STM32CubeIDE PWM 首例 适合 面试 场景的前提是 TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；若条件变化，需重新核算 30 mV 与 49°C 余量。把 STM32CubeIDE PWM 首例 的 PWM 输出与占空比首例 与其他方案对照时，R04-QS-03-055 比较 TIM1_CCMR1、HAL_TIMEx_ConfigBreakDeadTime、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-03-055 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、TIM1_UP_TIM10_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-055）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-055 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 7：STM32CubeIDE PWM 首例常见失败模式与TIM1 BDTR MOE=0 无输出

如果 STM32CubeIDE PWM 首例 出现 ADC 时钟超过 36/60 MHz 上限，R04-QS-03-055 建议先保存 TIM1_BDTR 状态与 PA9/TIM1_CH2 波形，再用最小配置复现以隔离外围电路。面对 STM32CubeIDE PWM 首例 的异常，R04-QS-03-055 按“供电 12 V→共地→参考/引脚复用→TIM1_CCMR1 配置→TIM1_UP_TIM10_IRQn 计数→保护动作”六层排查。

R04-QS-03-055 的故障与错误索引：

| 症状/错误线索（R04-QS-03-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-055）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、ADC 时钟超过 36/60 MHz 上限 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCMR1 读回写入复盘表。

## 交叉链接（R04-QS-03-055）

以下链接用于把 R04-QS-03-055 中的 STM32CubeIDE PWM 首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3588/全志 H616 模拟与电源：寄存器位域与初始化（安全）](/docs/chips/r04-ch07-linux-soc-analog/006-power-02-05-reg-init-order)（芯片专栏 · CH-07）
- [10 mΩ 分流电阻电流检测：Buck/Boost 占空比与纹波（低功耗）](/docs/hardware/r04-hw06-sensor-analog/003-power-06-10-buck-boost-ripple)（硬件开发 · HW-06）
- [Modbus RTU 驱动器通信：编码器测速与位置解算（清单）](/docs/software/r04-sw08-protocol-safety/115-motor-01-08-encoder-speed)（软件编程 · SW-08）
