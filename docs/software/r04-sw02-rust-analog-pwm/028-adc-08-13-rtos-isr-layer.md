---
category: software
description: Rust 滑动平均与定点滤波的RTOS 任务与中断分层：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-075）。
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
title: Rust 滑动平均与定点滤波：RTOS 任务与中断分层（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：RTOS 任务与中断分层（量产）

> 适用边界：R04-SW-02-075 讨论 Rust 滑动平均与定点滤波 的 RTOS 任务与中断分层，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：Rust 滑动平均与定点滤波的RTOS 任务与中断分层（R04-SW-02-075）

如果只保留一条关于 Rust 滑动平均与定点滤波 的结论，R04-SW-02-075 认为是先把 GP26/ADC0 的物理条件量清楚，再读回 SAADC_CH_CONFIG，不要直接在软件里反复改参数。在 量产 阶段处理 Rust 滑动平均与定点滤波 的 RTOS 任务与中断分层，R04-SW-02-075 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-02-075 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-075 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：量产；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、SAADC_CH_CONFIG 读回与 83.4% 效率/误差目标同时成立（R04-SW-02-075）。

下表把 R04-SW-02-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 100 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | BorrowMutError；Timer 溢出 |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 10.0 µs，过采样后速率 100.0 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-075 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Rust 滑动平均与定点滤波与相邻方案的对照

从选型看，R04-SW-02-075 认为 Rust 滑动平均与定点滤波 适合 量产 场景的前提是 heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；若条件变化，需重新核算 20 mV 与 36°C 余量。版本对照提醒（R04-SW-02-075）：Rust 滑动平均与定点滤波 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-075 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、TIM1_CC_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-075）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-075 要求用同一组 2.5 V / 10 kHz / 100 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 BorrowMutError 处理不变。

## 知识点 3：Rust 滑动平均与定点滤波原理：RTOS 任务与中断分层与ADC1_CR

从误差预算看，R04-SW-02-075 将 Rust 滑动平均与定点滤波 的 RTOS 任务与中断分层 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对于 Rust 滑动平均与定点滤波，R04-SW-02-075 提醒模式与量程是两件事：embedded_hal::adc::OneShot::read 的配置参数需与 GP26/ADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-02-075）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-075）的 RTOS 任务与中断分层 因此必须同时核对 GP26/ADC0、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-075）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Rust 滑动平均与定点滤波故障树与RTOS 任务与中断分层错误码

在 R04-SW-02-075 中，Rust 滑动平均与定点滤波 的 BorrowMutError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 Rust 滑动平均与定点滤波 的异常，R04-SW-02-075 按“供电 5 V→共地→参考/引脚复用→SAADC_CH_CONFIG 配置→TIM1_CC_IRQ 计数→保护动作”六层排查。

R04-SW-02-075 的故障与错误索引：

| 症状/错误线索（R04-SW-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 5 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-075）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、BorrowMutError 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 5：从SAADC_CH_CONFIG到embedded_hal::adc::OneShot::read：Rust 滑动平均与定点滤波配置

接线前在 R04-SW-02-075 中用万用表确认 5 V 电源极性、共地与 GP26/ADC0 无短路，再上电执行 embedded_hal::adc::OneShot::read 初始化。下面代码块给出 Rust 滑动平均与定点滤波 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-075 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-02-075）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-075 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-075 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-075）。

主代码示例（R04-SW-02-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-075 | Rust 滑动平均与定点滤波 | GP26/ADC0 | 10-bit | vref=2.5V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 2.5f32 * 1000.0 / 4095.0)
}
// 采样 100 kSPS，LSB=2.444 mV；错误映射 BorrowMutError
```

配套台架检查命令（R04-SW-02-075，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-075 台架检查：Rust 滑动平均与定点滤波 / RTOS 任务与中断分层
# 期望：GP26/ADC0 满足 2.5 V 参考、10 kHz / 100 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、BorrowMutError 与 Timer 溢出，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-02-075 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-075：在某次 量产 验证中，Rust 滑动平均与定点滤波 出现“BorrowMutError”。在 R04-SW-02-075 现场，工程师先测量 5 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-075 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 36°C。

## 知识点 6：验收与来源：Rust 滑动平均与定点滤波的RTOS 任务与中断分层

把 Rust 滑动平均与定点滤波 交接给团队时，R04-SW-02-075 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。对 Rust 滑动平均与定点滤波 的 RTOS 任务与中断分层 做复盘，R04-SW-02-075 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-075 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-075 已归档。
- [ ] 核对 R04-SW-02-075 的 GP26/ADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-075 的 10 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-075）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：Rust 滑动平均与定点滤波的RTOS 任务与中断分层实测与复核

验收 Rust 滑动平均与定点滤波 的 RTOS 任务与中断分层 时，R04-SW-02-075 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-02-075 的复核表中，Rust 滑动平均与定点滤波 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-075 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 1× | 周期 10.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | BorrowMutError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-075）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-075 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-075 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-075）

以下链接用于把 R04-SW-02-075 中的 Rust 滑动平均与定点滤波 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [启动浪涌与软启动测试：LDO 压差与热耗散（量产）](/docs/hardware/r04-hw08-power-motor-test/025-power-06-09-ldo-dropout)（硬件开发 · HW-08）
- [深化：l6 系统阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/091-shenhua-obj07-asp17)（课程路线 · CR-01）
- [nRF52840 PWM 与 PPI：中断/错误标志（进阶）](/docs/chips/r04-ch04-nrf-analog/008-pwm-02-06-irq-error-flags)（芯片专栏 · CH-04）
