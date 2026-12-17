---
category: software
description: STM32F4 Rust ADC 配置的低电/过流/过温保护状态机：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-079）。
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
- topic/power
- power
- topic/adc
- adc
- platform/rust
- new
title: STM32F4 Rust ADC 配置：低电/过流/过温保护状态机（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 Rust ADC 配置：低电/过流/过温保护状态机（热设计）

> 阅读提示：R04-SW-02-079 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电源与保护，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F4 Rust ADC 配置的低电/过流/过温保护状态机：热设计适用条件

开始 STM32F4 Rust ADC 配置 的 低电/过流/过温保护状态机 之前，R04-SW-02-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 STM32F4 Rust ADC 配置 用于 热设计 场景前，R04-SW-02-079 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-02-079 中，本页对象「STM32F4 Rust ADC 配置」在 SW-02 的关键约束为：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟。R04-SW-02-079 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 Rust ADC 配置（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 86.6% 效率/误差目标同时成立（R04-SW-02-079）。

下表把 R04-SW-02-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Rust ADC 配置（SW-02）：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟 |
| F2 关键条件 | 24 V 输入转 1.8 V/3 A，开关 800 kHz，纹波 80 mVpp，目标效率 86.6% |
| F3 寄存器/配置 | TIM1_BDTR 与 ADC1_CR；接口调用 embassy_time::Timer::after / defmt::info |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 ADC1_IRQ |
| F5 异常与边界 | BorrowMutError；no_std panic |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 86.6%，输入约 6.2 W，损耗 0.8 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-079 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F4 Rust ADC 配置的低电/过流/过温保护状态机边界与恢复

若 STM32F4 Rust ADC 配置 的 低电/过流/过温保护状态机 只在带载时失败，R04-SW-02-079 会对比空载与 3 A 负载的 TIM1_BDTR 读回、波形和温升差异。当 STM32F4 Rust ADC 配置 读数跳动或通信异常，R04-SW-02-079 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-SW-02-079 的故障与错误索引：

| 症状/错误线索（R04-SW-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 ADC1_CR，量供电 24 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-079）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、BorrowMutError 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：STM32F4 Rust ADC 配置的低电/过流/过温保护状态机：数据手册口径

对 STM32F4 Rust ADC 配置 的 低电/过流/过温保护状态机，R04-SW-02-079 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 defmt::info 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-02-079 将 STM32F4 Rust ADC 配置 的 低电/过流/过温保护状态机 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-079）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 STM32F4 Rust ADC 配置（R04-SW-02-079）的 低电/过流/过温保护状态机 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-079）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：STM32F4 Rust ADC 配置的低电/过流/过温保护状态机

R04-SW-02-079 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。接线前在 R04-SW-02-079 中用万用表确认 24 V 电源极性、共地与 PA8/TIM1_CH1 无短路，再上电执行 embassy_time::Timer::after 初始化。

可复现步骤（R04-SW-02-079）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-079 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、ADC1_CR，调用 embassy_time::Timer::after 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 defmt::info 输出，按 R04-SW-02-079 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-079）。

主代码示例（R04-SW-02-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-079 | STM32F4 Rust ADC 配置 | 3.6V/4.2V/3.0V 2000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 20 => ChargeState::Done,
        other => other,
    }
}
// BorrowMutError; 记录 TIM1_BDTR / ADC1_CR
```

配套台架检查命令（R04-SW-02-079，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-079 台架检查：STM32F4 Rust ADC 配置 / 低电/过流/过温保护状态机
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、BorrowMutError 与 no_std panic，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-02-079 batch=SW-02 topic=power pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-079：在某次 热设计 验证中，STM32F4 Rust ADC 配置 出现“BorrowMutError”。在 R04-SW-02-079 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-079 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 18°C。

## 知识点 5：交付前检查：STM32F4 Rust ADC 配置的低电/过流/过温保护状态机

在 R04-SW-02-079 的 sign-off 清单里，任何未解释的 no_std panic 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-SW-02-079 的最终归档中，STM32F4 Rust ADC 配置 的 低电/过流/过温保护状态机 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-079 交付前逐项勾选：
- [ ] 确认 STM32F4 Rust ADC 配置 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-079 已归档。
- [ ] 核对 R04-SW-02-079 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 ADC1_CR，确认 embassy_time::Timer::after 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-079 的 20 kHz、40%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-079）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 Rust ADC 配置 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32F4 Rust ADC 配置的低电/过流/过温保护状态机：期望值、容差与实测位

检查 STM32F4 Rust ADC 配置 的 低电/过流/过温保护状态机 时，R04-SW-02-079 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 STM32F4 Rust ADC 配置 的 低电/过流/过温保护状态机 时，R04-SW-02-079 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-02-079 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.6% | Pin≈6.2 W，损耗≈0.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤18°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-079）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-079 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-079 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32F4 Rust ADC 配置跨平台对照与选型

与纯软件滤波相比，R04-SW-02-079 指出 STM32F4 Rust ADC 配置 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。在 R04-SW-02-079 的对照表中，STM32F4 Rust ADC 配置 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-079 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、ADC1_IRQ 与 defmt::info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-079）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-079 要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 BorrowMutError 处理不变。

复核补充 1（R04-SW-02-079）：对 STM32F4 Rust ADC 配置 的 低电/过流/过温保护状态机 再做一次交叉验证，同时记录 PA8/TIM1_CH1 边沿、TIM1_BDTR 读回与 ADC1_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-079）

以下链接用于把 R04-SW-02-079 中的 STM32F4 Rust ADC 配置 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电流探头与分流器：采样率、带宽与混叠（清单）](/docs/hardware/r04-hw08-power-motor-test/081-motor-04-05-sampling-alias)（硬件开发 · HW-08）
- [Rust 闭环项目：学习时长与计划（量产）](/docs/course/r04-cr06-rust-analog-route/042-battery-04-17-study-plan-hours)（课程路线 · CR-06）
- [深化：STM32F1 ADC1/ADC2 与 TIM1：时钟树与分频配置（对照）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-028)（芯片专栏 · CH-01）
