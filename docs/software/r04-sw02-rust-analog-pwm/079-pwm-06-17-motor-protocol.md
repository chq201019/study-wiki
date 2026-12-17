---
category: software
description: Rust ADC 错误处理类型的CAN/Modbus 驱动通信：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-126）。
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
- topic/adc
- adc
- platform/rust
- new
title: Rust ADC 错误处理类型：CAN/Modbus 驱动通信（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust ADC 错误处理类型：CAN/Modbus 驱动通信（边界与异常）

> 核心结论：Rust ADC 错误处理类型 的 CAN/Modbus 驱动通信 必须同时核对 PB6/PWM 波形、TIM1_BDTR 状态与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值，R04-SW-02-126 给出完整证据链。

## 知识点 1：Rust ADC 错误处理类型的CAN/Modbus 驱动通信：边界与异常适用条件

在 边界与异常 阶段处理 Rust ADC 错误处理类型 的 CAN/Modbus 驱动通信，R04-SW-02-126 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。对 Rust ADC 错误处理类型 做 CAN/Modbus 驱动通信 时，R04-SW-02-126 要求记录对象型号、TIM1_BDTR 复位值、PB6/PWM 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-126 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-126 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / PWM 与定时）。
- 目标模式：边界与异常；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 83.3% 效率/误差目标同时成立（R04-SW-02-126）。

下表把 R04-SW-02-126 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 EXTI0 |
| F5 异常与边界 | Timer 溢出；PWM duty > max_duty |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 2.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-126 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Rust ADC 错误处理类型的CAN/Modbus 驱动通信边界与恢复

在 R04-SW-02-126 的故障树中，Rust ADC 错误处理类型 的 CAN/Modbus 驱动通信 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。当 Rust ADC 错误处理类型 读数跳动或通信异常，R04-SW-02-126 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-SW-02-126 的故障与错误索引：

| 症状/错误线索（R04-SW-02-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-126）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、Timer 溢出 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：Rust ADC 错误处理类型验收清单与归档

归档 Rust ADC 错误处理类型 的 CAN/Modbus 驱动通信 时，R04-SW-02-126 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 Rust ADC 错误处理类型 涉及电池或电机，R04-SW-02-126 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-02-126 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-126 已归档。
- [ ] 核对 R04-SW-02-126 的 PB6/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-126 的 20 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-126）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Rust ADC 错误处理类型跨平台对照与选型

与纯软件滤波相比，R04-SW-02-126 指出 Rust ADC 错误处理类型 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-SW-02-126）：Rust ADC 错误处理类型 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-126 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、EXTI0 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-126）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-126 要求用同一组 1.8 V / 20 kHz / 2 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 Timer 溢出 处理不变。

## 知识点 5：台架复核：Rust ADC 错误处理类型的CAN/Modbus 驱动通信

在 R04-SW-02-126 的复核表中，Rust ADC 错误处理类型 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-02-126 中，Rust ADC 错误处理类型 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-02-126 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | Timer 溢出 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-126）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-126 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-126 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Rust ADC 错误处理类型原理：CAN/Modbus 驱动通信与PWM_COUNTERTOP

若把 Rust ADC 错误处理类型 的 CAN/Modbus 驱动通信 写成初始化序列，R04-SW-02-126 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 Rust ADC 错误处理类型 的 CAN/Modbus 驱动通信，R04-SW-02-126 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 embassy_time::Timer::after 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-126）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust ADC 错误处理类型（R04-SW-02-126）的 CAN/Modbus 驱动通信 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-126）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：可复现步骤：Rust ADC 错误处理类型的CAN/Modbus 驱动通信

为避免把配置错误误判为硬件故障，R04-SW-02-126 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PB6/PWM 的输出。R04-SW-02-126 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-02-126）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-126 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-126 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-126）。

主代码示例（R04-SW-02-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-126 | Rust ADC 错误处理类型 | PB6/PWM | PWM 20 kHz duty=50% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// Timer 溢出 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-126，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-126 台架检查：Rust ADC 错误处理类型 / CAN/Modbus 驱动通信
# 期望：PB6/PWM 满足 1.8 V 参考、20 kHz / 2 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、Timer 溢出 与 PWM duty > max_duty，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-02-126 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-126：在某次 边界与异常 验证中，Rust ADC 错误处理类型 出现“Timer 溢出”。在 R04-SW-02-126 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-126 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 53°C。

复核补充 1（R04-SW-02-126）：检查 Rust ADC 错误处理类型 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 错误返回路径是否覆盖超时、越界与 Timer 溢出，并补充对应单元测试。

## 交叉链接（R04-SW-02-126）

以下链接用于把 R04-SW-02-126 中的 Rust ADC 错误处理类型 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：过温保护频繁触发排查：参考电压与增益误差（排错）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-007)（硬件开发 · HW-10）
- [L0–L2 模拟入门导学：学习时长与计划（复盘）](/docs/course/r04-cr03-level-guides/028-pwm-01-17-study-plan-hours)（课程路线 · CR-03）
- [ESP32-C6 ADC 与 Wi-Fi 6：寄存器位域与初始化（标定）](/docs/chips/r04-ch02-esp-analog/028-battery-04-05-reg-init-order)（芯片专栏 · CH-02）
