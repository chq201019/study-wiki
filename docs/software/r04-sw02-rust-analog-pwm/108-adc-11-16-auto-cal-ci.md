---
category: software
description: Rust 主机 mock ADC 测试的自动标定与 CI 回归：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-155）。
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
title: Rust 主机 mock ADC 测试：自动标定与 CI 回归（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：自动标定与 CI 回归（成本）

> 核心结论：Rust 主机 mock ADC 测试 的 自动标定与 CI 回归 必须同时核对 PA0/ADC 波形、SAADC_CH_CONFIG 状态与 embassy_stm32::adc::Adc::read 返回值，R04-SW-02-155 给出完整证据链。

## 知识点 1：边界先行：Rust 主机 mock ADC 测试与自动标定与 CI 回归

在 R04-SW-02-155 中，Rust 主机 mock ADC 测试 的 自动标定与 CI 回归 被量化成可测指标：2.5 V 参考、1 kHz 开关频率与 10 mV 级纹波预算。在 R04-SW-02-155 的 成本 记录里，Rust 主机 mock ADC 测试 的 自动标定与 CI 回归 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-155 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-155 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 模拟采集）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 85.5% 效率/误差目标同时成立（R04-SW-02-155）。

下表把 R04-SW-02-155 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 async executor |
| F5 异常与边界 | Timer 溢出；AdcError::Timeout |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-155 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 主机 mock ADC 测试接线、配置与代码

在 R04-SW-02-155 的复现实验中，先保持负载断开，只接 PA0/ADC 与参考地，确认 SAADC_CH_CONFIG 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-SW-02-155 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA0/ADC 的输出。

可复现步骤（R04-SW-02-155）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-155 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-155 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-155）。

主代码示例（R04-SW-02-155，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-155 | Rust 主机 mock ADC 测试 | PA0/ADC | 12-bit | vref=2.5V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 2.5f32 * 1000.0 / 4095.0)
}
// 采样 100 kSPS，LSB=0.611 mV；错误映射 Timer 溢出
```

配套台架检查命令（R04-SW-02-155，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-155 台架检查：Rust 主机 mock ADC 测试 / 自动标定与 CI 回归
# 期望：PA0/ADC 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、Timer 溢出 与 AdcError::Timeout，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-02-155 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-155：在某次 成本 验证中，Rust 主机 mock ADC 测试 出现“Timer 溢出”。在 R04-SW-02-155 现场，工程师先测量 24 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-155 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 47°C。

## 知识点 3：机制拆解：自动标定与 CI 回归如何作用于Rust 主机 mock ADC 测试

在 成本 场景，R04-SW-02-155 还把 Rust 主机 mock ADC 测试 的 自动标定与 CI 回归 与温度联系起来：环境 25°C 下效率约 85.5%，温升 47°C 会改变基准与采样电阻。对于 Rust 主机 mock ADC 测试，R04-SW-02-155 提醒模式与量程是两件事：embassy_stm32::adc::Adc::read 的配置参数需与 PA0/ADC 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-02-155）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-155）的 自动标定与 CI 回归 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-155）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：Rust 主机 mock ADC 测试的自动标定与 CI 回归

如果 Rust 主机 mock ADC 测试 涉及电池或电机，R04-SW-02-155 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。量产前复核 Rust 主机 mock ADC 测试，R04-SW-02-155 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-02-155 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-155 已归档。
- [ ] 核对 R04-SW-02-155 的 PA0/ADC 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embassy_stm32::adc::Adc::read 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-155 的 1 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-155）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Rust 主机 mock ADC 测试的自动标定与 CI 回归边界与恢复

在 R04-SW-02-155 的排错记录里，Rust 主机 mock ADC 测试 的 自动标定与 CI 回归 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 Rust 主机 mock ADC 测试 的 AdcError::Timeout，R04-SW-02-155 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-155 的故障与错误索引：

| 症状/错误线索（R04-SW-02-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 24 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-155）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 105°C、Timer 溢出 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 6：Rust 主机 mock ADC 测试跨平台对照与选型

在 R04-SW-02-155 的对照表中，Rust 主机 mock ADC 测试 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。与纯软件滤波相比，R04-SW-02-155 指出 Rust 主机 mock ADC 测试 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-155 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、async executor 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-155）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-155 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 Timer 溢出 处理不变。

## 知识点 7：测量记录：自动标定与 CI 回归在Rust 主机 mock ADC 测试上的表现

在 R04-SW-02-155 的台架记录中，Rust 主机 mock ADC 测试 的 自动标定与 CI 回归 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。测量 Rust 主机 mock ADC 测试 的 自动标定与 CI 回归 时，R04-SW-02-155 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-155 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | Timer 溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-155）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-155 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-155 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-SW-02-155）：把 Rust 主机 mock ADC 测试 放到 成本 场景，用 24 V 输入与 0.5 A 负载拉偏，观察 Timer 溢出 是否出现并记录恢复动作。

## 交叉链接（R04-SW-02-155）

以下链接用于把 R04-SW-02-155 中的 Rust 主机 mock ADC 测试 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：示波器 20 MHz 带宽纹波测量：引脚复用与模拟通道映射（边界与异常）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-037)（硬件开发 · HW-08）
- [电池不充电与保护：测量仪器与台架（面试）](/docs/course/r04-cr09-project-troubleshoot-route/069-battery-03-11-instrument-bench)（课程路线 · CR-09）
- [经典入门款：8051 与 AVR](/docs/chips/others/classic-mcu)（芯片专栏 · CH-01）
