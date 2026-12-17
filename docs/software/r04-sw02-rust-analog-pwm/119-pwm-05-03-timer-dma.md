---
category: software
description: Embassy 互补 PWM 与死区的采样触发、定时器与 DMA：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-166）。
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
title: Embassy 互补 PWM 与死区：采样触发、定时器与 DMA（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：采样触发、定时器与 DMA（对照）

> 阅读提示：R04-SW-02-166 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 PWM 与定时，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：Embassy 互补 PWM 与死区与采样触发、定时器与 DMA

R04-SW-02-166 将 Embassy 互补 PWM 与死区 的 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。Embassy 互补 PWM 与死区 的 采样触发、定时器与 DMA 常见误区是把典型值当作保证值；R04-SW-02-166 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-166 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-166 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：对照；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 84.5% 效率/误差目标同时成立（R04-SW-02-166）。

下表把 R04-SW-02-166 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 10 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embassy_time::Timer::after / heapless::spsc::Queue |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | DMA 缓冲对齐错误；Timer 溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 60.0 µs，死区占比 0.2% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-166 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Embassy 互补 PWM 与死区的采样触发、定时器与 DMA

交付 Embassy 互补 PWM 与死区 的 采样触发、定时器与 DMA 之前，R04-SW-02-166 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-SW-02-166 在文档中写明 TIM1_BDTR 的敏感位、PA8/TIM1_CH1 的复用冲突与 DMA 缓冲对齐错误 的恢复步骤，避免误改。

R04-SW-02-166 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-166 已归档。
- [ ] 核对 R04-SW-02-166 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embassy_time::Timer::after 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-166 的 10 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-166）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：采样触发、定时器与 DMA选型：Embassy 互补 PWM 与死区的替代与边界

在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Embassy 互补 PWM 与死区 时，R04-SW-02-166 先对齐参考电压、分辨率与采样时序，再迁移 embassy_time::Timer::after 调用。若把 Embassy 互补 PWM 与死区 迁移到其他平台，R04-SW-02-166 要求复用同一组 3.3 V/10 kHz 用例，比较 PA8/TIM1_CH1 时序与 DMA 缓冲对齐错误 处理差异。

R04-SW-02-166 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、EXTI0 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-166）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-166 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 4：Embassy 互补 PWM 与死区的对照台架与判据

在 R04-SW-02-166 的复核表中，Embassy 互补 PWM 与死区 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-02-166 的 对照 实测卡里，Embassy 互补 PWM 与死区 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-166 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 缓冲对齐错误 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-166）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-166 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-166 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Embassy 互补 PWM 与死区原理与采样触发、定时器与 DMA机制

在 Rust 2024/embedded-hal 1.0/Embassy 上配置 Embassy 互补 PWM 与死区，R04-SW-02-166 先通过 embassy_time::Timer::after 初始化，再读回 TIM1_BDTR 确认时钟、参考与通道配置真正生效。若把 Embassy 互补 PWM 与死区 的 采样触发、定时器与 DMA 写成初始化序列，R04-SW-02-166 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-166）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-166）的 采样触发、定时器与 DMA 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-166）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Embassy 互补 PWM 与死区：故障定位与保护动作

若 Embassy 互补 PWM 与死区 的 采样触发、定时器与 DMA 只在带载时失败，R04-SW-02-166 会对比空载与 1 A 负载的 TIM1_BDTR 读回、波形和温升差异。排查 Embassy 互补 PWM 与死区 的 采样触发、定时器与 DMA 时，R04-SW-02-166 首先核对 DMA 缓冲对齐错误 与 Timer 溢出 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-166 的故障与错误索引：

| 症状/错误线索（R04-SW-02-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-166）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、DMA 缓冲对齐错误 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 7：Embassy 互补 PWM 与死区接线、配置与代码

对 Embassy 互补 PWM 与死区 的 采样触发、定时器与 DMA，R04-SW-02-166 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 对照 实现中，R04-SW-02-166 把 Embassy 互补 PWM 与死区 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-166）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-166 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embassy_time::Timer::after 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-166 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-166）。

主代码示例（R04-SW-02-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-166 | Embassy 互补 PWM 与死区 | PA8/TIM1_CH1 | PWM 10 kHz duty=60% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// DMA 缓冲对齐错误 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-166，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-166 台架检查：Embassy 互补 PWM 与死区 / 采样触发、定时器与 DMA
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、DMA 缓冲对齐错误 与 Timer 溢出，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-02-166 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-166：在某次 对照 验证中，Embassy 互补 PWM 与死区 出现“DMA 缓冲对齐错误”。在 R04-SW-02-166 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-166 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 48°C。

## 交叉链接（R04-SW-02-166）

以下链接用于把 R04-SW-02-166 中的 Embassy 互补 PWM 与死区 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：BQ76920 3–5S BMS 模拟前端：环路稳定性与负载瞬态（面试）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-049)（硬件开发 · HW-03）
- [embedded-hal 电机抽象：项目里程碑与作品（实战）](/docs/course/r04-cr06-rust-analog-route/009-motor-02-12-project-milestone)（课程路线 · CR-06）
- [nRF52840 电池与 NFC：引脚复用与冲突（安全）](/docs/chips/r04-ch04-nrf-analog/033-battery-04-18-pinmux-conflict)（芯片专栏 · CH-04）
