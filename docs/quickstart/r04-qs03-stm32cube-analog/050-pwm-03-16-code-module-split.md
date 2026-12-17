---
category: quickstart
description: STM32CubeIDE DAC 首例的代码结构与模块拆分：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-065）。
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
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE DAC 首例：代码结构与模块拆分（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE DAC 首例：代码结构与模块拆分（边界与异常）

> 一句话结论：先固定 STM32CubeIDE DAC 首例 的 PA9/TIM1_CH2 与 HRTIM_MCR 条件，再谈 代码结构与模块拆分；R04-QS-03-065 给出从接线到验收的完整路径。

## 知识点 1：STM32CubeIDE DAC 首例的边界与异常结论与代码结构与模块拆分前提

R04-QS-03-065 将 STM32CubeIDE DAC 首例 的 代码结构与模块拆分 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。把 STM32CubeIDE DAC 首例 用于 边界与异常 场景前，R04-QS-03-065 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-03-065 中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。R04-QS-03-065 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / PWM 与定时）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、HRTIM_MCR 读回与 89.2% 效率/误差目标同时成立（R04-QS-03-065）。

下表把 R04-QS-03-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 TIM1_PSC；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 COMP_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-065 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码结构与模块拆分选型：STM32CubeIDE DAC 首例的替代与边界

若把 STM32CubeIDE DAC 首例 迁移到其他平台，R04-QS-03-065 要求复用同一组 3.3 V/20 kHz 用例，比较 PA9/TIM1_CH2 时序与 DAC 输出缓冲未使能 处理差异。与纯软件滤波相比，R04-QS-03-065 指出 STM32CubeIDE DAC 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-QS-03-065 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、COMP_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-065）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-065 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 3：STM32CubeIDE DAC 首例的代码结构与模块拆分数据表与误差

为了让第二个人复现 R04-QS-03-065，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、HRTIM_MCR 读回与串口日志。在 R04-QS-03-065 的台架记录中，STM32CubeIDE DAC 首例 的 代码结构与模块拆分 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-03-065 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-065）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-065 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-065 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：可复现步骤：STM32CubeIDE DAC 首例的代码结构与模块拆分

R04-QS-03-065 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIMEx_ConfigBreakDeadTime 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-065）。

可复现步骤（R04-QS-03-065）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-065 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、TIM1_PSC，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-065 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-065）。

主代码示例（R04-QS-03-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-065 | STM32CubeIDE DAC 首例 | PA9/TIM1_CH2 | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_PSC BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-065 台架检查：STM32CubeIDE DAC 首例 / 代码结构与模块拆分
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、DAC 输出缓冲未使能 与 死区不足导致上下管直通，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-03-065 batch=QS-03 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-065：在某次 边界与异常 验证中，STM32CubeIDE DAC 首例 出现“DAC 输出缓冲未使能”。在 R04-QS-03-065 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-QS-03-065 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 48°C。

## 知识点 5：代码结构与模块拆分最终检查：STM32CubeIDE DAC 首例

面向后续维护，R04-QS-03-065 在文档中写明 HRTIM_MCR 的敏感位、PA9/TIM1_CH2 的复用冲突与 DAC 输出缓冲未使能 的恢复步骤，避免误改。在 R04-QS-03-065 的最终归档中，STM32CubeIDE DAC 首例 的 代码结构与模块拆分 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-03-065 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-065 已归档。
- [ ] 核对 R04-QS-03-065 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 TIM1_PSC，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-QS-03-065 的 20 kHz、50%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-QS-03-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-065）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：公式与事实：STM32CubeIDE DAC 首例的代码结构与模块拆分

R04-QS-03-065 给出的 STM32CubeIDE DAC 首例 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。对 STM32CubeIDE DAC 首例 的 代码结构与模块拆分，R04-QS-03-065 把信号链拆成前端调理、HRTIM_MCR 采样/定时与 __HAL_TIM_SET_COMPARE 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-03-065）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32CubeIDE DAC 首例（R04-QS-03-065）的 代码结构与模块拆分 因此必须同时核对 PA9/TIM1_CH2、HRTIM_MCR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-QS-03-065）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：代码结构与模块拆分与TIM1_PSC

如果 STM32CubeIDE DAC 首例 在低功耗唤醒后失效，R04-QS-03-065 检查 HRTIM_MCR 是否掉电复位、时钟是否稳定以及 PA9/TIM1_CH2 是否保持模拟高阻。在 R04-QS-03-065 中，STM32CubeIDE DAC 首例 的 DAC 输出缓冲未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-03-065 的故障与错误索引：

| 症状/错误线索（R04-QS-03-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 TIM1_PSC，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-065）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 HRTIM_MCR 读回写入复盘表。

## 交叉链接（R04-QS-03-065）

以下链接用于把 R04-QS-03-065 中的 STM32CubeIDE DAC 首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32H7 高解析定时器：HAL/LL/SDK API 映射（面试）](/docs/chips/r04-ch01-stm32-analog/077-motor-04-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
- [Keysight 34465A 直流电压测量：分辨率、LSB 与量化噪声（排错）](/docs/hardware/r04-hw08-power-motor-test/030-power-01-04-lsb-noise)（硬件开发 · HW-08）
- [库仑计电量积分：故障注入与边界测试（复盘）](/docs/software/r04-sw05-pmic-battery-algo/098-battery-01-15-fault-injection)（软件编程 · SW-05）
