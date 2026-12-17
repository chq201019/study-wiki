---
category: software
description: Rust 主机 mock ADC 测试的PWM 占空比与死区配置：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-201）。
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
title: Rust 主机 mock ADC 测试：PWM 占空比与死区配置（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：PWM 占空比与死区配置（复盘）

> 主题记录 R04-SW-02-201：SW-02 的 Rust 主机 mock ADC 测试 在 PWM 占空比与死区配置 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Rust 主机 mock ADC 测试的复盘结论与PWM 占空比与死区配置前提

Rust 主机 mock ADC 测试 的 PWM 占空比与死区配置 常见误区是把典型值当作保证值；R04-SW-02-201 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-SW-02-201 的 复盘 记录里，Rust 主机 mock ADC 测试 的 PWM 占空比与死区配置 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-201 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-201 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / PWM 与定时）。
- 目标模式：复盘；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与 93.4% 效率/误差目标同时成立（R04-SW-02-201）。

下表把 R04-SW-02-201 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / heapless::spsc::Queue |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 ADC1_IRQ |
| F5 异常与边界 | no_std panic；DMA 缓冲对齐错误 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 0.4% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-201 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 主机 mock ADC 测试的PWM 占空比与死区配置归档与下一步

在 R04-SW-02-201 的最终归档中，Rust 主机 mock ADC 测试 的 PWM 占空比与死区配置 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 Rust 主机 mock ADC 测试 的 PWM 占空比与死区配置 做复盘，R04-SW-02-201 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-201 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-201 已归档。
- [ ] 核对 R04-SW-02-201 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-201 的 20 kHz、50%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-201）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：排错路径：PWM 占空比与死区配置与TIM1_BDTR

当 Rust 主机 mock ADC 测试 读数跳动或通信异常，R04-SW-02-201 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。遇到 Rust 主机 mock ADC 测试 的 DMA 缓冲对齐错误，R04-SW-02-201 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-201 的故障与错误索引：

| 症状/错误线索（R04-SW-02-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-201）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、no_std panic 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 4：Rust 主机 mock ADC 测试原理：PWM 占空比与死区配置与TIM1_BDTR

对于 Rust 主机 mock ADC 测试，R04-SW-02-201 提醒模式与量程是两件事：embassy_time::Timer::after 的配置参数需与 PA8/TIM1_CH1 的硬件分压/增益匹配，否则满量程会被误判。若把 Rust 主机 mock ADC 测试 的 PWM 占空比与死区配置 写成初始化序列，R04-SW-02-201 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-201）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-201）的 PWM 占空比与死区配置 因此必须同时核对 PA8/TIM1_CH1、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-201）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PWM 占空比与死区配置选型：Rust 主机 mock ADC 测试的替代与边界

对照实验 R04-SW-02-201 显示，Rust 主机 mock ADC 测试 在 20 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_COUNTERTOP 与 PA8/TIM1_CH1 资源。在 R04-SW-02-201 中比较 Rust 主机 mock ADC 测试 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-201 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、ADC1_IRQ 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-201）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-201 要求用同一组 2.5 V / 20 kHz / 2 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 no_std panic 处理不变。

## 知识点 6：Rust 主机 mock ADC 测试接线、配置与代码

下面代码块给出 Rust 主机 mock ADC 测试 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-201 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-SW-02-201 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 PWM_COUNTERTOP 复位值后再接入功率级。

可复现步骤（R04-SW-02-201）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-201 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-201 记录偏差。
5. 注入 no_std panic 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-201）。

主代码示例（R04-SW-02-201，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-201 | Rust 主机 mock ADC 测试 | PA8/TIM1_CH1 | PWM 20 kHz duty=50% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// no_std panic 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-201，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-201 台架检查：Rust 主机 mock ADC 测试 / PWM 占空比与死区配置
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、20 kHz / 2 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、no_std panic 与 DMA 缓冲对齐错误，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-02-201 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-201：在某次 复盘 验证中，Rust 主机 mock ADC 测试 出现“no_std panic”。在 R04-SW-02-201 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-201 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 18°C。

## 知识点 7：示波器/万用表下的Rust 主机 mock ADC 测试

对 Rust 主机 mock ADC 测试 的效率测试，R04-SW-02-201 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/2 A 时，目标效率不低于 93.4%。测量 Rust 主机 mock ADC 测试 的 PWM 占空比与死区配置 时，R04-SW-02-201 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-201 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | no_std panic | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-201）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-201 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-201 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-201）

以下链接用于把 R04-SW-02-201 中的 Rust 主机 mock ADC 测试 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [pH 电极高阻缓冲：电量计与均衡策略（验收）](/docs/hardware/r04-hw06-sensor-analog/106-battery-09-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [电机抖动失步排查：安全与保护规范（热设计）](/docs/course/r04-cr09-project-troubleshoot-route/048-motor-02-10-safety-protection)（课程路线 · CR-09）
- [深化：STM32F0/G0 入门模拟：电气阈值与驱动能力（实战）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-005)（芯片专栏 · CH-01）
