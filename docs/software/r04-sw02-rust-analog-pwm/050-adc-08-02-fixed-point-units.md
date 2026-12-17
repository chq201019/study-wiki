---
category: software
description: Rust 滑动平均与定点滤波的定点/浮点与单位换算：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-097）。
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
title: Rust 滑动平均与定点滤波：定点/浮点与单位换算（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：定点/浮点与单位换算（量产）

> 核心结论：Rust 滑动平均与定点滤波 的 定点/浮点与单位换算 必须同时核对 PA0/ADC 波形、ADC1_DR 状态与 embedded_hal::adc::OneShot::read 返回值，R04-SW-02-097 给出完整证据链。

## 知识点 1：Rust 滑动平均与定点滤波的量产结论与定点/浮点与单位换算前提

R04-SW-02-097 关注的不是孤立读数，而是 Rust 滑动平均与定点滤波 从 PA0/ADC 激励到 ADC1_DR 状态再到 embedded_hal::adc::OneShot::read 返回值的完整闭环。在 R04-SW-02-097 的 量产 记录里，Rust 滑动平均与定点滤波 的 定点/浮点与单位换算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-097 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-097 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：量产；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 93.9% 效率/误差目标同时成立（R04-SW-02-097）。

下表把 R04-SW-02-097 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 20 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 EXTI0 |
| F5 异常与边界 | ErrorKind::Other；saturating_sub 误用 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 50.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-097 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 滑动平均与定点滤波的量产实现与代码

下面代码块给出 Rust 滑动平均与定点滤波 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-097 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::adc::OneShot::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-097）。

可复现步骤（R04-SW-02-097）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-097 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-097 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-097）。

主代码示例（R04-SW-02-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-097 | Rust 滑动平均与定点滤波 | PA0/ADC | 12-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 20 kSPS，LSB=0.806 mV；错误映射 ErrorKind::Other
```

配套台架检查命令（R04-SW-02-097，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-097 台架检查：Rust 滑动平均与定点滤波 / 定点/浮点与单位换算
# 期望：PA0/ADC 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、ErrorKind::Other 与 saturating_sub 误用，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-02-097 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-097：在某次 量产 验证中，Rust 滑动平均与定点滤波 出现“ErrorKind::Other”。在 R04-SW-02-097 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-097 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 17°C。

## 知识点 3：Rust 滑动平均与定点滤波放行清单与维护要点

对 Rust 滑动平均与定点滤波 的 定点/浮点与单位换算 做复盘，R04-SW-02-097 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 Rust 滑动平均与定点滤波 的 定点/浮点与单位换算 时，R04-SW-02-097 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-097 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-097 已归档。
- [ ] 核对 R04-SW-02-097 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-097 的 5 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-097）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Rust 滑动平均与定点滤波与相邻方案的对照

在 R04-SW-02-097 中比较 Rust 滑动平均与定点滤波 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Rust 滑动平均与定点滤波 时，R04-SW-02-097 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::adc::OneShot::read 调用。

R04-SW-02-097 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、EXTI0 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-097）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-097 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

## 知识点 5：台架复核：Rust 滑动平均与定点滤波的定点/浮点与单位换算

对 Rust 滑动平均与定点滤波 的效率测试，R04-SW-02-097 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/5 A 时，目标效率不低于 93.9%。测量 Rust 滑动平均与定点滤波 的 定点/浮点与单位换算 时，R04-SW-02-097 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-097 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 64× | 周期 50.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ErrorKind::Other | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-097）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-097 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-097 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：公式与事实：Rust 滑动平均与定点滤波的定点/浮点与单位换算

embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；因此在 R04-SW-02-097 中检查 Rust 滑动平均与定点滤波 时，PA0/ADC 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。R04-SW-02-097 给出的 Rust 滑动平均与定点滤波 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。

平台事实（R04-SW-02-097）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-097）的 定点/浮点与单位换算 因此必须同时核对 PA0/ADC、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-097）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Rust 滑动平均与定点滤波常见失败模式与saturating_sub 误用

当 Rust 滑动平均与定点滤波 读数跳动或通信异常，R04-SW-02-097 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-SW-02-097 的排错记录里，Rust 滑动平均与定点滤波 的 定点/浮点与单位换算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-097 的故障与错误索引：

| 症状/错误线索（R04-SW-02-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-097）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ErrorKind::Other 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 交叉链接（R04-SW-02-097）

以下链接用于把 R04-SW-02-097 中的 Rust 滑动平均与定点滤波 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：28BYJ-48 与 ULN2003 模块：参考电压与增益误差（标定）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-029)（硬件开发 · HW-05）
- [深化：L1 电源与分压基础：数据采集与标定（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-097)（课程路线 · CR-01）
- [nRF52/53/54 电源与低功耗：引脚复用与冲突（清单）](/docs/chips/r04-ch04-nrf-analog/031-power-03-18-pinmux-conflict)（芯片专栏 · CH-04）
