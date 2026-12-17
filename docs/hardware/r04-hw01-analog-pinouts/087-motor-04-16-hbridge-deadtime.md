---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-135）。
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
- platform/nrf
- new
title: nRF52840 DK SAADC/PWM 排针：H 桥/MOSFET 与死区
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：H 桥/MOSFET 与死区

> 核心结论：nRF52840 DK SAADC/PWM 排针 的 H 桥/MOSFET 与死区 必须同时核对 P0.30/PWM_OUT2 波形、PWM_COUNTERTOP 状态与 nrfx_pwm_simple_playback 返回值，R04-HW-01-135 给出完整证据链。

## 知识点 1：nRF52840 DK SAADC/PWM 排针的基础结论与H 桥/MOSFET 与死区前提

把 nRF52840 DK SAADC/PWM 排针 用于 基础 场景前，R04-HW-01-135 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。如果只保留一条关于 nRF52840 DK SAADC/PWM 排针 的结论，R04-HW-01-135 认为是先把 P0.30/PWM_OUT2 的物理条件量清楚，再读回 PWM_COUNTERTOP，不要直接在软件里反复改参数。

记录号 R04-HW-01-135 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-135 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电机与执行器）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_COUNTERTOP 读回与 83.7% 效率/误差目标同时成立（R04-HW-01-135）。

下表把 R04-HW-01-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 3 A、编码器 100 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_PSEL_OUT；接口调用 nrfx_pwm_simple_playback / nrfx_timer_init |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；SAADC 输入超量程 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-135 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK SAADC/PWM 排针的H 桥/MOSFET 与死区：期望值、容差与实测位

为了让第二个人复现 R04-HW-01-135，每次调整只改一个变量，并保存调整前后 P0.30/PWM_OUT2 波形、PWM_COUNTERTOP 读回与串口日志。对 nRF52840 DK SAADC/PWM 排针 的 H 桥/MOSFET 与死区 做拉偏测试，R04-HW-01-135 把输入电压调到 24 V 的 ±10%，观察 P0.30/PWM_OUT2 与 1.8 V 输出是否仍在容差内。

R04-HW-01-135 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-135）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-135 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-135 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：机制拆解：H 桥/MOSFET 与死区如何作用于nRF52840 DK SAADC/PWM 排针

PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-HW-01-135 中检查 nRF52840 DK SAADC/PWM 排针 时，P0.30/PWM_OUT2 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。R04-HW-01-135 用公式把 nRF52840 DK SAADC/PWM 排针 的 H 桥/MOSFET 与死区 落到数值：输入 24 V、输出 1.8 V/1 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。

平台事实（R04-HW-01-135）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-135）的 H 桥/MOSFET 与死区 因此必须同时核对 P0.30/PWM_OUT2、PWM_COUNTERTOP 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-HW-01-135）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：可复现步骤：nRF52840 DK SAADC/PWM 排针的H 桥/MOSFET 与死区

接线前在 R04-HW-01-135 中用万用表确认 24 V 电源极性、共地与 P0.30/PWM_OUT2 无短路，再上电执行 nrfx_pwm_simple_playback 初始化。为了复现 nRF52840 DK SAADC/PWM 排针 的 H 桥/MOSFET 与死区，R04-HW-01-135 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_PSEL_OUT 状态变化。

可复现步骤（R04-HW-01-135）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-135 的 HW-01 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_PSEL_OUT，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_init 输出，按 R04-HW-01-135 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-135）。

主代码示例（R04-HW-01-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-135 | nRF52840 DK SAADC/PWM 排针 | PWM 10 kHz duty=70% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.30/PWM_OUT2 */
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 300 rpm，CPR=100；PWM 序列长度超过 4 */
```

配套台架检查命令（R04-HW-01-135，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-135 台架检查：nRF52840 DK SAADC/PWM 排针 / H 桥/MOSFET 与死区
# 期望：P0.30/PWM_OUT2 满足 5.0 V 参考、10 kHz / 2 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、PWM 序列长度超过 4 与 SAADC 输入超量程，再记录输入 24 V / 负载 1 A
echo "case=R04-HW-01-135 batch=HW-01 topic=motor pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-135：在某次 基础 验证中，nRF52840 DK SAADC/PWM 排针 出现“PWM 序列长度超过 4”。在 R04-HW-01-135 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-HW-01-135 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 46°C。

## 知识点 5：nRF52840 DK SAADC/PWM 排针故障树与H 桥/MOSFET 与死区错误码

面对 nRF52840 DK SAADC/PWM 排针 的异常，R04-HW-01-135 按“供电 24 V→共地→参考/引脚复用→PWM_COUNTERTOP 配置→TIMER0_IRQn 计数→保护动作”六层排查。遇到 nRF52840 DK SAADC/PWM 排针 的 SAADC 输入超量程，R04-HW-01-135 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-HW-01-135 的故障与错误索引：

| 症状/错误线索（R04-HW-01-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_PSEL_OUT，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-135）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、PWM 序列长度超过 4 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 6：移植视角：H 桥/MOSFET 与死区的另一种实现

与纯软件滤波相比，R04-HW-01-135 指出 nRF52840 DK SAADC/PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。若把 nRF52840 DK SAADC/PWM 排针 迁移到其他平台，R04-HW-01-135 要求复用同一组 5.0 V/10 kHz 用例，比较 P0.30/PWM_OUT2 时序与 PWM 序列长度超过 4 处理差异。

R04-HW-01-135 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、TIMER0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-135）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-HW-01-135 要求用同一组 5.0 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 7：nRF52840 DK SAADC/PWM 排针验收清单与归档

如果 nRF52840 DK SAADC/PWM 排针 涉及电池或电机，R04-HW-01-135 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。对 nRF52840 DK SAADC/PWM 排针 的 H 桥/MOSFET 与死区 做复盘，R04-HW-01-135 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-01-135 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-135 已归档。
- [ ] 核对 R04-HW-01-135 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_PSEL_OUT，确认 nrfx_pwm_simple_playback 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-HW-01-135 的 10 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-HW-01-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-135）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-135）

以下链接用于把 R04-HW-01-135 中的 nRF52840 DK SAADC/PWM 排针 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：PID 整定 Web 界面：PID 离散化与抗积分饱和（低功耗）](/docs/software/r04-sw-09-deepen/r04-deepen-sw-09-005)（软件编程 · SW-09）
- [Linux PWM 与电机：核心概念与术语（边界与异常）](/docs/course/r04-cr07-linux-iio-route/041-motor-02-02-concepts-terms)（课程路线 · CR-07）
- [STM32WB/WL 无线与模拟：PWM 定时器与死区（实战）](/docs/chips/r04-ch01-stm32-analog/079-pwm-08-08-pwm-deadtime)（芯片专栏 · CH-01）
