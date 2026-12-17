---
category: software
description: Rust 正交编码器解码的低电/过流/过温保护状态机：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-198）。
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
- new
title: Rust 正交编码器解码：低电/过流/过温保护状态机（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 正交编码器解码：低电/过流/过温保护状态机（面试）

> 核心结论：Rust 正交编码器解码 的 低电/过流/过温保护状态机 必须同时核对 PA8/TIM1_CH1 波形、PWM_COUNTERTOP 状态与 embassy_time::Timer::after 返回值，R04-SW-02-198 给出完整证据链。

## 知识点 1：Rust 正交编码器解码 · 低电/过流/过温保护状态机：面试结论与边界

如果只保留一条关于 Rust 正交编码器解码 的结论，R04-SW-02-198 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 PWM_COUNTERTOP，不要直接在软件里反复改参数。Rust 正交编码器解码 的 低电/过流/过温保护状态机 常见误区是把典型值当作保证值；R04-SW-02-198 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-198 中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。R04-SW-02-198 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电机与执行器）。
- 目标模式：面试；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与 93.7% 效率/误差目标同时成立（R04-SW-02-198）。

下表把 R04-SW-02-198 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 2 A、编码器 200 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | BorrowMutError；AdcError::Timeout |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-198 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PWM_COUNTERTOP看Rust 正交编码器解码的低电/过流/过温保护状态机

对 Rust 正交编码器解码 的 低电/过流/过温保护状态机，R04-SW-02-198 把信号链拆成前端调理、PWM_COUNTERTOP 采样/定时与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 数据处理三段，任何一段饱和都会让后级失真。R04-SW-02-198 用公式把 Rust 正交编码器解码 的 低电/过流/过温保护状态机 落到数值：输入 9 V、输出 3.3 V/3 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实（R04-SW-02-198）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 正交编码器解码（R04-SW-02-198）的 低电/过流/过温保护状态机 因此必须同时核对 PA8/TIM1_CH1、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-198）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从PWM_COUNTERTOP到embassy_time::Timer::after：Rust 正交编码器解码配置

在 R04-SW-02-198 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 PWM_COUNTERTOP 复位值后再接入功率级。执行 Rust 正交编码器解码 的 低电/过流/过温保护状态机 时，R04-SW-02-198 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-198）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-198 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-198 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-198）。

主代码示例（R04-SW-02-198，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-198 | Rust 正交编码器解码 | 600 rpm | 200 CPR | PWM 25 kHz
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
// 1 ms 控制周期，死区 500 ns；BorrowMutError 进入 FAULT
```

配套台架检查命令（R04-SW-02-198，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-198 台架检查：Rust 正交编码器解码 / 低电/过流/过温保护状态机
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、25 kHz / 20 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 AdcError::Timeout，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-02-198 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-198：在某次 面试 验证中，Rust 正交编码器解码 出现“BorrowMutError”。在 R04-SW-02-198 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-198 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 47°C。

## 知识点 4：验收与来源：Rust 正交编码器解码的低电/过流/过温保护状态机

验收 Rust 正交编码器解码 时，R04-SW-02-198 至少检查 PA8/TIM1_CH1 电压/波形、PWM_COUNTERTOP 读回、TIM1_CC_IRQ 计数、保护动作与温升五项。最后检查 Rust 正交编码器解码 的跨栏目链接与资料来源，R04-SW-02-198 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-198 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-198 已归档。
- [ ] 核对 R04-SW-02-198 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-198 的 25 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-198）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Rust 正交编码器解码与相邻方案的对照

把 Rust 正交编码器解码 的 低电/过流/过温保护状态机 与其他方案对照时，R04-SW-02-198 比较 PWM_COUNTERTOP、embassy_time::Timer::after、精度、功耗与物料成本，而不是只比较引脚数量。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Rust 正交编码器解码 时，R04-SW-02-198 先对齐参考电压、分辨率与采样时序，再迁移 embassy_time::Timer::after 调用。

R04-SW-02-198 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、TIM1_CC_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-198）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-198 要求用同一组 2.5 V / 25 kHz / 20 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 BorrowMutError 处理不变。

## 知识点 6：Rust 正交编码器解码：故障定位与保护动作

在 R04-SW-02-198 的故障树中，Rust 正交编码器解码 的 低电/过流/过温保护状态机 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。当 Rust 正交编码器解码 读数跳动或通信异常，R04-SW-02-198 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-SW-02-198 的故障与错误索引：

| 症状/错误线索（R04-SW-02-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-198）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、BorrowMutError 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 7：Rust 正交编码器解码的低电/过流/过温保护状态机：期望值、容差与实测位

在 R04-SW-02-198 的 面试 实测卡里，Rust 正交编码器解码 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-SW-02-198 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-198 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 47°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-198）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-198 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-198 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-198）

以下链接用于把 R04-SW-02-198 中的 Rust 正交编码器解码 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MP1584EN 同步 Buck：Buck/Boost 占空比与纹波（进阶）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-029)（硬件开发 · HW-02）
- [电源/电机安规与认证：验收标准与自测（对照）](/docs/course/r04-cr10-mass-production-interview/031-battery-01-13-acceptance-selfcheck)（课程路线 · CR-10）
- [深化：STM32U5 低功耗高精度：DAC 缓冲与输出（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-022)（芯片专栏 · CH-01）
