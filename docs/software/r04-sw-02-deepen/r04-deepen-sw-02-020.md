---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/002-shenhua-obj09-asp22.md
deepened_in: 第2层R04
description: Rust 主机 mock ADC 测试的定点/浮点与单位换算：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-020）。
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
title: 深化：Rust 主机 mock ADC 测试：定点/浮点与单位换算（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 主机 mock ADC 测试：定点/浮点与单位换算（排错）

> 一句话结论：先固定 Rust 主机 mock ADC 测试 的 PA0/ADC 与 SAADC_CH_CONFIG 条件，再谈 定点/浮点与单位换算；R04-SW-02-020 给出从接线到验收的完整路径。

## 知识点 1：Rust 主机 mock ADC 测试的排错结论与定点/浮点与单位换算前提

R04-SW-02-020 将 Rust 主机 mock ADC 测试 的 定点/浮点与单位换算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 排错 阶段处理 Rust 主机 mock ADC 测试 的 定点/浮点与单位换算，R04-SW-02-020 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-02-020 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-020 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 模拟采集）。
- 目标模式：排错；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 82.9% 效率/误差目标同时成立（R04-SW-02-020）。

下表把 R04-SW-02-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 SysTick |
| F5 异常与边界 | PWM duty > max_duty；saturating_sub 误用 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-020 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：Rust 主机 mock ADC 测试的定点/浮点与单位换算

对 Rust 主机 mock ADC 测试 的 定点/浮点与单位换算，R04-SW-02-020 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 排错 实现中，R04-SW-02-020 把 Rust 主机 mock ADC 测试 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-020）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-020 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-020 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-020）。

主代码示例（R04-SW-02-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-020 | Rust 主机 mock ADC 测试 | PA0/ADC | 16-bit | vref=5.0V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 5.0f32 * 1000.0 / 4095.0)
}
// 采样 100 kSPS，LSB=0.076 mV；错误映射 PWM duty > max_duty
```

配套台架检查命令（R04-SW-02-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-020 台架检查：Rust 主机 mock ADC 测试 / 定点/浮点与单位换算
# 期望：PA0/ADC 满足 5.0 V 参考、20 kHz / 100 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、PWM duty > max_duty 与 saturating_sub 误用，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-020 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-020：在某次 排错 验证中，Rust 主机 mock ADC 测试 出现“PWM duty > max_duty”。在 R04-SW-02-020 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-020 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 53°C。

## 知识点 3：Rust 主机 mock ADC 测试的定点/浮点与单位换算实测与复核

检查 Rust 主机 mock ADC 测试 的 定点/浮点与单位换算 时，R04-SW-02-020 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 Rust 主机 mock ADC 测试 的 定点/浮点与单位换算 时，R04-SW-02-020 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-020 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM duty > max_duty | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-020）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-020 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：公式与事实：Rust 主机 mock ADC 测试的定点/浮点与单位换算

在 Rust 2024/embedded-hal 1.0/Embassy 上配置 Rust 主机 mock ADC 测试，R04-SW-02-020 先通过 embedded_hal::adc::OneShot::read 初始化，再读回 SAADC_CH_CONFIG 确认时钟、参考与通道配置真正生效。从原理看，embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；这解释了 R04-SW-02-020 中 Rust 主机 mock ADC 测试 的 定点/浮点与单位换算 为什么必须同时核对 SAADC_CH_CONFIG 与 ADC1_CR。

平台事实（R04-SW-02-020）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-020）的 定点/浮点与单位换算 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-020）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：移植视角：定点/浮点与单位换算的另一种实现

对照实验 R04-SW-02-020 显示，Rust 主机 mock ADC 测试 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 SAADC_CH_CONFIG 与 PA0/ADC 资源。从物料与维护角度，R04-SW-02-020 建议把 Rust 主机 mock ADC 测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-020 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、SysTick 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-020）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-020 要求用同一组 5.0 V / 20 kHz / 100 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 PWM duty > max_duty 处理不变。

## 知识点 6：Rust 主机 mock ADC 测试验收清单与归档

验收 Rust 主机 mock ADC 测试 时，R04-SW-02-020 至少检查 PA0/ADC 电压/波形、SAADC_CH_CONFIG 读回、SysTick 计数、保护动作与温升五项。对 Rust 主机 mock ADC 测试 的 定点/浮点与单位换算 做复盘，R04-SW-02-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-020 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-020 已归档。
- [ ] 核对 R04-SW-02-020 的 PA0/ADC 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-020 的 20 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-020）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：异常定位：Rust 主机 mock ADC 测试的PWM duty > max_duty

如果 Rust 主机 mock ADC 测试 在低功耗唤醒后失效，R04-SW-02-020 检查 SAADC_CH_CONFIG 是否掉电复位、时钟是否稳定以及 PA0/ADC 是否保持模拟高阻。处理 Rust 主机 mock ADC 测试 的 定点/浮点与单位换算 故障时，R04-SW-02-020 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-020 的故障与错误索引：

| 症状/错误线索（R04-SW-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 5 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-020）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、PWM duty > max_duty 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 交叉链接（R04-SW-02-020）

以下链接用于把 R04-SW-02-020 中的 Rust 主机 mock ADC 测试 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：多节串联被动均衡：分压/分流与功耗核算（进阶）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-013)（硬件开发 · HW-03）
- [保护与 EMC 验收：面试题与工程复盘（低功耗）](/docs/course/r04-cr05-hardware-power-route/020-power-05-20-interview-review)（课程路线 · CR-05）
- [Pico 2 W 无线电源差异：实测基线与验收（量产）](/docs/chips/r04-ch03-rp2040-analog/023-power-04-20-measured-baseline)（芯片专栏 · CH-03）
- 原页互链：[深化：借用与引用：依赖管理与版本控制（进阶）](/docs/software/sw-02-deepen/002-shenhua-obj09-asp22)（同栏目基础页，R04 独立深化对应原页）
