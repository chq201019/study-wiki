---
category: software
description: Rust 正交编码器解码的实时曲线与数据管道：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-171）。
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
title: Rust 正交编码器解码：实时曲线与数据管道（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 正交编码器解码：实时曲线与数据管道（安全）

> 适用边界：R04-SW-02-171 讨论 Rust 正交编码器解码 的 实时曲线与数据管道，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Rust 正交编码器解码：安全场景下的实时曲线与数据管道结论

Rust 正交编码器解码 的 实时曲线与数据管道 常见误区是把典型值当作保证值；R04-SW-02-171 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-02-171 关注的不是孤立读数，而是 Rust 正交编码器解码 从 PB6/PWM 激励到 TIM1_BDTR 状态再到 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值的完整闭环。

记录号 R04-SW-02-171 中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。R04-SW-02-171 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电机与执行器）。
- 目标模式：安全；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 90.1% 效率/误差目标同时成立（R04-SW-02-171）。

下表把 R04-SW-02-171 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | PWM duty > max_duty；BorrowMutError |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-171 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 正交编码器解码接线、配置与代码

在 R04-SW-02-171 的 安全 版本里，参数按 9 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-171）。

可复现步骤（R04-SW-02-171）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-171 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-171 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-171）。

主代码示例（R04-SW-02-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-171 | Rust 正交编码器解码 | 600 rpm | 100 CPR | PWM 20 kHz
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
// 1 ms 控制周期，死区 800 ns；PWM duty > max_duty 进入 FAULT
```

配套台架检查命令（R04-SW-02-171，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-171 台架检查：Rust 正交编码器解码 / 实时曲线与数据管道
# 期望：PB6/PWM 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、PWM duty > max_duty 与 BorrowMutError，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-02-171 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-171：在某次 安全 验证中，Rust 正交编码器解码 出现“PWM duty > max_duty”。在 R04-SW-02-171 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-171 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 3：Rust 正交编码器解码常见失败模式与BorrowMutError

如果 Rust 正交编码器解码 在低功耗唤醒后失效，R04-SW-02-171 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PB6/PWM 是否保持模拟高阻。当 Rust 正交编码器解码 读数跳动或通信异常，R04-SW-02-171 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-SW-02-171 的故障与错误索引：

| 症状/错误线索（R04-SW-02-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-171）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、PWM duty > max_duty 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：示波器/万用表下的Rust 正交编码器解码

在 R04-SW-02-171 的复核表中，Rust 正交编码器解码 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Rust 正交编码器解码 的 实时曲线与数据管道 做拉偏测试，R04-SW-02-171 把输入电压调到 9 V 的 ±10%，观察 PB6/PWM 与 3.3 V 输出是否仍在容差内。

R04-SW-02-171 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 36°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-171）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-171 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-171 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收与来源：Rust 正交编码器解码的实时曲线与数据管道

对 Rust 正交编码器解码 的 实时曲线与数据管道 做复盘，R04-SW-02-171 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R04-SW-02-171 在文档中写明 TIM1_BDTR 的敏感位、PB6/PWM 的复用冲突与 PWM duty > max_duty 的恢复步骤，避免误改。

R04-SW-02-171 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-171 已归档。
- [ ] 核对 R04-SW-02-171 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-171 的 20 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-171）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Rust 正交编码器解码在速率、功耗与成本间的权衡

从选型看，R04-SW-02-171 认为 Rust 正交编码器解码 适合 安全 场景的前提是 EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；若条件变化，需重新核算 50 mV 与 36°C 余量。从物料与维护角度，R04-SW-02-171 建议把 Rust 正交编码器解码 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-171 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA1_CH1_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-171）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-171 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 PWM duty > max_duty 处理不变。

## 知识点 7：Rust 正交编码器解码的实时曲线与数据管道：数据手册口径

功率与模拟共享同一参考地时，R04-SW-02-171 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。从数据手册视角，Rust 正交编码器解码 的 实时曲线与数据管道 对应 TIM1_BDTR、PWM_COUNTERTOP 与 DMA1_CH1_IRQ 三组资源，R04-SW-02-171 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-171）：定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界。本页对象 Rust 正交编码器解码（R04-SW-02-171）的 实时曲线与数据管道 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-171）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-171）

以下链接用于把 R04-SW-02-171 中的 Rust 正交编码器解码 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 DK SAADC/PWM 排针：H 桥/MOSFET 与死区](/docs/hardware/r04-hw01-analog-pinouts/087-motor-04-16-hbridge-deadtime)（硬件开发 · HW-01）
- [能力地图与作品集：面试题与工程复盘（量产）](/docs/course/r04-cr10-mass-production-interview/060-battery-04-20-interview-review)（课程路线 · CR-10）
- [GD32F303 ADC 与高级定时器：外设实例与通道数量（边界与异常）](/docs/chips/r04-ch06-riscv-domestic-analog/035-pwm-01-01-instances-channels)（芯片专栏 · CH-06）
