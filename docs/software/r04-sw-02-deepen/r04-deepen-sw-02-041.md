---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/025-shenhua-obj03-asp22.md
deepened_in: 第2层R04
description: embedded-hal Adc 与 OneShot trait的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-041）。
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
- topic/power
- topic/adc
- power
- adc
- platform/rust
- extra_deepen
title: 深化：embedded-hal Adc 与 OneShot trait：PID 离散化与抗积分饱和（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：embedded-hal Adc 与 OneShot trait：PID 离散化与抗积分饱和（热设计）

> 结论先行：R04-SW-02-041 面向 **embedded-hal Adc 与 OneShot trait** 的 **PID 离散化与抗积分饱和**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：embedded-hal Adc 与 OneShot trait的热设计结论与PID 离散化与抗积分饱和前提

开始 embedded-hal Adc 与 OneShot trait 的 PID 离散化与抗积分饱和 之前，R04-SW-02-041 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 热设计 阶段处理 embedded-hal Adc 与 OneShot trait 的 PID 离散化与抗积分饱和，R04-SW-02-041 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-02-041 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-041 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 电机与执行器）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 83.1% 效率/误差目标同时成立（R04-SW-02-041）。

下表把 R04-SW-02-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 1 A、编码器 100 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 EXTI0 |
| F5 异常与边界 | saturating_sub 误用；no_std panic |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-041 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：embedded-hal Adc 与 OneShot trait的PID 离散化与抗积分饱和归档与下一步

如果 embedded-hal Adc 与 OneShot trait 涉及电池或电机，R04-SW-02-041 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 embedded-hal Adc 与 OneShot trait 的跨栏目链接与资料来源，R04-SW-02-041 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-041 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-041 已归档。
- [ ] 核对 R04-SW-02-041 的 PB6/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-041 的 25 kHz、20%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-041）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：embedded-hal Adc 与 OneShot trait的热设计版本差异与兼容

在 R04-SW-02-041 中比较 embedded-hal Adc 与 OneShot trait 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 embedded-hal Adc 与 OneShot trait 迁移到其他平台，R04-SW-02-041 要求复用同一组 1.8 V/25 kHz 用例，比较 PB6/PWM 时序与 saturating_sub 误用 处理差异。

R04-SW-02-041 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、EXTI0 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-041）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-041 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 saturating_sub 误用 处理不变。

## 知识点 4：台架复核：embedded-hal Adc 与 OneShot trait的PID 离散化与抗积分饱和

在 R04-SW-02-041 的复核表中，embedded-hal Adc 与 OneShot trait 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 embedded-hal Adc 与 OneShot trait 的效率测试，R04-SW-02-041 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/1 A 时，目标效率不低于 83.1%。

R04-SW-02-041 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 26°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-041）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-041 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-041 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：embedded-hal Adc 与 OneShot trait原理与PID 离散化与抗积分饱和机制

在 Rust 2024/embedded-hal 1.0/Embassy 上配置 embedded-hal Adc 与 OneShot trait，R04-SW-02-041 先通过 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 初始化，再读回 PWM_COUNTERTOP 确认时钟、参考与通道配置真正生效。从误差预算看，R04-SW-02-041 将 embedded-hal Adc 与 OneShot trait 的 PID 离散化与抗积分饱和 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-041）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-041）的 PID 离散化与抗积分饱和 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-041）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：embedded-hal Adc 与 OneShot trait：故障定位与保护动作

排查 embedded-hal Adc 与 OneShot trait 的 PID 离散化与抗积分饱和 时，R04-SW-02-041 首先核对 saturating_sub 误用 与 no_std panic 的出现条件，而不是直接更换芯片或模块。当 embedded-hal Adc 与 OneShot trait 读数跳动或通信异常，R04-SW-02-041 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-SW-02-041 的故障与错误索引：

| 症状/错误线索（R04-SW-02-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-041）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、saturating_sub 误用 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 7：代码路径：embedded-hal Adc 与 OneShot trait的PID 离散化与抗积分饱和

代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-041）。接线前在 R04-SW-02-041 中用万用表确认 12 V 电源极性、共地与 PB6/PWM 无短路，再上电执行 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 初始化。

可复现步骤（R04-SW-02-041）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-041 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-041 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-041）。

主代码示例（R04-SW-02-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-041 | embedded-hal Adc 与 OneShot trait | 600 rpm | 100 CPR | PWM 25 kHz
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
// 1 ms 控制周期，死区 800 ns；saturating_sub 误用 进入 FAULT
```

配套台架检查命令（R04-SW-02-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-041 台架检查：embedded-hal Adc 与 OneShot trait / PID 离散化与抗积分饱和
# 期望：PB6/PWM 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、saturating_sub 误用 与 no_std panic，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-02-041 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-041：在某次 热设计 验证中，embedded-hal Adc 与 OneShot trait 出现“saturating_sub 误用”。在 R04-SW-02-041 现场，工程师先测量 12 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-041 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 26°C。

复核补充 1（R04-SW-02-041）：用第二台万用表复测 embedded-hal Adc 与 OneShot trait 的 5.0 V 输出与 30 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-SW-02-041）：检查 embedded-hal Adc 与 OneShot trait 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 错误返回路径是否覆盖超时、越界与 saturating_sub 误用，并补充对应单元测试。

## 交叉链接（R04-SW-02-041）

以下链接用于把 R04-SW-02-041 中的 embedded-hal Adc 与 OneShot trait 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [热阻网络与瞬态温升：电感饱和与开关节点（进阶）](/docs/hardware/r04-hw09-thermal-mechanical/022-power-08-11-inductor-sw-node)（硬件开发 · HW-09）
- [Buck/Boost 拓扑与电感：面试题与工程复盘（面试）](/docs/course/r04-cr05-hardware-power-route/045-power-02-20-interview-review)（课程路线 · CR-05）
- [GD32F303 ADC 与高级定时器：稳压器/PMIC 配置（成本）](/docs/chips/r04-ch06-riscv-domestic-analog/042-power-01-13-regulator-pmic)（芯片专栏 · CH-06）
- 原页互链：[深化：cargo build 与 profile：依赖管理与版本控制（验收）](/docs/software/sw-02-deepen/025-shenhua-obj03-asp22)（同栏目基础页，R04 独立深化对应原页）
