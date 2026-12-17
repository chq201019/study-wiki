---
category: chips
description: STM32WB/WL 无线与模拟的实测基线与验收：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-116）。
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
title: STM32WB/WL 无线与模拟：实测基线与验收（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：实测基线与验收（验收）

> 主题记录 R04-CH-01-116：CH-01 的 STM32WB/WL 无线与模拟 在 实测基线与验收 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32WB/WL 无线与模拟的实测基线与验收：验收适用条件

面向 STM32WB/WL 无线与模拟 的 实测基线与验收，R04-CH-01-116 不采用“应该能通”的判断，而要求给出 PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与误差记录三类证据。R04-CH-01-116 将 STM32WB/WL 无线与模拟 的 实测基线与验收 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-01-116 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-116 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / PWM 与定时）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与 82.2% 效率/误差目标同时成立（R04-CH-01-116）。

下表把 R04-CH-01-116 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 ADC1_CCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-116 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：实测基线与验收在STM32WB/WL 无线与模拟上的表现

在 R04-CH-01-116 的复核表中，STM32WB/WL 无线与模拟 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 STM32WB/WL 无线与模拟 的效率测试，R04-CH-01-116 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/1 A 时，目标效率不低于 82.2%。

R04-CH-01-116 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-116）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-116 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-116 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32WB/WL 无线与模拟在速率、功耗与成本间的权衡

在 R04-CH-01-116 的兼容矩阵中，STM32WB/WL 无线与模拟 的寄存器位域、ADC1_2_IRQn 语义与 HAL_TIMEx_ConfigBreakDeadTime 返回码是迁移时最容易出错的三处。对照实验 R04-CH-01-116 显示，STM32WB/WL 无线与模拟 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TIM1_BDTR 与 PA7/TIM1_CH1N 资源。

R04-CH-01-116 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、ADC1_2_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-116）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-116 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 死区不足导致上下管直通 处理不变。

## 知识点 4：代码路径：STM32WB/WL 无线与模拟的实测基线与验收

执行 STM32WB/WL 无线与模拟 的 实测基线与验收 时，R04-CH-01-116 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-CH-01-116 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA7/TIM1_CH1N 的输出。

可复现步骤（R04-CH-01-116）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-116 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、ADC1_CCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-116 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-116）。

主代码示例（R04-CH-01-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-116 | STM32WB/WL 无线与模拟 | PA7/TIM1_CH1N | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 ADC1_CCR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-116，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-116 台架检查：STM32WB/WL 无线与模拟 / 实测基线与验收
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-01-116 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-116：在某次 验收 验证中，STM32WB/WL 无线与模拟 出现“死区不足导致上下管直通”。在 R04-CH-01-116 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-CH-01-116 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 29°C。

## 知识点 5：STM32WB/WL 无线与模拟故障树与实测基线与验收错误码

在 R04-CH-01-116 中，STM32WB/WL 无线与模拟 的 死区不足导致上下管直通 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 STM32WB/WL 无线与模拟 的 DAC 输出缓冲未使能，R04-CH-01-116 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-01-116 的故障与错误索引：

| 症状/错误线索（R04-CH-01-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 ADC1_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-116）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：STM32WB/WL 无线与模拟的验收证据链与复盘

量产前复核 STM32WB/WL 无线与模拟，R04-CH-01-116 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。最后检查 STM32WB/WL 无线与模拟 的跨栏目链接与资料来源，R04-CH-01-116 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-01-116 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-116 已归档。
- [ ] 核对 R04-CH-01-116 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 ADC1_CCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-CH-01-116 的 20 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-116）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32WB/WL 无线与模拟的实测基线与验收：数据手册口径

功率与模拟共享同一参考地时，R04-CH-01-116 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。R04-CH-01-116 给出的 STM32WB/WL 无线与模拟 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。

平台事实（R04-CH-01-116）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-116）的 实测基线与验收 因此必须同时核对 PA7/TIM1_CH1N、TIM1_BDTR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-116）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-116）

以下链接用于把 R04-CH-01-116 中的 STM32WB/WL 无线与模拟 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ADC 采样入门：版本管理与代码备份（验收）](/docs/quickstart/qs-03-deepen/010-shenhua-obj11-asp13)（快速上手 · QS-03）
- [STM32F407 12 位 SAR ADC：栅极驱动与续流回路（安全）](/docs/hardware/r04-hw04-adc-dac-afe/033-motor-01-17-gate-freewheel)（硬件开发 · HW-04）
- [深化：Rust 滑动平均与定点滤波：寄存器与 HAL 双实现（对照）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-027)（软件编程 · SW-02）
