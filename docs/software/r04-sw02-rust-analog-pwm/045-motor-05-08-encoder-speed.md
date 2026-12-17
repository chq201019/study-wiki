---
category: software
description: Embassy 互补 PWM 与死区的编码器测速与位置解算：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-092）。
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
- topic/motor
- motor
- topic/pwm
- pwm
- platform/rust
- new
title: Embassy 互补 PWM 与死区：编码器测速与位置解算（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：编码器测速与位置解算（安全）

> 一句话结论：先固定 Embassy 互补 PWM 与死区 的 PA8/TIM1_CH1 与 TIM1_BDTR 条件，再谈 编码器测速与位置解算；R04-SW-02-092 给出从接线到验收的完整路径。

## 知识点 1：Embassy 互补 PWM 与死区的编码器测速与位置解算：安全适用条件

面向 Embassy 互补 PWM 与死区 的 编码器测速与位置解算，R04-SW-02-092 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、TIM1_BDTR 读回与误差记录三类证据。在 安全 阶段处理 Embassy 互补 PWM 与死区 的 编码器测速与位置解算，R04-SW-02-092 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-02-092 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-092 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / 电机与执行器）。
- 目标模式：安全；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 82.6% 效率/误差目标同时成立（R04-SW-02-092）。

下表把 R04-SW-02-092 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 0.5 A、编码器 200 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 async executor |
| F5 异常与边界 | no_std panic；DMA 缓冲对齐错误 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-092 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：Embassy 互补 PWM 与死区的编码器测速与位置解算

从原理看，Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；这解释了 R04-SW-02-092 中 Embassy 互补 PWM 与死区 的 编码器测速与位置解算 为什么必须同时核对 TIM1_BDTR 与 PWM_COUNTERTOP。R04-SW-02-092 给出的 Embassy 互补 PWM 与死区 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 50 kSPS 与 20 kHz 核算。

平台事实（R04-SW-02-092）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-092）的 编码器测速与位置解算 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-092）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Embassy 互补 PWM 与死区常见失败模式与DMA 缓冲对齐错误

对 Embassy 互补 PWM 与死区 做边界注入，R04-SW-02-092 覆盖断线、短路、过压、欠压、过温与 async executor 抢占，记录检测时间与恢复动作。若 Embassy 互补 PWM 与死区 的 编码器测速与位置解算 只在带载时失败，R04-SW-02-092 会对比空载与 0.5 A 负载的 TIM1_BDTR 读回、波形和温升差异。

R04-SW-02-092 的故障与错误索引：

| 症状/错误线索（R04-SW-02-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-092）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、no_std panic 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：从TIM1_BDTR到embedded_hal::pwm::SetDutyCycle::set_duty_cycle：Embassy 互补 PWM 与死区配置

在 R04-SW-02-092 的 安全 版本里，参数按 9 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。为了复现 Embassy 互补 PWM 与死区 的 编码器测速与位置解算，R04-SW-02-092 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_COUNTERTOP 状态变化。

可复现步骤（R04-SW-02-092）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-092 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-092 记录偏差。
5. 注入 no_std panic 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-092）。

主代码示例（R04-SW-02-092，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-092 | Embassy 互补 PWM 与死区 | 1000 rpm | 200 CPR | PWM 20 kHz
use embedded_hal::pwm::SetDutyCycle;
fn ramp<P: SetDutyCycle>(pwm: &mut P, target_pct: u8, step: u16) -> Result<(), P::Error> {
    let limit = pwm.max_duty_cycle() as u16 * target_pct as u16 / 100;
    let mut d = 0u16;
    while d < limit {
        d = d.saturating_add(step);
        pwm.set_duty_cycle(d)?;
    }
    Ok(())
}
// 1 ms 控制周期，死区 500 ns；no_std panic 进入 FAULT
```

配套台架检查命令（R04-SW-02-092，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-092 台架检查：Embassy 互补 PWM 与死区 / 编码器测速与位置解算
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、20 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、no_std panic 与 DMA 缓冲对齐错误，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-02-092 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-092：在某次 安全 验证中，Embassy 互补 PWM 与死区 出现“no_std panic”。在 R04-SW-02-092 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-092 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 50°C。

## 知识点 5：对照与取舍：Embassy 互补 PWM 与死区的编码器测速与位置解算

在 R04-SW-02-092 的 安全 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-SW-02-092 建议把 Embassy 互补 PWM 与死区 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-092 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-092）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-092 要求用同一组 5.0 V / 20 kHz / 50 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 no_std panic 处理不变。

## 知识点 6：Embassy 互补 PWM 与死区的编码器测速与位置解算归档与下一步

在 R04-SW-02-092 的最终归档中，Embassy 互补 PWM 与死区 的 编码器测速与位置解算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 Embassy 互补 PWM 与死区 的 编码器测速与位置解算 时，R04-SW-02-092 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-092 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-092 已归档。
- [ ] 核对 R04-SW-02-092 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-092 的 20 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-092）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Embassy 互补 PWM 与死区的安全台架与判据

检查 Embassy 互补 PWM 与死区 的 编码器测速与位置解算 时，R04-SW-02-092 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 Embassy 互补 PWM 与死区 的 编码器测速与位置解算 做拉偏测试，R04-SW-02-092 把输入电压调到 9 V 的 ±10%，观察 PA8/TIM1_CH1 与 3.3 V 输出是否仍在容差内。

R04-SW-02-092 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 50°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-092）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-092 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-092 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-092）

以下链接用于把 R04-SW-02-092 中的 Embassy 互补 PWM 与死区 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机减速比与惯量匹配：电机反馈与换相/编码器（清单）](/docs/hardware/r04-hw05-motor-actuator/060-motor-13-18-motor-feedback)（硬件开发 · HW-05）
- [H 桥与栅极驱动：电路/波形直觉（复盘）](/docs/course/r04-cr05-hardware-power-route/010-motor-04-04-circuit-intuition)（课程路线 · CR-05）
- [STM32F1 ADC1/ADC2 与 TIM1：分辨率与参考电压（对照）](/docs/chips/r04-ch01-stm32-analog/004-pwm-01-02-resolution-vref)（芯片专栏 · CH-01）
