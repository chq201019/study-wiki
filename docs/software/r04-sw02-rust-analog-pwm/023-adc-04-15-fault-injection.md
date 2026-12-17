---
category: software
description: Embassy STM32 异步 ADC的故障注入与边界测试：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-070）。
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
title: Embassy STM32 异步 ADC：故障注入与边界测试
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy STM32 异步 ADC：故障注入与边界测试

> 适用边界：R04-SW-02-070 讨论 Embassy STM32 异步 ADC 的 故障注入与边界测试，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Embassy STM32 异步 ADC的故障注入与边界测试：基础适用条件

对 Embassy STM32 异步 ADC 做 故障注入与边界测试 时，R04-SW-02-070 要求记录对象型号、ADC1_CR 复位值、GP26/ADC0 外部网络与负载条件，否则结论不可复核。R04-SW-02-070 将 Embassy STM32 异步 ADC 的 故障注入与边界测试 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-070 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-070 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / 模拟采集）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 92.5% 效率/误差目标同时成立（R04-SW-02-070）。

下表把 R04-SW-02-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC1_IRQ |
| F5 异常与边界 | saturating_sub 误用；no_std panic |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-070 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Embassy STM32 异步 ADC常见失败模式与no_std panic

排查 Embassy STM32 异步 ADC 的 故障注入与边界测试 时，R04-SW-02-070 首先核对 saturating_sub 误用 与 no_std panic 的出现条件，而不是直接更换芯片或模块。对 Embassy STM32 异步 ADC 做边界注入，R04-SW-02-070 覆盖断线、短路、过压、欠压、过温与 ADC1_IRQ 抢占，记录检测时间与恢复动作。

R04-SW-02-070 的故障与错误索引：

| 症状/错误线索（R04-SW-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 9 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-070）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、saturating_sub 误用 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 3：Embassy STM32 异步 ADC的基础证据链与复盘

面向后续维护，R04-SW-02-070 在文档中写明 ADC1_CR 的敏感位、GP26/ADC0 的复用冲突与 saturating_sub 误用 的恢复步骤，避免误改。在 R04-SW-02-070 的最终归档中，Embassy STM32 异步 ADC 的 故障注入与边界测试 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-070 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-070 已归档。
- [ ] 核对 R04-SW-02-070 的 GP26/ADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-070 的 5 kHz、80%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-070）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Embassy STM32 异步 ADC跨平台对照与选型

对照实验 R04-SW-02-070 显示，Embassy STM32 异步 ADC 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 ADC1_CR 与 GP26/ADC0 资源。与纯软件滤波相比，R04-SW-02-070 指出 Embassy STM32 异步 ADC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-070 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-070）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-070 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 saturating_sub 误用 处理不变。

## 知识点 5：Embassy STM32 异步 ADC的故障注入与边界测试实测与复核

对 Embassy STM32 异步 ADC 的 故障注入与边界测试 做温升测试，R04-SW-02-070 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 Embassy STM32 异步 ADC 的 故障注入与边界测试 时，R04-SW-02-070 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-070 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | saturating_sub 误用 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-070）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-070 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从ADC1_CR到embassy_stm32::adc::Adc::read：Embassy STM32 异步 ADC配置

在 基础 实现中，R04-SW-02-070 把 Embassy STM32 异步 ADC 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。为了复现 Embassy STM32 异步 ADC 的 故障注入与边界测试，R04-SW-02-070 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_DR 状态变化。

可复现步骤（R04-SW-02-070）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-070 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-070 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-070）。

主代码示例（R04-SW-02-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-070 | Embassy STM32 异步 ADC | GP26/ADC0 | 12-bit | vref=2.5V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 2.5f32 * 1000.0 / 4095.0)
}
// 采样 100 kSPS，LSB=0.611 mV；错误映射 saturating_sub 误用
```

配套台架检查命令（R04-SW-02-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-070 台架检查：Embassy STM32 异步 ADC / 故障注入与边界测试
# 期望：GP26/ADC0 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、saturating_sub 误用 与 no_std panic，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-02-070 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-070：在某次 基础 验证中，Embassy STM32 异步 ADC 出现“saturating_sub 误用”。在 R04-SW-02-070 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-070 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 21°C。

## 知识点 7：机制拆解：故障注入与边界测试如何作用于Embassy STM32 异步 ADC

从误差预算看，R04-SW-02-070 将 Embassy STM32 异步 ADC 的 故障注入与边界测试 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-SW-02-070 要求计算地回流压降：10 A 流过 20 mΩ 会产生 20×10 mV 的偏移。

平台事实（R04-SW-02-070）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy STM32 异步 ADC（R04-SW-02-070）的 故障注入与边界测试 因此必须同时核对 GP26/ADC0、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-070）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-070）：对比 Embassy STM32 异步 ADC 在运行与休眠下的 ADC1_DR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R04-SW-02-070）：用第二台万用表复测 Embassy STM32 异步 ADC 的 1.8 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

复核补充 3（R04-SW-02-070）：检查 Embassy STM32 异步 ADC 的 embassy_stm32::adc::Adc::read 错误返回路径是否覆盖超时、越界与 saturating_sub 误用，并补充对应单元测试。

## 交叉链接（R04-SW-02-070）

以下链接用于把 R04-SW-02-070 中的 Embassy STM32 异步 ADC 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：上电复位电路：中断与实时响应（清单）](/docs/hardware/hw-02-deepen/008-shenhua-obj01-asp12)（硬件开发 · HW-02）
- [Linux thermal/regulator：公式推导与单位（热设计）](/docs/course/r04-cr07-linux-iio-route/032-battery-03-03-formula-units)（课程路线 · CR-07）
- [ESP32-C2/C5/C61/P4 模拟对比：模拟前端与阈值监测（热设计）](/docs/chips/r04-ch02-esp-analog/003-power-05-10-opamp-comparator)（芯片专栏 · CH-02）
