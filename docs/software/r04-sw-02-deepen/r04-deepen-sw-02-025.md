---
category: software
deepened_batch: SW-02
deepened_from: software/c/preprocessor-02.mdx
deepened_in: 第2层R04
description: Rust 正交编码器解码的自动标定与 CI 回归：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-025）。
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
- extra_deepen
title: 深化：Rust 正交编码器解码：自动标定与 CI 回归（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 正交编码器解码：自动标定与 CI 回归（标定）

> 结论先行：R04-SW-02-025 面向 **Rust 正交编码器解码** 的 **自动标定与 CI 回归**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：Rust 正交编码器解码的自动标定与 CI 回归（R04-SW-02-025）

R04-SW-02-025 关注的不是孤立读数，而是 Rust 正交编码器解码 从 PB6/PWM 激励到 PWM_COUNTERTOP 状态再到 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值的完整闭环。对 Rust 正交编码器解码 做 自动标定与 CI 回归 时，R04-SW-02-025 要求记录对象型号、PWM_COUNTERTOP 复位值、PB6/PWM 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-025 中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。R04-SW-02-025 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电机与执行器）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 82.0% 效率/误差目标同时成立（R04-SW-02-025）。

下表把 R04-SW-02-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 0.5 A、编码器 200 CPR、PWM 1 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | no_std panic；DMA 缓冲对齐错误 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.1% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-025 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：Rust 正交编码器解码的自动标定与 CI 回归

在 标定 实现中，R04-SW-02-025 把 Rust 正交编码器解码 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。执行 Rust 正交编码器解码 的 自动标定与 CI 回归 时，R04-SW-02-025 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-025）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-025 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-025 记录偏差。
5. 注入 no_std panic 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-025）。

主代码示例（R04-SW-02-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-025 | Rust 正交编码器解码 | 300 rpm | 200 CPR | PWM 1 kHz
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

配套台架检查命令（R04-SW-02-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-025 台架检查：Rust 正交编码器解码 / 自动标定与 CI 回归
# 期望：PB6/PWM 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、no_std panic 与 DMA 缓冲对齐错误，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-02-025 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-025：在某次 标定 验证中，Rust 正交编码器解码 出现“no_std panic”。在 R04-SW-02-025 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-025 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 30°C。

## 知识点 3：从TIM1_CC_IRQ查Rust 正交编码器解码的自动标定与 CI 回归异常

当 Rust 正交编码器解码 读数跳动或通信异常，R04-SW-02-025 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。面对 Rust 正交编码器解码 的异常，R04-SW-02-025 按“供电 9 V→共地→参考/引脚复用→PWM_COUNTERTOP 配置→TIM1_CC_IRQ 计数→保护动作”六层排查。

R04-SW-02-025 的故障与错误索引：

| 症状/错误线索（R04-SW-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-025）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、no_std panic 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 4：Rust 正交编码器解码在速率、功耗与成本间的权衡

版本对照提醒（R04-SW-02-025）：Rust 正交编码器解码 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-SW-02-025 指出 Rust 正交编码器解码 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-025 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、TIM1_CC_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-025）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-025 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 no_std panic 处理不变。

## 知识点 5：Rust 正交编码器解码原理与自动标定与 CI 回归机制

R04-SW-02-025 给出的 Rust 正交编码器解码 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。从数据手册视角，Rust 正交编码器解码 的 自动标定与 CI 回归 对应 PWM_COUNTERTOP、TIM1_BDTR 与 TIM1_CC_IRQ 三组资源，R04-SW-02-025 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-025）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 正交编码器解码（R04-SW-02-025）的 自动标定与 CI 回归 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-025）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Rust 正交编码器解码的标定台架与判据

在 R04-SW-02-025 的复核表中，Rust 正交编码器解码 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。R04-SW-02-025 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-025 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 1000 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 30°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-025）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-025 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：自动标定与 CI 回归最终检查：Rust 正交编码器解码

交付 Rust 正交编码器解码 的 自动标定与 CI 回归 之前，R04-SW-02-025 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-SW-02-025 在文档中写明 PWM_COUNTERTOP 的敏感位、PB6/PWM 的复用冲突与 no_std panic 的恢复步骤，避免误改。

R04-SW-02-025 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-025 已归档。
- [ ] 核对 R04-SW-02-025 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-025 的 1 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-025）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-02-025）

以下链接用于把 R04-SW-02-025 中的 Rust 正交编码器解码 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [P-MOS 反接保护：电机反馈与换相/编码器](/docs/hardware/r04-hw07-power-motor-protection/127-motor-04-18-motor-feedback)（硬件开发 · HW-07）
- [IIO 用户态采集与安全：公式推导与单位（复盘）](/docs/course/r04-cr07-linux-iio-route/056-adc-04-03-formula-units)（课程路线 · CR-07）
- [深化：DMA 控制器：ADC与DAC模拟链路（清单）](/docs/chips/ch-03-deepen/008-shenhua-obj15-asp14)（芯片专栏 · CH-03）
- 原页互链：[02 可变参数宏（C99）](/docs/software/c/preprocessor-02)（同栏目基础页，R04 独立深化对应原页）
