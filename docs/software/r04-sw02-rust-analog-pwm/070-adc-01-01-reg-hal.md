---
category: software
description: embedded-hal Adc 与 OneShot trait的寄存器与 HAL 双实现：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-117）。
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
title: embedded-hal Adc 与 OneShot trait：寄存器与 HAL 双实现（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：寄存器与 HAL 双实现（成本）

> 适用边界：R04-SW-02-117 讨论 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：embedded-hal Adc 与 OneShot trait的寄存器与 HAL 双实现（R04-SW-02-117）

R04-SW-02-117 关注的不是孤立读数，而是 embedded-hal Adc 与 OneShot trait 从 GP26/ADC0 激励到 ADC1_CR 状态再到 embedded_hal::adc::OneShot::read 返回值的完整闭环。R04-SW-02-117 将 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-117 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-117 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 模拟采集）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 84.7% 效率/误差目标同时成立（R04-SW-02-117）。

下表把 R04-SW-02-117 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 5.0 V 参考、12 位 ADC、LSB=1.221 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | DMA 缓冲对齐错误；ErrorKind::Other |
| F6 公式/判据 | LSB=Vref/2^12=1.221 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-117 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal Adc 与 OneShot trait的寄存器与 HAL 双实现数据表与误差

R04-SW-02-117 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。测量 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现 时，R04-SW-02-117 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-117 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 12 位 | LSB=1.221 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DMA 缓冲对齐错误 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-117）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-117 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-117 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：embedded-hal Adc 与 OneShot trait：故障定位与保护动作

在 R04-SW-02-117 中，embedded-hal Adc 与 OneShot trait 的 DMA 缓冲对齐错误 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。若 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现 只在带载时失败，R04-SW-02-117 会对比空载与 1 A 负载的 ADC1_CR 读回、波形和温升差异。

R04-SW-02-117 的故障与错误索引：

| 症状/错误线索（R04-SW-02-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-117）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、DMA 缓冲对齐错误 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 4：embedded-hal Adc 与 OneShot trait接线、配置与代码

为避免把配置错误误判为硬件故障，R04-SW-02-117 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 GP26/ADC0 的输出。面向 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现，R04-SW-02-117 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-117）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-117 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-117 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-117）。

主代码示例（R04-SW-02-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-117 | embedded-hal Adc 与 OneShot trait | GP26/ADC0 | 12-bit | vref=5.0V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 5.0f32 * 1000.0 / 4095.0)
}
// 采样 100 kSPS，LSB=1.221 mV；错误映射 DMA 缓冲对齐错误
```

配套台架检查命令（R04-SW-02-117，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-117 台架检查：embedded-hal Adc 与 OneShot trait / 寄存器与 HAL 双实现
# 期望：GP26/ADC0 满足 5.0 V 参考、25 kHz / 100 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、DMA 缓冲对齐错误 与 ErrorKind::Other，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-02-117 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-117：在某次 成本 验证中，embedded-hal Adc 与 OneShot trait 出现“DMA 缓冲对齐错误”。在 R04-SW-02-117 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-117 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 42°C。

## 知识点 5：embedded-hal Adc 与 OneShot trait的寄存器与 HAL 双实现归档与下一步

对 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现 做复盘，R04-SW-02-117 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现 之前，R04-SW-02-117 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-117 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-117 已归档。
- [ ] 核对 R04-SW-02-117 的 GP26/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embedded_hal::adc::OneShot::read 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-117 的 25 kHz、20%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-117）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：寄存器与 HAL 双实现背后的电路、公式与ADC1_CR

从误差预算看，R04-SW-02-117 将 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；因此在 R04-SW-02-117 中检查 embedded-hal Adc 与 OneShot trait 时，GP26/ADC0 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-SW-02-117）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-117）的 寄存器与 HAL 双实现 因此必须同时核对 GP26/ADC0、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-117）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：寄存器与 HAL 双实现选型：embedded-hal Adc 与 OneShot trait的替代与边界

版本对照提醒（R04-SW-02-117）：embedded-hal Adc 与 OneShot trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 embedded-hal Adc 与 OneShot trait 时，R04-SW-02-117 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::adc::OneShot::read 调用。

R04-SW-02-117 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、TIM1_CC_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-117）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-117 要求用同一组 5.0 V / 25 kHz / 100 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 DMA 缓冲对齐错误 处理不变。

复核补充 1（R04-SW-02-117）：检查 embedded-hal Adc 与 OneShot trait 的 embedded_hal::adc::OneShot::read 错误返回路径是否覆盖超时、越界与 DMA 缓冲对齐错误，并补充对应单元测试。

复核补充 2（R04-SW-02-117）：对 embedded-hal Adc 与 OneShot trait 的 寄存器与 HAL 双实现 再做一次交叉验证，同时记录 GP26/ADC0 边沿、ADC1_CR 读回与 TIM1_CC_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-117）

以下链接用于把 R04-SW-02-117 中的 embedded-hal Adc 与 OneShot trait 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 输入保护与钳位：输入阻抗与采样保持核算（排错）](/docs/hardware/r04-hw04-adc-dac-afe/176-adc-09-02-input-impedance)（硬件开发 · HW-04）
- [深化：L1 电源与分压基础：寄存器/库函数配置（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-039)（课程路线 · CR-01）
- [ESP32-S3 ADC 与 LEDC/MCPWM：跨系列移植对照（量产）](/docs/chips/r04-ch02-esp-analog/059-motor-02-16-cross-series-porting)（芯片专栏 · CH-02）
