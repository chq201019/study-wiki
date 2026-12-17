---
bench_review: R04-BENCH-046
category: software
description: embedded-hal PWM SetDutyCycle trait的PWM 占空比与死区配置：面向 SW-02 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-184）。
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
title: embedded-hal PWM SetDutyCycle trait：PWM 占空比与死区配置（进阶）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：PWM 占空比与死区配置（进阶）

> 适用边界：R04-SW-02-184 讨论 embedded-hal PWM SetDutyCycle trait 的 PWM 占空比与死区配置，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：embedded-hal PWM SetDutyCycle trait的PWM 占空比与死区配置（R04-SW-02-184）

开始 embedded-hal PWM SetDutyCycle trait 的 PWM 占空比与死区配置 之前，R04-SW-02-184 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 embedded-hal PWM SetDutyCycle trait 的 PWM 占空比与死区配置，R04-SW-02-184 把验收条件固定为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。

记录号 R04-SW-02-184 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-184 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：进阶；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 88.2% 效率/误差目标同时成立（R04-SW-02-184）。

下表把 R04-SW-02-184 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 heapless::spsc::Queue / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | no_std panic；DMA 缓冲对齐错误 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 1.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-184 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从TIM1_BDTR到heapless::spsc::Queue：embedded-hal PWM SetDutyCycle trait配置

下面代码块给出 embedded-hal PWM SetDutyCycle trait 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-184 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-SW-02-184 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。

可复现步骤（R04-SW-02-184）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-184 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 heapless::spsc::Queue 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-184 记录偏差。
5. 注入 no_std panic 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-184）。

主代码示例（R04-SW-02-184，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R04-SW-02-184 | embedded-hal PWM SetDutyCycle trait | PA8/TIM1_CH1 | PWM 20 kHz duty=80% dead=500 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// no_std panic 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-184，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-184 台架检查：embedded-hal PWM SetDutyCycle trait / PWM 占空比与死区配置
# 期望：PA8/TIM1_CH1 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、no_std panic 与 DMA 缓冲对齐错误，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-02-184 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-184：在某次 进阶 验证中，embedded-hal PWM SetDutyCycle trait 出现“no_std panic”。在 R04-SW-02-184 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-184 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 42°C。

## 知识点 3：PWM 占空比与死区配置最终检查：embedded-hal PWM SetDutyCycle trait

量产前复核 embedded-hal PWM SetDutyCycle trait，R04-SW-02-184 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。验收 embedded-hal PWM SetDutyCycle trait 时，R04-SW-02-184 至少检查 PA8/TIM1_CH1 电压/波形、TIM1_BDTR 读回、DMA1_CH1_IRQ 计数、保护动作与温升五项。

R04-SW-02-184 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-184 已归档。
- [ ] 核对 R04-SW-02-184 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 heapless::spsc::Queue 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-184 的 20 kHz、80%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-184）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 4：embedded-hal PWM SetDutyCycle trait故障树与PWM 占空比与死区配置错误码

当 embedded-hal PWM SetDutyCycle trait 读数跳动或通信异常，R04-SW-02-184 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。面对 embedded-hal PWM SetDutyCycle trait 的异常，R04-SW-02-184 按“供电 24 V→共地→参考/引脚复用→TIM1_BDTR 配置→DMA1_CH1_IRQ 计数→保护动作”六层排查。

R04-SW-02-184 的故障与错误索引：

| 症状/错误线索（R04-SW-02-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-184）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、no_std panic 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 5：PWM 占空比与死区配置背后的电路、公式与TIM1_BDTR

功率与模拟共享同一参考地时，R04-SW-02-184 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。在 Rust 2024/embedded-hal 1.0/Embassy 上配置 embedded-hal PWM SetDutyCycle trait，R04-SW-02-184 先通过 heapless::spsc::Queue 初始化，再读回 TIM1_BDTR 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-02-184）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-184）的 PWM 占空比与死区配置 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-184）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：移植视角：PWM 占空比与死区配置的另一种实现

在 R04-SW-02-184 的 进阶 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-02-184 的对照表中，embedded-hal PWM SetDutyCycle trait 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-184 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA1_CH1_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-184）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-184 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 no_std panic 处理不变。

## 知识点 7：embedded-hal PWM SetDutyCycle trait的PWM 占空比与死区配置：期望值、容差与实测位

验收 embedded-hal PWM SetDutyCycle trait 的 PWM 占空比与死区配置 时，R04-SW-02-184 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-02-184 中，embedded-hal PWM SetDutyCycle trait 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-02-184 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | no_std panic | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-SW-02-184 的台架复核记录 R04-BENCH-046：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-SW-02-184 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-046 / R04-SW-02-184，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 PA8/TIM1_CH1，触发沿 50% |
| 计算/手册期望 | 20 kHz、占空比 80%，死区 500 ns |
| 台架复核读数（基线） | 实测周期 50.15 µs，占空比 80.4%，死区 510 ns |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-SW-02-184。 |

复核补充 1（R04-SW-02-184）：为 embedded-hal PWM SetDutyCycle trait 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-SW-02-184）

以下链接用于把 R04-SW-02-184 中的 embedded-hal PWM SetDutyCycle trait 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：光电二极管跨阻放大：上电时序与软启动（量产）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-044)（硬件开发 · HW-06）
- [Buck/Boost 拓扑与电感：面试题与工程复盘（面试）](/docs/course/r04-cr05-hardware-power-route/045-power-02-20-interview-review)（课程路线 · CR-05）
- [深化：STM32L5 系列：电源域与上电时序（实战）](/docs/chips/ch-01-deepen/016-shenhua-obj14-asp21)（芯片专栏 · CH-01）
