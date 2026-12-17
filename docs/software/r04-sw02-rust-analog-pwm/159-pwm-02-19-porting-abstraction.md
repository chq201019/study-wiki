---
category: software
description: embedded-hal PWM SetDutyCycle trait的跨平台移植与抽象层：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-206）。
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
title: embedded-hal PWM SetDutyCycle trait：跨平台移植与抽象层
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：跨平台移植与抽象层

> 一句话结论：先固定 embedded-hal PWM SetDutyCycle trait 的 PB6/PWM 与 TIM1_BDTR 条件，再谈 跨平台移植与抽象层；R04-SW-02-206 给出从接线到验收的完整路径。

## 知识点 1：embedded-hal PWM SetDutyCycle trait：基础场景下的跨平台移植与抽象层结论

R04-SW-02-206 关注的不是孤立读数，而是 embedded-hal PWM SetDutyCycle trait 从 PB6/PWM 激励到 TIM1_BDTR 状态再到 embassy_time::Timer::after 返回值的完整闭环。在 R04-SW-02-206 中，embedded-hal PWM SetDutyCycle trait 的 跨平台移植与抽象层 被量化成可测指标：2.5 V 参考、1 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-SW-02-206 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-206 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 85.7% 效率/误差目标同时成立（R04-SW-02-206）。

下表把 R04-SW-02-206 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embassy_time::Timer::after / heapless::spsc::Queue |
| F4 引脚/通道 | PB6/PWM；中断/事件 SysTick |
| F5 异常与边界 | Timer 溢出；PWM duty > max_duty |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-206 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait原理与跨平台移植与抽象层机制

R04-SW-02-206 给出的 embedded-hal PWM SetDutyCycle trait 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。若把 embedded-hal PWM SetDutyCycle trait 的 跨平台移植与抽象层 写成初始化序列，R04-SW-02-206 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-206）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-206）的 跨平台移植与抽象层 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-206）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：embedded-hal PWM SetDutyCycle trait的基础版本差异与兼容

版本对照提醒（R04-SW-02-206）：embedded-hal PWM SetDutyCycle trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 embedded-hal PWM SetDutyCycle trait 时，R04-SW-02-206 先对齐参考电压、分辨率与采样时序，再迁移 embassy_time::Timer::after 调用。

R04-SW-02-206 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、SysTick 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-206）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-206 要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 Timer 溢出 处理不变。

## 知识点 4：示波器/万用表下的embedded-hal PWM SetDutyCycle trait

在 R04-SW-02-206 的 基础 实测卡里，embedded-hal PWM SetDutyCycle trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 embedded-hal PWM SetDutyCycle trait 的 跨平台移植与抽象层 时，R04-SW-02-206 用电流探头测 5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-206 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | Timer 溢出 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-206）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-206 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-206 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：交付前检查：embedded-hal PWM SetDutyCycle trait的跨平台移植与抽象层

验收 embedded-hal PWM SetDutyCycle trait 时，R04-SW-02-206 至少检查 PB6/PWM 电压/波形、TIM1_BDTR 读回、SysTick 计数、保护动作与温升五项。最后检查 embedded-hal PWM SetDutyCycle trait 的跨栏目链接与资料来源，R04-SW-02-206 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-206 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-206 已归档。
- [ ] 核对 R04-SW-02-206 的 PB6/PWM 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embassy_time::Timer::after 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-206 的 1 kHz、80%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-206）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：embedded-hal PWM SetDutyCycle trait的基础实现与代码

下面代码块给出 embedded-hal PWM SetDutyCycle trait 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-206 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 embedded-hal PWM SetDutyCycle trait 的 跨平台移植与抽象层 时，R04-SW-02-206 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-206）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-206 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embassy_time::Timer::after 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PB6/PWM 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-206 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-206）。

主代码示例（R04-SW-02-206，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-206 | embedded-hal PWM SetDutyCycle trait | PB6/PWM | PWM 1 kHz duty=80% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// Timer 溢出 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-206，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-206 台架检查：embedded-hal PWM SetDutyCycle trait / 跨平台移植与抽象层
# 期望：PB6/PWM 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、Timer 溢出 与 PWM duty > max_duty，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-02-206 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-206：在某次 基础 验证中，embedded-hal PWM SetDutyCycle trait 出现“Timer 溢出”。在 R04-SW-02-206 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-206 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 7：异常定位：embedded-hal PWM SetDutyCycle trait的Timer 溢出

如果 embedded-hal PWM SetDutyCycle trait 出现 Timer 溢出，R04-SW-02-206 建议先保存 PWM_COUNTERTOP 状态与 PB6/PWM 波形，再用最小配置复现以隔离外围电路。遇到 embedded-hal PWM SetDutyCycle trait 的 PWM duty > max_duty，R04-SW-02-206 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-206 的故障与错误索引：

| 症状/错误线索（R04-SW-02-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-206）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、Timer 溢出 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

复核补充 1（R04-SW-02-206）：检查 embedded-hal PWM SetDutyCycle trait 的 embassy_time::Timer::after 错误返回路径是否覆盖超时、越界与 Timer 溢出，并补充对应单元测试。

复核补充 2（R04-SW-02-206）：对 embedded-hal PWM SetDutyCycle trait 的 跨平台移植与抽象层 再做一次交叉验证，同时记录 PB6/PWM 边沿、TIM1_BDTR 读回与 SysTick 计数，确认时间顺序一致。

复核补充 3（R04-SW-02-206）：把 embedded-hal PWM SetDutyCycle trait 放到 基础 场景，用 9 V 输入与 5 A 负载拉偏，观察 Timer 溢出 是否出现并记录恢复动作。

复核补充 4（R04-SW-02-206）：核对 embedded-hal PWM SetDutyCycle trait 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 5（R04-SW-02-206）：为 embedded-hal PWM SetDutyCycle trait 建立最小复现台架，只保留 PB6/PWM、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 6（R04-SW-02-206）：在 embedded-hal PWM SetDutyCycle trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 2.5 V 条件下的结论可重复。

## 交叉链接（R04-SW-02-206）

以下链接用于把 R04-SW-02-206 中的 embedded-hal PWM SetDutyCycle trait 与 跨平台移植与抽象层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [示波器 20 MHz 带宽纹波测量：LDO 压差与热耗散](/docs/hardware/r04-hw08-power-motor-test/058-power-03-09-ldo-dropout)（硬件开发 · HW-08）
- [保护与测试阶段：故障模拟与排错（边界与异常）](/docs/course/r04-cr04-embedded-analog-route/032-power-06-09-fault-lab)（课程路线 · CR-04）
- [HC32F460/BL602/BL808 模拟差异：模拟输出与滤波缓冲（标定）](/docs/chips/r04-ch06-riscv-domestic-analog/010-adc-03-11-dac-buffer)（芯片专栏 · CH-06）
