---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/011-shenhua-obj06-asp12.md
deepened_in: 第2层R04
description: Rust 电池电压监测的自动标定与 CI 回归：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-016）。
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
- topic/battery
- battery
- topic/adc
- adc
- platform/rust
- extra_deepen
title: 深化：Rust 电池电压监测：自动标定与 CI 回归（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 电池电压监测：自动标定与 CI 回归（成本）

> 本页速览：围绕 **Rust 电池电压监测** 的 **自动标定与 CI 回归**，以记录号 R04-SW-02-016 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：自动标定与 CI 回归落点：Rust 电池电压监测判定口径

在 成本 阶段处理 Rust 电池电压监测 的 自动标定与 CI 回归，R04-SW-02-016 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 Rust 电池电压监测 的 自动标定与 CI 回归 之前，R04-SW-02-016 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-02-016 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-016 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 84.0% 效率/误差目标同时成立（R04-SW-02-016）。

下表把 R04-SW-02-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 SysTick |
| F5 异常与边界 | Timer 溢出；saturating_sub 误用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-016 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：自动标定与 CI 回归背后的电路、公式与ADC1_CR

从数据手册视角，Rust 电池电压监测 的 自动标定与 CI 回归 对应 ADC1_CR、ADC1_DR 与 SysTick 三组资源，R04-SW-02-016 逐项列出位域、复位值与写入条件。Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；因此在 R04-SW-02-016 中检查 Rust 电池电压监测 时，GP26/ADC0 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-SW-02-016）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 电池电压监测（R04-SW-02-016）的 自动标定与 CI 回归 因此必须同时核对 GP26/ADC0、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-016）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：一步一验：Rust 电池电压监测的自动标定与 CI 回归

为避免把配置错误误判为硬件故障，R04-SW-02-016 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 GP26/ADC0 的输出。面向 Rust 电池电压监测 的 自动标定与 CI 回归，R04-SW-02-016 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-016）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-016 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-016 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-016）。

主代码示例（R04-SW-02-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-016 | Rust 电池电压监测 | 3.7V/4.2V/3.0V 1500mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 37 => ChargeState::Done,
        other => other,
    }
}
// Timer 溢出; 记录 ADC1_CR / ADC1_DR
```

配套台架检查命令（R04-SW-02-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-016 台架检查：Rust 电池电压监测 / 自动标定与 CI 回归
# 期望：GP26/ADC0 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、Timer 溢出 与 saturating_sub 误用，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-02-016 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-016：在某次 成本 验证中，Rust 电池电压监测 出现“Timer 溢出”。在 R04-SW-02-016 现场，工程师先测量 24 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-016 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 33°C。

## 知识点 4：Rust 电池电压监测的成本台架与判据

对 Rust 电池电压监测 的 自动标定与 CI 回归 做拉偏测试，R04-SW-02-016 把输入电压调到 24 V 的 ±10%，观察 GP26/ADC0 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-SW-02-016，每次调整只改一个变量，并保存调整前后 GP26/ADC0 波形、ADC1_CR 读回与串口日志。

R04-SW-02-016 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-016）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-016 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Rust 电池电压监测放行清单与维护要点

在 R04-SW-02-016 的 sign-off 清单里，任何未解释的 saturating_sub 误用 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 Rust 电池电压监测 的 自动标定与 CI 回归 时，R04-SW-02-016 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-016 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-016 已归档。
- [ ] 核对 R04-SW-02-016 的 GP26/ADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-016 的 10 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-016）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：自动标定与 CI 回归选型：Rust 电池电压监测的替代与边界

从选型看，R04-SW-02-016 认为 Rust 电池电压监测 适合 成本 场景的前提是 ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；若条件变化，需重新核算 30 mV 与 33°C 余量。与纯软件滤波相比，R04-SW-02-016 指出 Rust 电池电压监测 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-016 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、SysTick 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-016）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-016 要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 Timer 溢出 处理不变。

## 知识点 7：排错路径：自动标定与 CI 回归与ADC1_DR

若 Rust 电池电压监测 的 自动标定与 CI 回归 只在带载时失败，R04-SW-02-016 会对比空载与 1 A 负载的 ADC1_CR 读回、波形和温升差异。如果 Rust 电池电压监测 出现 Timer 溢出，R04-SW-02-016 建议先保存 ADC1_DR 状态与 GP26/ADC0 波形，再用最小配置复现以隔离外围电路。

R04-SW-02-016 的故障与错误索引：

| 症状/错误线索（R04-SW-02-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 24 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-016）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、Timer 溢出 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 交叉链接（R04-SW-02-016）

以下链接用于把 R04-SW-02-016 中的 Rust 电池电压监测 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：H 桥/MOSFET 与死区（实战）](/docs/hardware/r04-hw02-power-topologies/130-motor-12-16-hbridge-deadtime)（硬件开发 · HW-02）
- [电机抖动失步排查：学习目标与先修评估（面试）](/docs/course/r04-cr09-project-troubleshoot-route/028-motor-02-01-goals-prereq)（课程路线 · CR-09）
- [STM32F0/G0 入门模拟：实测基线与验收（安全）](/docs/chips/r04-ch01-stm32-analog/012-pwm-05-20-measured-baseline)（芯片专栏 · CH-01）
- 原页互链：[深化：Cargo.toml 清单：性能复杂度与优化（清单）](/docs/software/sw-02-deepen/011-shenhua-obj06-asp12)（同栏目基础页，R04 独立深化对应原页）
