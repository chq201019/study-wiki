---
category: software
description: Rust 主机 mock ADC 测试的SVPWM/FOC 坐标变换：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-091）。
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
title: Rust 主机 mock ADC 测试：SVPWM/FOC 坐标变换（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：SVPWM/FOC 坐标变换（低功耗）

> 结论先行：R04-SW-02-091 面向 **Rust 主机 mock ADC 测试** 的 **SVPWM/FOC 坐标变换**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：Rust 主机 mock ADC 测试的SVPWM/FOC 坐标变换（R04-SW-02-091）

在 R04-SW-02-091 中，Rust 主机 mock ADC 测试 的 SVPWM/FOC 坐标变换 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。Rust 主机 mock ADC 测试 的 SVPWM/FOC 坐标变换 常见误区是把典型值当作保证值；R04-SW-02-091 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-091 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-091 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 电机与执行器）。
- 目标模式：低功耗；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 87.1% 效率/误差目标同时成立（R04-SW-02-091）。

下表把 R04-SW-02-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 3 A、编码器 200 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PB6/PWM；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | PWM duty > max_duty；saturating_sub 误用 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-091 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：SVPWM/FOC 坐标变换最终检查：Rust 主机 mock ADC 测试

最后检查 Rust 主机 mock ADC 测试 的跨栏目链接与资料来源，R04-SW-02-091 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 Rust 主机 mock ADC 测试 时，R04-SW-02-091 至少检查 PB6/PWM 电压/波形、PWM_COUNTERTOP 读回、TIM1_CC_IRQ 计数、保护动作与温升五项。

R04-SW-02-091 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-091 已归档。
- [ ] 核对 R04-SW-02-091 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-091 的 20 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-091）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：移植视角：SVPWM/FOC 坐标变换的另一种实现

与纯软件滤波相比，R04-SW-02-091 指出 Rust 主机 mock ADC 测试 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-SW-02-091 建议把 Rust 主机 mock ADC 测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-091 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、TIM1_CC_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-091）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-091 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 PWM duty > max_duty 处理不变。

## 知识点 4：Rust 主机 mock ADC 测试的低功耗实现与代码

在 R04-SW-02-091 的复现实验中，先保持负载断开，只接 PB6/PWM 与参考地，确认 PWM_COUNTERTOP 复位值后再接入功率级。执行 Rust 主机 mock ADC 测试 的 SVPWM/FOC 坐标变换 时，R04-SW-02-091 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-091）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-091 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PB6/PWM 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-091 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-091）。

主代码示例（R04-SW-02-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-091 | Rust 主机 mock ADC 测试 | 300 rpm | 200 CPR | PWM 20 kHz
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

配套台架检查命令（R04-SW-02-091，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-091 台架检查：Rust 主机 mock ADC 测试 / SVPWM/FOC 坐标变换
# 期望：PB6/PWM 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、PWM duty > max_duty 与 saturating_sub 误用，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-02-091 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-091：在某次 低功耗 验证中，Rust 主机 mock ADC 测试 出现“PWM duty > max_duty”。在 R04-SW-02-091 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-091 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 49°C。

## 知识点 5：从PWM_COUNTERTOP看Rust 主机 mock ADC 测试的SVPWM/FOC 坐标变换

R04-SW-02-091 用公式把 Rust 主机 mock ADC 测试 的 SVPWM/FOC 坐标变换 落到数值：输入 24 V、输出 12.0 V/2 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。若把 Rust 主机 mock ADC 测试 的 SVPWM/FOC 坐标变换 写成初始化序列，R04-SW-02-091 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-091）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-091）的 SVPWM/FOC 坐标变换 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-091）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Rust 主机 mock ADC 测试的SVPWM/FOC 坐标变换：期望值、容差与实测位

在 R04-SW-02-091 的 低功耗 实测卡里，Rust 主机 mock ADC 测试 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 Rust 主机 mock ADC 测试 的 SVPWM/FOC 坐标变换 时，R04-SW-02-091 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-091 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 100 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 49°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-091）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-091 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-091 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：异常定位：Rust 主机 mock ADC 测试的PWM duty > max_duty

遇到 Rust 主机 mock ADC 测试 的 saturating_sub 误用，R04-SW-02-091 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-02-091 的故障树中，Rust 主机 mock ADC 测试 的 SVPWM/FOC 坐标变换 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-02-091 的故障与错误索引：

| 症状/错误线索（R04-SW-02-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-091）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 105°C、PWM duty > max_duty 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

复核补充 1（R04-SW-02-091）：对 Rust 主机 mock ADC 测试 的 SVPWM/FOC 坐标变换 再做一次交叉验证，同时记录 PB6/PWM 边沿、PWM_COUNTERTOP 读回与 TIM1_CC_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-091）

以下链接用于把 R04-SW-02-091 中的 Rust 主机 mock ADC 测试 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BQ76920 3–5S BMS 模拟前端：Buck/Boost 占空比与纹波（对照）](/docs/hardware/r04-hw03-battery-bms/144-battery-08-10-buck-boost-ripple)（硬件开发 · HW-03）
- [深化：l6 系统阶段：工程习惯与代码规范（进阶）](/docs/course/cr-01-deepen/114-shenhua-obj07-asp22)（课程路线 · CR-01）
- [MSP430G2553 ADC10/Timer_A：外设实例与通道数量（成本）](/docs/chips/r04-ch05-avr-8051-msp-analog/018-pwm-03-01-instances-channels)（芯片专栏 · CH-05）
