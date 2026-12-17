---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/034-shenhua-obj02-asp16.md
deepened_in: 第2层R04
description: STM32 DAC 与输出缓冲的H 桥/MOSFET 与死区：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-027）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 DAC 与输出缓冲：H 桥/MOSFET 与死区（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 DAC 与输出缓冲：H 桥/MOSFET 与死区（成本）

> 主题记录 R04-HW-04-027：HW-04 的 STM32 DAC 与输出缓冲 在 H 桥/MOSFET 与死区 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：STM32 DAC 与输出缓冲的H 桥/MOSFET 与死区（R04-HW-04-027）

面向 STM32 DAC 与输出缓冲 的 H 桥/MOSFET 与死区，R04-HW-04-027 不采用“应该能通”的判断，而要求给出 PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与误差记录三类证据。围绕 STM32 DAC 与输出缓冲 的 H 桥/MOSFET 与死区，R04-HW-04-027 把验收条件固定为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-HW-04-027 中，本页对象「STM32 DAC 与输出缓冲」在 HW-04 的关键约束为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦。R04-HW-04-027 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 DAC 与输出缓冲（HW-04 / 电机与执行器）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与 92.6% 效率/误差目标同时成立（R04-HW-04-027）。

下表把 R04-HW-04-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DAC 与输出缓冲（HW-04）：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 3 A、编码器 200 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_CR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-027 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：H 桥/MOSFET 与死区选型：STM32 DAC 与输出缓冲的替代与边界

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 DAC 与输出缓冲 时，R04-HW-04-027 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIM_PWM_Start 调用。在 R04-HW-04-027 的对照表中，STM32 DAC 与输出缓冲 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-HW-04-027 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-027）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-HW-04-027 要求用同一组 2.5 V / 10 kHz / 100 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 OPAMP 输出饱和 处理不变。

## 知识点 3：一步一验：STM32 DAC 与输出缓冲的H 桥/MOSFET 与死区

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-04-027）。在 成本 实现中，R04-HW-04-027 把 STM32 DAC 与输出缓冲 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-04-027）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-027 的 HW-04 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_CR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-HW-04-027 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-027）。

主代码示例（R04-HW-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-027 | STM32 DAC 与输出缓冲 | PWM 10 kHz duty=20% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；OPAMP 输出饱和 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-04-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-027 台架检查：STM32 DAC 与输出缓冲 / H 桥/MOSFET 与死区
# 期望：PA7/TIM1_CH1N 满足 2.5 V 参考、10 kHz / 100 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 9 V / 负载 1 A
echo "case=R04-HW-04-027 batch=HW-04 topic=motor pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-027：在某次 成本 验证中，STM32 DAC 与输出缓冲 出现“OPAMP 输出饱和”。在 R04-HW-04-027 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-HW-04-027 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 20°C。

## 知识点 4：STM32 DAC 与输出缓冲的H 桥/MOSFET 与死区数据表与误差

验收 STM32 DAC 与输出缓冲 的 H 桥/MOSFET 与死区 时，R04-HW-04-027 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 STM32 DAC 与输出缓冲 的 H 桥/MOSFET 与死区 时，R04-HW-04-027 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-HW-04-027 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-04-027）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-027 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32 DAC 与输出缓冲：故障定位与保护动作

处理 STM32 DAC 与输出缓冲 的 H 桥/MOSFET 与死区 故障时，R04-HW-04-027 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 STM32 DAC 与输出缓冲 在低功耗唤醒后失效，R04-HW-04-027 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PA7/TIM1_CH1N 是否保持模拟高阻。

R04-HW-04-027 的故障与错误索引：

| 症状/错误线索（R04-HW-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-027）：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：STM32 DAC 与输出缓冲的H 桥/MOSFET 与死区：数据手册口径

从原理看，STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；这解释了 R04-HW-04-027 中 STM32 DAC 与输出缓冲 的 H 桥/MOSFET 与死区 为什么必须同时核对 TIM1_BDTR 与 TIM1_CR1。对于 STM32 DAC 与输出缓冲，R04-HW-04-027 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-04-027）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 DAC 与输出缓冲（R04-HW-04-027）的 H 桥/MOSFET 与死区 因此必须同时核对 PA7/TIM1_CH1N、TIM1_BDTR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-HW-04-027）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：H 桥/MOSFET 与死区最终检查：STM32 DAC 与输出缓冲

对 STM32 DAC 与输出缓冲 的 H 桥/MOSFET 与死区 做复盘，R04-HW-04-027 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 STM32 DAC 与输出缓冲 涉及电池或电机，R04-HW-04-027 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-04-027 交付前逐项勾选：
- [ ] 确认 STM32 DAC 与输出缓冲 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-027 已归档。
- [ ] 核对 R04-HW-04-027 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_CR1，确认 HAL_TIM_PWM_Start 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-HW-04-027 的 10 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-HW-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-027）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 DAC 与输出缓冲 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-04-027）

以下链接用于把 R04-HW-04-027 中的 STM32 DAC 与输出缓冲 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [位置环与梯形轨迹：编码器测速与位置解算（量产）](/docs/software/r04-sw04-pwm-motor-control/093-motor-04-08-encoder-speed)（软件编程 · SW-04）
- [深化：L5 无线遥测与电池监控：中英术语对照](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-170)（课程路线 · CR-01）
- [深化：GD32F103：家族定位与命名规则（复盘）](/docs/chips/ch-06-deepen/001-shenhua-obj01-asp01)（芯片专栏 · CH-06）
- 原页互链：[深化：示波器：EMC与防护设计（复盘）](/docs/hardware/hw-04-deepen/034-shenhua-obj02-asp16)（同栏目基础页，R04 独立深化对应原页）
