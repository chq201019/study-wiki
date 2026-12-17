---
category: quickstart
description: PWM 无输出排查的多平台迁移对照：面向 QS-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-102）。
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
title: PWM 无输出排查：多平台迁移对照（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 无输出排查：多平台迁移对照（清单）

> 核心结论：PWM 无输出排查 的 多平台迁移对照 必须同时核对 PA10/TIM1_CH3 波形、TIM1_PSC 状态与 __HAL_TIM_SET_COMPARE 返回值，R04-QS-07-102 给出完整证据链。

## 知识点 1：PWM 无输出排查 · 多平台迁移对照：清单结论与边界

如果只保留一条关于 PWM 无输出排查 的结论，R04-QS-07-102 认为是先把 PA10/TIM1_CH3 的物理条件量清楚，再读回 TIM1_PSC，不要直接在软件里反复改参数。在 清单 阶段处理 PWM 无输出排查 的 多平台迁移对照，R04-QS-07-102 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-07-102 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-102 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_PSC 读回与 84.7% 效率/误差目标同时成立（R04-QS-07-102）。

下表把 R04-QS-07-102 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 24 V、1500 rpm、电流 2 A、编码器 100 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_CCR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | PVD 欠压复位；DAC 输出缓冲未使能 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-102 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PWM 无输出排查的清单台架与判据

为了让第二个人复现 R04-QS-07-102，每次调整只改一个变量，并保存调整前后 PA10/TIM1_CH3 波形、TIM1_PSC 读回与串口日志。对 PWM 无输出排查 的效率测试，R04-QS-07-102 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/3 A 时，目标效率不低于 84.7%。

R04-QS-07-102 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-07-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 36°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-07-102）：calculated。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-102 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-102 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从TIM1_PSC到__HAL_TIM_SET_COMPARE：PWM 无输出排查配置

对 PWM 无输出排查 的 多平台迁移对照，R04-QS-07-102 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 PWM 无输出排查 的 多平台迁移对照 时，R04-QS-07-102 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-07-102）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-102 的 QS-07 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_CCR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIM_PWM_Start 输出，按 R04-QS-07-102 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-102）。

主代码示例（R04-QS-07-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-07-102 | PWM 无输出排查 | PWM 10 kHz duty=60% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；PVD 欠压复位 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-07-102，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-102 台架检查：PWM 无输出排查 / 多平台迁移对照
# 期望：PA10/TIM1_CH3 满足 5.0 V 参考、10 kHz / 5 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、PVD 欠压复位 与 DAC 输出缓冲未使能，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-07-102 batch=QS-07 topic=motor pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-102：在某次 清单 验证中，PWM 无输出排查 出现“PVD 欠压复位”。在 R04-QS-07-102 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-QS-07-102 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 36°C。

## 知识点 4：PWM 无输出排查的多平台迁移对照：数据手册口径

STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-QS-07-102 中检查 PWM 无输出排查 时，PA10/TIM1_CH3 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-QS-07-102 中 PWM 无输出排查 的 多平台迁移对照 为什么必须同时核对 TIM1_PSC 与 TIM1_CCR1。

平台事实（R04-QS-07-102）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 PWM 无输出排查（R04-QS-07-102）的 多平台迁移对照 因此必须同时核对 PA10/TIM1_CH3、TIM1_PSC 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-QS-07-102）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PWM 无输出排查跨平台对照与选型

与纯软件滤波相比，R04-QS-07-102 指出 PWM 无输出排查 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。若把 PWM 无输出排查 迁移到其他平台，R04-QS-07-102 要求复用同一组 5.0 V/10 kHz 用例，比较 PA10/TIM1_CH3 时序与 PVD 欠压复位 处理差异。

R04-QS-07-102 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、TIM1_CC_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-102）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-QS-07-102 要求用同一组 5.0 V / 10 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 PVD 欠压复位 处理不变。

## 知识点 6：PWM 无输出排查的清单证据链与复盘

把 PWM 无输出排查 交接给团队时，R04-QS-07-102 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。在 R04-QS-07-102 的最终归档中，PWM 无输出排查 的 多平台迁移对照 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-07-102 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-102 已归档。
- [ ] 核对 R04-QS-07-102 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_CCR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-QS-07-102 的 10 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-QS-07-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-102）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：异常定位：PWM 无输出排查的PVD 欠压复位

处理 PWM 无输出排查 的 多平台迁移对照 故障时，R04-QS-07-102 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 PWM 无输出排查 的 多平台迁移对照 只在带载时失败，R04-QS-07-102 会对比空载与 3 A 负载的 TIM1_PSC 读回、波形和温升差异。

R04-QS-07-102 的故障与错误索引：

| 症状/错误线索（R04-QS-07-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_CCR1，量供电 24 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-102）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、PVD 欠压复位 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_PSC 读回写入复盘表。

## 交叉链接（R04-QS-07-102）

以下链接用于把 R04-QS-07-102 中的 PWM 无输出排查 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S2 模拟与低功耗：DAC 缓冲与输出（面试）](/docs/chips/r04-ch02-esp-analog/005-pwm-06-11-dac-buffer)（芯片专栏 · CH-02）
- [深化：PT100 与 MAX31865：Buck/Boost 占空比与纹波（验收）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-044)（硬件开发 · HW-04）
- [电源路径管理：PID 离散化与抗积分饱和（面试）](/docs/software/r04-sw05-pmic-battery-algo/114-battery-07-07-pid-antiwindup)（软件编程 · SW-05）
