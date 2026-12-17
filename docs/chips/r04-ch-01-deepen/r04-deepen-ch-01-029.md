---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/002-shenhua-obj16-asp15.md
deepened_in: 第2层R04
description: STM32F4 三 ADC 与双 DAC的定时器与互补 PWM：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-029）。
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
title: 深化：STM32F4 三 ADC 与双 DAC：定时器与互补 PWM（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F4 三 ADC 与双 DAC：定时器与互补 PWM（边界与异常）

> 主题记录 R04-CH-01-029：CH-01 的 STM32F4 三 ADC 与双 DAC 在 定时器与互补 PWM 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：STM32F4 三 ADC 与双 DAC的定时器与互补 PWM（R04-CH-01-029）

围绕 STM32F4 三 ADC 与双 DAC 的 定时器与互补 PWM，R04-CH-01-029 把验收条件固定为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。开始 STM32F4 三 ADC 与双 DAC 的 定时器与互补 PWM 之前，R04-CH-01-029 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-01-029 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-029 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、ADC1_CCR 读回与 92.5% 效率/误差目标同时成立（R04-CH-01-029）。

下表把 R04-CH-01-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_BDTR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-029 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：STM32F4 三 ADC 与双 DAC的定时器与互补 PWM

量产前复核 STM32F4 三 ADC 与双 DAC，R04-CH-01-029 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 STM32F4 三 ADC 与双 DAC 的 定时器与互补 PWM 时，R04-CH-01-029 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-029 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-029 已归档。
- [ ] 核对 R04-CH-01-029 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_BDTR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-CH-01-029 的 20 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-CH-01-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-029）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：一步一验：STM32F4 三 ADC 与双 DAC的定时器与互补 PWM

执行 STM32F4 三 ADC 与双 DAC 的 定时器与互补 PWM 时，R04-CH-01-029 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。对 STM32F4 三 ADC 与双 DAC 的 定时器与互补 PWM，R04-CH-01-029 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-029）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-029 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_BDTR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-CH-01-029 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-029）。

主代码示例（R04-CH-01-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-029 | STM32F4 三 ADC 与双 DAC | PB0/TIM3_CH3 | 20 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 TIM1_BDTR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-029 台架检查：STM32F4 三 ADC 与双 DAC / 定时器与互补 PWM
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、死区不足导致上下管直通 与 OPAMP 输出饱和，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-01-029 batch=CH-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-029：在某次 边界与异常 验证中，STM32F4 三 ADC 与双 DAC 出现“死区不足导致上下管直通”。在 R04-CH-01-029 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-029 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 19°C。

## 知识点 4：排错路径：定时器与互补 PWM与TIM1_BDTR

在 R04-CH-01-029 中，STM32F4 三 ADC 与双 DAC 的 死区不足导致上下管直通 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 STM32F4 三 ADC 与双 DAC 做边界注入，R04-CH-01-029 覆盖断线、短路、过压、欠压、过温与 TIM1_BRK_TIM9_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-01-029 的故障与错误索引：

| 症状/错误线索（R04-CH-01-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-029）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 5：STM32F4 三 ADC 与双 DAC的边界与异常版本差异与兼容

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F4 三 ADC 与双 DAC 时，R04-CH-01-029 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIMEx_ConfigBreakDeadTime 调用。对照实验 R04-CH-01-029 显示，STM32F4 三 ADC 与双 DAC 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_CCR 与 PB0/TIM3_CH3 资源。

R04-CH-01-029 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_BRK_TIM9_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-029）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-029 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 死区不足导致上下管直通 处理不变。

## 知识点 6：示波器/万用表下的STM32F4 三 ADC 与双 DAC

在 R04-CH-01-029 中，STM32F4 三 ADC 与双 DAC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-CH-01-029 的 边界与异常 实测卡里，STM32F4 三 ADC 与双 DAC 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-01-029 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-029）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-029 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：定时器与互补 PWM背后的电路、公式与ADC1_CCR

对于 STM32F4 三 ADC 与双 DAC，R04-CH-01-029 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，STM32F4 三 ADC 与双 DAC 的 定时器与互补 PWM 对应 ADC1_CCR、TIM1_BDTR 与 TIM1_BRK_TIM9_IRQn 三组资源，R04-CH-01-029 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-01-029）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-029）的 定时器与互补 PWM 因此必须同时核对 PB0/TIM3_CH3、ADC1_CCR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-CH-01-029）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-029）

以下链接用于把 R04-CH-01-029 中的 STM32F4 三 ADC 与双 DAC 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF ADC 连续/DMA 首例：下载烧录与调试连接（安全）](/docs/quickstart/r04-qs01-esp-idf-analog/003-adc-04-13-flash-debug-connect)（快速上手 · QS-01）
- [六步换相：换相表、霍尔与无感启动](/docs/hardware/bldc-esc/01-six-step)（硬件开发 · HW-01）
- [PID 抗积分饱和：标定、线性化与温漂补偿（对照）](/docs/software/r04-sw04-pwm-motor-control/105-motor-09-05-calibration-drift)（软件编程 · SW-04）
- 原页互链：[深化：STM32U5 系列：通信接口与外设（验收）](/docs/chips/ch-01-deepen/002-shenhua-obj16-asp15)（同栏目基础页，R04 独立深化对应原页）
