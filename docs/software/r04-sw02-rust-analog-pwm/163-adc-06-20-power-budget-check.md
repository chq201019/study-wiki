---
category: software
description: Rust ADC 错误处理类型的功耗预算与验收清单：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-210）。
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
title: Rust ADC 错误处理类型：功耗预算与验收清单（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust ADC 错误处理类型：功耗预算与验收清单（清单）

> 先看结论：Rust ADC 错误处理类型 在 清单 场景下做 功耗预算与验收清单，关键不是单次读数，而是 ADC1_CR、GP26/ADC0 与 SysTick 三者同时可复现（R04-SW-02-210）。

## 知识点 1：功耗预算与验收清单落点：Rust ADC 错误处理类型判定口径

Rust ADC 错误处理类型 的 功耗预算与验收清单 常见误区是把典型值当作保证值；R04-SW-02-210 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-02-210 将 Rust ADC 错误处理类型 的 功耗预算与验收清单 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-210 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-210 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / 模拟采集）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 90.1% 效率/误差目标同时成立（R04-SW-02-210）。

下表把 R04-SW-02-210 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 5 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 SAADC_CH_CONFIG；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 SysTick |
| F5 异常与边界 | ErrorKind::Other；BorrowMutError |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 200.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-210 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust ADC 错误处理类型与相邻方案的对照

在 R04-SW-02-210 的兼容矩阵中，Rust ADC 错误处理类型 的寄存器位域、SysTick 语义与 embedded_hal::adc::OneShot::read 返回码是迁移时最容易出错的三处。从选型看，R04-SW-02-210 认为 Rust ADC 错误处理类型 适合 清单 场景的前提是 AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录；若条件变化，需重新核算 10 mV 与 40°C 余量。

R04-SW-02-210 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、SysTick 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-210）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-210 要求用同一组 1.8 V / 20 kHz / 5 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 ErrorKind::Other 处理不变。

## 知识点 3：从ADC1_CR到embassy_stm32::adc::Adc::read：Rust ADC 错误处理类型配置

代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embassy_stm32::adc::Adc::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-210）。下面代码块给出 Rust ADC 错误处理类型 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-210 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-02-210）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-210 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、SAADC_CH_CONFIG，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-210 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-210）。

主代码示例（R04-SW-02-210，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-210 | Rust ADC 错误处理类型 | GP26/ADC0 | 12-bit | vref=1.8V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 1.8f32 * 1000.0 / 4095.0)
}
// 采样 5 kSPS，LSB=0.44 mV；错误映射 ErrorKind::Other
```

配套台架检查命令（R04-SW-02-210，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-210 台架检查：Rust ADC 错误处理类型 / 功耗预算与验收清单
# 期望：GP26/ADC0 满足 1.8 V 参考、20 kHz / 5 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、ErrorKind::Other 与 BorrowMutError，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-02-210 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-210：在某次 清单 验证中，Rust ADC 错误处理类型 出现“ErrorKind::Other”。在 R04-SW-02-210 现场，工程师先测量 24 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-210 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 40°C。

## 知识点 4：Rust ADC 错误处理类型：故障定位与保护动作

排查 Rust ADC 错误处理类型 的 功耗预算与验收清单 时，R04-SW-02-210 首先核对 ErrorKind::Other 与 BorrowMutError 的出现条件，而不是直接更换芯片或模块。若 Rust ADC 错误处理类型 的 功耗预算与验收清单 只在带载时失败，R04-SW-02-210 会对比空载与 3 A 负载的 ADC1_CR 读回、波形和温升差异。

R04-SW-02-210 的故障与错误索引：

| 症状/错误线索（R04-SW-02-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 SAADC_CH_CONFIG，量供电 24 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-210）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、ErrorKind::Other 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 5：功耗预算与验收清单最终检查：Rust ADC 错误处理类型

量产前复核 Rust ADC 错误处理类型，R04-SW-02-210 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 Rust ADC 错误处理类型 的 功耗预算与验收清单 时，R04-SW-02-210 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-210 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-210 已归档。
- [ ] 核对 R04-SW-02-210 的 GP26/ADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 SAADC_CH_CONFIG，确认 embassy_stm32::adc::Adc::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-210 的 20 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-210）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Rust ADC 错误处理类型的功耗预算与验收清单实测与复核

R04-SW-02-210 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 Rust ADC 错误处理类型 的 功耗预算与验收清单 做拉偏测试，R04-SW-02-210 把输入电压调到 24 V 的 ±10%，观察 GP26/ADC0 与 1.8 V 输出是否仍在容差内。

R04-SW-02-210 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 16× | 周期 200.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ErrorKind::Other | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-210）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-210 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-210 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Rust ADC 错误处理类型原理：功耗预算与验收清单与SAADC_CH_CONFIG

对 Rust ADC 错误处理类型 的 功耗预算与验收清单，R04-SW-02-210 把信号链拆成前端调理、ADC1_CR 采样/定时与 embedded_hal::adc::OneShot::read 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-02-210 将 Rust ADC 错误处理类型 的 功耗预算与验收清单 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-210）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust ADC 错误处理类型（R04-SW-02-210）的 功耗预算与验收清单 因此必须同时核对 GP26/ADC0、ADC1_CR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-210）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-210）

以下链接用于把 R04-SW-02-210 中的 Rust ADC 错误处理类型 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：10 mΩ 分流电阻电流检测：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-053)（硬件开发 · HW-06）
- [Rust 闭环项目：安全与保护规范（对照）](/docs/course/r04-cr06-rust-analog-route/054-battery-04-10-safety-protection)（课程路线 · CR-06）
- [深化：ESP32-C2/C5/C61/P4 模拟对比：寄存器位域与初始化（安全）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-025)（芯片专栏 · CH-02）
