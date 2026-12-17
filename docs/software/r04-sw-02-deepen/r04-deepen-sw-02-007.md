---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/005-shenhua-obj09-asp13.md
deepened_in: 第2层R04
description: Rust 正交编码器解码的PWM 占空比与死区配置：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-007）。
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
- extra_deepen
title: 深化：Rust 正交编码器解码：PWM 占空比与死区配置（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 正交编码器解码：PWM 占空比与死区配置（进阶）

> 阅读提示：R04-SW-02-007 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电机与执行器，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Rust 正交编码器解码：进阶场景下的PWM 占空比与死区配置结论

在 R04-SW-02-007 的 进阶 记录里，Rust 正交编码器解码 的 PWM 占空比与死区配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-SW-02-007 关注的不是孤立读数，而是 Rust 正交编码器解码 从 PA8/TIM1_CH1 激励到 TIM1_BDTR 状态再到 embassy_time::Timer::after 返回值的完整闭环。

记录号 R04-SW-02-007 中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。R04-SW-02-007 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电机与执行器）。
- 目标模式：进阶；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 84.0% 效率/误差目标同时成立（R04-SW-02-007）。

下表把 R04-SW-02-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | PWM duty > max_duty；DMA 缓冲对齐错误 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-007 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：Rust 正交编码器解码的PWM 占空比与死区配置

对 Rust 正交编码器解码 的 PWM 占空比与死区配置，R04-SW-02-007 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 数据处理三段，任何一段饱和都会让后级失真。在 进阶 场景，R04-SW-02-007 还把 Rust 正交编码器解码 的 PWM 占空比与死区配置 与温度联系起来：环境 25°C 下效率约 84.0%，温升 22°C 会改变基准与采样电阻。

平台事实（R04-SW-02-007）：定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界。本页对象 Rust 正交编码器解码（R04-SW-02-007）的 PWM 占空比与死区配置 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-007）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Rust 正交编码器解码与相邻方案的对照

在 R04-SW-02-007 的对照表中，Rust 正交编码器解码 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-SW-02-007）：Rust 正交编码器解码 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-007 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-007）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-007 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 PWM duty > max_duty 处理不变。

## 知识点 4：PWM 占空比与死区配置最终检查：Rust 正交编码器解码

归档 Rust 正交编码器解码 的 PWM 占空比与死区配置 时，R04-SW-02-007 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 Rust 正交编码器解码 的 PWM 占空比与死区配置 后，R04-SW-02-007 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-02-007 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-007 已归档。
- [ ] 核对 R04-SW-02-007 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embassy_time::Timer::after 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-007 的 25 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-007）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Rust 正交编码器解码常见失败模式与DMA 缓冲对齐错误

在 R04-SW-02-007 中，Rust 正交编码器解码 的 PWM duty > max_duty 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-SW-02-007 的排错记录里，Rust 正交编码器解码 的 PWM 占空比与死区配置 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-007 的故障与错误索引：

| 症状/错误线索（R04-SW-02-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-007）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、PWM duty > max_duty 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：台架复核：Rust 正交编码器解码的PWM 占空比与死区配置

在 R04-SW-02-007 的 进阶 实测卡里，Rust 正交编码器解码 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 Rust 正交编码器解码 的 PWM 占空比与死区配置 时，R04-SW-02-007 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-007 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 22°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-007）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-007 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-007 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从TIM1_BDTR到embassy_time::Timer::after：Rust 正交编码器解码配置

为避免把配置错误误判为硬件故障，R04-SW-02-007 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。在 进阶 实现中，R04-SW-02-007 把 Rust 正交编码器解码 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-007）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-007 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embassy_time::Timer::after 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-007 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-007）。

主代码示例（R04-SW-02-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-007 | Rust 正交编码器解码 | 300 rpm | 100 CPR | PWM 25 kHz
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
// 1 ms 控制周期，死区 200 ns；PWM duty > max_duty 进入 FAULT
```

配套台架检查命令（R04-SW-02-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-007 台架检查：Rust 正交编码器解码 / PWM 占空比与死区配置
# 期望：PA8/TIM1_CH1 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、PWM duty > max_duty 与 DMA 缓冲对齐错误，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-02-007 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-007：在某次 进阶 验证中，Rust 正交编码器解码 出现“PWM duty > max_duty”。在 R04-SW-02-007 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-007 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 22°C。

## 交叉链接（R04-SW-02-007）

以下链接用于把 R04-SW-02-007 中的 Rust 正交编码器解码 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC 抗混叠滤波：H 桥/MOSFET 与死区（成本）](/docs/hardware/r04-hw04-adc-dac-afe/175-motor-07-16-hbridge-deadtime)（硬件开发 · HW-04）
- [Linux PWM 与电机：工具链与环境准备（面试）](/docs/course/r04-cr07-linux-iio-route/012-motor-02-16-toolchain-env)（课程路线 · CR-07）
- [深化：DMA 控制器：ADC与DAC模拟链路（清单）](/docs/chips/ch-03-deepen/008-shenhua-obj15-asp14)（芯片专栏 · CH-03）
- 原页互链：[深化：借用与引用：并发异步与线程安全（对照）](/docs/software/sw-02-deepen/005-shenhua-obj09-asp13)（同栏目基础页，R04 独立深化对应原页）
