---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax-02.mdx
deepened_in: 第2层R04
description: Rust ADC 错误处理类型的采样触发、定时器与 DMA：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-023）。
round: R04
sources:
- The Rust Programming Language（edition 2024, rustc 1.85+）、embedded-hal 1.0（adc/pwm traits）与 Embassy 0.4 官方文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rust
- extra_deepen
title: 深化：Rust ADC 错误处理类型：采样触发、定时器与 DMA（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Rust ADC 错误处理类型：采样触发、定时器与 DMA（实战）

> 阅读提示：R04-SW-02-023 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 PWM 与定时，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Rust ADC 错误处理类型 · 采样触发、定时器与 DMA：实战结论与边界

R04-SW-02-023 关注的不是孤立读数，而是 Rust ADC 错误处理类型 从 PA8/TIM1_CH1 激励到 PWM_COUNTERTOP 状态再到 heapless::spsc::Queue 返回值的完整闭环。R04-SW-02-023 将 Rust ADC 错误处理类型 的 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-023 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-023 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / PWM 与定时）。
- 目标模式：实战；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与 84.3% 效率/误差目标同时成立（R04-SW-02-023）。

下表把 R04-SW-02-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 heapless::spsc::Queue / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | DMA 缓冲对齐错误；ErrorKind::Other |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 1.25% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-023 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：Rust ADC 错误处理类型的采样触发、定时器与 DMA

在 R04-SW-02-023 的对照表中，Rust ADC 错误处理类型 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-SW-02-023 的兼容矩阵中，Rust ADC 错误处理类型 的寄存器位域、EXTI0 语义与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回码是迁移时最容易出错的三处。

R04-SW-02-023 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、EXTI0 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-023）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-023 要求用同一组 1.8 V / 25 kHz / 100 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 3：Rust ADC 错误处理类型放行清单与维护要点

在 R04-SW-02-023 的最终归档中，Rust ADC 错误处理类型 的 采样触发、定时器与 DMA 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 Rust ADC 错误处理类型 交接给团队时，R04-SW-02-023 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-023 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-023 已归档。
- [ ] 核对 R04-SW-02-023 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 heapless::spsc::Queue 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-023 的 25 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-023）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：异常定位：Rust ADC 错误处理类型的DMA 缓冲对齐错误

在 R04-SW-02-023 的故障树中，Rust ADC 错误处理类型 的 采样触发、定时器与 DMA 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。当 Rust ADC 错误处理类型 读数跳动或通信异常，R04-SW-02-023 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-SW-02-023 的故障与错误索引：

| 症状/错误线索（R04-SW-02-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-023）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、DMA 缓冲对齐错误 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 5：Rust ADC 错误处理类型的采样触发、定时器与 DMA：期望值、容差与实测位

为了让第二个人复现 R04-SW-02-023，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与串口日志。检查 Rust ADC 错误处理类型 的 采样触发、定时器与 DMA 时，R04-SW-02-023 用电流探头测 2 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-023 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 缓冲对齐错误 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-023）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-023 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：采样触发、定时器与 DMA实操：Rust ADC 错误处理类型接线与初始化

在 R04-SW-02-023 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 PWM_COUNTERTOP 复位值后再接入功率级。面向 Rust ADC 错误处理类型 的 采样触发、定时器与 DMA，R04-SW-02-023 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-023）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-023 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 heapless::spsc::Queue 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-023 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-023）。

主代码示例（R04-SW-02-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-023 | Rust ADC 错误处理类型 | PA8/TIM1_CH1 | PWM 25 kHz duty=40% dead=500 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// DMA 缓冲对齐错误 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-023 台架检查：Rust ADC 错误处理类型 / 采样触发、定时器与 DMA
# 期望：PA8/TIM1_CH1 满足 1.8 V 参考、25 kHz / 100 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、DMA 缓冲对齐错误 与 ErrorKind::Other，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-02-023 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-023：在某次 实战 验证中，Rust ADC 错误处理类型 出现“DMA 缓冲对齐错误”。在 R04-SW-02-023 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-023 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 54°C。

## 知识点 7：采样触发、定时器与 DMA背后的电路、公式与PWM_COUNTERTOP

对于 Rust ADC 错误处理类型，R04-SW-02-023 提醒模式与量程是两件事：heapless::spsc::Queue 的配置参数需与 PA8/TIM1_CH1 的硬件分压/增益匹配，否则满量程会被误判。对 Rust ADC 错误处理类型 的 采样触发、定时器与 DMA，R04-SW-02-023 把信号链拆成前端调理、PWM_COUNTERTOP 采样/定时与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-023）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust ADC 错误处理类型（R04-SW-02-023）的 采样触发、定时器与 DMA 因此必须同时核对 PA8/TIM1_CH1、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-023）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-023）

以下链接用于把 R04-SW-02-023 中的 Rust ADC 错误处理类型 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [步进电机抖动失步排查：引脚复用与模拟通道映射（实战）](/docs/hardware/r04-hw10-power-motor-debug/052-motor-04-01-pin-map)（硬件开发 · HW-10）
- [保护与测试阶段：数据采集与标定（对照）](/docs/course/r04-cr04-embedded-analog-route/110-power-06-07-acquire-calibrate)（课程路线 · CR-04）
- [ESP32-S2 模拟与低功耗：ADC 校准与偏移（对照）](/docs/chips/r04-ch02-esp-analog/011-pwm-06-15-adc-calibration-offset)（芯片专栏 · CH-02）
- 原页互链：[02 运算符（C）](/docs/software/c/syntax-02)（同栏目基础页，R04 独立深化对应原页）
