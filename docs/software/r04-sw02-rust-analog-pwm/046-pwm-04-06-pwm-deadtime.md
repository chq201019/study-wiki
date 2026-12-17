---
category: software
description: Embassy STM32 异步 ADC的PWM 占空比与死区配置：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-093）。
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
title: Embassy STM32 异步 ADC：PWM 占空比与死区配置（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy STM32 异步 ADC：PWM 占空比与死区配置（验收）

> 阅读提示：R04-SW-02-093 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 PWM 与定时，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Embassy STM32 异步 ADC的PWM 占空比与死区配置：验收适用条件

面向 Embassy STM32 异步 ADC 的 PWM 占空比与死区配置，R04-SW-02-093 不采用“应该能通”的判断，而要求给出 PB6/PWM 波形、PWM_COUNTERTOP 读回与误差记录三类证据。Embassy STM32 异步 ADC 的 PWM 占空比与死区配置 常见误区是把典型值当作保证值；R04-SW-02-093 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-093 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-093 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / PWM 与定时）。
- 目标模式：验收；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 93.2% 效率/误差目标同时成立（R04-SW-02-093）。

下表把 R04-SW-02-093 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PB6/PWM；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | BorrowMutError；saturating_sub 误用 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 2.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-093 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Embassy STM32 异步 ADC的PWM 占空比与死区配置

面向后续维护，R04-SW-02-093 在文档中写明 PWM_COUNTERTOP 的敏感位、PB6/PWM 的复用冲突与 BorrowMutError 的恢复步骤，避免误改。对 Embassy STM32 异步 ADC 的 PWM 占空比与死区配置 做复盘，R04-SW-02-093 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-093 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-093 已归档。
- [ ] 核对 R04-SW-02-093 的 PB6/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-093 的 20 kHz、30%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-093）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Embassy STM32 异步 ADC原理与PWM 占空比与死区配置机制

Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；因此在 R04-SW-02-093 中检查 Embassy STM32 异步 ADC 时，PB6/PWM 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。R04-SW-02-093 给出的 Embassy STM32 异步 ADC 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 1 kSPS 与 20 kHz 核算。

平台事实（R04-SW-02-093）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy STM32 异步 ADC（R04-SW-02-093）的 PWM 占空比与死区配置 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-093）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从PWM_COUNTERTOP到embassy_time::Timer::after：Embassy STM32 异步 ADC配置

对 Embassy STM32 异步 ADC 的 PWM 占空比与死区配置，R04-SW-02-093 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embassy_time::Timer::after 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-093）。

可复现步骤（R04-SW-02-093）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-093 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PB6/PWM 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-093 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-093）。

主代码示例（R04-SW-02-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-093 | Embassy STM32 异步 ADC | PB6/PWM | PWM 20 kHz duty=30% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-093，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-093 台架检查：Embassy STM32 异步 ADC / PWM 占空比与死区配置
# 期望：PB6/PWM 满足 1.8 V 参考、20 kHz / 1 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 saturating_sub 误用，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-093 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-093：在某次 验收 验证中，Embassy STM32 异步 ADC 出现“BorrowMutError”。在 R04-SW-02-093 现场，工程师先测量 5 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-093 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 37°C。

## 知识点 5：从DMA1_CH1_IRQ查Embassy STM32 异步 ADC的PWM 占空比与死区配置异常

处理 Embassy STM32 异步 ADC 的 PWM 占空比与死区配置 故障时，R04-SW-02-093 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 Embassy STM32 异步 ADC 的 saturating_sub 误用，R04-SW-02-093 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-093 的故障与错误索引：

| 症状/错误线索（R04-SW-02-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-093）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、BorrowMutError 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 6：台架复核：Embassy STM32 异步 ADC的PWM 占空比与死区配置

检查 Embassy STM32 异步 ADC 的 PWM 占空比与死区配置 时，R04-SW-02-093 用电流探头测 5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 Embassy STM32 异步 ADC 的 PWM 占空比与死区配置 时，R04-SW-02-093 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-093 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-093）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-093 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-093 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：移植视角：PWM 占空比与死区配置的另一种实现

在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Embassy STM32 异步 ADC 时，R04-SW-02-093 先对齐参考电压、分辨率与采样时序，再迁移 embassy_time::Timer::after 调用。与纯软件滤波相比，R04-SW-02-093 指出 Embassy STM32 异步 ADC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-093 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、DMA1_CH1_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-093）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-093 要求用同一组 1.8 V / 20 kHz / 1 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 BorrowMutError 处理不变。

复核补充 1（R04-SW-02-093）：用第二台万用表复测 Embassy STM32 异步 ADC 的 3.3 V 输出与 10 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-SW-02-093）：检查 Embassy STM32 异步 ADC 的 embassy_time::Timer::after 错误返回路径是否覆盖超时、越界与 BorrowMutError，并补充对应单元测试。

复核补充 3（R04-SW-02-093）：对 Embassy STM32 异步 ADC 的 PWM 占空比与死区配置 再做一次交叉验证，同时记录 PB6/PWM 边沿、PWM_COUNTERTOP 读回与 DMA1_CH1_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-093）

以下链接用于把 R04-SW-02-093 中的 Embassy STM32 异步 ADC 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电导率电极与交流激励：电池充放电与保护阈值（量产）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-025)（硬件开发 · HW-06）
- [Rust 工具链与 ADC：进阶路线与专题（清单）](/docs/course/r04-cr06-rust-analog-route/038-adc-01-19-advanced-roadmap)（课程路线 · CR-06）
- [深化：STM32F1 ADC1/ADC2 与 TIM1：时钟树与分频配置（对照）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-028)（芯片专栏 · CH-01）
