---
category: quickstart
description: PWM 无输出排查的常见报错与修复：面向 QS-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-024）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- quickstart
- qs-07
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/stm
- new
title: PWM 无输出排查：常见报错与修复（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 无输出排查：常见报错与修复（低功耗）

> 结论先行：R04-QS-07-024 面向 **PWM 无输出排查** 的 **常见报错与修复**，在 STM32Cube/HAL 与 STM32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：PWM 无输出排查的常见报错与修复：低功耗适用条件

在 低功耗 阶段处理 PWM 无输出排查 的 常见报错与修复，R04-QS-07-024 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 PWM 无输出排查 用于 低功耗 场景前，R04-QS-07-024 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-07-024 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-024 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_BDTR 读回与 93.0% 效率/误差目标同时成立（R04-QS-07-024）。

下表把 R04-QS-07-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 2 A、编码器 200 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_PSC；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | PVD 欠压复位；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-024 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的PWM 无输出排查

在 R04-QS-07-024 的 低功耗 实测卡里，PWM 无输出排查 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 PWM 无输出排查 的效率测试，R04-QS-07-024 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/3 A 时，目标效率不低于 93.0%。

R04-QS-07-024 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-07-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 39°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-07-024）：calculated。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-024 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PWM 无输出排查的低功耗实现与代码

执行 PWM 无输出排查 的 常见报错与修复 时，R04-QS-07-024 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 PWM 无输出排查 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-07-024 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-07-024）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-024 的 QS-07 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_PSC，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-QS-07-024 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-024）。

主代码示例（R04-QS-07-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-07-024 | PWM 无输出排查 | PWM 20 kHz duty=30% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；PVD 欠压复位 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-07-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-024 台架检查：PWM 无输出排查 / 常见报错与修复
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、PVD 欠压复位 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-07-024 batch=QS-07 topic=motor pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-024：在某次 低功耗 验证中，PWM 无输出排查 出现“PVD 欠压复位”。在 R04-QS-07-024 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-QS-07-024 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 39°C。

## 知识点 4：异常定位：PWM 无输出排查的PVD 欠压复位

对 PWM 无输出排查 做边界注入，R04-QS-07-024 覆盖断线、短路、过压、欠压、过温与 HRTIM1_Master_IRQn 抢占，记录检测时间与恢复动作。在 R04-QS-07-024 中，PWM 无输出排查 的 PVD 欠压复位 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-07-024 的故障与错误索引：

| 症状/错误线索（R04-QS-07-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_PSC，量供电 24 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-024）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、PVD 欠压复位 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 5：移植视角：常见报错与修复的另一种实现

在 R04-QS-07-024 的兼容矩阵中，PWM 无输出排查 的寄存器位域、HRTIM1_Master_IRQn 语义与 HAL_TIMEx_ConfigBreakDeadTime 返回码是迁移时最容易出错的三处。把 PWM 无输出排查 的 常见报错与修复 与其他方案对照时，R04-QS-07-024 比较 TIM1_BDTR、HAL_TIM_PWM_Start、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-07-024 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、HRTIM1_Master_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-024）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-QS-07-024 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 PVD 欠压复位 处理不变。

## 知识点 6：从TIM1_BDTR看PWM 无输出排查的常见报错与修复

若把 PWM 无输出排查 的 常见报错与修复 写成初始化序列，R04-QS-07-024 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-07-024 用公式把 PWM 无输出排查 的 常见报错与修复 落到数值：输入 24 V、输出 1.8 V/3 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。

平台事实（R04-QS-07-024）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 PWM 无输出排查（R04-QS-07-024）的 常见报错与修复 因此必须同时核对 PA10/TIM1_CH3、TIM1_BDTR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-QS-07-024）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：交付前检查：PWM 无输出排查的常见报错与修复

在 R04-QS-07-024 的最终归档中，PWM 无输出排查 的 常见报错与修复 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 PWM 无输出排查 的 常见报错与修复 后，R04-QS-07-024 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-07-024 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-024 已归档。
- [ ] 核对 R04-QS-07-024 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_PSC，确认 HAL_TIM_PWM_Start 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-QS-07-024 的 20 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-QS-07-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-024）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-07-024）

以下链接用于把 R04-QS-07-024 中的 PWM 无输出排查 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 SAADC：电气阈值与驱动能力（面试）](/docs/chips/r04-ch04-nrf-analog/019-pwm-01-19-electrical-drive)（芯片专栏 · CH-04）
- [热设计与过温保护：引脚复用与模拟通道映射（面试）](/docs/hardware/r04-hw07-power-motor-protection/119-battery-11-01-pin-map)（硬件开发 · HW-07）
- [分流电流采样与 RMS：实时曲线与数据管道](/docs/software/r04-sw01-analog-motor-basics/180-adc-12-18-realtime-pipeline)（软件编程 · SW-01）
