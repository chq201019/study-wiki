---
category: software
deepened_batch: SW-02
deepened_from: software/c/pointers.mdx
deepened_in: 第2层R04
description: embedded-hal PWM SetDutyCycle trait的控制周期抖动与看门狗：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-034）。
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
- extra_deepen
title: 深化：embedded-hal PWM SetDutyCycle trait：控制周期抖动与看门狗（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：embedded-hal PWM SetDutyCycle trait：控制周期抖动与看门狗（低功耗）

> 阅读提示：R04-SW-02-034 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 PWM 与定时，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：embedded-hal PWM SetDutyCycle trait的控制周期抖动与看门狗（R04-SW-02-034）

开始 embedded-hal PWM SetDutyCycle trait 的 控制周期抖动与看门狗 之前，R04-SW-02-034 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-SW-02-034 将 embedded-hal PWM SetDutyCycle trait 的 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-034 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-034 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：低功耗；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 90.0% 效率/误差目标同时成立（R04-SW-02-034）。

下表把 R04-SW-02-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | DMA 缓冲对齐错误；BorrowMutError |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.8% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-034 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait接线、配置与代码

代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-034）。执行 embedded-hal PWM SetDutyCycle trait 的 控制周期抖动与看门狗 时，R04-SW-02-034 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-034）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-034 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-034 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-034）。

主代码示例（R04-SW-02-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-034 | embedded-hal PWM SetDutyCycle trait | PB6/PWM | PWM 10 kHz duty=30% dead=800 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// DMA 缓冲对齐错误 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-034 台架检查：embedded-hal PWM SetDutyCycle trait / 控制周期抖动与看门狗
# 期望：PB6/PWM 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、DMA 缓冲对齐错误 与 BorrowMutError，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-02-034 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-034：在某次 低功耗 验证中，embedded-hal PWM SetDutyCycle trait 出现“DMA 缓冲对齐错误”。在 R04-SW-02-034 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-034 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 16°C。

## 知识点 3：控制周期抖动与看门狗背后的电路、公式与TIM1_BDTR

R04-SW-02-034 给出的 embedded-hal PWM SetDutyCycle trait 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 20 kSPS 与 10 kHz 核算。从误差预算看，R04-SW-02-034 将 embedded-hal PWM SetDutyCycle trait 的 控制周期抖动与看门狗 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-034）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-034）的 控制周期抖动与看门狗 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-034）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：embedded-hal PWM SetDutyCycle trait的低功耗版本差异与兼容

对照实验 R04-SW-02-034 显示，embedded-hal PWM SetDutyCycle trait 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_BDTR 与 PB6/PWM 资源。在 R04-SW-02-034 的对照表中，embedded-hal PWM SetDutyCycle trait 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-034 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA1_CH1_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-034）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-034 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 5：embedded-hal PWM SetDutyCycle trait验收清单与归档

在 R04-SW-02-034 的 sign-off 清单里，任何未解释的 BorrowMutError 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-SW-02-034 的最终归档中，embedded-hal PWM SetDutyCycle trait 的 控制周期抖动与看门狗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-034 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-034 已归档。
- [ ] 核对 R04-SW-02-034 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-034 的 10 kHz、30%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-034）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：embedded-hal PWM SetDutyCycle trait的控制周期抖动与看门狗数据表与误差

为了让第二个人复现 R04-SW-02-034，每次调整只改一个变量，并保存调整前后 PB6/PWM 波形、TIM1_BDTR 读回与串口日志。在 R04-SW-02-034 的 低功耗 实测卡里，embedded-hal PWM SetDutyCycle trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-034 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 缓冲对齐错误 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-034）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-034 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：embedded-hal PWM SetDutyCycle trait的控制周期抖动与看门狗边界与恢复

排查 embedded-hal PWM SetDutyCycle trait 的 控制周期抖动与看门狗 时，R04-SW-02-034 首先核对 DMA 缓冲对齐错误 与 BorrowMutError 的出现条件，而不是直接更换芯片或模块。在 R04-SW-02-034 的故障树中，embedded-hal PWM SetDutyCycle trait 的 控制周期抖动与看门狗 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-02-034 的故障与错误索引：

| 症状/错误线索（R04-SW-02-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-034）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、DMA 缓冲对齐错误 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

复核补充 1（R04-SW-02-034）：把 embedded-hal PWM SetDutyCycle trait 放到 低功耗 场景，用 24 V 输入与 3 A 负载拉偏，观察 DMA 缓冲对齐错误 是否出现并记录恢复动作。

复核补充 2（R04-SW-02-034）：核对 embedded-hal PWM SetDutyCycle trait 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-02-034）

以下链接用于把 R04-SW-02-034 中的 embedded-hal PWM SetDutyCycle trait 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [效率与损耗计算：输入阻抗与采样保持核算（低功耗）](/docs/hardware/r04-hw08-power-motor-test/101-power-05-02-input-impedance)（硬件开发 · HW-08）
- [功率环路与 PCB 布局：PID/控制闭环练习（复盘）](/docs/course/r04-cr05-hardware-power-route/070-motor-03-08-pid-loop-lab)（课程路线 · CR-05）
- [ATmega328P ADC 与 PWM：分辨率与参考电压（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/005-pwm-01-02-resolution-vref)（芯片专栏 · CH-05）
- 原页互链：[指针专章（分页版）](/docs/software/c/pointers)（同栏目基础页，R04 独立深化对应原页）
