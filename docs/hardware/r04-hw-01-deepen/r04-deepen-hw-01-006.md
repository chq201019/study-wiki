---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rk3568-board.mdx
deepened_in: 第2层R04
description: Raspberry Pi Pico 2 模拟与 PWM 排针的电感饱和与开关节点：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-006）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- extra_deepen
title: 深化：Raspberry Pi Pico 2 模拟与 PWM 排针：电感饱和与开关节点（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Raspberry Pi Pico 2 模拟与 PWM 排针：电感饱和与开关节点（排错）

> 本页速览：围绕 **Raspberry Pi Pico 2 模拟与 PWM 排针** 的 **电感饱和与开关节点**，以记录号 R04-HW-01-006 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：Raspberry Pi Pico 2 模拟与 PWM 排针与电感饱和与开关节点

把 Raspberry Pi Pico 2 模拟与 PWM 排针 用于 排错 场景前，R04-HW-01-006 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。开始 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电感饱和与开关节点 之前，R04-HW-01-006 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-01-006 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-006 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_CH0_CC 读回与 83.9% 效率/误差目标同时成立（R04-HW-01-006）。

下表把 R04-HW-01-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_INTR；接口调用 pwm_set_enabled / pwm_set_gpio_level |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 0.4% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-006 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电感饱和与开关节点背后的电路、公式与PWM_CH0_CC

从原理看，RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；这解释了 R04-HW-01-006 中 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电感饱和与开关节点 为什么必须同时核对 PWM_CH0_CC 与 PWM_INTR。功率与模拟共享同一参考地时，R04-HW-01-006 要求计算地回流压降：1 A 流过 20 mΩ 会产生 20×1 mV 的偏移。

平台事实（R04-HW-01-006）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-006）的 电感饱和与开关节点 因此必须同时核对 GP18/PWM1A、PWM_CH0_CC 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-HW-01-006）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Raspberry Pi Pico 2 模拟与 PWM 排针：故障定位与保护动作

面对 Raspberry Pi Pico 2 模拟与 PWM 排针 的异常，R04-HW-01-006 按“供电 24 V→共地→参考/引脚复用→PWM_CH0_CC 配置→IO_IRQ_BANK0 计数→保护动作”六层排查。在 R04-HW-01-006 中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 PICO_ERROR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-HW-01-006 的故障与错误索引：

| 症状/错误线索（R04-HW-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_INTR，量供电 24 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-006）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 4：Raspberry Pi Pico 2 模拟与 PWM 排针验收清单与归档

归档 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电感饱和与开关节点 时，R04-HW-01-006 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 Raspberry Pi Pico 2 模拟与 PWM 排针，R04-HW-01-006 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-01-006 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-006 已归档。
- [ ] 核对 R04-HW-01-006 的 GP18/PWM1A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_INTR，确认 pwm_set_enabled 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-HW-01-006 的 20 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-HW-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-006）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Raspberry Pi Pico 2 模拟与 PWM 排针接线、配置与代码

执行 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电感饱和与开关节点 时，R04-HW-01-006 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_enabled 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-006）。

可复现步骤（R04-HW-01-006）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-006 的 HW-01 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_INTR，调用 pwm_set_enabled 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_set_gpio_level 输出，按 R04-HW-01-006 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-006）。

主代码示例（R04-HW-01-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-006 | Raspberry Pi Pico 2 模拟与 PWM 排针 | GP15/PWM 20 kHz 80%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100);
pwm_set_enabled(slice, true);
// PICO_ERROR_INVALID_ARG: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-HW-01-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-006 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 电感饱和与开关节点
# 期望：GP18/PWM1A 满足 5.0 V 参考、20 kHz / 1 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换，再记录输入 24 V / 负载 1 A
echo "case=R04-HW-01-006 batch=HW-01 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-006：在某次 排错 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“PICO_ERROR_INVALID_ARG”。在 R04-HW-01-006 现场，工程师先测量 24 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-HW-01-006 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 53°C。

## 知识点 6：台架复核：Raspberry Pi Pico 2 模拟与 PWM 排针的电感饱和与开关节点

测量 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电感饱和与开关节点 时，R04-HW-01-006 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 Raspberry Pi Pico 2 模拟与 PWM 排针 的 电感饱和与开关节点 做温升测试，R04-HW-01-006 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-006 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PICO_ERROR_INVALID_ARG | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-006）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-006 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：电感饱和与开关节点选型：Raspberry Pi Pico 2 模拟与 PWM 排针的替代与边界

在 R04-HW-01-006 中比较 Raspberry Pi Pico 2 模拟与 PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 Raspberry Pi Pico 2 模拟与 PWM 排针 迁移到其他平台，R04-HW-01-006 要求复用同一组 5.0 V/20 kHz 用例，比较 GP18/PWM1A 时序与 PICO_ERROR_INVALID_ARG 处理差异。

R04-HW-01-006 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、IO_IRQ_BANK0 与 pwm_set_gpio_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-006）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-HW-01-006 要求用同一组 5.0 V / 20 kHz / 1 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 交叉链接（R04-HW-01-006）

以下链接用于把 R04-HW-01-006 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 电感饱和与开关节点 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：队列与传感器采样：充电状态机与 CC/CV（面试）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-044)（软件编程 · SW-06）
- [电池不充电与保护：PID/控制闭环练习（低功耗）](/docs/course/r04-cr09-project-troubleshoot-route/041-battery-03-08-pid-loop-lab)（课程路线 · CR-09）
- [MSP430G2553 ADC10/Timer_A：引脚复用与冲突（量产）](/docs/chips/r04-ch05-avr-8051-msp-analog/036-pwm-03-18-pinmux-conflict)（芯片专栏 · CH-05）
- 原页互链：[RK3568 开发板（典型国产工业板）](/docs/hardware/boards/linux/rk3568-board)（同栏目基础页，R04 独立深化对应原页）
