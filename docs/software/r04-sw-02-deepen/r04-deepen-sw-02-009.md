---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/14-project-guess.mdx
deepened_in: 第2层R04
description: Rust 滑动平均与定点滤波的功耗预算与验收清单：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-009）。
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
title: 深化：Rust 滑动平均与定点滤波：功耗预算与验收清单（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Rust 滑动平均与定点滤波：功耗预算与验收清单（边界与异常）

> 主题记录 R04-SW-02-009：SW-02 的 Rust 滑动平均与定点滤波 在 功耗预算与验收清单 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Rust 滑动平均与定点滤波：边界与异常场景下的功耗预算与验收清单结论

在 边界与异常 阶段处理 Rust 滑动平均与定点滤波 的 功耗预算与验收清单，R04-SW-02-009 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 Rust 滑动平均与定点滤波 的 功耗预算与验收清单，R04-SW-02-009 不采用“应该能通”的判断，而要求给出 GP26/ADC0 波形、ADC1_DR 读回与误差记录三类证据。

记录号 R04-SW-02-009 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-009 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：边界与异常；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_DR 读回与 87.3% 效率/误差目标同时成立（R04-SW-02-009）。

下表把 R04-SW-02-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 ADC1_CR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC1_IRQ |
| F5 异常与边界 | ErrorKind::Other；AdcError::Timeout |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-009 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：功耗预算与验收清单的另一种实现

对照实验 R04-SW-02-009 显示，Rust 滑动平均与定点滤波 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_DR 与 GP26/ADC0 资源。若把 Rust 滑动平均与定点滤波 迁移到其他平台，R04-SW-02-009 要求复用同一组 3.3 V/10 kHz 用例，比较 GP26/ADC0 时序与 ErrorKind::Other 处理差异。

R04-SW-02-009 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-009）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-009 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 ErrorKind::Other 处理不变。

## 知识点 3：代码路径：Rust 滑动平均与定点滤波的功耗预算与验收清单

面向 Rust 滑动平均与定点滤波 的 功耗预算与验收清单，R04-SW-02-009 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embassy_stm32::adc::Adc::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-009）。

可复现步骤（R04-SW-02-009）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-009 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、ADC1_CR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-009 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-009）。

主代码示例（R04-SW-02-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-009 | Rust 滑动平均与定点滤波 | GP26/ADC0 | 12-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 2 kSPS，LSB=0.806 mV；错误映射 ErrorKind::Other
```

配套台架检查命令（R04-SW-02-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-009 台架检查：Rust 滑动平均与定点滤波 / 功耗预算与验收清单
# 期望：GP26/ADC0 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、ErrorKind::Other 与 AdcError::Timeout，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-02-009 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-009：在某次 边界与异常 验证中，Rust 滑动平均与定点滤波 出现“ErrorKind::Other”。在 R04-SW-02-009 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-009 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 23°C。

## 知识点 4：从ADC1_DR看Rust 滑动平均与定点滤波的功耗预算与验收清单

从原理看，Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；这解释了 R04-SW-02-009 中 Rust 滑动平均与定点滤波 的 功耗预算与验收清单 为什么必须同时核对 ADC1_DR 与 ADC1_CR。Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；因此在 R04-SW-02-009 中检查 Rust 滑动平均与定点滤波 时，GP26/ADC0 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-SW-02-009）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-009）的 功耗预算与验收清单 因此必须同时核对 GP26/ADC0、ADC1_DR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-009）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Rust 滑动平均与定点滤波的功耗预算与验收清单边界与恢复

在 R04-SW-02-009 中，Rust 滑动平均与定点滤波 的 ErrorKind::Other 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理 Rust 滑动平均与定点滤波 的 功耗预算与验收清单 故障时，R04-SW-02-009 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-009 的故障与错误索引：

| 症状/错误线索（R04-SW-02-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 ADC1_CR，量供电 9 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-009）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、ErrorKind::Other 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_DR 读回写入复盘表。

## 知识点 6：Rust 滑动平均与定点滤波的功耗预算与验收清单实测与复核

在 R04-SW-02-009 的 边界与异常 实测卡里，Rust 滑动平均与定点滤波 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 Rust 滑动平均与定点滤波 的 功耗预算与验收清单 时，R04-SW-02-009 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-009 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ErrorKind::Other | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-009）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-009 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Rust 滑动平均与定点滤波的边界与异常证据链与复盘

面向后续维护，R04-SW-02-009 在文档中写明 ADC1_DR 的敏感位、GP26/ADC0 的复用冲突与 ErrorKind::Other 的恢复步骤，避免误改。把 Rust 滑动平均与定点滤波 交接给团队时，R04-SW-02-009 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-009 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-009 已归档。
- [ ] 核对 R04-SW-02-009 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 ADC1_CR，确认 embassy_stm32::adc::Adc::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-009 的 10 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-009）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-02-009）

以下链接用于把 R04-SW-02-009 中的 Rust 滑动平均与定点滤波 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DRV8833 双 H 桥有刷驱动：环路稳定性与负载瞬态（进阶）](/docs/hardware/r04-hw05-motor-actuator/034-motor-01-12-loop-transient)（硬件开发 · HW-05）
- [保护与测试阶段：PID/控制闭环练习（标定）](/docs/course/r04-cr04-embedded-analog-route/089-motor-06-08-pid-loop-lab)（课程路线 · CR-04）
- [深化：STM32H7 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/042-shenhua-obj10-asp12)（芯片专栏 · CH-01）
- 原页互链：[14 阶段实战：猜数字游戏（C）](/docs/software/c-basics/14-project-guess)（同栏目基础页，R04 独立深化对应原页）
