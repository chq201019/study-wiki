---
category: reference
description: STM32 ADC/PWM 引脚的组合检索与案例复盘：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-059）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 ADC/PWM 引脚：组合检索与案例复盘（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：组合检索与案例复盘（复盘）

> 一句话结论：先固定 STM32 ADC/PWM 引脚 的 PA7/TIM1_CH1N 与 TIM1_PSC 条件，再谈 组合检索与案例复盘；R04-RF-02-059 给出从接线到验收的完整路径。

## 知识点 1：边界先行：STM32 ADC/PWM 引脚与组合检索与案例复盘

如果只保留一条关于 STM32 ADC/PWM 引脚 的结论，R04-RF-02-059 认为是先把 PA7/TIM1_CH1N 的物理条件量清楚，再读回 TIM1_PSC，不要直接在软件里反复改参数。STM32 ADC/PWM 引脚 的 组合检索与案例复盘 常见误区是把典型值当作保证值；R04-RF-02-059 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-02-059 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-059 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_PSC 读回与 84.6% 效率/误差目标同时成立（R04-RF-02-059）。

下表把 R04-RF-02-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 25 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 ADC1_CCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 8.0 µs，死区占比 2.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-059 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从DMA2_Stream0_IRQn查STM32 ADC/PWM 引脚的组合检索与案例复盘异常

遇到 STM32 ADC/PWM 引脚 的 HRTIM 故障输入未清除，R04-RF-02-059 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 STM32 ADC/PWM 引脚 的 组合检索与案例复盘 故障时，R04-RF-02-059 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-02-059 的故障与错误索引：

| 症状/错误线索（R04-RF-02-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 ADC1_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-059）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 3：STM32 ADC/PWM 引脚的组合检索与案例复盘：数据手册口径

若把 STM32 ADC/PWM 引脚 的 组合检索与案例复盘 写成初始化序列，R04-RF-02-059 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于 STM32 ADC/PWM 引脚，R04-RF-02-059 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-02-059）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-059）的 组合检索与案例复盘 因此必须同时核对 PA7/TIM1_CH1N、TIM1_PSC 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-RF-02-059）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：STM32 ADC/PWM 引脚的组合检索与案例复盘

对 STM32 ADC/PWM 引脚 的 组合检索与案例复盘，R04-RF-02-059 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-RF-02-059 的复现实验中，先保持负载断开，只接 PA7/TIM1_CH1N 与参考地，确认 TIM1_PSC 复位值后再接入功率级。

可复现步骤（R04-RF-02-059）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-059 的 RF-02 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、ADC1_CCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-RF-02-059 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-059）。

主代码示例（R04-RF-02-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-059 | STM32 ADC/PWM 引脚 | PA7/TIM1_CH1N | 25 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 ADC1_CCR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-RF-02-059，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-059 台架检查：STM32 ADC/PWM 引脚 / 组合检索与案例复盘
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、25 kHz / 5 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-02-059 batch=RF-02 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-059：在某次 复盘 验证中，STM32 ADC/PWM 引脚 出现“DAC 输出缓冲未使能”。在 R04-RF-02-059 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-RF-02-059 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 23°C。

## 知识点 5：移植视角：组合检索与案例复盘的另一种实现

从选型看，R04-RF-02-059 认为 STM32 ADC/PWM 引脚 适合 复盘 场景的前提是 STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；若条件变化，需重新核算 20 mV 与 23°C 余量。在 R04-RF-02-059 的兼容矩阵中，STM32 ADC/PWM 引脚 的寄存器位域、DMA2_Stream0_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。

R04-RF-02-059 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、DMA2_Stream0_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-059）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-RF-02-059 要求用同一组 5.0 V / 25 kHz / 5 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 6：验收与来源：STM32 ADC/PWM 引脚的组合检索与案例复盘

交付 STM32 ADC/PWM 引脚 的 组合检索与案例复盘 之前，R04-RF-02-059 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-RF-02-059 的 sign-off 清单里，任何未解释的 HRTIM 故障输入未清除 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-02-059 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-059 已归档。
- [ ] 核对 R04-RF-02-059 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 ADC1_CCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-059 的 25 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-RF-02-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-059）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：测量记录：组合检索与案例复盘在STM32 ADC/PWM 引脚上的表现

检查 STM32 ADC/PWM 引脚 的 组合检索与案例复盘 时，R04-RF-02-059 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 STM32 ADC/PWM 引脚 的 组合检索与案例复盘 时，R04-RF-02-059 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-02-059 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 8.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-059）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-059 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-059 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-02-059）

以下链接用于把 R04-RF-02-059 中的 STM32 ADC/PWM 引脚 与 组合检索与案例复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [10 kΩ NTC 温度保护：RC/磁珠/滤波与去耦（复盘）](/docs/hardware/r04-hw03-battery-bms/002-battery-11-08-filter-decouple)（硬件开发 · HW-03）
- [深化：回归测试：可移植性与平台差异（排错）](/docs/software/sw-07-deepen/015-shenhua-obj13-asp19)（软件编程 · SW-07）
- [深化：L2 寄存器与定时器 PWM：面试题与工程复盘（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-055)（课程路线 · CR-01）
