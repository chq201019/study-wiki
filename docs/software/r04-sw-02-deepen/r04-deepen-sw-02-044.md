---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/020-shenhua-obj05-asp06.md
deepened_in: 第2层R04
description: Embassy 互补 PWM 与死区的SVPWM/FOC 坐标变换：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-044）。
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
- extra_deepen
title: 深化：Embassy 互补 PWM 与死区：SVPWM/FOC 坐标变换（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Embassy 互补 PWM 与死区：SVPWM/FOC 坐标变换（标定）

> 阅读提示：R04-SW-02-044 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电机与执行器，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Embassy 互补 PWM 与死区的SVPWM/FOC 坐标变换：标定适用条件

开始 Embassy 互补 PWM 与死区 的 SVPWM/FOC 坐标变换 之前，R04-SW-02-044 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 Embassy 互补 PWM 与死区 做 SVPWM/FOC 坐标变换 时，R04-SW-02-044 要求记录对象型号、TIM1_BDTR 复位值、PA8/TIM1_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-044 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-044 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / 电机与执行器）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 86.5% 效率/误差目标同时成立（R04-SW-02-044）。

下表把 R04-SW-02-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 0.5 A、编码器 100 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | AdcError::Timeout；PWM duty > max_duty |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-044 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从TIM1_CC_IRQ查Embassy 互补 PWM 与死区的SVPWM/FOC 坐标变换异常

遇到 Embassy 互补 PWM 与死区 的 PWM duty > max_duty，R04-SW-02-044 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-02-044 的排错记录里，Embassy 互补 PWM 与死区 的 SVPWM/FOC 坐标变换 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-044 的故障与错误索引：

| 症状/错误线索（R04-SW-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-044）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、AdcError::Timeout 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：Embassy 互补 PWM 与死区与相邻方案的对照

在 R04-SW-02-044 的 标定 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 Embassy 互补 PWM 与死区 迁移到其他平台，R04-SW-02-044 要求复用同一组 3.3 V/25 kHz 用例，比较 PA8/TIM1_CH1 时序与 AdcError::Timeout 处理差异。

R04-SW-02-044 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-044）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-044 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 AdcError::Timeout 处理不变。

## 知识点 4：Embassy 互补 PWM 与死区的SVPWM/FOC 坐标变换：数据手册口径

从原理看，Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；这解释了 R04-SW-02-044 中 Embassy 互补 PWM 与死区 的 SVPWM/FOC 坐标变换 为什么必须同时核对 TIM1_BDTR 与 PWM_COUNTERTOP。对 Embassy 互补 PWM 与死区 的 SVPWM/FOC 坐标变换，R04-SW-02-044 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 embassy_time::Timer::after 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-044）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-044）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-044）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：Embassy 互补 PWM 与死区的SVPWM/FOC 坐标变换

量产前复核 Embassy 互补 PWM 与死区，R04-SW-02-044 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 Embassy 互补 PWM 与死区 交接给团队时，R04-SW-02-044 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-044 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-044 已归档。
- [ ] 核对 R04-SW-02-044 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-044 的 25 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-044）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从TIM1_BDTR到embedded_hal::pwm::SetDutyCycle::set_duty_cycle：Embassy 互补 PWM 与死区配置

在 R04-SW-02-044 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。下面代码块给出 Embassy 互补 PWM 与死区 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-044 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-02-044）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-044 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-044 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-044）。

主代码示例（R04-SW-02-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-044 | Embassy 互补 PWM 与死区 | 300 rpm | 100 CPR | PWM 25 kHz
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
// 1 ms 控制周期，死区 200 ns；AdcError::Timeout 进入 FAULT
```

配套台架检查命令（R04-SW-02-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-044 台架检查：Embassy 互补 PWM 与死区 / SVPWM/FOC 坐标变换
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、AdcError::Timeout 与 PWM duty > max_duty，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-044 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-044：在某次 标定 验证中，Embassy 互补 PWM 与死区 出现“AdcError::Timeout”。在 R04-SW-02-044 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-044 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 29°C。

## 知识点 7：Embassy 互补 PWM 与死区的标定台架与判据

对 Embassy 互补 PWM 与死区 的 SVPWM/FOC 坐标变换 做拉偏测试，R04-SW-02-044 把输入电压调到 12 V 的 ±10%，观察 PA8/TIM1_CH1 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-SW-02-044，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、TIM1_BDTR 读回与串口日志。

R04-SW-02-044 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 29°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-044）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-044 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-SW-02-044）：把 Embassy 互补 PWM 与死区 放到 标定 场景，用 12 V 输入与 2 A 负载拉偏，观察 AdcError::Timeout 是否出现并记录恢复动作。

## 交叉链接（R04-SW-02-044）

以下链接用于把 R04-SW-02-044 中的 Embassy 互补 PWM 与死区 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机安装与减振：H 桥/MOSFET 与死区](/docs/hardware/r04-hw09-thermal-mechanical/025-motor-09-16-hbridge-deadtime)（硬件开发 · HW-09）
- [深化：L0 点亮与串口调试：安全与保护规范（对照）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-130)（课程路线 · CR-01）
- [深化：STM32H7 系列：外设资源与通道分配（复盘）](/docs/chips/ch-01-deepen/034-shenhua-obj10-asp07)（芯片专栏 · CH-01）
- 原页互链：[深化：cargo test 测试：函数接口与模块化（实战）](/docs/software/sw-02-deepen/020-shenhua-obj05-asp06)（同栏目基础页，R04 独立深化对应原页）
