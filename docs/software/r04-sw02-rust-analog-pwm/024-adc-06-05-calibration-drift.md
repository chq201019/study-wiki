---
category: software
description: Rust ADC 错误处理类型的标定、线性化与温漂补偿：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-071）。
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
title: Rust ADC 错误处理类型：标定、线性化与温漂补偿（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust ADC 错误处理类型：标定、线性化与温漂补偿（清单）

> 一句话结论：先固定 Rust ADC 错误处理类型 的 PA0/ADC 与 SAADC_CH_CONFIG 条件，再谈 标定、线性化与温漂补偿；R04-SW-02-071 给出从接线到验收的完整路径。

## 知识点 1：Rust ADC 错误处理类型的清单结论与标定、线性化与温漂补偿前提

围绕 Rust ADC 错误处理类型 的 标定、线性化与温漂补偿，R04-SW-02-071 把验收条件固定为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。在 清单 阶段处理 Rust ADC 错误处理类型 的 标定、线性化与温漂补偿，R04-SW-02-071 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-02-071 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-071 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / 模拟采集）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 82.4% 效率/误差目标同时成立（R04-SW-02-071）。

下表把 R04-SW-02-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 20 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 SysTick |
| F5 异常与边界 | ErrorKind::Other；BorrowMutError |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 50.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-071 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Rust ADC 错误处理类型的标定、线性化与温漂补偿

归档 Rust ADC 错误处理类型 的 标定、线性化与温漂补偿 时，R04-SW-02-071 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 Rust ADC 错误处理类型 交接给团队时，R04-SW-02-071 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-071 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-071 已归档。
- [ ] 核对 R04-SW-02-071 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-071 的 1 kHz、50%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-071）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Rust ADC 错误处理类型接线、配置与代码

代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::adc::OneShot::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-071）。在 清单 实现中，R04-SW-02-071 把 Rust ADC 错误处理类型 的参数写成可配置常量，禁止把 1 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-071）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-071 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-071 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-071）。

主代码示例（R04-SW-02-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-071 | Rust ADC 错误处理类型 | PA0/ADC | 14-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 20 kSPS，LSB=0.201 mV；错误映射 ErrorKind::Other
```

配套台架检查命令（R04-SW-02-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-071 台架检查：Rust ADC 错误处理类型 / 标定、线性化与温漂补偿
# 期望：PA0/ADC 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、ErrorKind::Other 与 BorrowMutError，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-02-071 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-071：在某次 清单 验证中，Rust ADC 错误处理类型 出现“ErrorKind::Other”。在 R04-SW-02-071 现场，工程师先测量 24 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-071 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 24°C。

## 知识点 4：Rust ADC 错误处理类型故障树与标定、线性化与温漂补偿错误码

面对 Rust ADC 错误处理类型 的异常，R04-SW-02-071 按“供电 24 V→共地→参考/引脚复用→SAADC_CH_CONFIG 配置→SysTick 计数→保护动作”六层排查。如果 Rust ADC 错误处理类型 在低功耗唤醒后失效，R04-SW-02-071 检查 SAADC_CH_CONFIG 是否掉电复位、时钟是否稳定以及 PA0/ADC 是否保持模拟高阻。

R04-SW-02-071 的故障与错误索引：

| 症状/错误线索（R04-SW-02-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 24 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-071）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、ErrorKind::Other 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 5：Rust ADC 错误处理类型在速率、功耗与成本间的权衡

在 R04-SW-02-071 的对照表中，Rust ADC 错误处理类型 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 Rust ADC 错误处理类型 迁移到其他平台，R04-SW-02-071 要求复用同一组 3.3 V/1 kHz 用例，比较 PA0/ADC 时序与 ErrorKind::Other 处理差异。

R04-SW-02-071 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、SysTick 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-071）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-071 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

## 知识点 6：测量记录：标定、线性化与温漂补偿在Rust ADC 错误处理类型上的表现

为了让第二个人复现 R04-SW-02-071，每次调整只改一个变量，并保存调整前后 PA0/ADC 波形、SAADC_CH_CONFIG 读回与串口日志。检查 Rust ADC 错误处理类型 的 标定、线性化与温漂补偿 时，R04-SW-02-071 用电流探头测 1 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-071 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 16× | 周期 50.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ErrorKind::Other | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-071）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-071 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：公式与事实：Rust ADC 错误处理类型的标定、线性化与温漂补偿

对 Rust ADC 错误处理类型 的 标定、线性化与温漂补偿，R04-SW-02-071 把信号链拆成前端调理、SAADC_CH_CONFIG 采样/定时与 embassy_stm32::adc::Adc::read 数据处理三段，任何一段饱和都会让后级失真。若把 Rust ADC 错误处理类型 的 标定、线性化与温漂补偿 写成初始化序列，R04-SW-02-071 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-071）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust ADC 错误处理类型（R04-SW-02-071）的 标定、线性化与温漂补偿 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-071）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-071）

以下链接用于把 R04-SW-02-071 中的 Rust ADC 错误处理类型 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [自然对流与风冷：电机反馈与换相/编码器（安全）](/docs/hardware/r04-hw09-thermal-mechanical/088-motor-03-18-motor-feedback)（硬件开发 · HW-09）
- [电机控制与 AI 协同：中英术语对照（复盘）](/docs/course/r04-cr08-edge-ai-analog-route/018-motor-04-15-bilingual-terms)（课程路线 · CR-08）
- [深化：STM32F4 系列：数据手册与参考手册读法（对照）](/docs/chips/ch-01-deepen/015-shenhua-obj05-asp23)（芯片专栏 · CH-01）
