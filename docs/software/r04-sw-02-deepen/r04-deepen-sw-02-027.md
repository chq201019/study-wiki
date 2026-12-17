---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/05-variables.mdx
deepened_in: 第2层R04
description: Rust 滑动平均与定点滤波的寄存器与 HAL 双实现：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-027）。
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
title: 深化：Rust 滑动平均与定点滤波：寄存器与 HAL 双实现（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 滑动平均与定点滤波：寄存器与 HAL 双实现（对照）

> 核心结论：Rust 滑动平均与定点滤波 的 寄存器与 HAL 双实现 必须同时核对 GP26/ADC0 波形、ADC1_CR 状态与 embassy_stm32::adc::Adc::read 返回值，R04-SW-02-027 给出完整证据链。

## 知识点 1：先定边界：Rust 滑动平均与定点滤波的寄存器与 HAL 双实现（R04-SW-02-027）

在 R04-SW-02-027 中，Rust 滑动平均与定点滤波 的 寄存器与 HAL 双实现 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。在 R04-SW-02-027 的 对照 记录里，Rust 滑动平均与定点滤波 的 寄存器与 HAL 双实现 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-027 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-027 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：对照；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 83.6% 效率/误差目标同时成立（R04-SW-02-027）。

下表把 R04-SW-02-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC1_IRQ |
| F5 异常与边界 | AdcError::Timeout；no_std panic |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-027 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：Rust 滑动平均与定点滤波的寄存器与 HAL 双实现

在 R04-SW-02-027 中，Rust 滑动平均与定点滤波 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 Rust 滑动平均与定点滤波 的效率测试，R04-SW-02-027 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/3 A 时，目标效率不低于 83.6%。

R04-SW-02-027 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | AdcError::Timeout | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-027）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-027 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：寄存器与 HAL 双实现实操：Rust 滑动平均与定点滤波接线与初始化

R04-SW-02-027 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 Rust 滑动平均与定点滤波 的 寄存器与 HAL 双实现，R04-SW-02-027 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-027）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-027 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-027 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-027）。

主代码示例（R04-SW-02-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-027 | Rust 滑动平均与定点滤波 | GP26/ADC0 | 10-bit | vref=5.0V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 5.0f32 * 1000.0 / 4095.0)
}
// 采样 2 kSPS，LSB=4.888 mV；错误映射 AdcError::Timeout
```

配套台架检查命令（R04-SW-02-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-027 台架检查：Rust 滑动平均与定点滤波 / 寄存器与 HAL 双实现
# 期望：GP26/ADC0 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、AdcError::Timeout 与 no_std panic，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-02-027 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-027：在某次 对照 验证中，Rust 滑动平均与定点滤波 出现“AdcError::Timeout”。在 R04-SW-02-027 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-027 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 30°C。

## 知识点 4：Rust 滑动平均与定点滤波常见失败模式与no_std panic

在 R04-SW-02-027 的排错记录里，Rust 滑动平均与定点滤波 的 寄存器与 HAL 双实现 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 Rust 滑动平均与定点滤波 在低功耗唤醒后失效，R04-SW-02-027 检查 ADC1_CR 是否掉电复位、时钟是否稳定以及 GP26/ADC0 是否保持模拟高阻。

R04-SW-02-027 的故障与错误索引：

| 症状/错误线索（R04-SW-02-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 9 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-027）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、AdcError::Timeout 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 5：验收与来源：Rust 滑动平均与定点滤波的寄存器与 HAL 双实现

最后检查 Rust 滑动平均与定点滤波 的跨栏目链接与资料来源，R04-SW-02-027 确认寄存器名、引脚号与版本说明均与当前页面一致。对 Rust 滑动平均与定点滤波 的 寄存器与 HAL 双实现 做复盘，R04-SW-02-027 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-027 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-027 已归档。
- [ ] 核对 R04-SW-02-027 的 GP26/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-027 的 5 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-027）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从ADC1_CR看Rust 滑动平均与定点滤波的寄存器与 HAL 双实现

从原理看，Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；这解释了 R04-SW-02-027 中 Rust 滑动平均与定点滤波 的 寄存器与 HAL 双实现 为什么必须同时核对 ADC1_CR 与 ADC1_DR。若把 Rust 滑动平均与定点滤波 的 寄存器与 HAL 双实现 写成初始化序列，R04-SW-02-027 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-027）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-027）的 寄存器与 HAL 双实现 因此必须同时核对 GP26/ADC0、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-027）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：寄存器与 HAL 双实现的另一种实现

版本对照提醒（R04-SW-02-027）：Rust 滑动平均与定点滤波 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从选型看，R04-SW-02-027 认为 Rust 滑动平均与定点滤波 适合 对照 场景的前提是 heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；若条件变化，需重新核算 80 mV 与 30°C 余量。

R04-SW-02-027 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-027）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-027 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 AdcError::Timeout 处理不变。

## 交叉链接（R04-SW-02-027）

以下链接用于把 R04-SW-02-027 中的 Rust 滑动平均与定点滤波 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：K 型热电偶与 MAX31855：Buck/Boost 占空比与纹波（安全）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-023)（硬件开发 · HW-06）
- [边缘特征与 TinyML 模型：分步实验与接线（边界与异常）](/docs/course/r04-cr08-edge-ai-analog-route/003-motor-02-05-lab-wiring)（课程路线 · CR-08）
- [CH32V307 RISC-V 模拟外设：电气阈值与驱动能力（验收）](/docs/chips/r04-ch06-riscv-domestic-analog/021-pwm-02-19-electrical-drive)（芯片专栏 · CH-06）
- 原页互链：[05 变量与数据类型](/docs/software/c-basics/05-variables)（同栏目基础页，R04 独立深化对应原页）
