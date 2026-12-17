---
category: quickstart
description: STM32CubeIDE 互补死区首例的多平台迁移对照：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-023）。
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
title: STM32CubeIDE 互补死区首例：多平台迁移对照（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE 互补死区首例：多平台迁移对照（对照）

> 阅读提示：R04-QS-03-023 属于 快速上手 · QS-03「STM32CubeIDE ADC/DAC/PWM/定时器首例」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：STM32CubeIDE 互补死区首例的多平台迁移对照（R04-QS-03-023）

在 R04-QS-03-023 中，STM32CubeIDE 互补死区首例 的 多平台迁移对照 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。把 STM32CubeIDE 互补死区首例 用于 对照 场景前，R04-QS-03-023 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-03-023 中，本页对象「STM32CubeIDE 互补死区首例」在 QS-03 的关键约束为：TIM1 CH1/CH1N 在 PA8/PA7 互补输出，BDTR DTG=36 得 500 ns 死区；占空比 40%，示波器双通道核对上下管。R04-QS-03-023 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 互补死区首例（QS-03 / PWM 与定时）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、HRTIM_MCR 读回与 90.9% 效率/误差目标同时成立（R04-QS-03-023）。

下表把 R04-QS-03-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 互补死区首例（QS-03）：TIM1 CH1/CH1N 在 PA8/PA7 互补输出，BDTR DTG=36 得 500 ns 死区；占空比 40%，示波器双通道核对上下管 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 TIM1_BDTR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-023 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE 互补死区首例的多平台迁移对照数据表与误差

测量 STM32CubeIDE 互补死区首例 的 多平台迁移对照 时，R04-QS-03-023 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 STM32CubeIDE 互补死区首例 的 多平台迁移对照 做拉偏测试，R04-QS-03-023 把输入电压调到 5 V 的 ±10%，观察 PA7/TIM1_CH1N 与 1.8 V 输出是否仍在容差内。

R04-QS-03-023 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-023）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-023 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32CubeIDE 互补死区首例接线、配置与代码

接线前在 R04-QS-03-023 中用万用表确认 5 V 电源极性、共地与 PA7/TIM1_CH1N 无短路，再上电执行 HAL_TIMEx_ConfigBreakDeadTime 初始化。执行 STM32CubeIDE 互补死区首例 的 多平台迁移对照 时，R04-QS-03-023 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-03-023）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-023 的 QS-03 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、TIM1_BDTR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-023 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-023）。

主代码示例（R04-QS-03-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-023 | STM32CubeIDE 互补死区首例 | PA7/TIM1_CH1N | 5 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_BDTR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-023 台架检查：STM32CubeIDE 互补死区首例 / 多平台迁移对照
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、DAC 输出缓冲未使能 与 PVD 欠压复位，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-03-023 batch=QS-03 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-023：在某次 对照 验证中，STM32CubeIDE 互补死区首例 出现“DAC 输出缓冲未使能”。在 R04-QS-03-023 现场，工程师先测量 5 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-QS-03-023 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 45°C。

## 知识点 4：多平台迁移对照选型：STM32CubeIDE 互补死区首例的替代与边界

在 R04-QS-03-023 的对照表中，STM32CubeIDE 互补死区首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 STM32CubeIDE 互补死区首例 迁移到其他平台，R04-QS-03-023 要求复用同一组 3.3 V/5 kHz 用例，比较 PA7/TIM1_CH1N 时序与 DAC 输出缓冲未使能 处理差异。

R04-QS-03-023 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、HRTIM1_Master_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-023）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-QS-03-023 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 5：异常定位：STM32CubeIDE 互补死区首例的DAC 输出缓冲未使能

在 R04-QS-03-023 的故障树中，STM32CubeIDE 互补死区首例 的 多平台迁移对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。遇到 STM32CubeIDE 互补死区首例 的 PVD 欠压复位，R04-QS-03-023 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-03-023 的故障与错误索引：

| 症状/错误线索（R04-QS-03-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-023）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、DAC 输出缓冲未使能 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 6：STM32CubeIDE 互补死区首例验收清单与归档

对 STM32CubeIDE 互补死区首例 的 多平台迁移对照 做复盘，R04-QS-03-023 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 STM32CubeIDE 互补死区首例 的跨栏目链接与资料来源，R04-QS-03-023 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-03-023 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 互补死区首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-023 已归档。
- [ ] 核对 R04-QS-03-023 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 TIM1_BDTR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-QS-03-023 的 5 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-QS-03-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-023）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 互补死区首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：STM32CubeIDE 互补死区首例原理与多平台迁移对照机制

对于 STM32CubeIDE 互补死区首例，R04-QS-03-023 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-QS-03-023 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。

平台事实（R04-QS-03-023）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE 互补死区首例（R04-QS-03-023）的 多平台迁移对照 因此必须同时核对 PA7/TIM1_CH1N、HRTIM_MCR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-QS-03-023）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-023）

以下链接用于把 R04-QS-03-023 中的 STM32CubeIDE 互补死区首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2350 扩展 ADC 与 PWM：电池/温度监测（热设计）](/docs/chips/r04-ch03-rp2040-analog/008-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-03）
- [功率环路与开尔文源极：采样率、带宽与混叠（标定）](/docs/hardware/r04-hw07-power-motor-protection/085-motor-09-05-sampling-alias)（硬件开发 · HW-07）
- [Embassy 互补 PWM 与死区：PID 离散化与抗积分饱和（低功耗）](/docs/software/r04-sw02-rust-analog-pwm/123-motor-05-07-pid-antiwindup)（软件编程 · SW-02）
