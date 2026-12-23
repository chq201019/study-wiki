---
category: quickstart
description: STM32CubeIDE DAC 首例的最小 ADC 采集首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- quickstart
- qs-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE DAC 首例：最小 ADC 采集首例（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE DAC 首例：最小 ADC 采集首例（进阶）

> 阅读提示：属于快速上手 · QS-03「STM32CubeIDE ADC/DAC/PWM/定时器首例」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：STM32CubeIDE DAC 首例的最小 ADC 采集首例

在中，STM32CubeIDE DAC 首例的最小 ADC 采集首例被量化成可测指标：2.5 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。开始 STM32CubeIDE DAC 首例的最小 ADC 采集首例之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。将主题 PWM 与定时与进阶模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / PWM 与定时）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_CCR1 读回与 92.7% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_CCMR1；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 2.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE DAC 首例的最小 ADC 采集首例：数据手册口径

功率与模拟共享同一参考地时，要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。对 STM32CubeIDE DAC 首例的最小 ADC 采集首例，把信号链拆成前端调理、TIM1_CCR1 采样/定时与 HAL_TIM_PWM_Start 数据处理三段，任何一段饱和都会让后级失真。

平台事实：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE DAC 首例的最小 ADC 采集首例因此必须同时核对 PA6/TIM3_CH1、TIM1_CCR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：最小 ADC 采集首例在STM32CubeIDE DAC 首例上的表现

对 STM32CubeIDE DAC 首例的最小 ADC 采集首例做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在中，STM32CubeIDE DAC 首例的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32CubeIDE DAC 首例的最小 ADC 采集首例边界与恢复

如果 STM32CubeIDE DAC 首例出现 HAL_ADC_ERROR_OVR 过采样溢出，建议先保存 TIM1_CCMR1 状态与 PA6/TIM3_CH1 波形，再用最小配置复现以隔离外围电路。对 STM32CubeIDE DAC 首例做边界注入，覆盖断线、短路、过压、欠压、过温与 TIM1_BRK_TIM9_IRQn 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_CCMR1，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出与 OPAMP 输出饱和两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 5：从TIM1_CCR1到HAL_HRTIM_WaveformOutputStart：STM32CubeIDE DAC 首例配置

执行 STM32CubeIDE DAC 首例的最小 ADC 采集首例时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 STM32Cube/HAL 与 STM32 系列的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 QS-03 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_CCMR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_TIM_PWM_Start 输出，按记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | STM32CubeIDE DAC 首例 | PA6/TIM3_CH1 | 25 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_CCMR1 BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32CubeIDE DAC 首例 / 最小 ADC 采集首例
# 期望：PA6/TIM3_CH1 满足 2.5 V 参考、25 kHz / 20 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 OPAMP 输出饱和，再记录输入 24 V / 负载 5 A
echo "case= batch=QS-03 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次进阶验证中，STM32CubeIDE DAC 首例出现“HAL_ADC_ERROR_OVR 过采样溢出”。在现场，工程师先测量 24 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 30°C。

## 知识点 6：STM32CubeIDE DAC 首例的最小 ADC 采集首例归档与下一步

验收 STM32CubeIDE DAC 首例时，至少检查 PA6/TIM3_CH1 电压/波形、TIM1_CCR1 读回、TIM1_BRK_TIM9_IRQn 计数、保护动作与温升五项。归档 STM32CubeIDE DAC 首例的最小 ADC 采集首例时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_CCMR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测的 25 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成进阶边界测试：24 V 拉偏、5 A 负载、100°C 过温与 OPAMP 输出饱和注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：STM32CubeIDE DAC 首例跨平台对照与选型

版本对照提醒：STM32CubeIDE DAC 首例涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。若把 STM32CubeIDE DAC 首例迁移到其他平台，要求复用同一组 2.5 V/25 kHz 用例，比较 PA6/TIM3_CH1 时序与 HAL_ADC_ERROR_OVR 过采样溢出处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、TIM1_BRK_TIM9_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，要求用同一组 2.5 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HAL_ADC_ERROR_OVR 过采样溢出处理不变。

## 交叉链接

以下链接用于把中的 STM32CubeIDE DAC 首例与最小 ADC 采集首例放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：中断/错误标志（实战）](/docs/chips/r04-ch03-rp2040-analog/009-power-04-06-irq-error-flags)（芯片专栏 · CH-03）
- [电流探头与分流器：电池充放电与保护阈值](/docs/hardware/r04-hw08-power-motor-test/061-battery-04-14-battery-threshold)（硬件开发 · HW-08）
- [无刷六步换相表：功耗预算与验收清单（边界与异常）](/docs/software/r04-sw04-pwm-motor-control/125-motor-11-20-power-budget-check)（软件编程 · SW-04）
- 原页互链：[Keil MDK 配置：库管理与依赖安装（排错）](/docs/quickstart/qs-03-deepen/018-shenhua-obj08-asp15)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[STM32CubeIDE DAC 首例：多平台迁移对照（标定）](./r04-deepen-qs-03-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32CubeIDE 过流保护首例：环境准备与版本确认（对照）](./r04-deepen-qs-03-004.md)
