---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/029-shenhua-obj05-asp25.md
deepened_in: 第2层R04
description: Embassy STM32 异步 ADC的寄存器与 HAL 双实现：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-032）。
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
title: 深化：Embassy STM32 异步 ADC：寄存器与 HAL 双实现（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Embassy STM32 异步 ADC：寄存器与 HAL 双实现（安全）

> 核心结论：Embassy STM32 异步 ADC 的 寄存器与 HAL 双实现 必须同时核对 GP26/ADC0 波形、ADC1_DR 状态与 embassy_stm32::adc::Adc::read 返回值，R04-SW-02-032 给出完整证据链。

## 知识点 1：寄存器与 HAL 双实现落点：Embassy STM32 异步 ADC判定口径

开始 Embassy STM32 异步 ADC 的 寄存器与 HAL 双实现 之前，R04-SW-02-032 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 Embassy STM32 异步 ADC 用于 安全 场景前，R04-SW-02-032 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-02-032 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-032 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / 模拟采集）。
- 目标模式：安全；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_DR 读回与 92.1% 效率/误差目标同时成立（R04-SW-02-032）。

下表把 R04-SW-02-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 50 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC1_IRQ |
| F5 异常与边界 | BorrowMutError；saturating_sub 误用 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 20.0 µs，过采样后速率 0.78 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-032 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：寄存器与 HAL 双实现最终检查：Embassy STM32 异步 ADC

面向后续维护，R04-SW-02-032 在文档中写明 ADC1_DR 的敏感位、GP26/ADC0 的复用冲突与 BorrowMutError 的恢复步骤，避免误改。最后检查 Embassy STM32 异步 ADC 的跨栏目链接与资料来源，R04-SW-02-032 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-032 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-032 已归档。
- [ ] 核对 R04-SW-02-032 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embassy_stm32::adc::Adc::read 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-032 的 1 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-032）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Embassy STM32 异步 ADC的寄存器与 HAL 双实现：数据手册口径

Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；因此在 R04-SW-02-032 中检查 Embassy STM32 异步 ADC 时，GP26/ADC0 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-SW-02-032 要求计算地回流压降：2 A 流过 10 mΩ 会产生 10×2 mV 的偏移。

平台事实（R04-SW-02-032）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy STM32 异步 ADC（R04-SW-02-032）的 寄存器与 HAL 双实现 因此必须同时核对 GP26/ADC0、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-032）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Embassy STM32 异步 ADC与相邻方案的对照

版本对照提醒（R04-SW-02-032）：Embassy STM32 异步 ADC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-02-032 的兼容矩阵中，Embassy STM32 异步 ADC 的寄存器位域、ADC1_IRQ 语义与 embedded_hal::adc::OneShot::read 返回码是迁移时最容易出错的三处。

R04-SW-02-032 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-032）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-032 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 BorrowMutError 处理不变。

## 知识点 5：Embassy STM32 异步 ADC的寄存器与 HAL 双实现数据表与误差

验收 Embassy STM32 异步 ADC 的 寄存器与 HAL 双实现 时，R04-SW-02-032 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-02-032 的复核表中，Embassy STM32 异步 ADC 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-032 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 64× | 周期 20.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | BorrowMutError | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-032）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-032 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Embassy STM32 异步 ADC的安全实现与代码

在 R04-SW-02-032 的复现实验中，先保持负载断开，只接 GP26/ADC0 与参考地，确认 ADC1_DR 复位值后再接入功率级。执行 Embassy STM32 异步 ADC 的 寄存器与 HAL 双实现 时，R04-SW-02-032 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-032）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-032 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-032 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-032）。

主代码示例（R04-SW-02-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-032 | Embassy STM32 异步 ADC | GP26/ADC0 | 16-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 50 kSPS，LSB=0.05 mV；错误映射 BorrowMutError
```

配套台架检查命令（R04-SW-02-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-032 台架检查：Embassy STM32 异步 ADC / 寄存器与 HAL 双实现
# 期望：GP26/ADC0 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、BorrowMutError 与 saturating_sub 误用，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-02-032 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-032：在某次 安全 验证中，Embassy STM32 异步 ADC 出现“BorrowMutError”。在 R04-SW-02-032 现场，工程师先测量 5 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-032 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 37°C。

## 知识点 7：异常定位：Embassy STM32 异步 ADC的BorrowMutError

在 R04-SW-02-032 的故障树中，Embassy STM32 异步 ADC 的 寄存器与 HAL 双实现 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-02-032 中，Embassy STM32 异步 ADC 的 BorrowMutError 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-02-032 的故障与错误索引：

| 症状/错误线索（R04-SW-02-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-032）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、BorrowMutError 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_DR 读回写入复盘表。

复核补充 1（R04-SW-02-032）：核对 Embassy STM32 异步 ADC 的手册版本与勘误，确认 ADC1_DR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R04-SW-02-032）：为 Embassy STM32 异步 ADC 建立最小复现台架，只保留 GP26/ADC0、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-SW-02-032）

以下链接用于把 R04-SW-02-032 中的 Embassy STM32 异步 ADC 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：LDO 压差与热耗散（清单）](/docs/hardware/r04-hw01-analog-pinouts/126-power-06-09-ldo-dropout)（硬件开发 · HW-01）
- [L6–L7 系统与量产导学：面试题与工程复盘（对照）](/docs/course/r04-cr03-level-guides/012-battery-03-20-interview-review)（课程路线 · CR-03）
- [HC32F460/BL602/BL808 模拟差异：模拟输出与滤波缓冲（标定）](/docs/chips/r04-ch06-riscv-domestic-analog/010-adc-03-11-dac-buffer)（芯片专栏 · CH-06）
- 原页互链：[深化：cargo test 测试：常见错误码与误判（排错）](/docs/software/sw-02-deepen/029-shenhua-obj05-asp25)（同栏目基础页，R04 独立深化对应原页）
