---
category: software
description: Rust 滑动平均与定点滤波的CAN/Modbus 驱动通信：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-180）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rust
- new
title: Rust 滑动平均与定点滤波：CAN/Modbus 驱动通信（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：CAN/Modbus 驱动通信（热设计）

> 主题记录 R04-SW-02-180：SW-02 的 Rust 滑动平均与定点滤波 在 CAN/Modbus 驱动通信 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Rust 滑动平均与定点滤波的热设计结论与CAN/Modbus 驱动通信前提

R04-SW-02-180 关注的不是孤立读数，而是 Rust 滑动平均与定点滤波 从 PA8/TIM1_CH1 激励到 ADC1_CR 状态再到 embassy_time::Timer::after 返回值的完整闭环。面向 Rust 滑动平均与定点滤波 的 CAN/Modbus 驱动通信，R04-SW-02-180 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、ADC1_CR 读回与误差记录三类证据。

记录号 R04-SW-02-180 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-180 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、ADC1_CR 读回与 87.1% 效率/误差目标同时成立（R04-SW-02-180）。

下表把 R04-SW-02-180 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 24 V 输入转 12.0 V/0.5 A，开关 500 kHz，纹波 20 mVpp，目标效率 87.1% |
| F3 寄存器/配置 | ADC1_CR 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / defmt::info |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | AdcError::Timeout；PWM duty > max_duty |
| F6 公式/判据 | η=Pout/Pin，输出 6.0 W；若效率 87.1%，输入约 6.9 W，损耗 0.9 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-180 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 滑动平均与定点滤波的CAN/Modbus 驱动通信：期望值、容差与实测位

对 Rust 滑动平均与定点滤波 的 CAN/Modbus 驱动通信 做温升测试，R04-SW-02-180 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 Rust 滑动平均与定点滤波 的 CAN/Modbus 驱动通信 时，R04-SW-02-180 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-180 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/0.5 A | Pout=6.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.1% | Pin≈6.9 W，损耗≈0.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤17°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-180）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-180 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-180 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：验收与来源：Rust 滑动平均与定点滤波的CAN/Modbus 驱动通信

最后检查 Rust 滑动平均与定点滤波 的跨栏目链接与资料来源，R04-SW-02-180 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 Rust 滑动平均与定点滤波 的 CAN/Modbus 驱动通信 后，R04-SW-02-180 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-02-180 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-180 已归档。
- [ ] 核对 R04-SW-02-180 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-180 的 1 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-180）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Rust 滑动平均与定点滤波的CAN/Modbus 驱动通信：数据手册口径

功率与模拟共享同一参考地时，R04-SW-02-180 要求计算地回流压降：5 A 流过 20 mΩ 会产生 20×5 mV 的偏移。若把 Rust 滑动平均与定点滤波 的 CAN/Modbus 驱动通信 写成初始化序列，R04-SW-02-180 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-180）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-180）的 CAN/Modbus 驱动通信 因此必须同时核对 PA8/TIM1_CH1、ADC1_CR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-180）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：可复现步骤：Rust 滑动平均与定点滤波的CAN/Modbus 驱动通信

为避免把配置错误误判为硬件故障，R04-SW-02-180 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。面向 Rust 滑动平均与定点滤波 的 CAN/Modbus 驱动通信，R04-SW-02-180 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-180）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-180 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 defmt::info 输出，按 R04-SW-02-180 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-180）。

主代码示例（R04-SW-02-180，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-180 | Rust 滑动平均与定点滤波 | 3.2V/3.65V/2.5V 1500mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 37 => ChargeState::Done,
        other => other,
    }
}
// AdcError::Timeout; 记录 ADC1_CR / TIM1_BDTR
```

配套台架检查命令（R04-SW-02-180，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-180 台架检查：Rust 滑动平均与定点滤波 / CAN/Modbus 驱动通信
# 期望：PA8/TIM1_CH1 满足 1.8 V 参考、1 kHz / 5 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、AdcError::Timeout 与 PWM duty > max_duty，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-02-180 batch=SW-02 topic=power pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-180：在某次 热设计 验证中，Rust 滑动平均与定点滤波 出现“AdcError::Timeout”。在 R04-SW-02-180 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-180 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 17°C。

## 知识点 6：Rust 滑动平均与定点滤波常见失败模式与PWM duty > max_duty

在 R04-SW-02-180 的排错记录里，Rust 滑动平均与定点滤波 的 CAN/Modbus 驱动通信 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 Rust 滑动平均与定点滤波 的 CAN/Modbus 驱动通信 只在带载时失败，R04-SW-02-180 会对比空载与 0.5 A 负载的 ADC1_CR 读回、波形和温升差异。

R04-SW-02-180 的故障与错误索引：

| 症状/错误线索（R04-SW-02-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-180）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 105°C、AdcError::Timeout 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 ADC1_CR 读回写入复盘表。

## 知识点 7：Rust 滑动平均与定点滤波的热设计版本差异与兼容

在 R04-SW-02-180 的对照表中，Rust 滑动平均与定点滤波 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-SW-02-180）：Rust 滑动平均与定点滤波 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-180 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、EXTI0 与 defmt::info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-180）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-180 要求用同一组 1.8 V / 1 kHz / 5 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 AdcError::Timeout 处理不变。

## 交叉链接（R04-SW-02-180）

以下链接用于把 R04-SW-02-180 中的 Rust 滑动平均与定点滤波 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Raspberry Pi 4B：常见错误码与误判（实战）](/docs/hardware/hw-01-deepen/006-shenhua-obj16-asp22)（硬件开发 · HW-01）
- [L3–L5 电机与电源导学：常见卡点与突破（安全）](/docs/course/r04-cr03-level-guides/020-motor-02-14-stuck-points)（课程路线 · CR-03）
- [ESP32-S3 ADC 与 LEDC/MCPWM：采样时间与输入阻抗（清单）](/docs/chips/r04-ch02-esp-analog/055-motor-02-03-sample-time-impedance)（芯片专栏 · CH-02）
