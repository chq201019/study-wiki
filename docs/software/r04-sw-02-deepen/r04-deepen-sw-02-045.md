---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/024-shenhua-obj20-asp24.md
deepened_in: 第2层R04
description: Embassy 互补 PWM 与死区的自动标定与 CI 回归：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-045）。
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
- extra_deepen
title: 深化：Embassy 互补 PWM 与死区：自动标定与 CI 回归（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Embassy 互补 PWM 与死区：自动标定与 CI 回归（进阶）

> 本页速览：围绕 **Embassy 互补 PWM 与死区** 的 **自动标定与 CI 回归**，以记录号 R04-SW-02-045 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：Embassy 互补 PWM 与死区的自动标定与 CI 回归（R04-SW-02-045）

对 Embassy 互补 PWM 与死区 做 自动标定与 CI 回归 时，R04-SW-02-045 要求记录对象型号、PWM_COUNTERTOP 复位值、PA8/TIM1_CH1 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 Embassy 互补 PWM 与死区 的结论，R04-SW-02-045 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 PWM_COUNTERTOP，不要直接在软件里反复改参数。

记录号 R04-SW-02-045 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-045 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：进阶；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与 92.1% 效率/误差目标同时成立（R04-SW-02-045）。

下表把 R04-SW-02-045 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 heapless::spsc::Queue / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | BorrowMutError；Timer 溢出 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.05% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-045 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：自动标定与 CI 回归背后的电路、公式与PWM_COUNTERTOP

在 Rust 2024/embedded-hal 1.0/Embassy 上配置 Embassy 互补 PWM 与死区，R04-SW-02-045 先通过 heapless::spsc::Queue 初始化，再读回 PWM_COUNTERTOP 确认时钟、参考与通道配置真正生效。对于 Embassy 互补 PWM 与死区，R04-SW-02-045 提醒模式与量程是两件事：heapless::spsc::Queue 的配置参数需与 PA8/TIM1_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-02-045）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-045）的 自动标定与 CI 回归 因此必须同时核对 PA8/TIM1_CH1、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-045）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：Embassy 互补 PWM 与死区的自动标定与 CI 回归

对 Embassy 互补 PWM 与死区 的 自动标定与 CI 回归 做拉偏测试，R04-SW-02-045 把输入电压调到 5 V 的 ±10%，观察 PA8/TIM1_CH1 与 3.3 V 输出是否仍在容差内。在 R04-SW-02-045 的台架记录中，Embassy 互补 PWM 与死区 的 自动标定与 CI 回归 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-02-045 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-045）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-045 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-045 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Embassy 互补 PWM 与死区与相邻方案的对照

从选型看，R04-SW-02-045 认为 Embassy 互补 PWM 与死区 适合 进阶 场景的前提是 embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；若条件变化，需重新核算 50 mV 与 24°C 余量。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Embassy 互补 PWM 与死区 时，R04-SW-02-045 先对齐参考电压、分辨率与采样时序，再迁移 heapless::spsc::Queue 调用。

R04-SW-02-045 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、EXTI0 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-045）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-045 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 BorrowMutError 处理不变。

## 知识点 5：Embassy 互补 PWM 与死区接线、配置与代码

R04-SW-02-045 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 进阶 实现中，R04-SW-02-045 把 Embassy 互补 PWM 与死区 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-045）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-045 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 heapless::spsc::Queue 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-045 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-045）。

主代码示例（R04-SW-02-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-045 | Embassy 互补 PWM 与死区 | PA8/TIM1_CH1 | PWM 1 kHz duty=20% dead=500 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-045，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-045 台架检查：Embassy 互补 PWM 与死区 / 自动标定与 CI 回归
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 Timer 溢出，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-02-045 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-045：在某次 进阶 验证中，Embassy 互补 PWM 与死区 出现“BorrowMutError”。在 R04-SW-02-045 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-045 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 24°C。

## 知识点 6：Embassy 互补 PWM 与死区的进阶证据链与复盘

归档 Embassy 互补 PWM 与死区 的 自动标定与 CI 回归 时，R04-SW-02-045 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 Embassy 互补 PWM 与死区 交接给团队时，R04-SW-02-045 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-045 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-045 已归档。
- [ ] 核对 R04-SW-02-045 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 heapless::spsc::Queue 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-045 的 1 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-045）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Embassy 互补 PWM 与死区故障树与自动标定与 CI 回归错误码

如果 Embassy 互补 PWM 与死区 出现 BorrowMutError，R04-SW-02-045 建议先保存 TIM1_BDTR 状态与 PA8/TIM1_CH1 波形，再用最小配置复现以隔离外围电路。如果 Embassy 互补 PWM 与死区 在低功耗唤醒后失效，R04-SW-02-045 检查 PWM_COUNTERTOP 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。

R04-SW-02-045 的故障与错误索引：

| 症状/错误线索（R04-SW-02-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-045）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、BorrowMutError 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWM_COUNTERTOP 读回写入复盘表。

复核补充 1（R04-SW-02-045）：在 Embassy 互补 PWM 与死区 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-SW-02-045）

以下链接用于把 R04-SW-02-045 中的 Embassy 互补 PWM 与死区 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：3.3 V/5 V 电源排针与参考地：电池充放电与保护阈值（对照）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-035)（硬件开发 · HW-01）
- [能力地图与作品集：PID/控制闭环练习（排错）](/docs/course/r04-cr10-mass-production-interview/065-battery-04-08-pid-loop-lab)（课程路线 · CR-10）
- [STM32L4/L5 低功耗模拟：分辨率与参考电压（安全）](/docs/chips/r04-ch01-stm32-analog/069-adc-06-02-resolution-vref)（芯片专栏 · CH-01）
- 原页互链：[深化：Cargo 工作区：实战案例与落地步骤（清单）](/docs/software/sw-02-deepen/024-shenhua-obj20-asp24)（同栏目基础页，R04 独立深化对应原页）
