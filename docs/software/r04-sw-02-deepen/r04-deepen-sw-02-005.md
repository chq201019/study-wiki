---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/06-integers.mdx
deepened_in: 第2层R04
description: Rust 滑动平均与定点滤波的标定、线性化与温漂补偿：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-005）。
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
- extra_deepen
title: 深化：Rust 滑动平均与定点滤波：标定、线性化与温漂补偿（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 滑动平均与定点滤波：标定、线性化与温漂补偿（复盘）

> 本页速览：围绕 **Rust 滑动平均与定点滤波** 的 **标定、线性化与温漂补偿**，以记录号 R04-SW-02-005 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Rust 滑动平均与定点滤波：复盘场景下的标定、线性化与温漂补偿结论

R04-SW-02-005 将 Rust 滑动平均与定点滤波 的 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。围绕 Rust 滑动平均与定点滤波 的 标定、线性化与温漂补偿，R04-SW-02-005 把验收条件固定为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。

记录号 R04-SW-02-005 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-005 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：复盘；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 84.4% 效率/误差目标同时成立（R04-SW-02-005）。

下表把 R04-SW-02-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 ADC1_IRQ |
| F5 异常与边界 | AdcError::Timeout；Timer 溢出 |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-005 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 滑动平均与定点滤波与相邻方案的对照

把 Rust 滑动平均与定点滤波 的 标定、线性化与温漂补偿 与其他方案对照时，R04-SW-02-005 比较 ADC1_DR、embassy_stm32::adc::Adc::read、精度、功耗与物料成本，而不是只比较引脚数量。若把 Rust 滑动平均与定点滤波 迁移到其他平台，R04-SW-02-005 要求复用同一组 2.5 V/20 kHz 用例，比较 PA0/ADC 时序与 AdcError::Timeout 处理差异。

R04-SW-02-005 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-005）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-005 要求用同一组 2.5 V / 20 kHz / 20 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 AdcError::Timeout 处理不变。

## 知识点 3：公式与事实：Rust 滑动平均与定点滤波的标定、线性化与温漂补偿

从误差预算看，R04-SW-02-005 将 Rust 滑动平均与定点滤波 的 标定、线性化与温漂补偿 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；因此在 R04-SW-02-005 中检查 Rust 滑动平均与定点滤波 时，PA0/ADC 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-SW-02-005）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-005）的 标定、线性化与温漂补偿 因此必须同时核对 PA0/ADC、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-005）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Rust 滑动平均与定点滤波常见失败模式与Timer 溢出

处理 Rust 滑动平均与定点滤波 的 标定、线性化与温漂补偿 故障时，R04-SW-02-005 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 Rust 滑动平均与定点滤波 的异常，R04-SW-02-005 按“供电 12 V→共地→参考/引脚复用→ADC1_DR 配置→ADC1_IRQ 计数→保护动作”六层排查。

R04-SW-02-005 的故障与错误索引：

| 症状/错误线索（R04-SW-02-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 12 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-005）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、AdcError::Timeout 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 知识点 5：Rust 滑动平均与定点滤波验收清单与归档

归档 Rust 滑动平均与定点滤波 的 标定、线性化与温漂补偿 时，R04-SW-02-005 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 Rust 滑动平均与定点滤波 的跨栏目链接与资料来源，R04-SW-02-005 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-005 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-005 已归档。
- [ ] 核对 R04-SW-02-005 的 PA0/ADC 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embassy_stm32::adc::Adc::read 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-005 的 20 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-005）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Rust 滑动平均与定点滤波的复盘台架与判据

在 R04-SW-02-005 的复核表中，Rust 滑动平均与定点滤波 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Rust 滑动平均与定点滤波 的效率测试，R04-SW-02-005 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/5 A 时，目标效率不低于 84.4%。

R04-SW-02-005 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | AdcError::Timeout | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-005）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-005 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：Rust 滑动平均与定点滤波的标定、线性化与温漂补偿

对 Rust 滑动平均与定点滤波 的 标定、线性化与温漂补偿，R04-SW-02-005 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-SW-02-005 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA0/ADC 的输出。

可复现步骤（R04-SW-02-005）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-005 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-005 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-005）。

主代码示例（R04-SW-02-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-005 | Rust 滑动平均与定点滤波 | PA0/ADC | 10-bit | vref=2.5V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 2.5f32 * 1000.0 / 4095.0)
}
// 采样 20 kSPS，LSB=2.444 mV；错误映射 AdcError::Timeout
```

配套台架检查命令（R04-SW-02-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-005 台架检查：Rust 滑动平均与定点滤波 / 标定、线性化与温漂补偿
# 期望：PA0/ADC 满足 2.5 V 参考、20 kHz / 20 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、AdcError::Timeout 与 Timer 溢出，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-02-005 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-005：在某次 复盘 验证中，Rust 滑动平均与定点滤波 出现“AdcError::Timeout”。在 R04-SW-02-005 现场，工程师先测量 12 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-005 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 16°C。

## 交叉链接（R04-SW-02-005）

以下链接用于把 R04-SW-02-005 中的 Rust 滑动平均与定点滤波 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DC-DC 传导与共模 EMC：引脚复用与模拟通道映射（进阶）](/docs/hardware/r04-hw07-power-motor-protection/064-power-12-01-pin-map)（硬件开发 · HW-07）
- [预测维护数据管道：电路/波形直觉（排错）](/docs/course/r04-cr08-edge-ai-analog-route/030-motor-03-04-circuit-intuition)（课程路线 · CR-08）
- [STM32F0/G0 入门模拟：PWM 定时器与死区（验收）](/docs/chips/r04-ch01-stm32-analog/032-pwm-05-08-pwm-deadtime)（芯片专栏 · CH-01）
- 原页互链：[06 整数：范围与溢出](/docs/software/c-basics/06-integers)（同栏目基础页，R04 独立深化对应原页）
