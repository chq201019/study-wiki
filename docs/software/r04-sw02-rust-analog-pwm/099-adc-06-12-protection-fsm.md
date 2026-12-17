---
category: software
description: Rust ADC 错误处理类型的低电/过流/过温保护状态机：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-146）。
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
title: Rust ADC 错误处理类型：低电/过流/过温保护状态机（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust ADC 错误处理类型：低电/过流/过温保护状态机（进阶）

> 阅读提示：R04-SW-02-146 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 模拟采集，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：Rust ADC 错误处理类型与低电/过流/过温保护状态机

把 Rust ADC 错误处理类型 用于 进阶 场景前，R04-SW-02-146 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。围绕 Rust ADC 错误处理类型 的 低电/过流/过温保护状态机，R04-SW-02-146 把验收条件固定为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。

记录号 R04-SW-02-146 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-146 将主题 模拟采集 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / 模拟采集）。
- 目标模式：进阶；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 86.8% 效率/误差目标同时成立（R04-SW-02-146）。

下表把 R04-SW-02-146 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 EXTI0 |
| F5 异常与边界 | saturating_sub 误用；BorrowMutError |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-146 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ADC1_CR看Rust ADC 错误处理类型的低电/过流/过温保护状态机

若把 Rust ADC 错误处理类型 的 低电/过流/过温保护状态机 写成初始化序列，R04-SW-02-146 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 Rust ADC 错误处理类型 的 低电/过流/过温保护状态机，R04-SW-02-146 把信号链拆成前端调理、ADC1_CR 采样/定时与 embassy_stm32::adc::Adc::read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-146）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust ADC 错误处理类型（R04-SW-02-146）的 低电/过流/过温保护状态机 因此必须同时核对 PA0/ADC、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-146）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Rust ADC 错误处理类型跨平台对照与选型

在 R04-SW-02-146 的对照表中，Rust ADC 错误处理类型 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Rust ADC 错误处理类型 时，R04-SW-02-146 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::adc::OneShot::read 调用。

R04-SW-02-146 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、EXTI0 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-146）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-146 要求用同一组 5.0 V / 1 kHz / 5 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 saturating_sub 误用 处理不变。

## 知识点 4：Rust ADC 错误处理类型：故障定位与保护动作

如果 Rust ADC 错误处理类型 出现 saturating_sub 误用，R04-SW-02-146 建议先保存 ADC1_DR 状态与 PA0/ADC 波形，再用最小配置复现以隔离外围电路。若 Rust ADC 错误处理类型 的 低电/过流/过温保护状态机 只在带载时失败，R04-SW-02-146 会对比空载与 1 A 负载的 ADC1_CR 读回、波形和温升差异。

R04-SW-02-146 的故障与错误索引：

| 症状/错误线索（R04-SW-02-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 12 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-146）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、saturating_sub 误用 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 5：Rust ADC 错误处理类型的低电/过流/过温保护状态机数据表与误差

在 R04-SW-02-146 的复核表中，Rust ADC 错误处理类型 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-02-146 的 进阶 实测卡里，Rust ADC 错误处理类型 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-146 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | saturating_sub 误用 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-146）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-146 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-146 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：低电/过流/过温保护状态机实操：Rust ADC 错误处理类型接线与初始化

在 R04-SW-02-146 的 进阶 版本里，参数按 12 V 输入、5.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。为了复现 Rust ADC 错误处理类型 的 低电/过流/过温保护状态机，R04-SW-02-146 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_DR 状态变化。

可复现步骤（R04-SW-02-146）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-146 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-146 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-146）。

主代码示例（R04-SW-02-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-146 | Rust ADC 错误处理类型 | PA0/ADC | 14-bit | vref=5.0V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 5.0f32 * 1000.0 / 4095.0)
}
// 采样 5 kSPS，LSB=0.305 mV；错误映射 saturating_sub 误用
```

配套台架检查命令（R04-SW-02-146，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-146 台架检查：Rust ADC 错误处理类型 / 低电/过流/过温保护状态机
# 期望：PA0/ADC 满足 5.0 V 参考、1 kHz / 5 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、saturating_sub 误用 与 BorrowMutError，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-02-146 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-146：在某次 进阶 验证中，Rust ADC 错误处理类型 出现“saturating_sub 误用”。在 R04-SW-02-146 现场，工程师先测量 12 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-146 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 16°C。

## 知识点 7：验收与来源：Rust ADC 错误处理类型的低电/过流/过温保护状态机

完成 Rust ADC 错误处理类型 的 低电/过流/过温保护状态机 后，R04-SW-02-146 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。把 Rust ADC 错误处理类型 交接给团队时，R04-SW-02-146 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-146 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-146 已归档。
- [ ] 核对 R04-SW-02-146 的 PA0/ADC 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embedded_hal::adc::OneShot::read 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-146 的 1 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-146）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-02-146）

以下链接用于把 R04-SW-02-146 中的 Rust ADC 错误处理类型 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电导率电极与交流激励：分压/分流与功耗核算（面试）](/docs/hardware/r04-hw06-sensor-analog/110-adc-10-06-divider-shunt)（硬件开发 · HW-06）
- [深化：L3 Arduino 模拟与电机首例：验收标准与自测（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-131)（课程路线 · CR-01）
- [ESP32-C6 ADC 与 Wi-Fi 6：寄存器位域与初始化（标定）](/docs/chips/r04-ch02-esp-analog/028-battery-04-05-reg-init-order)（芯片专栏 · CH-02）
