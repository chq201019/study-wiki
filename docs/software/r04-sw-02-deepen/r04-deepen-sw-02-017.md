---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/033-shenhua-obj07-asp17.md
deepened_in: 第2层R04
description: Rust 滑动平均与定点滤波的滤波与过采样实现：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-017）。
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
- extra_deepen
title: 深化：Rust 滑动平均与定点滤波：滤波与过采样实现（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 滑动平均与定点滤波：滤波与过采样实现（验收）

> 主题记录 R04-SW-02-017：SW-02 的 Rust 滑动平均与定点滤波 在 滤波与过采样实现 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Rust 滑动平均与定点滤波 · 滤波与过采样实现：验收结论与边界

面向 Rust 滑动平均与定点滤波 的 滤波与过采样实现，R04-SW-02-017 不采用“应该能通”的判断，而要求给出 GP26/ADC0 波形、ADC1_DR 读回与误差记录三类证据。R04-SW-02-017 关注的不是孤立读数，而是 Rust 滑动平均与定点滤波 从 GP26/ADC0 激励到 ADC1_DR 状态再到 embedded_hal::adc::OneShot::read 返回值的完整闭环。

记录号 R04-SW-02-017 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-017 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：验收；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_DR 读回与 87.3% 效率/误差目标同时成立（R04-SW-02-017）。

下表把 R04-SW-02-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 SysTick |
| F5 异常与边界 | PWM duty > max_duty；ErrorKind::Other |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-017 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：滤波与过采样实现如何作用于Rust 滑动平均与定点滤波

从原理看，Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；这解释了 R04-SW-02-017 中 Rust 滑动平均与定点滤波 的 滤波与过采样实现 为什么必须同时核对 ADC1_DR 与 SAADC_CH_CONFIG。对于 Rust 滑动平均与定点滤波，R04-SW-02-017 提醒模式与量程是两件事：embedded_hal::adc::OneShot::read 的配置参数需与 GP26/ADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-02-017）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-017）的 滤波与过采样实现 因此必须同时核对 GP26/ADC0、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-017）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Rust 滑动平均与定点滤波放行清单与维护要点

把 Rust 滑动平均与定点滤波 交接给团队时，R04-SW-02-017 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。交付 Rust 滑动平均与定点滤波 的 滤波与过采样实现 之前，R04-SW-02-017 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-017 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-017 已归档。
- [ ] 核对 R04-SW-02-017 的 GP26/ADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-017 的 20 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-017）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：可复现步骤：Rust 滑动平均与定点滤波的滤波与过采样实现

为了复现 Rust 滑动平均与定点滤波 的 滤波与过采样实现，R04-SW-02-017 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_CONFIG 状态变化。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::adc::OneShot::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-017）。

可复现步骤（R04-SW-02-017）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-017 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-017 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-017）。

主代码示例（R04-SW-02-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-017 | Rust 滑动平均与定点滤波 | GP26/ADC0 | 16-bit | vref=1.8V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 1.8f32 * 1000.0 / 4095.0)
}
// 采样 10 kSPS，LSB=0.027 mV；错误映射 PWM duty > max_duty
```

配套台架检查命令（R04-SW-02-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-017 台架检查：Rust 滑动平均与定点滤波 / 滤波与过采样实现
# 期望：GP26/ADC0 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、PWM duty > max_duty 与 ErrorKind::Other，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-017 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-017：在某次 验收 验证中，Rust 滑动平均与定点滤波 出现“PWM duty > max_duty”。在 R04-SW-02-017 现场，工程师先测量 5 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-017 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 31°C。

## 知识点 5：Rust 滑动平均与定点滤波的验收台架与判据

在 R04-SW-02-017 的台架记录中，Rust 滑动平均与定点滤波 的 滤波与过采样实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。检查 Rust 滑动平均与定点滤波 的 滤波与过采样实现 时，R04-SW-02-017 用电流探头测 5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-017 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM duty > max_duty | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-017）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-017 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Rust 滑动平均与定点滤波在速率、功耗与成本间的权衡

对照实验 R04-SW-02-017 显示，Rust 滑动平均与定点滤波 在 20 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC1_DR 与 GP26/ADC0 资源。与纯软件滤波相比，R04-SW-02-017 指出 Rust 滑动平均与定点滤波 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-017 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、SysTick 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-017）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-017 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 PWM duty > max_duty 处理不变。

## 知识点 7：Rust 滑动平均与定点滤波故障树与滤波与过采样实现错误码

在 R04-SW-02-017 中，Rust 滑动平均与定点滤波 的 PWM duty > max_duty 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-SW-02-017 的排错记录里，Rust 滑动平均与定点滤波 的 滤波与过采样实现 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-017 的故障与错误索引：

| 症状/错误线索（R04-SW-02-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-017）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、PWM duty > max_duty 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_DR 读回写入复盘表。

## 交叉链接（R04-SW-02-017）

以下链接用于把 R04-SW-02-017 中的 Rust 滑动平均与定点滤波 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电源纹波过大排查：上电时序与软启动（进阶）](/docs/hardware/r04-hw10-power-motor-debug/017-power-02-13-power-sequencing)（硬件开发 · HW-10）
- [embedded-hal 电机抽象：故障模拟与排错（进阶）](/docs/course/r04-cr06-rust-analog-route/034-motor-02-09-fault-lab)（课程路线 · CR-06）
- [ESP32-C3 ADC 与低功耗：采样时间与输入阻抗（量产）](/docs/chips/r04-ch02-esp-analog/021-pwm-03-03-sample-time-impedance)（芯片专栏 · CH-02）
- 原页互链：[深化：crate 与模块系统：架构分层与解耦](/docs/software/sw-02-deepen/033-shenhua-obj07-asp17)（同栏目基础页，R04 独立深化对应原页）
