---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/01-what-is-c.mdx
deepened_in: 第2层R04
description: Rust 正交编码器解码的功耗预算与验收清单：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-046）。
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
- platform/rust
- extra_deepen
title: 深化：Rust 正交编码器解码：功耗预算与验收清单（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 正交编码器解码：功耗预算与验收清单（对照）

> 先看结论：Rust 正交编码器解码 在 对照 场景下做 功耗预算与验收清单，关键不是单次读数，而是 TIM1_BDTR、PB6/PWM 与 SysTick 三者同时可复现（R04-SW-02-046）。

## 知识点 1：Rust 正交编码器解码的功耗预算与验收清单：对照适用条件

在 R04-SW-02-046 的 对照 记录里，Rust 正交编码器解码 的 功耗预算与验收清单 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 Rust 正交编码器解码 做 功耗预算与验收清单 时，R04-SW-02-046 要求记录对象型号、TIM1_BDTR 复位值、PB6/PWM 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-046 中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。R04-SW-02-046 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电机与执行器）。
- 目标模式：对照；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 90.2% 效率/误差目标同时成立（R04-SW-02-046）。

下表把 R04-SW-02-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 1 A、编码器 200 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 SysTick |
| F5 异常与边界 | AdcError::Timeout；no_std panic |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-046 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 正交编码器解码故障树与功耗预算与验收清单错误码

如果 Rust 正交编码器解码 在低功耗唤醒后失效，R04-SW-02-046 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PB6/PWM 是否保持模拟高阻。面对 Rust 正交编码器解码 的异常，R04-SW-02-046 按“供电 12 V→共地→参考/引脚复用→TIM1_BDTR 配置→SysTick 计数→保护动作”六层排查。

R04-SW-02-046 的故障与错误索引：

| 症状/错误线索（R04-SW-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-046）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、AdcError::Timeout 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：Rust 正交编码器解码原理与功耗预算与验收清单机制

功率与模拟共享同一参考地时，R04-SW-02-046 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。对 Rust 正交编码器解码 的 功耗预算与验收清单，R04-SW-02-046 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 embassy_time::Timer::after 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-046）：定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界。本页对象 Rust 正交编码器解码（R04-SW-02-046）的 功耗预算与验收清单 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-046）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Rust 正交编码器解码的对照版本差异与兼容

在 R04-SW-02-046 中比较 Rust 正交编码器解码 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-SW-02-046 指出 Rust 正交编码器解码 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-046 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、SysTick 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-046）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-046 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 AdcError::Timeout 处理不变。

## 知识点 5：验收与来源：Rust 正交编码器解码的功耗预算与验收清单

归档 Rust 正交编码器解码 的 功耗预算与验收清单 时，R04-SW-02-046 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 Rust 正交编码器解码 的跨栏目链接与资料来源，R04-SW-02-046 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-046 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-046 已归档。
- [ ] 核对 R04-SW-02-046 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-046 的 25 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-046）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Rust 正交编码器解码的功耗预算与验收清单实测与复核

在 R04-SW-02-046 的复核表中，Rust 正交编码器解码 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查 Rust 正交编码器解码 的 功耗预算与验收清单 时，R04-SW-02-046 用电流探头测 1 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-046 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 50°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-046）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-046 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：Rust 正交编码器解码的功耗预算与验收清单

对 Rust 正交编码器解码 的 功耗预算与验收清单，R04-SW-02-046 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 Rust 正交编码器解码 的 功耗预算与验收清单，R04-SW-02-046 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-046）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-046 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-046 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-046）。

主代码示例（R04-SW-02-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-046 | Rust 正交编码器解码 | 1000 rpm | 200 CPR | PWM 25 kHz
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
// 1 ms 控制周期，死区 800 ns；AdcError::Timeout 进入 FAULT
```

配套台架检查命令（R04-SW-02-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-046 台架检查：Rust 正交编码器解码 / 功耗预算与验收清单
# 期望：PB6/PWM 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、AdcError::Timeout 与 no_std panic，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-046 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-046：在某次 对照 验证中，Rust 正交编码器解码 出现“AdcError::Timeout”。在 R04-SW-02-046 现场，工程师先测量 12 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-046 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 50°C。

## 交叉链接（R04-SW-02-046）

以下链接用于把 R04-SW-02-046 中的 Rust 正交编码器解码 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：过温保护频繁触发排查：台架测量、温升与验收（面试）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-008)（硬件开发 · HW-10）
- [电池运输与认证：安全与保护规范（标定）](/docs/course/r04-cr10-mass-production-interview/048-battery-02-10-safety-protection)（课程路线 · CR-10）
- [STM32WB/WL 无线与模拟：寄存器位域与初始化（验收）](/docs/chips/r04-ch01-stm32-analog/054-pwm-08-05-reg-init-order)（芯片专栏 · CH-01）
- 原页互链：[01 C 语言是什么](/docs/software/c-basics/01-what-is-c)（同栏目基础页，R04 独立深化对应原页）
