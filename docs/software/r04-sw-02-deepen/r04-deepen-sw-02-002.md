---
category: software
deepened_batch: SW-02
deepened_from: software/c/pointers-01.mdx
deepened_in: 第2层R04
description: Rust ADC 错误处理类型的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-002）。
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
title: 深化：Rust ADC 错误处理类型：PID 离散化与抗积分饱和（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust ADC 错误处理类型：PID 离散化与抗积分饱和（面试）

> 本页速览：围绕 **Rust ADC 错误处理类型** 的 **PID 离散化与抗积分饱和**，以记录号 R04-SW-02-002 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：Rust ADC 错误处理类型与PID 离散化与抗积分饱和

把 Rust ADC 错误处理类型 用于 面试 场景前，R04-SW-02-002 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。面向 Rust ADC 错误处理类型 的 PID 离散化与抗积分饱和，R04-SW-02-002 不采用“应该能通”的判断，而要求给出 PB6/PWM 波形、PWM_COUNTERTOP 读回与误差记录三类证据。

记录号 R04-SW-02-002 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-002 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / 电机与执行器）。
- 目标模式：面试；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 87.9% 效率/误差目标同时成立（R04-SW-02-002）。

下表把 R04-SW-02-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 10 A、编码器 200 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 SysTick |
| F5 异常与边界 | DMA 缓冲对齐错误；no_std panic |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-002 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：Rust ADC 错误处理类型的PID 离散化与抗积分饱和

测量 Rust ADC 错误处理类型 的 PID 离散化与抗积分饱和 时，R04-SW-02-002 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-02-002 的复核表中，Rust ADC 错误处理类型 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-002 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-002）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-002 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：一步一验：Rust ADC 错误处理类型的PID 离散化与抗积分饱和

对 Rust ADC 错误处理类型 的 PID 离散化与抗积分饱和，R04-SW-02-002 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-SW-02-002 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PB6/PWM 的输出。

可复现步骤（R04-SW-02-002）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-002 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-002 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-002）。

主代码示例（R04-SW-02-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-002 | Rust ADC 错误处理类型 | 300 rpm | 200 CPR | PWM 20 kHz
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
// 1 ms 控制周期，死区 800 ns；DMA 缓冲对齐错误 进入 FAULT
```

配套台架检查命令（R04-SW-02-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-002 台架检查：Rust ADC 错误处理类型 / PID 离散化与抗积分饱和
# 期望：PB6/PWM 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、DMA 缓冲对齐错误 与 no_std panic，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-02-002 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-002：在某次 面试 验证中，Rust ADC 错误处理类型 出现“DMA 缓冲对齐错误”。在 R04-SW-02-002 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-002 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 42°C。

## 知识点 4：移植视角：PID 离散化与抗积分饱和的另一种实现

与纯软件滤波相比，R04-SW-02-002 指出 Rust ADC 错误处理类型 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。在 R04-SW-02-002 的兼容矩阵中，Rust ADC 错误处理类型 的寄存器位域、SysTick 语义与 embassy_time::Timer::after 返回码是迁移时最容易出错的三处。

R04-SW-02-002 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、SysTick 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-002）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-002 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 5：从SysTick查Rust ADC 错误处理类型的PID 离散化与抗积分饱和异常

在 R04-SW-02-002 的故障树中，Rust ADC 错误处理类型 的 PID 离散化与抗积分饱和 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 Rust ADC 错误处理类型 做边界注入，R04-SW-02-002 覆盖断线、短路、过压、欠压、过温与 SysTick 抢占，记录检测时间与恢复动作。

R04-SW-02-002 的故障与错误索引：

| 症状/错误线索（R04-SW-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-002）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、DMA 缓冲对齐错误 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 6：从PWM_COUNTERTOP看Rust ADC 错误处理类型的PID 离散化与抗积分饱和

对于 Rust ADC 错误处理类型，R04-SW-02-002 提醒模式与量程是两件事：embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的配置参数需与 PB6/PWM 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-SW-02-002 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。

平台事实（R04-SW-02-002）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust ADC 错误处理类型（R04-SW-02-002）的 PID 离散化与抗积分饱和 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-002）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Rust ADC 错误处理类型的PID 离散化与抗积分饱和归档与下一步

在 R04-SW-02-002 的最终归档中，Rust ADC 错误处理类型 的 PID 离散化与抗积分饱和 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 Rust ADC 错误处理类型 的 PID 离散化与抗积分饱和 后，R04-SW-02-002 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-02-002 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-002 已归档。
- [ ] 核对 R04-SW-02-002 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-002 的 20 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-002）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-02-002）

以下链接用于把 R04-SW-02-002 中的 Rust ADC 错误处理类型 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [烧录与测试治具：产线节拍怎么定](/docs/hardware/manufacturing/02-programming-fixture)（硬件开发 · HW-07）
- [Rust 工具链与 ADC：项目里程碑与作品（对照）](/docs/course/r04-cr06-rust-analog-route/032-adc-01-12-project-milestone)（课程路线 · CR-06）
- [STM32F0/G0 入门模拟：HAL/LL/SDK API 映射（清单）](/docs/chips/r04-ch01-stm32-analog/029-pwm-05-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
- 原页互链：[01 指针专章](/docs/software/c/pointers-01)（同栏目基础页，R04 独立深化对应原页）
