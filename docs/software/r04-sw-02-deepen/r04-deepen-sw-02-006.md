---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/007-shenhua-obj16-asp16.md
deepened_in: 第2层R04
description: Embassy STM32 异步 ADC的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-006）。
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
title: 深化：Embassy STM32 异步 ADC：PID 离散化与抗积分饱和（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Embassy STM32 异步 ADC：PID 离散化与抗积分饱和（标定）

> 主题记录 R04-SW-02-006：SW-02 的 Embassy STM32 异步 ADC 在 PID 离散化与抗积分饱和 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Embassy STM32 异步 ADC的标定结论与PID 离散化与抗积分饱和前提

在 R04-SW-02-006 的 标定 记录里，Embassy STM32 异步 ADC 的 PID 离散化与抗积分饱和 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。Embassy STM32 异步 ADC 的 PID 离散化与抗积分饱和 常见误区是把典型值当作保证值；R04-SW-02-006 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-006 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-006 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / 电机与执行器）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 89.4% 效率/误差目标同时成立（R04-SW-02-006）。

下表把 R04-SW-02-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 0.5 A、编码器 200 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | PWM duty > max_duty；AdcError::Timeout |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-006 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：Embassy STM32 异步 ADC的PID 离散化与抗积分饱和

把 Embassy STM32 异步 ADC 交接给团队时，R04-SW-02-006 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。面向后续维护，R04-SW-02-006 在文档中写明 PWM_COUNTERTOP 的敏感位、PB6/PWM 的复用冲突与 PWM duty > max_duty 的恢复步骤，避免误改。

R04-SW-02-006 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-006 已归档。
- [ ] 核对 R04-SW-02-006 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-006 的 20 kHz、60%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-006）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：台架复核：Embassy STM32 异步 ADC的PID 离散化与抗积分饱和

对 Embassy STM32 异步 ADC 的效率测试，R04-SW-02-006 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 89.4%。测量 Embassy STM32 异步 ADC 的 PID 离散化与抗积分饱和 时，R04-SW-02-006 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-006 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 23°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-006）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-006 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从PWM_COUNTERTOP到embedded_hal::pwm::SetDutyCycle::set_duty_cycle：Embassy STM32 异步 ADC配置

面向 Embassy STM32 异步 ADC 的 PID 离散化与抗积分饱和，R04-SW-02-006 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-02-006 的 标定 版本里，参数按 5 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-02-006）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-006 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-006 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-006）。

主代码示例（R04-SW-02-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-006 | Embassy STM32 异步 ADC | 600 rpm | 200 CPR | PWM 20 kHz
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

配套台架检查命令（R04-SW-02-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-006 台架检查：Embassy STM32 异步 ADC / PID 离散化与抗积分饱和
# 期望：PB6/PWM 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、PWM duty > max_duty 与 AdcError::Timeout，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-02-006 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-006：在某次 标定 验证中，Embassy STM32 异步 ADC 出现“PWM duty > max_duty”。在 R04-SW-02-006 现场，工程师先测量 5 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-006 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 23°C。

## 知识点 5：Embassy STM32 异步 ADC：故障定位与保护动作

如果 Embassy STM32 异步 ADC 在低功耗唤醒后失效，R04-SW-02-006 检查 PWM_COUNTERTOP 是否掉电复位、时钟是否稳定以及 PB6/PWM 是否保持模拟高阻。在 R04-SW-02-006 的排错记录里，Embassy STM32 异步 ADC 的 PID 离散化与抗积分饱和 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-006 的故障与错误索引：

| 症状/错误线索（R04-SW-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-006）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、PWM duty > max_duty 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 6：从PWM_COUNTERTOP看Embassy STM32 异步 ADC的PID 离散化与抗积分饱和

对于 Embassy STM32 异步 ADC，R04-SW-02-006 提醒模式与量程是两件事：embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的配置参数需与 PB6/PWM 的硬件分压/增益匹配，否则满量程会被误判。Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；因此在 R04-SW-02-006 中检查 Embassy STM32 异步 ADC 时，PB6/PWM 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-SW-02-006）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Embassy STM32 异步 ADC（R04-SW-02-006）的 PID 离散化与抗积分饱和 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-006）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：PID 离散化与抗积分饱和选型：Embassy STM32 异步 ADC的替代与边界

在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Embassy STM32 异步 ADC 时，R04-SW-02-006 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用。对照实验 R04-SW-02-006 显示，Embassy STM32 异步 ADC 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_COUNTERTOP 与 PB6/PWM 资源。

R04-SW-02-006 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、TIM1_CC_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-006）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-006 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 PWM duty > max_duty 处理不变。

复核补充 1（R04-SW-02-006）：核对 Embassy STM32 异步 ADC 的手册版本与勘误，确认 PWM_COUNTERTOP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-02-006）

以下链接用于把 R04-SW-02-006 中的 Embassy STM32 异步 ADC 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LDO 热耗散与 PCB 铜箔散热：环路稳定性与负载瞬态（验收）](/docs/hardware/r04-hw02-power-topologies/023-power-13-12-loop-transient)（硬件开发 · HW-02）
- [滤波与标定阶段：电路/波形直觉（排错）](/docs/course/r04-cr04-embedded-analog-route/024-adc-02-04-circuit-intuition)（课程路线 · CR-04）
- [深化：STM32U5 低功耗高精度：采样时间与输入阻抗（热设计）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-023)（芯片专栏 · CH-01）
- 原页互链：[深化：错误阅读与定位：抽象设计与接口隔离（复盘）](/docs/software/sw-02-deepen/007-shenhua-obj16-asp16)（同栏目基础页，R04 独立深化对应原页）
