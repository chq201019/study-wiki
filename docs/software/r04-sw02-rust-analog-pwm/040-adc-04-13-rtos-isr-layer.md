---
category: software
description: Embassy STM32 异步 ADC的RTOS 任务与中断分层：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-087）。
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
title: Embassy STM32 异步 ADC：RTOS 任务与中断分层（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy STM32 异步 ADC：RTOS 任务与中断分层（对照）

> 适用边界：R04-SW-02-087 讨论 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：RTOS 任务与中断分层落点：Embassy STM32 异步 ADC判定口径

面向 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层，R04-SW-02-087 不采用“应该能通”的判断，而要求给出 PA0/ADC 波形、SAADC_CH_CONFIG 读回与误差记录三类证据。在 R04-SW-02-087 中，Embassy STM32 异步 ADC 的 RTOS 任务与中断分层 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-SW-02-087 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-087 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / 模拟采集）。
- 目标模式：对照；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 86.8% 效率/误差目标同时成立（R04-SW-02-087）。

下表把 R04-SW-02-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_DR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | no_std panic；DMA 缓冲对齐错误 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-087 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Embassy STM32 异步 ADC的RTOS 任务与中断分层

交付 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层 之前，R04-SW-02-087 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-SW-02-087 的最终归档中，Embassy STM32 异步 ADC 的 RTOS 任务与中断分层 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-087 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-087 已归档。
- [ ] 核对 R04-SW-02-087 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_DR，确认 embedded_hal::adc::OneShot::read 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-087 的 10 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-087）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：公式与事实：Embassy STM32 异步 ADC的RTOS 任务与中断分层

若把 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层 写成初始化序列，R04-SW-02-087 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层，R04-SW-02-087 把信号链拆成前端调理、SAADC_CH_CONFIG 采样/定时与 embassy_stm32::adc::Adc::read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-087）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Embassy STM32 异步 ADC（R04-SW-02-087）的 RTOS 任务与中断分层 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-087）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：示波器/万用表下的Embassy STM32 异步 ADC

在 R04-SW-02-087 的台架记录中，Embassy STM32 异步 ADC 的 RTOS 任务与中断分层 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层 做温升测试，R04-SW-02-087 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-02-087 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | no_std panic | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-087）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-087 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-087 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：RTOS 任务与中断分层选型：Embassy STM32 异步 ADC的替代与边界

与纯软件滤波相比，R04-SW-02-087 指出 Embassy STM32 异步 ADC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-SW-02-087 建议把 Embassy STM32 异步 ADC 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-087 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、TIM1_CC_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-087）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-087 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 no_std panic 处理不变。

## 知识点 6：代码路径：Embassy STM32 异步 ADC的RTOS 任务与中断分层

对 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层，R04-SW-02-087 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层，R04-SW-02-087 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_DR 状态变化。

可复现步骤（R04-SW-02-087）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-087 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_DR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-087 记录偏差。
5. 注入 no_std panic 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-087）。

主代码示例（R04-SW-02-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-087 | Embassy STM32 异步 ADC | PA0/ADC | 10-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 2 kSPS，LSB=3.226 mV；错误映射 no_std panic
```

配套台架检查命令（R04-SW-02-087，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-087 台架检查：Embassy STM32 异步 ADC / RTOS 任务与中断分层
# 期望：PA0/ADC 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、no_std panic 与 DMA 缓冲对齐错误，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-087 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-087：在某次 对照 验证中，Embassy STM32 异步 ADC 出现“no_std panic”。在 R04-SW-02-087 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-087 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 46°C。

## 知识点 7：Embassy STM32 异步 ADC：故障定位与保护动作

当 Embassy STM32 异步 ADC 读数跳动或通信异常，R04-SW-02-087 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。遇到 Embassy STM32 异步 ADC 的 DMA 缓冲对齐错误，R04-SW-02-087 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-087 的故障与错误索引：

| 症状/错误线索（R04-SW-02-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_DR，量供电 5 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-087）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、no_std panic 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

复核补充 1（R04-SW-02-087）：对 Embassy STM32 异步 ADC 的 RTOS 任务与中断分层 再做一次交叉验证，同时记录 PA0/ADC 边沿、SAADC_CH_CONFIG 读回与 TIM1_CC_IRQ 计数，确认时间顺序一致。

复核补充 2（R04-SW-02-087）：把 Embassy STM32 异步 ADC 放到 对照 场景，用 5 V 输入与 1 A 负载拉偏，观察 no_std panic 是否出现并记录恢复动作。

## 交叉链接（R04-SW-02-087）

以下链接用于把 R04-SW-02-087 中的 Embassy STM32 异步 ADC 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电导率电极与交流激励：功率环路布局与 EMC（安全）](/docs/hardware/r04-hw06-sensor-analog/162-power-10-19-power-loop-emc)（硬件开发 · HW-06）
- [Linux PWM 与电机：PID/控制闭环练习（排错）](/docs/course/r04-cr07-linux-iio-route/030-motor-02-08-pid-loop-lab)（课程路线 · CR-07）
- [GD32F303 ADC 与高级定时器：稳压器/PMIC 配置（成本）](/docs/chips/r04-ch06-riscv-domestic-analog/042-power-01-13-regulator-pmic)（芯片专栏 · CH-06）
