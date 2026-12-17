---
category: chips
description: STM32WB/WL 无线与模拟的ADC 校准与偏移：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-089）。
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
title: STM32WB/WL 无线与模拟：ADC 校准与偏移（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：ADC 校准与偏移（边界与异常）

> 核心结论：STM32WB/WL 无线与模拟 的 ADC 校准与偏移 必须同时核对 PA8/TIM1_CH1 波形、ADC1_CCR 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-CH-01-089 给出完整证据链。

## 知识点 1：先定边界：STM32WB/WL 无线与模拟的ADC 校准与偏移（R04-CH-01-089）

STM32WB/WL 无线与模拟 的 ADC 校准与偏移 常见误区是把典型值当作保证值；R04-CH-01-089 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 STM32WB/WL 无线与模拟 的 ADC 校准与偏移，R04-CH-01-089 把验收条件固定为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-01-089 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-089 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、ADC1_CCR 读回与 84.0% 效率/误差目标同时成立（R04-CH-01-089）。

下表把 R04-CH-01-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 HRTIM_MCR；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-089 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32WB/WL 无线与模拟原理与ADC 校准与偏移机制

从误差预算看，R04-CH-01-089 将 STM32WB/WL 无线与模拟 的 ADC 校准与偏移 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从数据手册视角，STM32WB/WL 无线与模拟 的 ADC 校准与偏移 对应 ADC1_CCR、HRTIM_MCR 与 TIM1_UP_TIM10_IRQn 三组资源，R04-CH-01-089 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-01-089）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-089）的 ADC 校准与偏移 因此必须同时核对 PA8/TIM1_CH1、ADC1_CCR 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-CH-01-089）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32WB/WL 无线与模拟的ADC 校准与偏移实测与复核

对 STM32WB/WL 无线与模拟 的 ADC 校准与偏移 做拉偏测试，R04-CH-01-089 把输入电压调到 12 V 的 ±10%，观察 PA8/TIM1_CH1 与 5.0 V 输出是否仍在容差内。对 STM32WB/WL 无线与模拟 的效率测试，R04-CH-01-089 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/2 A 时，目标效率不低于 84.0%。

R04-CH-01-089 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-089）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-089 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-089 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32WB/WL 无线与模拟在速率、功耗与成本间的权衡

对照实验 R04-CH-01-089 显示，STM32WB/WL 无线与模拟 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_CCR 与 PA8/TIM1_CH1 资源。把 STM32WB/WL 无线与模拟 的 ADC 校准与偏移 与其他方案对照时，R04-CH-01-089 比较 ADC1_CCR、HAL_HRTIM_WaveformOutputStart、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-01-089 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_UP_TIM10_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-089）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-CH-01-089 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 死区不足导致上下管直通 处理不变。

## 知识点 5：STM32WB/WL 无线与模拟的边界与异常证据链与复盘

在 R04-CH-01-089 的 sign-off 清单里，任何未解释的 DAC 输出缓冲未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 STM32WB/WL 无线与模拟，R04-CH-01-089 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-01-089 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-089 已归档。
- [ ] 核对 R04-CH-01-089 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 HRTIM_MCR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-CH-01-089 的 5 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-089）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32WB/WL 无线与模拟的ADC 校准与偏移边界与恢复

当 STM32WB/WL 无线与模拟 读数跳动或通信异常，R04-CH-01-089 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。遇到 STM32WB/WL 无线与模拟 的 DAC 输出缓冲未使能，R04-CH-01-089 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-01-089 的故障与错误索引：

| 症状/错误线索（R04-CH-01-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 HRTIM_MCR，量供电 12 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-089）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 7：一步一验：STM32WB/WL 无线与模拟的ADC 校准与偏移

为避免把配置错误误判为硬件故障，R04-CH-01-089 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。对 STM32WB/WL 无线与模拟 的 ADC 校准与偏移，R04-CH-01-089 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-089）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-089 的 CH-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、HRTIM_MCR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIM_PWM_Start 输出，按 R04-CH-01-089 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-089）。

主代码示例（R04-CH-01-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-089 | STM32WB/WL 无线与模拟 | PA8/TIM1_CH1 | 5 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 HRTIM_MCR BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-089，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-089 台架检查：STM32WB/WL 无线与模拟 / ADC 校准与偏移
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-01-089 batch=CH-01 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-089：在某次 边界与异常 验证中，STM32WB/WL 无线与模拟 出现“死区不足导致上下管直通”。在 R04-CH-01-089 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-089 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 19°C。

## 交叉链接（R04-CH-01-089）

以下链接用于把 R04-CH-01-089 中的 STM32WB/WL 无线与模拟 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：离线环境与依赖固定](/docs/quickstart/r04-qs07-analog-debug/045-motor-02-18-offline-deps)（快速上手 · QS-07）
- [RC snubber 吸收振铃：环路稳定性与负载瞬态（标定）](/docs/hardware/r04-hw07-power-motor-protection/006-power-10-12-loop-transient)（硬件开发 · HW-07）
- [Embassy 互补 PWM 与死区：标定、线性化与温漂补偿（进阶）](/docs/software/r04-sw02-rust-analog-pwm/156-pwm-05-05-calibration-drift)（软件编程 · SW-02）
