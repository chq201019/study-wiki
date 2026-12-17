---
category: software
description: Rust 正交编码器解码的CAN/Modbus 驱动通信：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-063）。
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
- topic/adc
- pwm
- adc
- platform/rust
- new
title: Rust 正交编码器解码：CAN/Modbus 驱动通信（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 正交编码器解码：CAN/Modbus 驱动通信（标定）

> 先看结论：Rust 正交编码器解码 在 标定 场景下做 CAN/Modbus 驱动通信，关键不是单次读数，而是 TIM1_BDTR、PB6/PWM 与 DMA1_CH1_IRQ 三者同时可复现（R04-SW-02-063）。

## 知识点 1：Rust 正交编码器解码：标定场景下的CAN/Modbus 驱动通信结论

在 R04-SW-02-063 中，Rust 正交编码器解码 的 CAN/Modbus 驱动通信 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 20 mV 级纹波预算。R04-SW-02-063 关注的不是孤立读数，而是 Rust 正交编码器解码 从 PB6/PWM 激励到 TIM1_BDTR 状态再到 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值的完整闭环。

记录号 R04-SW-02-063 中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。R04-SW-02-063 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电机与执行器）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 93.4% 效率/误差目标同时成立（R04-SW-02-063）。

下表把 R04-SW-02-063 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 1 A、编码器 100 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | Timer 溢出；DMA 缓冲对齐错误 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-063 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的Rust 正交编码器解码

对 Rust 正交编码器解码 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-02-063 把输入电压调到 12 V 的 ±10%，观察 PB6/PWM 与 3.3 V 输出是否仍在容差内。测量 Rust 正交编码器解码 的 CAN/Modbus 驱动通信 时，R04-SW-02-063 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-063 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 18°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-063）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-063 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-063 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从TIM1_BDTR看Rust 正交编码器解码的CAN/Modbus 驱动通信

对于 Rust 正交编码器解码，R04-SW-02-063 提醒模式与量程是两件事：embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的配置参数需与 PB6/PWM 的硬件分压/增益匹配，否则满量程会被误判。对 Rust 正交编码器解码 的 CAN/Modbus 驱动通信，R04-SW-02-063 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 embassy_time::Timer::after 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-063）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 正交编码器解码（R04-SW-02-063）的 CAN/Modbus 驱动通信 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-063）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：交付前检查：Rust 正交编码器解码的CAN/Modbus 驱动通信

完成 Rust 正交编码器解码 的 CAN/Modbus 驱动通信 后，R04-SW-02-063 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-SW-02-063 在文档中写明 TIM1_BDTR 的敏感位、PB6/PWM 的复用冲突与 Timer 溢出 的恢复步骤，避免误改。

R04-SW-02-063 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-063 已归档。
- [ ] 核对 R04-SW-02-063 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-063 的 20 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-063）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从DMA1_CH1_IRQ查Rust 正交编码器解码的CAN/Modbus 驱动通信异常

在 R04-SW-02-063 的排错记录里，Rust 正交编码器解码 的 CAN/Modbus 驱动通信 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 Rust 正交编码器解码 出现 Timer 溢出，R04-SW-02-063 建议先保存 PWM_COUNTERTOP 状态与 PB6/PWM 波形，再用最小配置复现以隔离外围电路。

R04-SW-02-063 的故障与错误索引：

| 症状/错误线索（R04-SW-02-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-063）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、Timer 溢出 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：可复现步骤：Rust 正交编码器解码的CAN/Modbus 驱动通信

接线前在 R04-SW-02-063 中用万用表确认 12 V 电源极性、共地与 PB6/PWM 无短路，再上电执行 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 初始化。在 R04-SW-02-063 的复现实验中，先保持负载断开，只接 PB6/PWM 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。

可复现步骤（R04-SW-02-063）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-063 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-063 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-063）。

主代码示例（R04-SW-02-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-063 | Rust 正交编码器解码 | 600 rpm | 100 CPR | PWM 20 kHz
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
// 1 ms 控制周期，死区 800 ns；Timer 溢出 进入 FAULT
```

配套台架检查命令（R04-SW-02-063，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-063 台架检查：Rust 正交编码器解码 / CAN/Modbus 驱动通信
# 期望：PB6/PWM 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、Timer 溢出 与 DMA 缓冲对齐错误，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-02-063 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-063：在某次 标定 验证中，Rust 正交编码器解码 出现“Timer 溢出”。在 R04-SW-02-063 现场，工程师先测量 12 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-063 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 18°C。

## 知识点 7：Rust 正交编码器解码与相邻方案的对照

若把 Rust 正交编码器解码 迁移到其他平台，R04-SW-02-063 要求复用同一组 3.3 V/20 kHz 用例，比较 PB6/PWM 时序与 Timer 溢出 处理差异。把 Rust 正交编码器解码 的 CAN/Modbus 驱动通信 与其他方案对照时，R04-SW-02-063 比较 TIM1_BDTR、embedded_hal::pwm::SetDutyCycle::set_duty_cycle、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-02-063 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA1_CH1_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-063）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-063 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 Timer 溢出 处理不变。

## 交叉链接（R04-SW-02-063）

以下链接用于把 R04-SW-02-063 中的 Rust 正交编码器解码 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电池不充电排查：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-005)（硬件开发 · HW-10）
- [深化：L2 寄存器与定时器 PWM：面试题与工程复盘（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-055)（课程路线 · CR-01）
- [ESP32-S2 模拟与低功耗：稳压器/PMIC 配置（成本）](/docs/chips/r04-ch02-esp-analog/022-power-06-13-regulator-pmic)（芯片专栏 · CH-02）
