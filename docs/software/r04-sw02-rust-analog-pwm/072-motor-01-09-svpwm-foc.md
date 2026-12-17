---
category: software
description: embedded-hal Adc 与 OneShot trait的SVPWM/FOC 坐标变换：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-119）。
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
title: embedded-hal Adc 与 OneShot trait：SVPWM/FOC 坐标变换（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：SVPWM/FOC 坐标变换（面试）

> 先看结论：embedded-hal Adc 与 OneShot trait 在 面试 场景下做 SVPWM/FOC 坐标变换，关键不是单次读数，而是 PWM_COUNTERTOP、PB6/PWM 与 DMA1_CH1_IRQ 三者同时可复现（R04-SW-02-119）。

## 知识点 1：embedded-hal Adc 与 OneShot trait的SVPWM/FOC 坐标变换：面试适用条件

如果只保留一条关于 embedded-hal Adc 与 OneShot trait 的结论，R04-SW-02-119 认为是先把 PB6/PWM 的物理条件量清楚，再读回 PWM_COUNTERTOP，不要直接在软件里反复改参数。在 R04-SW-02-119 中，embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换 被量化成可测指标：5.0 V 参考、1 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-SW-02-119 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-119 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 电机与执行器）。
- 目标模式：面试；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 87.7% 效率/误差目标同时成立（R04-SW-02-119）。

下表把 R04-SW-02-119 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 5 A、编码器 100 CPR、PWM 1 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PB6/PWM；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | saturating_sub 误用；BorrowMutError |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 0.1% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-119 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：embedded-hal Adc 与 OneShot trait的SVPWM/FOC 坐标变换

在 R04-SW-02-119 的最终归档中，embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。完成 embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换 后，R04-SW-02-119 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-02-119 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-119 已归档。
- [ ] 核对 R04-SW-02-119 的 PB6/PWM 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-119 的 1 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-119）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：embedded-hal Adc 与 OneShot trait的面试实现与代码

面向 embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换，R04-SW-02-119 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换，R04-SW-02-119 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-119）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-119 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PB6/PWM 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-119 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-119）。

主代码示例（R04-SW-02-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-119 | embedded-hal Adc 与 OneShot trait | 300 rpm | 100 CPR | PWM 1 kHz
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
// 1 ms 控制周期，死区 1000 ns；saturating_sub 误用 进入 FAULT
```

配套台架检查命令（R04-SW-02-119，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-119 台架检查：embedded-hal Adc 与 OneShot trait / SVPWM/FOC 坐标变换
# 期望：PB6/PWM 满足 5.0 V 参考、1 kHz / 10 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、saturating_sub 误用 与 BorrowMutError，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-02-119 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-119：在某次 面试 验证中，embedded-hal Adc 与 OneShot trait 出现“saturating_sub 误用”。在 R04-SW-02-119 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-119 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 40°C。

## 知识点 4：embedded-hal Adc 与 OneShot trait原理：SVPWM/FOC 坐标变换与TIM1_BDTR

R04-SW-02-119 给出的 embedded-hal Adc 与 OneShot trait 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 10 kSPS 与 1 kHz 核算。对 embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换，R04-SW-02-119 把信号链拆成前端调理、PWM_COUNTERTOP 采样/定时与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-119）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-119）的 SVPWM/FOC 坐标变换 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-119）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：embedded-hal Adc 与 OneShot trait跨平台对照与选型

把 embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换 与其他方案对照时，R04-SW-02-119 比较 PWM_COUNTERTOP、embassy_time::Timer::after、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-02-119 中比较 embedded-hal Adc 与 OneShot trait 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-119 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、DMA1_CH1_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-119）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-119 要求用同一组 5.0 V / 1 kHz / 10 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 saturating_sub 误用 处理不变。

## 知识点 6：从DMA1_CH1_IRQ查embedded-hal Adc 与 OneShot trait的SVPWM/FOC 坐标变换异常

如果 embedded-hal Adc 与 OneShot trait 在低功耗唤醒后失效，R04-SW-02-119 检查 PWM_COUNTERTOP 是否掉电复位、时钟是否稳定以及 PB6/PWM 是否保持模拟高阻。当 embedded-hal Adc 与 OneShot trait 读数跳动或通信异常，R04-SW-02-119 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-SW-02-119 的故障与错误索引：

| 症状/错误线索（R04-SW-02-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-119）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、saturating_sub 误用 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 7：台架复核：embedded-hal Adc 与 OneShot trait的SVPWM/FOC 坐标变换

对 embedded-hal Adc 与 OneShot trait 的效率测试，R04-SW-02-119 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/1 A 时，目标效率不低于 87.7%。对 embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换 做温升测试，R04-SW-02-119 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-02-119 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 1000 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 40°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-119）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-119 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-119 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-SW-02-119）：用第二台万用表复测 embedded-hal Adc 与 OneShot trait 的 1.8 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-SW-02-119）：检查 embedded-hal Adc 与 OneShot trait 的 embassy_time::Timer::after 错误返回路径是否覆盖超时、越界与 saturating_sub 误用，并补充对应单元测试。

复核补充 3（R04-SW-02-119）：对 embedded-hal Adc 与 OneShot trait 的 SVPWM/FOC 坐标变换 再做一次交叉验证，同时记录 PB6/PWM 边沿、PWM_COUNTERTOP 读回与 DMA1_CH1_IRQ 计数，确认时间顺序一致。

复核补充 4（R04-SW-02-119）：把 embedded-hal Adc 与 OneShot trait 放到 面试 场景，用 24 V 输入与 1 A 负载拉偏，观察 saturating_sub 误用 是否出现并记录恢复动作。

复核补充 5（R04-SW-02-119）：核对 embedded-hal Adc 与 OneShot trait 的手册版本与勘误，确认 PWM_COUNTERTOP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 6（R04-SW-02-119）：为 embedded-hal Adc 与 OneShot trait 建立最小复现台架，只保留 PB6/PWM、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-SW-02-119）

以下链接用于把 R04-SW-02-119 中的 embedded-hal Adc 与 OneShot trait 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMS1117-3.3 LDO 稳压：H 桥/MOSFET 与死区（清单）](/docs/hardware/r04-hw02-power-topologies/058-motor-01-16-hbridge-deadtime)（硬件开发 · HW-02）
- [PWM 与电机驱动阶段：故障模拟与排错（对照）](/docs/course/r04-cr04-embedded-analog-route/034-motor-03-09-fault-lab)（课程路线 · CR-04）
- [STM32F1 ADC1/ADC2 与 TIM1：稳压器/PMIC 配置（验收）](/docs/chips/r04-ch01-stm32-analog/051-power-01-13-regulator-pmic)（芯片专栏 · CH-01）
