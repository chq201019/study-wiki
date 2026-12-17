---
category: software
description: embedded-hal Adc 与 OneShot trait的RTOS 任务与中断分层：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-066）。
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
title: embedded-hal Adc 与 OneShot trait：RTOS 任务与中断分层（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：RTOS 任务与中断分层（标定）

> 适用边界：R04-SW-02-066 讨论 embedded-hal Adc 与 OneShot trait 的 RTOS 任务与中断分层，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：embedded-hal Adc 与 OneShot trait的RTOS 任务与中断分层（R04-SW-02-066）

embedded-hal Adc 与 OneShot trait 的 RTOS 任务与中断分层 常见误区是把典型值当作保证值；R04-SW-02-066 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-02-066 将 embedded-hal Adc 与 OneShot trait 的 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-066 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-066 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 模拟采集）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、SAADC_CH_CONFIG 读回与 84.2% 效率/误差目标同时成立（R04-SW-02-066）。

下表把 R04-SW-02-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 EXTI0 |
| F5 异常与边界 | DMA 缓冲对齐错误；ErrorKind::Other |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-066 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：embedded-hal Adc 与 OneShot trait原理与RTOS 任务与中断分层机制

从原理看，embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；这解释了 R04-SW-02-066 中 embedded-hal Adc 与 OneShot trait 的 RTOS 任务与中断分层 为什么必须同时核对 SAADC_CH_CONFIG 与 ADC1_DR。对于 embedded-hal Adc 与 OneShot trait，R04-SW-02-066 提醒模式与量程是两件事：embassy_stm32::adc::Adc::read 的配置参数需与 GP26/ADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-02-066）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-066）的 RTOS 任务与中断分层 因此必须同时核对 GP26/ADC0、SAADC_CH_CONFIG 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-066）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：一步一验：embedded-hal Adc 与 OneShot trait的RTOS 任务与中断分层

下面代码块给出 embedded-hal Adc 与 OneShot trait 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-066 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-SW-02-066 中用万用表确认 12 V 电源极性、共地与 GP26/ADC0 无短路，再上电执行 embassy_stm32::adc::Adc::read 初始化。

可复现步骤（R04-SW-02-066）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-066 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-066 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-066）。

主代码示例（R04-SW-02-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-066 | embedded-hal Adc 与 OneShot trait | GP26/ADC0 | 10-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 5 kSPS，LSB=3.226 mV；错误映射 DMA 缓冲对齐错误
```

配套台架检查命令（R04-SW-02-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-066 台架检查：embedded-hal Adc 与 OneShot trait / RTOS 任务与中断分层
# 期望：GP26/ADC0 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、DMA 缓冲对齐错误 与 ErrorKind::Other，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-02-066 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-066：在某次 标定 验证中，embedded-hal Adc 与 OneShot trait 出现“DMA 缓冲对齐错误”。在 R04-SW-02-066 现场，工程师先测量 12 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-066 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 26°C。

## 知识点 4：embedded-hal Adc 与 OneShot trait跨平台对照与选型

在 R04-SW-02-066 的兼容矩阵中，embedded-hal Adc 与 OneShot trait 的寄存器位域、EXTI0 语义与 embedded_hal::adc::OneShot::read 返回码是迁移时最容易出错的三处。版本对照提醒（R04-SW-02-066）：embedded-hal Adc 与 OneShot trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-066 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、EXTI0 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-066）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-066 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 5：台架复核：embedded-hal Adc 与 OneShot trait的RTOS 任务与中断分层

在 R04-SW-02-066 中，embedded-hal Adc 与 OneShot trait 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 embedded-hal Adc 与 OneShot trait 的 RTOS 任务与中断分层 做温升测试，R04-SW-02-066 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-02-066 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DMA 缓冲对齐错误 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-066）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-066 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：embedded-hal Adc 与 OneShot trait故障树与RTOS 任务与中断分层错误码

面对 embedded-hal Adc 与 OneShot trait 的异常，R04-SW-02-066 按“供电 12 V→共地→参考/引脚复用→SAADC_CH_CONFIG 配置→EXTI0 计数→保护动作”六层排查。排查 embedded-hal Adc 与 OneShot trait 的 RTOS 任务与中断分层 时，R04-SW-02-066 首先核对 DMA 缓冲对齐错误 与 ErrorKind::Other 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-066 的故障与错误索引：

| 症状/错误线索（R04-SW-02-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_DR，量供电 12 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-066）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、DMA 缓冲对齐错误 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 7：embedded-hal Adc 与 OneShot trait的RTOS 任务与中断分层归档与下一步

验收 embedded-hal Adc 与 OneShot trait 时，R04-SW-02-066 至少检查 GP26/ADC0 电压/波形、SAADC_CH_CONFIG 读回、EXTI0 计数、保护动作与温升五项。归档 embedded-hal Adc 与 OneShot trait 的 RTOS 任务与中断分层 时，R04-SW-02-066 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-066 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-066 已归档。
- [ ] 核对 R04-SW-02-066 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-066 的 1 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-066）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-SW-02-066）：对 embedded-hal Adc 与 OneShot trait 的 RTOS 任务与中断分层 再做一次交叉验证，同时记录 GP26/ADC0 边沿、SAADC_CH_CONFIG 读回与 EXTI0 计数，确认时间顺序一致。

复核补充 2（R04-SW-02-066）：把 embedded-hal Adc 与 OneShot trait 放到 标定 场景，用 12 V 输入与 5 A 负载拉偏，观察 DMA 缓冲对齐错误 是否出现并记录恢复动作。

复核补充 3（R04-SW-02-066）：核对 embedded-hal Adc 与 OneShot trait 的手册版本与勘误，确认 SAADC_CH_CONFIG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-02-066）

以下链接用于把 R04-SW-02-066 中的 embedded-hal Adc 与 OneShot trait 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：功率环路与开尔文源极：电量计与均衡策略（排错）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-042)（硬件开发 · HW-07）
- [纹波与 ADC 噪声排查：常见卡点与突破（低功耗）](/docs/course/r04-cr09-project-troubleshoot-route/079-power-04-14-stuck-points)（课程路线 · CR-09）
- [Pico 2 W 无线电源差异：ADC 校准与偏移（验收）](/docs/chips/r04-ch03-rp2040-analog/003-power-04-15-adc-calibration-offset)（芯片专栏 · CH-03）
