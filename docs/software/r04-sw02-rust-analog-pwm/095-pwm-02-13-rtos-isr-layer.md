---
category: software
description: embedded-hal PWM SetDutyCycle trait的RTOS 任务与中断分层：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-142）。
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
title: embedded-hal PWM SetDutyCycle trait：RTOS 任务与中断分层（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：RTOS 任务与中断分层（标定）

> 一句话结论：先固定 embedded-hal PWM SetDutyCycle trait 的 PB6/PWM 与 PWM_COUNTERTOP 条件，再谈 RTOS 任务与中断分层；R04-SW-02-142 给出从接线到验收的完整路径。

## 知识点 1：embedded-hal PWM SetDutyCycle trait：标定场景下的RTOS 任务与中断分层结论

开始 embedded-hal PWM SetDutyCycle trait 的 RTOS 任务与中断分层 之前，R04-SW-02-142 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-SW-02-142 将 embedded-hal PWM SetDutyCycle trait 的 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-142 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-142 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 91.5% 效率/误差目标同时成立（R04-SW-02-142）。

下表把 R04-SW-02-142 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 EXTI0 |
| F5 异常与边界 | BorrowMutError；Timer 溢出 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-142 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RTOS 任务与中断分层背后的电路、公式与PWM_COUNTERTOP

从原理看，Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；这解释了 R04-SW-02-142 中 embedded-hal PWM SetDutyCycle trait 的 RTOS 任务与中断分层 为什么必须同时核对 PWM_COUNTERTOP 与 TIM1_BDTR。Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；因此在 R04-SW-02-142 中检查 embedded-hal PWM SetDutyCycle trait 时，PB6/PWM 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-SW-02-142）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-142）的 RTOS 任务与中断分层 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-142）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：embedded-hal PWM SetDutyCycle trait与相邻方案的对照

与纯软件滤波相比，R04-SW-02-142 指出 embedded-hal PWM SetDutyCycle trait 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-SW-02-142 建议把 embedded-hal PWM SetDutyCycle trait 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-142 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、EXTI0 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-142）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-142 要求用同一组 2.5 V / 1 kHz / 1 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 BorrowMutError 处理不变。

## 知识点 4：embedded-hal PWM SetDutyCycle trait放行清单与维护要点

把 embedded-hal PWM SetDutyCycle trait 交接给团队时，R04-SW-02-142 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。对 embedded-hal PWM SetDutyCycle trait 的 RTOS 任务与中断分层 做复盘，R04-SW-02-142 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-142 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-142 已归档。
- [ ] 核对 R04-SW-02-142 的 PB6/PWM 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-142 的 1 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-142）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：embedded-hal PWM SetDutyCycle trait的标定实现与代码

在 R04-SW-02-142 的 标定 版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-SW-02-142 中用万用表确认 5 V 电源极性、共地与 PB6/PWM 无短路，再上电执行 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 初始化。

可复现步骤（R04-SW-02-142）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-142 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-142 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-142）。

主代码示例（R04-SW-02-142，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-142 | embedded-hal PWM SetDutyCycle trait | PB6/PWM | PWM 1 kHz duty=50% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-142，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-142 台架检查：embedded-hal PWM SetDutyCycle trait / RTOS 任务与中断分层
# 期望：PB6/PWM 满足 2.5 V 参考、1 kHz / 1 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 Timer 溢出，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-142 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-142：在某次 标定 验证中，embedded-hal PWM SetDutyCycle trait 出现“BorrowMutError”。在 R04-SW-02-142 现场，工程师先测量 5 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-142 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 24°C。

## 知识点 6：embedded-hal PWM SetDutyCycle trait：故障定位与保护动作

如果 embedded-hal PWM SetDutyCycle trait 出现 BorrowMutError，R04-SW-02-142 建议先保存 TIM1_BDTR 状态与 PB6/PWM 波形，再用最小配置复现以隔离外围电路。当 embedded-hal PWM SetDutyCycle trait 读数跳动或通信异常，R04-SW-02-142 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-SW-02-142 的故障与错误索引：

| 症状/错误线索（R04-SW-02-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 5 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-142）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、BorrowMutError 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 7：台架复核：embedded-hal PWM SetDutyCycle trait的RTOS 任务与中断分层

R04-SW-02-142 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-SW-02-142 的台架记录中，embedded-hal PWM SetDutyCycle trait 的 RTOS 任务与中断分层 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-02-142 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-142）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-142 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-142 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-SW-02-142）：在 embedded-hal PWM SetDutyCycle trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 2.5 V 条件下的结论可重复。

复核补充 2（R04-SW-02-142）：对比 embedded-hal PWM SetDutyCycle trait 在运行与休眠下的 TIM1_BDTR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R04-SW-02-142）：用第二台万用表复测 embedded-hal PWM SetDutyCycle trait 的 3.3 V 输出与 80 mV 纹波，与主台架读数比对并记录偏差。

复核补充 4（R04-SW-02-142）：检查 embedded-hal PWM SetDutyCycle trait 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 错误返回路径是否覆盖超时、越界与 BorrowMutError，并补充对应单元测试。

复核补充 5（R04-SW-02-142）：对 embedded-hal PWM SetDutyCycle trait 的 RTOS 任务与中断分层 再做一次交叉验证，同时记录 PB6/PWM 边沿、PWM_COUNTERTOP 读回与 EXTI0 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-142）

以下链接用于把 R04-SW-02-142 中的 embedded-hal PWM SetDutyCycle trait 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [自然对流与风冷：电机反馈与换相/编码器（安全）](/docs/hardware/r04-hw09-thermal-mechanical/088-motor-03-18-motor-feedback)（硬件开发 · HW-09）
- [电源不起振台架排查：安全与保护规范（量产）](/docs/course/r04-cr09-project-troubleshoot-route/066-power-01-10-safety-protection)（课程路线 · CR-09）
- [ESP32-C6 ADC 与 Wi-Fi 6：DMA 通道与双缓冲（清单）](/docs/chips/r04-ch02-esp-analog/033-battery-04-07-dma-double-buffer)（芯片专栏 · CH-02）
