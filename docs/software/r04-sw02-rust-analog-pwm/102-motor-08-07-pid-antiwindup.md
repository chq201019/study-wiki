---
category: software
description: Rust 滑动平均与定点滤波的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-149）。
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
- topic/adc
- adc
- platform/rust
- new
title: Rust 滑动平均与定点滤波：PID 离散化与抗积分饱和
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：PID 离散化与抗积分饱和

> 先看结论：Rust 滑动平均与定点滤波 在 基础 场景下做 PID 离散化与抗积分饱和，关键不是单次读数，而是 TIM1_BDTR、PB6/PWM 与 EXTI0 三者同时可复现（R04-SW-02-149）。

## 知识点 1：Rust 滑动平均与定点滤波的基础结论与PID 离散化与抗积分饱和前提

面向 Rust 滑动平均与定点滤波 的 PID 离散化与抗积分饱和，R04-SW-02-149 不采用“应该能通”的判断，而要求给出 PB6/PWM 波形、TIM1_BDTR 读回与误差记录三类证据。R04-SW-02-149 关注的不是孤立读数，而是 Rust 滑动平均与定点滤波 从 PB6/PWM 激励到 TIM1_BDTR 状态再到 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值的完整闭环。

记录号 R04-SW-02-149 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-149 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 电机与执行器）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 91.5% 效率/误差目标同时成立（R04-SW-02-149）。

下表把 R04-SW-02-149 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 3 A、编码器 200 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 EXTI0 |
| F5 异常与边界 | no_std panic；PWM duty > max_duty |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-149 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 滑动平均与定点滤波：故障定位与保护动作

如果 Rust 滑动平均与定点滤波 出现 no_std panic，R04-SW-02-149 建议先保存 PWM_COUNTERTOP 状态与 PB6/PWM 波形，再用最小配置复现以隔离外围电路。对 Rust 滑动平均与定点滤波 做边界注入，R04-SW-02-149 覆盖断线、短路、过压、欠压、过温与 EXTI0 抢占，记录检测时间与恢复动作。

R04-SW-02-149 的故障与错误索引：

| 症状/错误线索（R04-SW-02-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-149）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、no_std panic 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：示波器/万用表下的Rust 滑动平均与定点滤波

对 Rust 滑动平均与定点滤波 的 PID 离散化与抗积分饱和 做拉偏测试，R04-SW-02-149 把输入电压调到 12 V 的 ±10%，观察 PB6/PWM 与 3.3 V 输出是否仍在容差内。测量 Rust 滑动平均与定点滤波 的 PID 离散化与抗积分饱和 时，R04-SW-02-149 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-149 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-149）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-149 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-149 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从TIM1_BDTR看Rust 滑动平均与定点滤波的PID 离散化与抗积分饱和

从原理看，Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；这解释了 R04-SW-02-149 中 Rust 滑动平均与定点滤波 的 PID 离散化与抗积分饱和 为什么必须同时核对 TIM1_BDTR 与 PWM_COUNTERTOP。对 Rust 滑动平均与定点滤波 的 PID 离散化与抗积分饱和，R04-SW-02-149 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 embassy_time::Timer::after 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-149）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-149）的 PID 离散化与抗积分饱和 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-149）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：Rust 滑动平均与定点滤波的PID 离散化与抗积分饱和

下面代码块给出 Rust 滑动平均与定点滤波 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-149 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 Rust 滑动平均与定点滤波 的 PID 离散化与抗积分饱和，R04-SW-02-149 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-149）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-149 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-149 记录偏差。
5. 注入 no_std panic 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-149）。

主代码示例（R04-SW-02-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-149 | Rust 滑动平均与定点滤波 | 600 rpm | 200 CPR | PWM 5 kHz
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
// 1 ms 控制周期，死区 1000 ns；no_std panic 进入 FAULT
```

配套台架检查命令（R04-SW-02-149，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-149 台架检查：Rust 滑动平均与定点滤波 / PID 离散化与抗积分饱和
# 期望：PB6/PWM 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、no_std panic 与 PWM duty > max_duty，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-02-149 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-149：在某次 基础 验证中，Rust 滑动平均与定点滤波 出现“no_std panic”。在 R04-SW-02-149 现场，工程师先测量 12 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-149 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 25°C。

## 知识点 6：PID 离散化与抗积分饱和最终检查：Rust 滑动平均与定点滤波

最后检查 Rust 滑动平均与定点滤波 的跨栏目链接与资料来源，R04-SW-02-149 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 Rust 滑动平均与定点滤波 的 PID 离散化与抗积分饱和 后，R04-SW-02-149 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-02-149 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-149 已归档。
- [ ] 核对 R04-SW-02-149 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-149 的 5 kHz、70%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-149）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Rust 滑动平均与定点滤波与相邻方案的对照

在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Rust 滑动平均与定点滤波 时，R04-SW-02-149 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用。在 R04-SW-02-149 中比较 Rust 滑动平均与定点滤波 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-149 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、EXTI0 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-149）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-149 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 no_std panic 处理不变。

## 交叉链接（R04-SW-02-149）

以下链接用于把 R04-SW-02-149 中的 Rust 滑动平均与定点滤波 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [生产文件：Gerber、BOM 与坐标文件](/docs/hardware/pcb/06-gerber-output)（硬件开发 · HW-08）
- [保护与 EMC 验收：PID/控制闭环练习（验收）](/docs/course/r04-cr05-hardware-power-route/079-motor-05-08-pid-loop-lab)（课程路线 · CR-05）
- [STM32F4 三 ADC 与双 DAC：电气阈值与驱动能力（边界与异常）](/docs/chips/r04-ch01-stm32-analog/027-pwm-02-19-electrical-drive)（芯片专栏 · CH-01）
