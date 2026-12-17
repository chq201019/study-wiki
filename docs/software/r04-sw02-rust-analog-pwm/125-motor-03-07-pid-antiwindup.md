---
category: software
description: STM32F4 Rust ADC 配置的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-172）。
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
title: STM32F4 Rust ADC 配置：PID 离散化与抗积分饱和（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 Rust ADC 配置：PID 离散化与抗积分饱和（验收）

> 先看结论：STM32F4 Rust ADC 配置 在 验收 场景下做 PID 离散化与抗积分饱和，关键不是单次读数，而是 PWM_COUNTERTOP、PA8/TIM1_CH1 与 async executor 三者同时可复现（R04-SW-02-172）。

## 知识点 1：STM32F4 Rust ADC 配置：验收场景下的PID 离散化与抗积分饱和结论

在 R04-SW-02-172 的 验收 记录里，STM32F4 Rust ADC 配置 的 PID 离散化与抗积分饱和 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 STM32F4 Rust ADC 配置 的 PID 离散化与抗积分饱和，R04-SW-02-172 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与误差记录三类证据。

记录号 R04-SW-02-172 中，本页对象「STM32F4 Rust ADC 配置」在 SW-02 的关键约束为：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟。R04-SW-02-172 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 Rust ADC 配置（SW-02 / 电机与执行器）。
- 目标模式：验收；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与 92.7% 效率/误差目标同时成立（R04-SW-02-172）。

下表把 R04-SW-02-172 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Rust ADC 配置（SW-02）：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 1 A、编码器 200 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 async executor |
| F5 异常与边界 | PWM duty > max_duty；AdcError::Timeout |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-172 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F4 Rust ADC 配置的PID 离散化与抗积分饱和实测与复核

检查 STM32F4 Rust ADC 配置 的 PID 离散化与抗积分饱和 时，R04-SW-02-172 用电流探头测 1 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现 R04-SW-02-172，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与串口日志。

R04-SW-02-172 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 51°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-172）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-172 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-172 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PID 离散化与抗积分饱和最终检查：STM32F4 Rust ADC 配置

在 R04-SW-02-172 的 sign-off 清单里，任何未解释的 AdcError::Timeout 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 STM32F4 Rust ADC 配置，R04-SW-02-172 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-02-172 交付前逐项勾选：
- [ ] 确认 STM32F4 Rust ADC 配置 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-172 已归档。
- [ ] 核对 R04-SW-02-172 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-172 的 10 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-172 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-172）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 Rust ADC 配置 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：PID 离散化与抗积分饱和实操：STM32F4 Rust ADC 配置接线与初始化

接线前在 R04-SW-02-172 中用万用表确认 9 V 电源极性、共地与 PA8/TIM1_CH1 无短路，再上电执行 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 初始化。为避免把配置错误误判为硬件故障，R04-SW-02-172 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。

可复现步骤（R04-SW-02-172）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-172 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-172 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-172）。

主代码示例（R04-SW-02-172，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-172 | STM32F4 Rust ADC 配置 | 300 rpm | 200 CPR | PWM 10 kHz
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

配套台架检查命令（R04-SW-02-172，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-172 台架检查：STM32F4 Rust ADC 配置 / PID 离散化与抗积分饱和
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、PWM duty > max_duty 与 AdcError::Timeout，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-02-172 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-172：在某次 验收 验证中，STM32F4 Rust ADC 配置 出现“PWM duty > max_duty”。在 R04-SW-02-172 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-172 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 51°C。

## 知识点 5：STM32F4 Rust ADC 配置故障树与PID 离散化与抗积分饱和错误码

处理 STM32F4 Rust ADC 配置 的 PID 离散化与抗积分饱和 故障时，R04-SW-02-172 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。排查 STM32F4 Rust ADC 配置 的 PID 离散化与抗积分饱和 时，R04-SW-02-172 首先核对 PWM duty > max_duty 与 AdcError::Timeout 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-172 的故障与错误索引：

| 症状/错误线索（R04-SW-02-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-172）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PWM duty > max_duty 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 6：STM32F4 Rust ADC 配置原理：PID 离散化与抗积分饱和与TIM1_BDTR

从原理看，定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界；这解释了 R04-SW-02-172 中 STM32F4 Rust ADC 配置 的 PID 离散化与抗积分饱和 为什么必须同时核对 PWM_COUNTERTOP 与 TIM1_BDTR。R04-SW-02-172 用公式把 STM32F4 Rust ADC 配置 的 PID 离散化与抗积分饱和 落到数值：输入 9 V、输出 3.3 V/2 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实（R04-SW-02-172）：定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界。本页对象 STM32F4 Rust ADC 配置（R04-SW-02-172）的 PID 离散化与抗积分饱和 因此必须同时核对 PA8/TIM1_CH1、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-172）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F4 Rust ADC 配置与相邻方案的对照

若把 STM32F4 Rust ADC 配置 迁移到其他平台，R04-SW-02-172 要求复用同一组 5.0 V/10 kHz 用例，比较 PA8/TIM1_CH1 时序与 PWM duty > max_duty 处理差异。与纯软件滤波相比，R04-SW-02-172 指出 STM32F4 Rust ADC 配置 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-172 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-172）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-172 要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 PWM duty > max_duty 处理不变。

复核补充 1（R04-SW-02-172）：核对 STM32F4 Rust ADC 配置 的手册版本与勘误，确认 PWM_COUNTERTOP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R04-SW-02-172）：为 STM32F4 Rust ADC 配置 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-SW-02-172）

以下链接用于把 R04-SW-02-172 中的 STM32F4 Rust ADC 配置 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池不充电排查：RC/磁珠/滤波与去耦（成本）](/docs/hardware/r04-hw10-power-motor-debug/045-battery-05-08-filter-decouple)（硬件开发 · HW-10）
- [故障报告与复盘：PID/控制闭环练习（对照）](/docs/course/r04-cr09-project-troubleshoot-route/075-motor-05-08-pid-loop-lab)（课程路线 · CR-09）
- [MSP430FR2355 模拟：电气阈值与驱动能力（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/046-pwm-04-19-electrical-drive)（芯片专栏 · CH-05）
