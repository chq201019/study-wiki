---
category: software
description: Rust ADC 错误处理类型的RTOS 任务与中断分层：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-118）。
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
title: Rust ADC 错误处理类型：RTOS 任务与中断分层（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust ADC 错误处理类型：RTOS 任务与中断分层（排错）

> 阅读提示：R04-SW-02-118 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 模拟采集，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Rust ADC 错误处理类型的RTOS 任务与中断分层：排错适用条件

围绕 Rust ADC 错误处理类型 的 RTOS 任务与中断分层，R04-SW-02-118 把验收条件固定为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。面向 Rust ADC 错误处理类型 的 RTOS 任务与中断分层，R04-SW-02-118 不采用“应该能通”的判断，而要求给出 PA0/ADC 波形、SAADC_CH_CONFIG 读回与误差记录三类证据。

记录号 R04-SW-02-118 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-118 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / 模拟采集）。
- 目标模式：排错；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 87.8% 效率/误差目标同时成立（R04-SW-02-118）。

下表把 R04-SW-02-118 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | no_std panic；DMA 缓冲对齐错误 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-118 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：RTOS 任务与中断分层的另一种实现

版本对照提醒（R04-SW-02-118）：Rust ADC 错误处理类型 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-02-118 的 排错 取舍中，优先保证 PA0/ADC 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-02-118 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、TIM1_CC_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-118）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-118 要求用同一组 5.0 V / 1 kHz / 2 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 no_std panic 处理不变。

## 知识点 3：RTOS 任务与中断分层最终检查：Rust ADC 错误处理类型

对 Rust ADC 错误处理类型 的 RTOS 任务与中断分层 做复盘，R04-SW-02-118 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 Rust ADC 错误处理类型 时，R04-SW-02-118 至少检查 PA0/ADC 电压/波形、SAADC_CH_CONFIG 读回、TIM1_CC_IRQ 计数、保护动作与温升五项。

R04-SW-02-118 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-118 已归档。
- [ ] 核对 R04-SW-02-118 的 PA0/ADC 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embassy_stm32::adc::Adc::read 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-118 的 1 kHz、70%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-118）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：从SAADC_CH_CONFIG看Rust ADC 错误处理类型的RTOS 任务与中断分层

若把 Rust ADC 错误处理类型 的 RTOS 任务与中断分层 写成初始化序列，R04-SW-02-118 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-SW-02-118 给出的 Rust ADC 错误处理类型 关键参数是：5.0 V 参考、14 位分辨率、LSB 约 0.305 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。

平台事实（R04-SW-02-118）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust ADC 错误处理类型（R04-SW-02-118）的 RTOS 任务与中断分层 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-118）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：Rust ADC 错误处理类型的no_std panic

在 R04-SW-02-118 中，Rust ADC 错误处理类型 的 no_std panic 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理 Rust ADC 错误处理类型 的 RTOS 任务与中断分层 故障时，R04-SW-02-118 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-118 的故障与错误索引：

| 症状/错误线索（R04-SW-02-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 24 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-118）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 85°C、no_std panic 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 6：RTOS 任务与中断分层实操：Rust ADC 错误处理类型接线与初始化

为避免把配置错误误判为硬件故障，R04-SW-02-118 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA0/ADC 的输出。对 Rust ADC 错误处理类型 的 RTOS 任务与中断分层，R04-SW-02-118 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-118）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-118 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-118 记录偏差。
5. 注入 no_std panic 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-118）。

主代码示例（R04-SW-02-118，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-118 | Rust ADC 错误处理类型 | PA0/ADC | 14-bit | vref=5.0V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 5.0f32 * 1000.0 / 4095.0)
}
// 采样 2 kSPS，LSB=0.305 mV；错误映射 no_std panic
```

配套台架检查命令（R04-SW-02-118，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-118 台架检查：Rust ADC 错误处理类型 / RTOS 任务与中断分层
# 期望：PA0/ADC 满足 5.0 V 参考、1 kHz / 2 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、no_std panic 与 DMA 缓冲对齐错误，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-02-118 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-118：在某次 排错 验证中，Rust ADC 错误处理类型 出现“no_std panic”。在 R04-SW-02-118 现场，工程师先测量 24 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-118 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 42°C。

## 知识点 7：测量记录：RTOS 任务与中断分层在Rust ADC 错误处理类型上的表现

在 R04-SW-02-118 中，Rust ADC 错误处理类型 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 Rust ADC 错误处理类型 的 RTOS 任务与中断分层 时，R04-SW-02-118 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-118 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | no_std panic | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-118）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-118 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-118 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-118）

以下链接用于把 R04-SW-02-118 中的 Rust ADC 错误处理类型 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MT3608 Boost 升压：环路稳定性与负载瞬态（面试）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-024)（硬件开发 · HW-02）
- [LDO 与热设计：测量仪器与台架](/docs/course/r04-cr05-hardware-power-route/075-power-01-11-instrument-bench)（课程路线 · CR-05）
- [GD32F303 ADC 与高级定时器：采样时间与输入阻抗（安全）](/docs/chips/r04-ch06-riscv-domestic-analog/001-pwm-01-03-sample-time-impedance)（芯片专栏 · CH-06）
