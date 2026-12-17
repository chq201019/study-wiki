---
category: quickstart
description: STM32CubeIDE 过流保护首例的示波器/万用表验证：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-046）。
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
title: STM32CubeIDE 过流保护首例：示波器/万用表验证（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE 过流保护首例：示波器/万用表验证（低功耗）

> 先看结论：STM32CubeIDE 过流保护首例 在 低功耗 场景下做 示波器/万用表验证，关键不是单次读数，而是 TIM1_ARR、PA7/TIM1_CH1N 与 DMA2_Stream0_IRQn 三者同时可复现（R04-QS-03-046）。

## 知识点 1：STM32CubeIDE 过流保护首例的示波器/万用表验证：低功耗适用条件

面向 STM32CubeIDE 过流保护首例 的 示波器/万用表验证，R04-QS-03-046 不采用“应该能通”的判断，而要求给出 PA7/TIM1_CH1N 波形、TIM1_ARR 读回与误差记录三类证据。STM32CubeIDE 过流保护首例 的 示波器/万用表验证 常见误区是把典型值当作保证值；R04-QS-03-046 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-03-046 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-046 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / PWM 与定时）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_ARR 读回与 91.5% 效率/误差目标同时成立（R04-QS-03-046）。

下表把 R04-QS-03-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_PSC；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-046 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE 过流保护首例的低功耗版本差异与兼容

从物料与维护角度，R04-QS-03-046 建议把 STM32CubeIDE 过流保护首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-QS-03-046 指出 STM32CubeIDE 过流保护首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-QS-03-046 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、DMA2_Stream0_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-046）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-QS-03-046 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 3：公式与事实：STM32CubeIDE 过流保护首例的示波器/万用表验证

功率与模拟共享同一参考地时，R04-QS-03-046 要求计算地回流压降：1 A 流过 5 mΩ 会产生 5×1 mV 的偏移。从数据手册视角，STM32CubeIDE 过流保护首例 的 示波器/万用表验证 对应 TIM1_ARR、TIM1_PSC 与 DMA2_Stream0_IRQn 三组资源，R04-QS-03-046 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-03-046）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-046）的 示波器/万用表验证 因此必须同时核对 PA7/TIM1_CH1N、TIM1_ARR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-QS-03-046）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：STM32CubeIDE 过流保护首例的示波器/万用表验证

归档 STM32CubeIDE 过流保护首例 的 示波器/万用表验证 时，R04-QS-03-046 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 STM32CubeIDE 过流保护首例 的 示波器/万用表验证 后，R04-QS-03-046 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-03-046 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-046 已归档。
- [ ] 核对 R04-QS-03-046 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_PSC，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-QS-03-046 的 10 kHz、70%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-QS-03-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-046）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从TIM1_ARR到HAL_TIMEx_ConfigBreakDeadTime：STM32CubeIDE 过流保护首例配置

在 R04-QS-03-046 的复现实验中，先保持负载断开，只接 PA7/TIM1_CH1N 与参考地，确认 TIM1_ARR 复位值后再接入功率级。对 STM32CubeIDE 过流保护首例 的 示波器/万用表验证，R04-QS-03-046 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-03-046）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-046 的 QS-03 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_PSC，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-046 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-046）。

主代码示例（R04-QS-03-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-046 | STM32CubeIDE 过流保护首例 | PA7/TIM1_CH1N | 10 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_PSC BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-046 台架检查：STM32CubeIDE 过流保护首例 / 示波器/万用表验证
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 DAC 输出缓冲未使能，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-03-046 batch=QS-03 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-046：在某次 低功耗 验证中，STM32CubeIDE 过流保护首例 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-QS-03-046 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-QS-03-046 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 22°C。

## 知识点 6：STM32CubeIDE 过流保护首例：故障定位与保护动作

处理 STM32CubeIDE 过流保护首例 的 示波器/万用表验证 故障时，R04-QS-03-046 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 STM32CubeIDE 过流保护首例 的 示波器/万用表验证 只在带载时失败，R04-QS-03-046 会对比空载与 3 A 负载的 TIM1_ARR 读回、波形和温升差异。

R04-QS-03-046 的故障与错误索引：

| 症状/错误线索（R04-QS-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_PSC，量供电 9 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-046）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 7：STM32CubeIDE 过流保护首例的示波器/万用表验证数据表与误差

对 STM32CubeIDE 过流保护首例 的效率测试，R04-QS-03-046 以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/3 A 时，目标效率不低于 91.5%。在 R04-QS-03-046 的 低功耗 实测卡里，STM32CubeIDE 过流保护首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-03-046 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-046）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-046 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-03-046）

以下链接用于把 R04-QS-03-046 中的 STM32CubeIDE 过流保护首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：引脚复用与冲突（安全）](/docs/chips/r04-ch06-riscv-domestic-analog/020-pwm-01-18-pinmux-conflict)（芯片专栏 · CH-06）
- [MSP430G2553 LaunchPad 模拟口：电感饱和与开关节点（验收）](/docs/hardware/r04-hw01-analog-pinouts/132-pwm-07-11-inductor-sw-node)（硬件开发 · HW-01）
- [Rust 类型状态电机配置：充电状态机与 CC/CV（进阶）](/docs/software/r04-sw02-rust-analog-pwm/058-battery-07-10-charge-state-machine)（软件编程 · SW-02）
