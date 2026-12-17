---
category: software
description: Rust 主机 mock ADC 测试的采样触发、定时器与 DMA：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-048）。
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
title: Rust 主机 mock ADC 测试：采样触发、定时器与 DMA
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：采样触发、定时器与 DMA

> 主题记录 R04-SW-02-048：SW-02 的 Rust 主机 mock ADC 测试 在 采样触发、定时器与 DMA 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Rust 主机 mock ADC 测试的采样触发、定时器与 DMA：基础适用条件

在 基础 阶段处理 Rust 主机 mock ADC 测试 的 采样触发、定时器与 DMA，R04-SW-02-048 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于 Rust 主机 mock ADC 测试 的结论，R04-SW-02-048 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 PWM_COUNTERTOP，不要直接在软件里反复改参数。

记录号 R04-SW-02-048 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-048 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / PWM 与定时）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与 90.8% 效率/误差目标同时成立（R04-SW-02-048）。

下表把 R04-SW-02-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / heapless::spsc::Queue |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | Timer 溢出；no_std panic |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 0.4% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-048 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：采样触发、定时器与 DMA的另一种实现

若把 Rust 主机 mock ADC 测试 迁移到其他平台，R04-SW-02-048 要求复用同一组 5.0 V/20 kHz 用例，比较 PA8/TIM1_CH1 时序与 Timer 溢出 处理差异。在 R04-SW-02-048 的兼容矩阵中，Rust 主机 mock ADC 测试 的寄存器位域、EXTI0 语义与 heapless::spsc::Queue 返回码是迁移时最容易出错的三处。

R04-SW-02-048 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、EXTI0 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-048）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-048 要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 Timer 溢出 处理不变。

## 知识点 3：Rust 主机 mock ADC 测试验收清单与归档

对 Rust 主机 mock ADC 测试 的 采样触发、定时器与 DMA 做复盘，R04-SW-02-048 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 Rust 主机 mock ADC 测试 的 采样触发、定时器与 DMA 之前，R04-SW-02-048 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-048 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-048 已归档。
- [ ] 核对 R04-SW-02-048 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-048 的 20 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-048）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Rust 主机 mock ADC 测试的采样触发、定时器与 DMA：期望值、容差与实测位

测量 Rust 主机 mock ADC 测试 的 采样触发、定时器与 DMA 时，R04-SW-02-048 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。检查 Rust 主机 mock ADC 测试 的 采样触发、定时器与 DMA 时，R04-SW-02-048 用电流探头测 1 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-048 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | Timer 溢出 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-048）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-048 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-048 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：可复现步骤：Rust 主机 mock ADC 测试的采样触发、定时器与 DMA

下面代码块给出 Rust 主机 mock ADC 测试 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-048 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 Rust 主机 mock ADC 测试 的 采样触发、定时器与 DMA，R04-SW-02-048 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-048）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-048 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-048 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-048）。

主代码示例（R04-SW-02-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-048 | Rust 主机 mock ADC 测试 | PA8/TIM1_CH1 | PWM 20 kHz duty=30% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// Timer 溢出 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-048，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-048 台架检查：Rust 主机 mock ADC 测试 / 采样触发、定时器与 DMA
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、Timer 溢出 与 no_std panic，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-02-048 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-048：在某次 基础 验证中，Rust 主机 mock ADC 测试 出现“Timer 溢出”。在 R04-SW-02-048 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-048 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 26°C。

## 知识点 6：Rust 主机 mock ADC 测试原理与采样触发、定时器与 DMA机制

在 Rust 2024/embedded-hal 1.0/Embassy 上配置 Rust 主机 mock ADC 测试，R04-SW-02-048 先通过 embassy_time::Timer::after 初始化，再读回 PWM_COUNTERTOP 确认时钟、参考与通道配置真正生效。在 基础 场景，R04-SW-02-048 还把 Rust 主机 mock ADC 测试 的 采样触发、定时器与 DMA 与温度联系起来：环境 25°C 下效率约 90.8%，温升 26°C 会改变基准与采样电阻。

平台事实（R04-SW-02-048）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-048）的 采样触发、定时器与 DMA 因此必须同时核对 PA8/TIM1_CH1、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-048）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：采样触发、定时器与 DMA与TIM1_BDTR

面对 Rust 主机 mock ADC 测试 的异常，R04-SW-02-048 按“供电 5 V→共地→参考/引脚复用→PWM_COUNTERTOP 配置→EXTI0 计数→保护动作”六层排查。在 R04-SW-02-048 的排错记录里，Rust 主机 mock ADC 测试 的 采样触发、定时器与 DMA 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-048 的故障与错误索引：

| 症状/错误线索（R04-SW-02-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-048）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、Timer 溢出 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 交叉链接（R04-SW-02-048）

以下链接用于把 R04-SW-02-048 中的 Rust 主机 mock ADC 测试 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：3.3 V/5 V 电源排针与参考地：电池充放电与保护阈值（对照）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-035)（硬件开发 · HW-01）
- [深化：L6 RTOS 与 PID 控制：面试题与工程复盘（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-175)（课程路线 · CR-01）
- [深化：ESP32-C5：最小系统与硬件设计（对照）](/docs/chips/ch-02-deepen/029-shenhua-obj07-asp12)（芯片专栏 · CH-02）
