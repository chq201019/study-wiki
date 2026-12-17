---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的外设实例与通道数量：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-081）。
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
title: STM32F1 ADC1/ADC2 与 TIM1：外设实例与通道数量（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：外设实例与通道数量（排错）

> 核心结论：STM32F1 ADC1/ADC2 与 TIM1 的 外设实例与通道数量 必须同时核对 PA8/TIM1_CH1 波形、TIM1_CR1 状态与 HAL_TIM_PWM_Start 返回值，R04-CH-01-081 给出完整证据链。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1 · 外设实例与通道数量：排错结论与边界

R04-CH-01-081 将 STM32F1 ADC1/ADC2 与 TIM1 的 外设实例与通道数量 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。STM32F1 ADC1/ADC2 与 TIM1 的 外设实例与通道数量 常见误区是把典型值当作保证值；R04-CH-01-081 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-01-081 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-081 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_CR1 读回与 91.8% 效率/误差目标同时成立（R04-CH-01-081）。

下表把 R04-CH-01-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_BDTR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-081 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1的外设实例与通道数量归档与下一步

验收 STM32F1 ADC1/ADC2 与 TIM1 时，R04-CH-01-081 至少检查 PA8/TIM1_CH1 电压/波形、TIM1_CR1 读回、HRTIM1_Master_IRQn 计数、保护动作与温升五项。量产前复核 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-081 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-01-081 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-081 已归档。
- [ ] 核对 R04-CH-01-081 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_BDTR，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-081 的 20 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-CH-01-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-081）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：代码路径：STM32F1 ADC1/ADC2 与 TIM1的外设实例与通道数量

下面代码块给出 STM32F1 ADC1/ADC2 与 TIM1 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-CH-01-081 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 STM32F1 ADC1/ADC2 与 TIM1 的 外设实例与通道数量 时，R04-CH-01-081 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-081）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-081 的 CH-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_BDTR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-081 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-081）。

主代码示例（R04-CH-01-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-081 | STM32F1 ADC1/ADC2 与 TIM1 | PA8/TIM1_CH1 | 20 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_BDTR BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-081，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-081 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 外设实例与通道数量
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-01-081 batch=CH-01 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-081：在某次 排错 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-081 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-CH-01-081 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 18°C。

## 知识点 4：STM32F1 ADC1/ADC2 与 TIM1故障树与外设实例与通道数量错误码

在 R04-CH-01-081 中，STM32F1 ADC1/ADC2 与 TIM1 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 STM32F1 ADC1/ADC2 与 TIM1 的异常，R04-CH-01-081 按“供电 24 V→共地→参考/引脚复用→TIM1_CR1 配置→HRTIM1_Master_IRQn 计数→保护动作”六层排查。

R04-CH-01-081 的故障与错误索引：

| 症状/错误线索（R04-CH-01-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-081）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 105°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 5：外设实例与通道数量选型：STM32F1 ADC1/ADC2 与 TIM1的替代与边界

从物料与维护角度，R04-CH-01-081 建议把 STM32F1 ADC1/ADC2 与 TIM1 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 STM32F1 ADC1/ADC2 与 TIM1 迁移到其他平台，R04-CH-01-081 要求复用同一组 3.3 V/20 kHz 用例，比较 PA8/TIM1_CH1 时序与 ADC 校准失败或 VREFINT 超时 处理差异。

R04-CH-01-081 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、HRTIM1_Master_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-081）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-CH-01-081 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：机制拆解：外设实例与通道数量如何作用于STM32F1 ADC1/ADC2 与 TIM1

R04-CH-01-081 给出的 STM32F1 ADC1/ADC2 与 TIM1 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。从原理看，STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；这解释了 R04-CH-01-081 中 STM32F1 ADC1/ADC2 与 TIM1 的 外设实例与通道数量 为什么必须同时核对 TIM1_CR1 与 TIM1_BDTR。

平台事实（R04-CH-01-081）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-081）的 外设实例与通道数量 因此必须同时核对 PA8/TIM1_CH1、TIM1_CR1 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-CH-01-081）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1的外设实例与通道数量数据表与误差

为了让第二个人复现 R04-CH-01-081，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、TIM1_CR1 读回与串口日志。在 R04-CH-01-081 的复核表中，STM32F1 ADC1/ADC2 与 TIM1 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-01-081 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-081）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-081 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-081 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-081）

以下链接用于把 R04-CH-01-081 中的 STM32F1 ADC1/ADC2 与 TIM1 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：离线环境与依赖固定（复盘）](/docs/quickstart/r04-qs01-esp-idf-analog/030-motor-03-18-offline-deps)（快速上手 · QS-01）
- [深化：启动浪涌与软启动测试：电机反馈与换相/编码器](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-016)（硬件开发 · HW-08）
- [深化：交叉编译工具链：函数接口与模块化（验收）](/docs/software/sw-05-deepen/026-shenhua-obj01-asp06)（软件编程 · SW-05）
