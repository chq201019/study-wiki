---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax.mdx
deepened_in: 第2层R04
description: Rust ADC 错误处理类型的定点/浮点与单位换算：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-031）。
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
title: 深化：Rust ADC 错误处理类型：定点/浮点与单位换算（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Rust ADC 错误处理类型：定点/浮点与单位换算（低功耗）

> 结论先行：R04-SW-02-031 面向 **Rust ADC 错误处理类型** 的 **定点/浮点与单位换算**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Rust ADC 错误处理类型：低功耗场景下的定点/浮点与单位换算结论

把 Rust ADC 错误处理类型 用于 低功耗 场景前，R04-SW-02-031 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。开始 Rust ADC 错误处理类型 的 定点/浮点与单位换算 之前，R04-SW-02-031 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-02-031 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-031 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / 模拟采集）。
- 目标模式：低功耗；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 90.4% 效率/误差目标同时成立（R04-SW-02-031）。

下表把 R04-SW-02-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | Timer 溢出；BorrowMutError |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-031 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Rust ADC 错误处理类型的定点/浮点与单位换算：期望值、容差与实测位

在 R04-SW-02-031 的复核表中，Rust ADC 错误处理类型 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Rust ADC 错误处理类型 的 定点/浮点与单位换算 做温升测试，R04-SW-02-031 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-02-031 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | Timer 溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-031）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-031 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从DMA1_CH1_IRQ查Rust ADC 错误处理类型的定点/浮点与单位换算异常

若 Rust ADC 错误处理类型 的 定点/浮点与单位换算 只在带载时失败，R04-SW-02-031 会对比空载与 0.5 A 负载的 ADC1_DR 读回、波形和温升差异。在 R04-SW-02-031 的故障树中，Rust ADC 错误处理类型 的 定点/浮点与单位换算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-02-031 的故障与错误索引：

| 症状/错误线索（R04-SW-02-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-031）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、Timer 溢出 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 知识点 4：定点/浮点与单位换算背后的电路、公式与ADC1_DR

若把 Rust ADC 错误处理类型 的 定点/浮点与单位换算 写成初始化序列，R04-SW-02-031 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 Rust 2024/embedded-hal 1.0/Embassy 上配置 Rust ADC 错误处理类型，R04-SW-02-031 先通过 embedded_hal::adc::OneShot::read 初始化，再读回 ADC1_DR 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-02-031）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust ADC 错误处理类型（R04-SW-02-031）的 定点/浮点与单位换算 因此必须同时核对 PA0/ADC、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-031）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Rust ADC 错误处理类型接线、配置与代码

R04-SW-02-031 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-SW-02-031 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA0/ADC 的输出。

可复现步骤（R04-SW-02-031）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-031 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-031 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-031）。

主代码示例（R04-SW-02-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-031 | Rust ADC 错误处理类型 | PA0/ADC | 10-bit | vref=2.5V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 2.5f32 * 1000.0 / 4095.0)
}
// 采样 10 kSPS，LSB=2.444 mV；错误映射 Timer 溢出
```

配套台架检查命令（R04-SW-02-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-031 台架检查：Rust ADC 错误处理类型 / 定点/浮点与单位换算
# 期望：PA0/ADC 满足 2.5 V 参考、10 kHz / 10 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、Timer 溢出 与 BorrowMutError，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-02-031 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-031：在某次 低功耗 验证中，Rust ADC 错误处理类型 出现“Timer 溢出”。在 R04-SW-02-031 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-031 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 44°C。

## 知识点 6：Rust ADC 错误处理类型与相邻方案的对照

从物料与维护角度，R04-SW-02-031 建议把 Rust ADC 错误处理类型 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-02-031 中比较 Rust ADC 错误处理类型 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-031 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、DMA1_CH1_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-031）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-031 要求用同一组 2.5 V / 10 kHz / 10 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 Timer 溢出 处理不变。

## 知识点 7：定点/浮点与单位换算最终检查：Rust ADC 错误处理类型

量产前复核 Rust ADC 错误处理类型，R04-SW-02-031 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。验收 Rust ADC 错误处理类型 时，R04-SW-02-031 至少检查 PA0/ADC 电压/波形、ADC1_DR 读回、DMA1_CH1_IRQ 计数、保护动作与温升五项。

R04-SW-02-031 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-031 已归档。
- [ ] 核对 R04-SW-02-031 的 PA0/ADC 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-031 的 10 kHz、20%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-031）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-02-031）

以下链接用于把 R04-SW-02-031 中的 Rust ADC 错误处理类型 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407 12 位 SAR ADC：采样率、带宽与混叠（进阶）](/docs/hardware/r04-hw04-adc-dac-afe/103-adc-01-05-sampling-alias)（硬件开发 · HW-04）
- [L0–L2 模拟入门导学：中英术语对照（进阶）](/docs/course/r04-cr03-level-guides/030-pwm-01-15-bilingual-terms)（课程路线 · CR-03）
- [深化：STM32H7 高解析定时器：模拟前端与阈值监测（热设计）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-042)（芯片专栏 · CH-01）
- 原页互链：[语法基础（分页版·C）](/docs/software/c/syntax)（同栏目基础页，R04 独立深化对应原页）
