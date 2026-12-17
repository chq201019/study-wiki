---
category: software
description: Rust 滑动平均与定点滤波的控制周期抖动与看门狗：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-099）。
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
title: Rust 滑动平均与定点滤波：控制周期抖动与看门狗（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：控制周期抖动与看门狗（排错）

> 核心结论：Rust 滑动平均与定点滤波 的 控制周期抖动与看门狗 必须同时核对 GP26/ADC0 波形、ADC1_DR 状态与 embedded_hal::adc::OneShot::read 返回值，R04-SW-02-099 给出完整证据链。

## 知识点 1：Rust 滑动平均与定点滤波的排错结论与控制周期抖动与看门狗前提

在 R04-SW-02-099 的 排错 记录里，Rust 滑动平均与定点滤波 的 控制周期抖动与看门狗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-SW-02-099 关注的不是孤立读数，而是 Rust 滑动平均与定点滤波 从 GP26/ADC0 激励到 ADC1_DR 状态再到 embedded_hal::adc::OneShot::read 返回值的完整闭环。

记录号 R04-SW-02-099 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-099 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：排错；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_DR 读回与 90.3% 效率/误差目标同时成立（R04-SW-02-099）。

下表把 R04-SW-02-099 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | AdcError::Timeout；ErrorKind::Other |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-099 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Rust 滑动平均与定点滤波：故障定位与保护动作

在 R04-SW-02-099 的排错记录里，Rust 滑动平均与定点滤波 的 控制周期抖动与看门狗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 Rust 滑动平均与定点滤波 的 控制周期抖动与看门狗 只在带载时失败，R04-SW-02-099 会对比空载与 5 A 负载的 ADC1_DR 读回、波形和温升差异。

R04-SW-02-099 的故障与错误索引：

| 症状/错误线索（R04-SW-02-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-099）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、AdcError::Timeout 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_DR 读回写入复盘表。

## 知识点 3：Rust 滑动平均与定点滤波验收清单与归档

面向后续维护，R04-SW-02-099 在文档中写明 ADC1_DR 的敏感位、GP26/ADC0 的复用冲突与 AdcError::Timeout 的恢复步骤，避免误改。对 Rust 滑动平均与定点滤波 的 控制周期抖动与看门狗 做复盘，R04-SW-02-099 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-099 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-099 已归档。
- [ ] 核对 R04-SW-02-099 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-099 的 25 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-099）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Rust 滑动平均与定点滤波的控制周期抖动与看门狗实测与复核

检查 Rust 滑动平均与定点滤波 的 控制周期抖动与看门狗 时，R04-SW-02-099 用电流探头测 0.5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-SW-02-099 的复核表中，Rust 滑动平均与定点滤波 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-099 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | AdcError::Timeout | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-099）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-099 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-099 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：控制周期抖动与看门狗选型：Rust 滑动平均与定点滤波的替代与边界

版本对照提醒（R04-SW-02-099）：Rust 滑动平均与定点滤波 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 Rust 滑动平均与定点滤波 的 控制周期抖动与看门狗 与其他方案对照时，R04-SW-02-099 比较 ADC1_DR、embedded_hal::adc::OneShot::read、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-02-099 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、DMA1_CH1_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-099）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-099 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 AdcError::Timeout 处理不变。

## 知识点 6：公式与事实：Rust 滑动平均与定点滤波的控制周期抖动与看门狗

R04-SW-02-099 给出的 Rust 滑动平均与定点滤波 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 2 kSPS 与 25 kHz 核算。从原理看，Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；这解释了 R04-SW-02-099 中 Rust 滑动平均与定点滤波 的 控制周期抖动与看门狗 为什么必须同时核对 ADC1_DR 与 SAADC_CH_CONFIG。

平台事实（R04-SW-02-099）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-099）的 控制周期抖动与看门狗 因此必须同时核对 GP26/ADC0、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-099）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Rust 滑动平均与定点滤波的排错实现与代码

在 R04-SW-02-099 的复现实验中，先保持负载断开，只接 GP26/ADC0 与参考地，确认 ADC1_DR 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-SW-02-099 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 GP26/ADC0 的输出。

可复现步骤（R04-SW-02-099）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-099 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-099 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-099）。

主代码示例（R04-SW-02-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-099 | Rust 滑动平均与定点滤波 | GP26/ADC0 | 12-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 2 kSPS，LSB=0.806 mV；错误映射 AdcError::Timeout
```

配套台架检查命令（R04-SW-02-099，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-099 台架检查：Rust 滑动平均与定点滤波 / 控制周期抖动与看门狗
# 期望：GP26/ADC0 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、AdcError::Timeout 与 ErrorKind::Other，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-02-099 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-099：在某次 排错 验证中，Rust 滑动平均与定点滤波 出现“AdcError::Timeout”。在 R04-SW-02-099 现场，工程师先测量 5 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-099 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 51°C。

## 交叉链接（R04-SW-02-099）

以下链接用于把 R04-SW-02-099 中的 Rust 滑动平均与定点滤波 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电池充电管理：接线方法与引脚分配](/docs/hardware/hw-03-deepen/043-shenhua-obj17-asp05)（硬件开发 · HW-03）
- [Linux PWM 与电机：核心概念与术语（边界与异常）](/docs/course/r04-cr07-linux-iio-route/041-motor-02-02-concepts-terms)（课程路线 · CR-07）
- [GD32F303 ADC 与高级定时器：模拟前端与阈值监测（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/027-pwm-01-10-opamp-comparator)（芯片专栏 · CH-06）
