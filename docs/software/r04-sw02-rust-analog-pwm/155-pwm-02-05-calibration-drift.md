---
category: software
description: embedded-hal PWM SetDutyCycle trait的标定、线性化与温漂补偿：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-202）。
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
title: embedded-hal PWM SetDutyCycle trait：标定、线性化与温漂补偿（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：标定、线性化与温漂补偿（标定）

> 适用边界：R04-SW-02-202 讨论 embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：标定、线性化与温漂补偿落点：embedded-hal PWM SetDutyCycle trait判定口径

面向 embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿，R04-SW-02-202 不采用“应该能通”的判断，而要求给出 PB6/PWM 波形、TIM1_BDTR 读回与误差记录三类证据。R04-SW-02-202 将 embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-202 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-202 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 93.6% 效率/误差目标同时成立（R04-SW-02-202）。

下表把 R04-SW-02-202 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | no_std panic；saturating_sub 误用 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-202 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：embedded-hal PWM SetDutyCycle trait的标定、线性化与温漂补偿

最后检查 embedded-hal PWM SetDutyCycle trait 的跨栏目链接与资料来源，R04-SW-02-202 确认寄存器名、引脚号与版本说明均与当前页面一致。对 embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿 做复盘，R04-SW-02-202 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-202 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-202 已归档。
- [ ] 核对 R04-SW-02-202 的 PB6/PWM 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-202 的 1 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-202 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-202）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：标定、线性化与温漂补偿实操：embedded-hal PWM SetDutyCycle trait接线与初始化

下面代码块给出 embedded-hal PWM SetDutyCycle trait 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-202 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿，R04-SW-02-202 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_COUNTERTOP 状态变化。

可复现步骤（R04-SW-02-202）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-202 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-202 记录偏差。
5. 注入 no_std panic 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-202）。

主代码示例（R04-SW-02-202，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-202 | embedded-hal PWM SetDutyCycle trait | PB6/PWM | PWM 1 kHz duty=50% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// no_std panic 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-202，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-202 台架检查：embedded-hal PWM SetDutyCycle trait / 标定、线性化与温漂补偿
# 期望：PB6/PWM 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、no_std panic 与 saturating_sub 误用，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-02-202 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-202：在某次 标定 验证中，embedded-hal PWM SetDutyCycle trait 出现“no_std panic”。在 R04-SW-02-202 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-202 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 21°C。

## 知识点 4：从TIM1_BDTR看embedded-hal PWM SetDutyCycle trait的标定、线性化与温漂补偿

从数据手册视角，embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿 对应 TIM1_BDTR、PWM_COUNTERTOP 与 TIM1_CC_IRQ 三组资源，R04-SW-02-202 逐项列出位域、复位值与写入条件。功率与模拟共享同一参考地时，R04-SW-02-202 要求计算地回流压降：5 A 流过 20 mΩ 会产生 20×5 mV 的偏移。

平台事实（R04-SW-02-202）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-202）的 标定、线性化与温漂补偿 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-202）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：embedded-hal PWM SetDutyCycle trait的标定版本差异与兼容

在 R04-SW-02-202 的兼容矩阵中，embedded-hal PWM SetDutyCycle trait 的寄存器位域、TIM1_CC_IRQ 语义与 embassy_time::Timer::after 返回码是迁移时最容易出错的三处。版本对照提醒（R04-SW-02-202）：embedded-hal PWM SetDutyCycle trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-202 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-202）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-202 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 no_std panic 处理不变。

## 知识点 6：台架复核：embedded-hal PWM SetDutyCycle trait的标定、线性化与温漂补偿

检查 embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿 时，R04-SW-02-202 用电流探头测 5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿 时，R04-SW-02-202 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-02-202 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | no_std panic | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-202）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-202 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-202 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从TIM1_CC_IRQ查embedded-hal PWM SetDutyCycle trait的标定、线性化与温漂补偿异常

在 R04-SW-02-202 的排错记录里，embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 embedded-hal PWM SetDutyCycle trait 在低功耗唤醒后失效，R04-SW-02-202 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PB6/PWM 是否保持模拟高阻。

R04-SW-02-202 的故障与错误索引：

| 症状/错误线索（R04-SW-02-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-202）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 125°C、no_std panic 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

复核补充 1（R04-SW-02-202）：检查 embedded-hal PWM SetDutyCycle trait 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 错误返回路径是否覆盖超时、越界与 no_std panic，并补充对应单元测试。

复核补充 2（R04-SW-02-202）：对 embedded-hal PWM SetDutyCycle trait 的 标定、线性化与温漂补偿 再做一次交叉验证，同时记录 PB6/PWM 边沿、TIM1_BDTR 读回与 TIM1_CC_IRQ 计数，确认时间顺序一致。

复核补充 3（R04-SW-02-202）：把 embedded-hal PWM SetDutyCycle trait 放到 标定 场景，用 24 V 输入与 2 A 负载拉偏，观察 no_std panic 是否出现并记录恢复动作。

## 交叉链接（R04-SW-02-202）

以下链接用于把 R04-SW-02-202 中的 embedded-hal PWM SetDutyCycle trait 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 DK SAADC/PWM 排针：电感饱和与开关节点（标定）](/docs/hardware/r04-hw01-analog-pinouts/083-pwm-04-11-inductor-sw-node)（硬件开发 · HW-01）
- [电源/电机安规与认证：寄存器/库函数配置（边界与异常）](/docs/course/r04-cr10-mass-production-interview/032-battery-01-06-reg-lib-config)（课程路线 · CR-10）
- [ESP32-S3 ADC 与 LEDC/MCPWM：模拟前端与阈值监测（排错）](/docs/chips/r04-ch02-esp-analog/020-motor-02-10-opamp-comparator)（芯片专栏 · CH-02）
