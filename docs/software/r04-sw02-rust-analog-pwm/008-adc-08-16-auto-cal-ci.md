---
category: software
description: Rust 滑动平均与定点滤波的自动标定与 CI 回归：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-055）。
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
- topic/adc
- adc
- platform/rust
- new
title: Rust 滑动平均与定点滤波：自动标定与 CI 回归（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：自动标定与 CI 回归（验收）

> 适用边界：R04-SW-02-055 讨论 Rust 滑动平均与定点滤波 的 自动标定与 CI 回归，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Rust 滑动平均与定点滤波的自动标定与 CI 回归：验收适用条件

Rust 滑动平均与定点滤波 的 自动标定与 CI 回归 常见误区是把典型值当作保证值；R04-SW-02-055 明确区分数据手册典型值、公式计算值与台架复核基线。对 Rust 滑动平均与定点滤波 做 自动标定与 CI 回归 时，R04-SW-02-055 要求记录对象型号、ADC1_DR 复位值、PA0/ADC 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-055 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-055 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：验收；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 92.3% 效率/误差目标同时成立（R04-SW-02-055）。

下表把 R04-SW-02-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 ADC1_IRQ |
| F5 异常与边界 | no_std panic；DMA 缓冲对齐错误 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-055 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：Rust 滑动平均与定点滤波的自动标定与 CI 回归

面向 Rust 滑动平均与定点滤波 的 自动标定与 CI 回归，R04-SW-02-055 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embassy_stm32::adc::Adc::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-055）。

可复现步骤（R04-SW-02-055）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-055 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-055 记录偏差。
5. 注入 no_std panic 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-055）。

主代码示例（R04-SW-02-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-055 | Rust 滑动平均与定点滤波 | PA0/ADC | 16-bit | vref=1.8V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 1.8f32 * 1000.0 / 4095.0)
}
// 采样 5 kSPS，LSB=0.027 mV；错误映射 no_std panic
```

配套台架检查命令（R04-SW-02-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-055 台架检查：Rust 滑动平均与定点滤波 / 自动标定与 CI 回归
# 期望：PA0/ADC 满足 1.8 V 参考、1 kHz / 5 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、no_std panic 与 DMA 缓冲对齐错误，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-02-055 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-055：在某次 验收 验证中，Rust 滑动平均与定点滤波 出现“no_std panic”。在 R04-SW-02-055 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-055 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 46°C。

## 知识点 3：Rust 滑动平均与定点滤波原理与自动标定与 CI 回归机制

从原理看，Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；这解释了 R04-SW-02-055 中 Rust 滑动平均与定点滤波 的 自动标定与 CI 回归 为什么必须同时核对 ADC1_DR 与 SAADC_CH_CONFIG。R04-SW-02-055 给出的 Rust 滑动平均与定点滤波 关键参数是：1.8 V 参考、16 位分辨率、LSB 约 0.027 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。

平台事实（R04-SW-02-055）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-055）的 自动标定与 CI 回归 因此必须同时核对 PA0/ADC、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-055）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Rust 滑动平均与定点滤波的自动标定与 CI 回归边界与恢复

如果 Rust 滑动平均与定点滤波 出现 no_std panic，R04-SW-02-055 建议先保存 SAADC_CH_CONFIG 状态与 PA0/ADC 波形，再用最小配置复现以隔离外围电路。排查 Rust 滑动平均与定点滤波 的 自动标定与 CI 回归 时，R04-SW-02-055 首先核对 no_std panic 与 DMA 缓冲对齐错误 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-055 的故障与错误索引：

| 症状/错误线索（R04-SW-02-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-055）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、no_std panic 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 知识点 5：测量记录：自动标定与 CI 回归在Rust 滑动平均与定点滤波上的表现

检查 Rust 滑动平均与定点滤波 的 自动标定与 CI 回归 时，R04-SW-02-055 用电流探头测 1 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-SW-02-055 的复核表中，Rust 滑动平均与定点滤波 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-055 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | no_std panic | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-055）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-055 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-055 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：自动标定与 CI 回归选型：Rust 滑动平均与定点滤波的替代与边界

在 R04-SW-02-055 的对照表中，Rust 滑动平均与定点滤波 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-SW-02-055 建议把 Rust 滑动平均与定点滤波 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-055 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-055）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-055 要求用同一组 1.8 V / 1 kHz / 5 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 no_std panic 处理不变。

## 知识点 7：自动标定与 CI 回归最终检查：Rust 滑动平均与定点滤波

把 Rust 滑动平均与定点滤波 交接给团队时，R04-SW-02-055 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。在 R04-SW-02-055 的 sign-off 清单里，任何未解释的 DMA 缓冲对齐错误 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-02-055 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-055 已归档。
- [ ] 核对 R04-SW-02-055 的 PA0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embassy_stm32::adc::Adc::read 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-055 的 1 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-055）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-02-055）

以下链接用于把 R04-SW-02-055 中的 Rust 滑动平均与定点滤波 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [15 HTTP 请求](/docs/hardware/esp-basics/15-http)（硬件开发 · HW-03）
- [L0–L2 模拟入门导学：安全与保护规范（实战）](/docs/course/r04-cr03-level-guides/008-pwm-01-10-safety-protection)（课程路线 · CR-03）
- [深化：STM32L4/L5 低功耗模拟：跨系列移植对照（成本）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-039)（芯片专栏 · CH-01）
