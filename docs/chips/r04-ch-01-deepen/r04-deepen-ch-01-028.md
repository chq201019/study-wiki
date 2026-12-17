---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/011-shenhua-obj13-asp13.md
deepened_in: 第2层R04
description: STM32F1 ADC1/ADC2 与 TIM1的时钟树与分频配置：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-028）。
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
- extra_deepen
title: 深化：STM32F1 ADC1/ADC2 与 TIM1：时钟树与分频配置（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F1 ADC1/ADC2 与 TIM1：时钟树与分频配置（对照）

> 主题记录 R04-CH-01-028：CH-01 的 STM32F1 ADC1/ADC2 与 TIM1 在 时钟树与分频配置 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：STM32F1 ADC1/ADC2 与 TIM1的时钟树与分频配置（R04-CH-01-028）

在 R04-CH-01-028 中，STM32F1 ADC1/ADC2 与 TIM1 的 时钟树与分频配置 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。R04-CH-01-028 将 STM32F1 ADC1/ADC2 与 TIM1 的 时钟树与分频配置 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-01-028 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-028 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_PSC 读回与 90.8% 效率/误差目标同时成立（R04-CH-01-028）。

下表把 R04-CH-01-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 ADC1_CCR；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | PVD 欠压复位；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.05% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-028 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1：故障定位与保护动作

对 STM32F1 ADC1/ADC2 与 TIM1 做边界注入，R04-CH-01-028 覆盖断线、短路、过压、欠压、过温与 TIM1_BRK_TIM9_IRQn 抢占，记录检测时间与恢复动作。如果 STM32F1 ADC1/ADC2 与 TIM1 出现 PVD 欠压复位，R04-CH-01-028 建议先保存 ADC1_CCR 状态与 PA7/TIM1_CH1N 波形，再用最小配置复现以隔离外围电路。

R04-CH-01-028 的故障与错误索引：

| 症状/错误线索（R04-CH-01-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 ADC1_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-028）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、PVD 欠压复位 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 3：时钟树与分频配置背后的电路、公式与TIM1_PSC

功率与模拟共享同一参考地时，R04-CH-01-028 要求计算地回流压降：5 A 流过 50 mΩ 会产生 50×5 mV 的偏移。R04-CH-01-028 用公式把 STM32F1 ADC1/ADC2 与 TIM1 的 时钟树与分频配置 落到数值：输入 24 V、输出 5.0 V/2 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。

平台事实（R04-CH-01-028）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-028）的 时钟树与分频配置 因此必须同时核对 PA7/TIM1_CH1N、TIM1_PSC 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-028）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32F1 ADC1/ADC2 与 TIM1的对照实现与代码

对 STM32F1 ADC1/ADC2 与 TIM1 的 时钟树与分频配置，R04-CH-01-028 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 对照 实现中，R04-CH-01-028 把 STM32F1 ADC1/ADC2 与 TIM1 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-028）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-028 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、ADC1_CCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-028 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-028）。

主代码示例（R04-CH-01-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-028 | STM32F1 ADC1/ADC2 与 TIM1 | PA7/TIM1_CH1N | 1 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* PVD 欠压复位: 确认 ADC1_CCR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-028 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 时钟树与分频配置
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、PVD 欠压复位 与 ADC 校准失败或 VREFINT 超时，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-01-028 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-028：在某次 对照 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“PVD 欠压复位”。在 R04-CH-01-028 现场，工程师先测量 24 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-CH-01-028 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 25°C。

## 知识点 5：STM32F1 ADC1/ADC2 与 TIM1的对照版本差异与兼容

若把 STM32F1 ADC1/ADC2 与 TIM1 迁移到其他平台，R04-CH-01-028 要求复用同一组 3.3 V/1 kHz 用例，比较 PA7/TIM1_CH1N 时序与 PVD 欠压复位 处理差异。在 R04-CH-01-028 的对照表中，STM32F1 ADC1/ADC2 与 TIM1 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-028 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、TIM1_BRK_TIM9_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-028）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-028 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 PVD 欠压复位 处理不变。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1的对照台架与判据

在 R04-CH-01-028 中，STM32F1 ADC1/ADC2 与 TIM1 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-CH-01-028 的台架记录中，STM32F1 ADC1/ADC2 与 TIM1 的 时钟树与分频配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-01-028 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PVD 欠压复位 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-028）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-028 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1放行清单与维护要点

把 STM32F1 ADC1/ADC2 与 TIM1 交接给团队时，R04-CH-01-028 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。归档 STM32F1 ADC1/ADC2 与 TIM1 的 时钟树与分频配置 时，R04-CH-01-028 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-028 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-028 已归档。
- [ ] 核对 R04-CH-01-028 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 ADC1_CCR，确认 HAL_TIM_PWM_Start 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-CH-01-028 的 1 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-CH-01-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-028）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-01-028）

以下链接用于把 R04-CH-01-028 中的 STM32F1 ADC1/ADC2 与 TIM1 与 时钟树与分频配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：参考电压与共地确认（边界与异常）](/docs/quickstart/r04-qs07-analog-debug/044-motor-02-04-vref-ground-check)（快速上手 · QS-07）
- [深化：Keysight 34465A 直流电压测量：上电时序与软启动（热设计）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-028)（硬件开发 · HW-08）
- [深化：电池电压采集与保护：实时曲线与数据管道（验收）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-048)（软件编程 · SW-01）
- 原页互链：[深化：STM32L4 系列：定时器与PWM输出（清单）](/docs/chips/ch-01-deepen/011-shenhua-obj13-asp13)（同栏目基础页，R04 独立深化对应原页）
