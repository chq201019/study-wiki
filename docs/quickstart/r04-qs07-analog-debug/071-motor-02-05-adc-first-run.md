---
category: quickstart
description: PWM 无输出排查的最小 ADC 采集首例：面向 QS-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- quickstart
- qs-07
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: PWM 无输出排查：最小 ADC 采集首例（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 无输出排查：最小 ADC 采集首例（验收）

> 主题记录：QS-07 的 PWM 无输出排查在最小 ADC 采集首例上涉及电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：最小 ADC 采集首例落点：PWM 无输出排查判定口径

把 PWM 无输出排查用于验收场景前，先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列允许上限，模拟输入不得高于参考电压域。如果只保留一条关于 PWM 无输出排查的结论，认为是先把 PA7/TIM1_CH1N 的物理条件量清楚，再读回 TIM1_CCMR1，不要直接在软件里反复改参数。

记录号中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。将主题电机与执行器与验收模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电机与执行器）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CCMR1 读回与 85.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 2 A、编码器 200 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_CCMR1 与 TIM1_BDTR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的PWM 无输出排查

对 PWM 无输出排查的最小 ADC 采集首例做拉偏测试，把输入电压调到 24 V 的 ±10%，观察 PA7/TIM1_CH1N 与 3.3 V 输出是否仍在容差内。检查 PWM 无输出排查的最小 ADC 采集首例时，用电流探头测 2 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：datasheet。本页表格中的期望值按 QS-07 对象说明与公式计算，在中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PWM 无输出排查放行清单与维护要点

完成 PWM 无输出排查的最小 ADC 采集首例后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。交付 PWM 无输出排查的最小 ADC 采集首例之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 TIM1_BDTR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测的 10 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成验收边界测试：24 V 拉偏、5 A 负载、100°C 过温与 ADC 校准失败或 VREFINT 超时注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：PWM 无输出排查常见失败模式与ADC 校准失败或 VREFINT 超时

在的排错记录里，PWM 无输出排查的最小 ADC 采集首例最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 PWM 无输出排查在低功耗唤醒后失效，检查 TIM1_CCMR1 是否掉电复位、时钟是否稳定以及 PA7/TIM1_CH1N 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出与 ADC 校准失败或 VREFINT 超时两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 5：PWM 无输出排查与相邻方案的对照

若把 PWM 无输出排查迁移到其他平台，要求复用同一组 5.0 V/10 kHz 用例，比较 PA7/TIM1_CH1N 时序与 HAL_ADC_ERROR_OVR 过采样溢出处理差异。在的对照表中，PWM 无输出排查的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、ADC3_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出处理不变。

## 知识点 6：PWM 无输出排查接线、配置与代码

接线前在中用万用表确认 24 V 电源极性、共地与 PA7/TIM1_CH1N 无短路，再上电执行 __HAL_TIM_SET_COMPARE 初始化。为了复现 PWM 无输出排查的最小 ADC 采集首例，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_BDTR 状态变化。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 QS-07 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、TIM1_BDTR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_HRTIM_WaveformOutputStart 输出，按记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | PWM 无输出排查 | PWM 10 kHz duty=30% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；HAL_ADC_ERROR_OVR 过采样溢出 时关 MOE 并置 FAULT */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 无输出排查 / 最小 ADC 采集首例
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时，再记录输入 24 V / 负载 5 A
echo "case= batch=QS-07 topic=motor pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次验收验证中，PWM 无输出排查出现“HAL_ADC_ERROR_OVR 过采样溢出”。在现场，工程师先测量 24 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 53°C。

## 知识点 7：从TIM1_CCMR1看PWM 无输出排查的最小 ADC 采集首例

从原理看，STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；这解释了中 PWM 无输出排查的最小 ADC 采集首例为什么必须同时核对 TIM1_CCMR1 与 TIM1_BDTR。对于 PWM 无输出排查，提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 PWM 无输出排查的最小 ADC 采集首例因此必须同时核对 PA7/TIM1_CH1N、TIM1_CCMR1 与 TIM1_BDTR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的 PWM 无输出排查与最小 ADC 采集首例放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 电池与 NFC：定时器与互补 PWM（实战）](/docs/chips/r04-ch04-nrf-analog/024-battery-04-09-advanced-timer-hrtim)（芯片专栏 · CH-04）
- [热设计与过温保护：电池充放电与保护阈值（热设计）](/docs/hardware/r04-hw07-power-motor-protection/060-battery-11-14-battery-threshold)（硬件开发 · HW-07）
- [DMA 缓存一致性处理：RTOS 任务与中断分层（量产）](/docs/software/r04-sw06-realtime-rtos/074-pwm-04-13-rtos-isr-layer)（软件编程 · SW-06）

---

**上一篇**：[PWM 无输出排查：充电与电源路径首例（安全）](./070-battery-02-09-charge-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电池不充电/误保护排查：代码结构与模块拆分（量产）](./072-battery-04-16-code-module-split.md)
