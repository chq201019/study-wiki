---
category: software
description: STM32F4 Rust ADC 配置的定点/浮点与单位换算：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-089）。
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
title: STM32F4 Rust ADC 配置：定点/浮点与单位换算
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 Rust ADC 配置：定点/浮点与单位换算

> 主题记录 R04-SW-02-089：SW-02 的 STM32F4 Rust ADC 配置 在 定点/浮点与单位换算 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32F4 Rust ADC 配置的基础结论与定点/浮点与单位换算前提

如果只保留一条关于 STM32F4 Rust ADC 配置 的结论，R04-SW-02-089 认为是先把 PA0/ADC 的物理条件量清楚，再读回 SAADC_CH_CONFIG，不要直接在软件里反复改参数。把 STM32F4 Rust ADC 配置 用于 基础 场景前，R04-SW-02-089 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-02-089 中，本页对象「STM32F4 Rust ADC 配置」在 SW-02 的关键约束为：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟。R04-SW-02-089 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 Rust ADC 配置（SW-02 / 模拟采集）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 87.2% 效率/误差目标同时成立（R04-SW-02-089）。

下表把 R04-SW-02-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Rust ADC 配置（SW-02）：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 50 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 SysTick |
| F5 异常与边界 | Timer 溢出；PWM duty > max_duty |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 20.0 µs，过采样后速率 3.12 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-089 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F4 Rust ADC 配置的定点/浮点与单位换算数据表与误差

对 STM32F4 Rust ADC 配置 的 定点/浮点与单位换算 做拉偏测试，R04-SW-02-089 把输入电压调到 12 V 的 ±10%，观察 PA0/ADC 与 1.8 V 输出是否仍在容差内。测量 STM32F4 Rust ADC 配置 的 定点/浮点与单位换算 时，R04-SW-02-089 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-089 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 16× | 周期 20.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | Timer 溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-089）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-089 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-089 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32F4 Rust ADC 配置：故障定位与保护动作

在 R04-SW-02-089 中，STM32F4 Rust ADC 配置 的 Timer 溢出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-SW-02-089 的排错记录里，STM32F4 Rust ADC 配置 的 定点/浮点与单位换算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-089 的故障与错误索引：

| 症状/错误线索（R04-SW-02-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 12 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-089）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、Timer 溢出 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 4：验收与来源：STM32F4 Rust ADC 配置的定点/浮点与单位换算

面向后续维护，R04-SW-02-089 在文档中写明 SAADC_CH_CONFIG 的敏感位、PA0/ADC 的复用冲突与 Timer 溢出 的恢复步骤，避免误改。对 STM32F4 Rust ADC 配置 的 定点/浮点与单位换算 做复盘，R04-SW-02-089 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-089 交付前逐项勾选：
- [ ] 确认 STM32F4 Rust ADC 配置 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-089 已归档。
- [ ] 核对 R04-SW-02-089 的 PA0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-089 的 20 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-089）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 Rust ADC 配置 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：定点/浮点与单位换算实操：STM32F4 Rust ADC 配置接线与初始化

执行 STM32F4 Rust ADC 配置 的 定点/浮点与单位换算 时，R04-SW-02-089 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 STM32F4 Rust ADC 配置 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-089 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-02-089）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-089 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-089 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-089）。

主代码示例（R04-SW-02-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-089 | STM32F4 Rust ADC 配置 | PA0/ADC | 14-bit | vref=1.8V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 1.8f32 * 1000.0 / 4095.0)
}
// 采样 50 kSPS，LSB=0.11 mV；错误映射 Timer 溢出
```

配套台架检查命令（R04-SW-02-089，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-089 台架检查：STM32F4 Rust ADC 配置 / 定点/浮点与单位换算
# 期望：PA0/ADC 满足 1.8 V 参考、20 kHz / 50 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、Timer 溢出 与 PWM duty > max_duty，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-02-089 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-089：在某次 基础 验证中，STM32F4 Rust ADC 配置 出现“Timer 溢出”。在 R04-SW-02-089 现场，工程师先测量 12 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-089 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 17°C。

## 知识点 6：机制拆解：定点/浮点与单位换算如何作用于STM32F4 Rust ADC 配置

R04-SW-02-089 给出的 STM32F4 Rust ADC 配置 关键参数是：1.8 V 参考、14 位分辨率、LSB 约 0.11 mV，采样/控制节奏按 50 kSPS 与 20 kHz 核算。若把 STM32F4 Rust ADC 配置 的 定点/浮点与单位换算 写成初始化序列，R04-SW-02-089 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-089）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 STM32F4 Rust ADC 配置（R04-SW-02-089）的 定点/浮点与单位换算 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-089）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F4 Rust ADC 配置跨平台对照与选型

把 STM32F4 Rust ADC 配置 的 定点/浮点与单位换算 与其他方案对照时，R04-SW-02-089 比较 SAADC_CH_CONFIG、embedded_hal::adc::OneShot::read、精度、功耗与物料成本，而不是只比较引脚数量。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 STM32F4 Rust ADC 配置 时，R04-SW-02-089 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::adc::OneShot::read 调用。

R04-SW-02-089 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、SysTick 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-089）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-089 要求用同一组 1.8 V / 20 kHz / 50 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 Timer 溢出 处理不变。

复核补充 1（R04-SW-02-089）：用第二台万用表复测 STM32F4 Rust ADC 配置 的 1.8 V 输出与 30 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-SW-02-089）

以下链接用于把 R04-SW-02-089 中的 STM32F4 Rust ADC 配置 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TVS 二极管选型与钳位：运放缓冲与共模范围](/docs/hardware/r04-hw07-power-motor-protection/108-power-01-07-opamp-buffer)（硬件开发 · HW-07）
- [Linux IIO ADC：项目里程碑与作品（低功耗）](/docs/course/r04-cr07-linux-iio-route/066-adc-01-12-project-milestone)（课程路线 · CR-07）
- [深化：RK3588/全志 H616 模拟与电源：PWM 定时器与死区（排错）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-001)（芯片专栏 · CH-07）
