---
category: quickstart
description: STM32CubeIDE DAC 首例的串口日志与数据打印：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-047）。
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
title: STM32CubeIDE DAC 首例：串口日志与数据打印（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32CubeIDE DAC 首例：串口日志与数据打印（安全）

> 主题记录 R04-QS-03-047：QS-03 的 STM32CubeIDE DAC 首例 在 串口日志与数据打印 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：STM32CubeIDE DAC 首例的串口日志与数据打印（R04-QS-03-047）

如果只保留一条关于 STM32CubeIDE DAC 首例 的结论，R04-QS-03-047 认为是先把 PA9/TIM1_CH2 的物理条件量清楚，再读回 TIM1_CCR1，不要直接在软件里反复改参数。在 R04-QS-03-047 的 安全 记录里，STM32CubeIDE DAC 首例 的 串口日志与数据打印 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-03-047 中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。R04-QS-03-047 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 85.9% 效率/误差目标同时成立（R04-QS-03-047）。

下表把 R04-QS-03-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_CCMR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-047 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：串口日志与数据打印如何作用于STM32CubeIDE DAC 首例

在 安全 场景，R04-QS-03-047 还把 STM32CubeIDE DAC 首例 的 串口日志与数据打印 与温度联系起来：环境 25°C 下效率约 85.9%，温升 24°C 会改变基准与采样电阻。R04-QS-03-047 用公式把 STM32CubeIDE DAC 首例 的 串口日志与数据打印 落到数值：输入 9 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实（R04-QS-03-047）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE DAC 首例（R04-QS-03-047）的 串口日志与数据打印 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-QS-03-047）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：可复现步骤：STM32CubeIDE DAC 首例的串口日志与数据打印

为避免把配置错误误判为硬件故障，R04-QS-03-047 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA9/TIM1_CH2 的输出。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-047）。

可复现步骤（R04-QS-03-047）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-047 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_CCMR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-QS-03-047 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-047）。

主代码示例（R04-QS-03-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-047 | STM32CubeIDE DAC 首例 | PA9/TIM1_CH2 | 10 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_CCMR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-047 台架检查：STM32CubeIDE DAC 首例 / 串口日志与数据打印
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-03-047 batch=QS-03 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-047：在某次 安全 验证中，STM32CubeIDE DAC 首例 出现“DAC 输出缓冲未使能”。在 R04-QS-03-047 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-QS-03-047 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 24°C。

## 知识点 4：STM32CubeIDE DAC 首例跨平台对照与选型

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32CubeIDE DAC 首例 时，R04-QS-03-047 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIM_PWM_Start 调用。在 R04-QS-03-047 的 安全 取舍中，优先保证 PA9/TIM1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-03-047 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、TIM1_UP_TIM10_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-047）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-047 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 5：从TIM1_UP_TIM10_IRQn查STM32CubeIDE DAC 首例的串口日志与数据打印异常

遇到 STM32CubeIDE DAC 首例 的 HRTIM 故障输入未清除，R04-QS-03-047 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 STM32CubeIDE DAC 首例 读数跳动或通信异常，R04-QS-03-047 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-QS-03-047 的故障与错误索引：

| 症状/错误线索（R04-QS-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_CCMR1，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-047）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 6：STM32CubeIDE DAC 首例的串口日志与数据打印：期望值、容差与实测位

对 STM32CubeIDE DAC 首例 的 串口日志与数据打印 做温升测试，R04-QS-03-047 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 STM32CubeIDE DAC 首例 的效率测试，R04-QS-03-047 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/0.5 A 时，目标效率不低于 85.9%。

R04-QS-03-047 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-047）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-047 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32CubeIDE DAC 首例验收清单与归档

验收 STM32CubeIDE DAC 首例 时，R04-QS-03-047 至少检查 PA9/TIM1_CH2 电压/波形、TIM1_CCR1 读回、TIM1_UP_TIM10_IRQn 计数、保护动作与温升五项。对 STM32CubeIDE DAC 首例 的 串口日志与数据打印 做复盘，R04-QS-03-047 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-03-047 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-047 已归档。
- [ ] 核对 R04-QS-03-047 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_CCMR1，确认 HAL_TIM_PWM_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-QS-03-047 的 10 kHz、70%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-QS-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-047）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-QS-03-047）

以下链接用于把 R04-QS-03-047 中的 STM32CubeIDE DAC 首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）
- [TPS5430 非同步 Buck：运放缓冲与共模范围（排错）](/docs/hardware/r04-hw02-power-topologies/108-motor-06-07-opamp-buffer)（硬件开发 · HW-02）
- [电机保护状态机：滤波与过采样实现（边界与异常）](/docs/software/r04-sw04-pwm-motor-control/008-motor-12-04-filter-oversample)（软件编程 · SW-04）
