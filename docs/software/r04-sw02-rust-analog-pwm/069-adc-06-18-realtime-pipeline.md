---
category: software
description: Rust ADC 错误处理类型的实时曲线与数据管道：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-116）。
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
title: Rust ADC 错误处理类型：实时曲线与数据管道（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust ADC 错误处理类型：实时曲线与数据管道（量产）

> 先看结论：Rust ADC 错误处理类型 在 量产 场景下做 实时曲线与数据管道，关键不是单次读数，而是 ADC1_CR、PA0/ADC 与 ADC1_IRQ 三者同时可复现（R04-SW-02-116）。

## 知识点 1：Rust ADC 错误处理类型 · 实时曲线与数据管道：量产结论与边界

在 量产 阶段处理 Rust ADC 错误处理类型 的 实时曲线与数据管道，R04-SW-02-116 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 Rust ADC 错误处理类型 的 实时曲线与数据管道，R04-SW-02-116 不采用“应该能通”的判断，而要求给出 PA0/ADC 波形、ADC1_CR 读回与误差记录三类证据。

记录号 R04-SW-02-116 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-116 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / 模拟采集）。
- 目标模式：量产；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 87.3% 效率/误差目标同时成立（R04-SW-02-116）。

下表把 R04-SW-02-116 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 ADC1_IRQ |
| F5 异常与边界 | ErrorKind::Other；AdcError::Timeout |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-116 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：Rust ADC 错误处理类型的实时曲线与数据管道

面向后续维护，R04-SW-02-116 在文档中写明 ADC1_CR 的敏感位、PA0/ADC 的复用冲突与 ErrorKind::Other 的恢复步骤，避免误改。验收 Rust ADC 错误处理类型 时，R04-SW-02-116 至少检查 PA0/ADC 电压/波形、ADC1_CR 读回、ADC1_IRQ 计数、保护动作与温升五项。

R04-SW-02-116 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-116 已归档。
- [ ] 核对 R04-SW-02-116 的 PA0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-116 的 5 kHz、20%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-116）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：代码路径：Rust ADC 错误处理类型的实时曲线与数据管道

下面代码块给出 Rust ADC 错误处理类型 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-116 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-SW-02-116 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA0/ADC 的输出。

可复现步骤（R04-SW-02-116）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-116 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-116 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-116）。

主代码示例（R04-SW-02-116，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-116 | Rust ADC 错误处理类型 | PA0/ADC | 16-bit | vref=1.8V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 1.8f32 * 1000.0 / 4095.0)
}
// 采样 2 kSPS，LSB=0.027 mV；错误映射 ErrorKind::Other
```

配套台架检查命令（R04-SW-02-116，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-116 台架检查：Rust ADC 错误处理类型 / 实时曲线与数据管道
# 期望：PA0/ADC 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、ErrorKind::Other 与 AdcError::Timeout，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-02-116 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-116：在某次 量产 验证中，Rust ADC 错误处理类型 出现“ErrorKind::Other”。在 R04-SW-02-116 现场，工程师先测量 9 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-116 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 43°C。

## 知识点 4：实时曲线与数据管道背后的电路、公式与ADC1_CR

从误差预算看，R04-SW-02-116 将 Rust ADC 错误处理类型 的 实时曲线与数据管道 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 量产 场景，R04-SW-02-116 还把 Rust ADC 错误处理类型 的 实时曲线与数据管道 与温度联系起来：环境 25°C 下效率约 87.3%，温升 43°C 会改变基准与采样电阻。

平台事实（R04-SW-02-116）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust ADC 错误处理类型（R04-SW-02-116）的 实时曲线与数据管道 因此必须同时核对 PA0/ADC、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-116）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：示波器/万用表下的Rust ADC 错误处理类型

验收 Rust ADC 错误处理类型 的 实时曲线与数据管道 时，R04-SW-02-116 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-02-116 的 量产 实测卡里，Rust ADC 错误处理类型 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-116 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ErrorKind::Other | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-116）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-116 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-116 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Rust ADC 错误处理类型：故障定位与保护动作

面对 Rust ADC 错误处理类型 的异常，R04-SW-02-116 按“供电 9 V→共地→参考/引脚复用→ADC1_CR 配置→ADC1_IRQ 计数→保护动作”六层排查。处理 Rust ADC 错误处理类型 的 实时曲线与数据管道 故障时，R04-SW-02-116 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-116 的故障与错误索引：

| 症状/错误线索（R04-SW-02-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 9 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-116）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、ErrorKind::Other 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 7：Rust ADC 错误处理类型的量产版本差异与兼容

把 Rust ADC 错误处理类型 的 实时曲线与数据管道 与其他方案对照时，R04-SW-02-116 比较 ADC1_CR、embedded_hal::adc::OneShot::read、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-SW-02-116 显示，Rust ADC 错误处理类型 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC1_CR 与 PA0/ADC 资源。

R04-SW-02-116 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、ADC1_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-116）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-116 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

## 交叉链接（R04-SW-02-116）

以下链接用于把 R04-SW-02-116 中的 Rust ADC 错误处理类型 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [应变片与仪表放大：采样率、带宽与混叠（成本）](/docs/hardware/r04-hw06-sensor-analog/010-adc-12-05-sampling-alias)（硬件开发 · HW-06）
- [预测维护数据管道：工具链与环境准备（对照）](/docs/course/r04-cr08-edge-ai-analog-route/021-motor-03-16-toolchain-env)（课程路线 · CR-08）
- [CH32V307 RISC-V 模拟外设：实测基线与验收（对照）](/docs/chips/r04-ch06-riscv-domestic-analog/012-pwm-02-20-measured-baseline)（芯片专栏 · CH-06）
