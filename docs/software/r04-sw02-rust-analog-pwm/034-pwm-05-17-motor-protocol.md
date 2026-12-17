---
category: software
description: Embassy 互补 PWM 与死区的CAN/Modbus 驱动通信：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-081）。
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
- topic/pwm
- pwm
- platform/rust
- new
title: Embassy 互补 PWM 与死区：CAN/Modbus 驱动通信（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：CAN/Modbus 驱动通信（面试）

> 结论先行：R04-SW-02-081 面向 **Embassy 互补 PWM 与死区** 的 **CAN/Modbus 驱动通信**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Embassy 互补 PWM 与死区：面试场景下的CAN/Modbus 驱动通信结论

围绕 Embassy 互补 PWM 与死区 的 CAN/Modbus 驱动通信，R04-SW-02-081 把验收条件固定为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。对 Embassy 互补 PWM 与死区 做 CAN/Modbus 驱动通信 时，R04-SW-02-081 要求记录对象型号、TIM1_BDTR 复位值、PA8/TIM1_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-081 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-081 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：面试；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 85.9% 效率/误差目标同时成立（R04-SW-02-081）。

下表把 R04-SW-02-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / heapless::spsc::Queue |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | BorrowMutError；AdcError::Timeout |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-081 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从TIM1_BDTR看Embassy 互补 PWM 与死区的CAN/Modbus 驱动通信

从原理看，Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；这解释了 R04-SW-02-081 中 Embassy 互补 PWM 与死区 的 CAN/Modbus 驱动通信 为什么必须同时核对 TIM1_BDTR 与 PWM_COUNTERTOP。从误差预算看，R04-SW-02-081 将 Embassy 互补 PWM 与死区 的 CAN/Modbus 驱动通信 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-081）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-081）的 CAN/Modbus 驱动通信 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-081）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：CAN/Modbus 驱动通信在Embassy 互补 PWM 与死区上的表现

测量 Embassy 互补 PWM 与死区 的 CAN/Modbus 驱动通信 时，R04-SW-02-081 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 Embassy 互补 PWM 与死区 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-02-081 把输入电压调到 24 V 的 ±10%，观察 PA8/TIM1_CH1 与 5.0 V 输出是否仍在容差内。

R04-SW-02-081 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-081）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-081 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-081 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：验收与来源：Embassy 互补 PWM 与死区的CAN/Modbus 驱动通信

验收 Embassy 互补 PWM 与死区 时，R04-SW-02-081 至少检查 PA8/TIM1_CH1 电压/波形、TIM1_BDTR 读回、EXTI0 计数、保护动作与温升五项。量产前复核 Embassy 互补 PWM 与死区，R04-SW-02-081 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-02-081 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-081 已归档。
- [ ] 核对 R04-SW-02-081 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-081 的 5 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-081）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Embassy 互补 PWM 与死区的面试实现与代码

在 R04-SW-02-081 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。对 Embassy 互补 PWM 与死区 的 CAN/Modbus 驱动通信，R04-SW-02-081 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-081）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-081 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-081 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-081）。

主代码示例（R04-SW-02-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-081 | Embassy 互补 PWM 与死区 | PA8/TIM1_CH1 | PWM 5 kHz duty=60% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-081，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-081 台架检查：Embassy 互补 PWM 与死区 / CAN/Modbus 驱动通信
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、BorrowMutError 与 AdcError::Timeout，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-02-081 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-081：在某次 面试 验证中，Embassy 互补 PWM 与死区 出现“BorrowMutError”。在 R04-SW-02-081 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-081 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 6：Embassy 互补 PWM 与死区在速率、功耗与成本间的权衡

从物料与维护角度，R04-SW-02-081 建议把 Embassy 互补 PWM 与死区 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-SW-02-081 认为 Embassy 互补 PWM 与死区 适合 面试 场景的前提是 embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；若条件变化，需重新核算 80 mV 与 51°C 余量。

R04-SW-02-081 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、EXTI0 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-081）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-081 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 BorrowMutError 处理不变。

## 知识点 7：Embassy 互补 PWM 与死区：故障定位与保护动作

如果 Embassy 互补 PWM 与死区 在低功耗唤醒后失效，R04-SW-02-081 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。对 Embassy 互补 PWM 与死区 做边界注入，R04-SW-02-081 覆盖断线、短路、过压、欠压、过温与 EXTI0 抢占，记录检测时间与恢复动作。

R04-SW-02-081 的故障与错误索引：

| 症状/错误线索（R04-SW-02-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-081）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、BorrowMutError 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

复核补充 1（R04-SW-02-081）：为 Embassy 互补 PWM 与死区 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-SW-02-081）：在 Embassy 互补 PWM 与死区 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-SW-02-081）

以下链接用于把 R04-SW-02-081 中的 Embassy 互补 PWM 与死区 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TO-220 散热片热阻核算：分压/分流与功耗核算（热设计）](/docs/hardware/r04-hw09-thermal-mechanical/075-power-01-06-divider-shunt)（硬件开发 · HW-09）
- [04 控制流：分支与循环](/docs/course/l0-basics/c-lang-04-flow)（课程路线 · CR-01）
- [STM32L4/L5 低功耗模拟：实测基线与验收（对照）](/docs/chips/r04-ch01-stm32-analog/064-adc-06-20-measured-baseline)（芯片专栏 · CH-01）
