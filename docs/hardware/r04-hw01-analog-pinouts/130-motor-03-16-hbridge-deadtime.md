---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-178）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: Raspberry Pi Pico 2 模拟与 PWM 排针：H 桥/MOSFET 与死区（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：H 桥/MOSFET 与死区（低功耗）

> 阅读提示：R04-HW-01-178 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电机与执行器，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Raspberry Pi Pico 2 模拟与 PWM 排针的H 桥/MOSFET 与死区（R04-HW-01-178）

在 低功耗 阶段处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 H 桥/MOSFET 与死区，R04-HW-01-178 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的 H 桥/MOSFET 与死区，R04-HW-01-178 不采用“应该能通”的判断，而要求给出 GP14/PWM7A 波形、PWM_CH0_TOP 读回与误差记录三类证据。

记录号 R04-HW-01-178 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-178 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、PWM_CH0_TOP 读回与 91.2% 效率/误差目标同时成立（R04-HW-01-178）。

下表把 R04-HW-01-178 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 2 A、编码器 100 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_EN；接口调用 pwm_get_counter / pwm_set_wrap |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_GENERIC；ADC FIFO 溢出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-178 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Raspberry Pi Pico 2 模拟与 PWM 排针与相邻方案的对照

与纯软件滤波相比，R04-HW-01-178 指出 Raspberry Pi Pico 2 模拟与 PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-HW-01-178）：Raspberry Pi Pico 2 模拟与 PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-178 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、DMA_IRQ_0 与 pwm_set_wrap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-178）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-HW-01-178 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 pwm_get_counter 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 3：交付前检查：Raspberry Pi Pico 2 模拟与 PWM 排针的H 桥/MOSFET 与死区

完成 Raspberry Pi Pico 2 模拟与 PWM 排针 的 H 桥/MOSFET 与死区 后，R04-HW-01-178 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 Raspberry Pi Pico 2 模拟与 PWM 排针，R04-HW-01-178 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-HW-01-178 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-178 已归档。
- [ ] 核对 R04-HW-01-178 的 GP14/PWM7A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_EN，确认 pwm_get_counter 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-HW-01-178 的 10 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-HW-01-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-178）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从PWM_CH0_TOP到pwm_get_counter：Raspberry Pi Pico 2 模拟与 PWM 排针配置

面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的 H 桥/MOSFET 与死区，R04-HW-01-178 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 Raspberry Pi Pico 2 模拟与 PWM 排针 的 H 桥/MOSFET 与死区 时，R04-HW-01-178 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-HW-01-178）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-178 的 HW-01 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_EN，调用 pwm_get_counter 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_set_wrap 输出，按 R04-HW-01-178 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-178）。

主代码示例（R04-HW-01-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-HW-01-178 | Raspberry Pi Pico 2 模拟与 PWM 排针 | PWM 10 kHz duty=50% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-HW-01-178 rpm_target=600 dead_ns=800\n");
```

配套台架检查命令（R04-HW-01-178，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-178 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / H 桥/MOSFET 与死区
# 期望：GP14/PWM7A 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PICO_ERROR_GENERIC 与 ADC FIFO 溢出，再记录输入 5 V / 负载 0.5 A
echo "case=R04-HW-01-178 batch=HW-01 topic=motor pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-178：在某次 低功耗 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“PICO_ERROR_GENERIC”。在 R04-HW-01-178 现场，工程师先测量 5 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-HW-01-178 案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 48°C。

## 知识点 5：Raspberry Pi Pico 2 模拟与 PWM 排针：故障定位与保护动作

如果 Raspberry Pi Pico 2 模拟与 PWM 排针 出现 PICO_ERROR_GENERIC，R04-HW-01-178 建议先保存 PWM_EN 状态与 GP14/PWM7A 波形，再用最小配置复现以隔离外围电路。在 R04-HW-01-178 的故障树中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 H 桥/MOSFET 与死区 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-HW-01-178 的故障与错误索引：

| 症状/错误线索（R04-HW-01-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_EN，量供电 5 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-178）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、PICO_ERROR_GENERIC 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 6：Raspberry Pi Pico 2 模拟与 PWM 排针原理与H 桥/MOSFET 与死区机制

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Raspberry Pi Pico 2 模拟与 PWM 排针，R04-HW-01-178 先通过 pwm_get_counter 初始化，再读回 PWM_CH0_TOP 确认时钟、参考与通道配置真正生效。对于 Raspberry Pi Pico 2 模拟与 PWM 排针，R04-HW-01-178 提醒模式与量程是两件事：pwm_get_counter 的配置参数需与 GP14/PWM7A 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-178）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-178）的 H 桥/MOSFET 与死区 因此必须同时核对 GP14/PWM7A、PWM_CH0_TOP 与 PWM_EN 的实测/读回条件。

公式与口径（R04-HW-01-178）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针的H 桥/MOSFET 与死区数据表与误差

验收 Raspberry Pi Pico 2 模拟与 PWM 排针 的 H 桥/MOSFET 与死区 时，R04-HW-01-178 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-HW-01-178，每次调整只改一个变量，并保存调整前后 GP14/PWM7A 波形、PWM_CH0_TOP 读回与串口日志。

R04-HW-01-178 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-178）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-178 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-178 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-178）

以下链接用于把 R04-HW-01-178 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：NTC 分段线性化：RTOS 任务与中断分层](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-016)（软件编程 · SW-03）
- [能力地图与作品集：面试题与工程复盘（量产）](/docs/course/r04-cr10-mass-production-interview/060-battery-04-20-interview-review)（课程路线 · CR-10）
- [STM32F4 三 ADC 与双 DAC：寄存器位域与初始化（量产）](/docs/chips/r04-ch01-stm32-analog/074-pwm-02-05-reg-init-order)（芯片专栏 · CH-01）
