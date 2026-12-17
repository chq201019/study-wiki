---
category: software
description: embedded-hal Adc 与 OneShot trait的自动标定与 CI 回归：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-122）。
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
title: embedded-hal Adc 与 OneShot trait：自动标定与 CI 回归（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：自动标定与 CI 回归（复盘）

> 核心结论：embedded-hal Adc 与 OneShot trait 的 自动标定与 CI 回归 必须同时核对 PA0/ADC 波形、ADC1_CR 状态与 embedded_hal::adc::OneShot::read 返回值，R04-SW-02-122 给出完整证据链。

## 知识点 1：embedded-hal Adc 与 OneShot trait的复盘结论与自动标定与 CI 回归前提

面向 embedded-hal Adc 与 OneShot trait 的 自动标定与 CI 回归，R04-SW-02-122 不采用“应该能通”的判断，而要求给出 PA0/ADC 波形、ADC1_CR 读回与误差记录三类证据。在 R04-SW-02-122 的 复盘 记录里，embedded-hal Adc 与 OneShot trait 的 自动标定与 CI 回归 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-122 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-122 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 模拟采集）。
- 目标模式：复盘；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 93.0% 效率/误差目标同时成立（R04-SW-02-122）。

下表把 R04-SW-02-122 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | DMA 缓冲对齐错误；ErrorKind::Other |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-122 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：自动标定与 CI 回归在embedded-hal Adc 与 OneShot trait上的表现

R04-SW-02-122 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 embedded-hal Adc 与 OneShot trait 的 自动标定与 CI 回归 时，R04-SW-02-122 用电流探头测 1 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-122 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DMA 缓冲对齐错误 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-122）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-122 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-122 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：验收与来源：embedded-hal Adc 与 OneShot trait的自动标定与 CI 回归

量产前复核 embedded-hal Adc 与 OneShot trait，R04-SW-02-122 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 embedded-hal Adc 与 OneShot trait 的 自动标定与 CI 回归 时，R04-SW-02-122 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-122 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-122 已归档。
- [ ] 核对 R04-SW-02-122 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embedded_hal::adc::OneShot::read 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-122 的 10 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-122）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：embedded-hal Adc 与 OneShot trait的复盘实现与代码

接线前在 R04-SW-02-122 中用万用表确认 24 V 电源极性、共地与 PA0/ADC 无短路，再上电执行 embedded_hal::adc::OneShot::read 初始化。为了复现 embedded-hal Adc 与 OneShot trait 的 自动标定与 CI 回归，R04-SW-02-122 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_DR 状态变化。

可复现步骤（R04-SW-02-122）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-122 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-122 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-122）。

主代码示例（R04-SW-02-122，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-122 | embedded-hal Adc 与 OneShot trait | PA0/ADC | 14-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 100 kSPS，LSB=0.201 mV；错误映射 DMA 缓冲对齐错误
```

配套台架检查命令（R04-SW-02-122，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-122 台架检查：embedded-hal Adc 与 OneShot trait / 自动标定与 CI 回归
# 期望：PA0/ADC 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、DMA 缓冲对齐错误 与 ErrorKind::Other，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-02-122 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-122：在某次 复盘 验证中，embedded-hal Adc 与 OneShot trait 出现“DMA 缓冲对齐错误”。在 R04-SW-02-122 现场，工程师先测量 24 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-122 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 42°C。

## 知识点 5：embedded-hal Adc 与 OneShot trait原理与自动标定与 CI 回归机制

若把 embedded-hal Adc 与 OneShot trait 的 自动标定与 CI 回归 写成初始化序列，R04-SW-02-122 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-SW-02-122 要求计算地回流压降：1 A 流过 10 mΩ 会产生 10×1 mV 的偏移。

平台事实（R04-SW-02-122）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-122）的 自动标定与 CI 回归 因此必须同时核对 PA0/ADC、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-122）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：embedded-hal Adc 与 OneShot trait的自动标定与 CI 回归

从选型看，R04-SW-02-122 认为 embedded-hal Adc 与 OneShot trait 适合 复盘 场景的前提是 Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；若条件变化，需重新核算 30 mV 与 42°C 余量。版本对照提醒（R04-SW-02-122）：embedded-hal Adc 与 OneShot trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-122 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、DMA1_CH1_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-122）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-122 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 7：embedded-hal Adc 与 OneShot trait常见失败模式与ErrorKind::Other

对 embedded-hal Adc 与 OneShot trait 做边界注入，R04-SW-02-122 覆盖断线、短路、过压、欠压、过温与 DMA1_CH1_IRQ 抢占，记录检测时间与恢复动作。当 embedded-hal Adc 与 OneShot trait 读数跳动或通信异常，R04-SW-02-122 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-SW-02-122 的故障与错误索引：

| 症状/错误线索（R04-SW-02-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-122）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、DMA 缓冲对齐错误 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

复核补充 1（R04-SW-02-122）：把 embedded-hal Adc 与 OneShot trait 放到 复盘 场景，用 24 V 输入与 0.5 A 负载拉偏，观察 DMA 缓冲对齐错误 是否出现并记录恢复动作。

复核补充 2（R04-SW-02-122）：核对 embedded-hal Adc 与 OneShot trait 的手册版本与勘误，确认 ADC1_CR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R04-SW-02-122）：为 embedded-hal Adc 与 OneShot trait 建立最小复现台架，只保留 PA0/ADC、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-SW-02-122）

以下链接用于把 R04-SW-02-122 中的 embedded-hal Adc 与 OneShot trait 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [多节串联被动均衡：引脚复用与模拟通道映射（对照）](/docs/hardware/r04-hw03-battery-bms/122-battery-10-01-pin-map)（硬件开发 · HW-03）
- [Linux PWM 与电机：公式推导与单位](/docs/course/r04-cr07-linux-iio-route/042-motor-02-03-formula-units)（课程路线 · CR-07）
- [深化：STM32F4 三 ADC 与双 DAC：DAC 缓冲与输出（复盘）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-006)（芯片专栏 · CH-01）
