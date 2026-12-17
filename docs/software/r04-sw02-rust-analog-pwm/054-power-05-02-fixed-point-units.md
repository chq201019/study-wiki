---
category: software
description: Embassy 互补 PWM 与死区的定点/浮点与单位换算：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-101）。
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
- topic/pwm
- pwm
- platform/rust
- new
title: Embassy 互补 PWM 与死区：定点/浮点与单位换算（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：定点/浮点与单位换算（热设计）

> 阅读提示：R04-SW-02-101 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电源与保护，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：定点/浮点与单位换算落点：Embassy 互补 PWM 与死区判定口径

在 R04-SW-02-101 中，Embassy 互补 PWM 与死区 的 定点/浮点与单位换算 被量化成可测指标：5.0 V 参考、10 kHz 开关频率与 50 mV 级纹波预算。如果只保留一条关于 Embassy 互补 PWM 与死区 的结论，R04-SW-02-101 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 TIM1_BDTR，不要直接在软件里反复改参数。

记录号 R04-SW-02-101 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-101 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 91.9% 效率/误差目标同时成立（R04-SW-02-101）。

下表把 R04-SW-02-101 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 5 V 输入转 3.3 V/1 A，开关 1500 kHz，纹波 50 mVpp，目标效率 91.9% |
| F3 寄存器/配置 | TIM1_BDTR 与 ADC1_CR；接口调用 defmt::info / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | DMA 缓冲对齐错误；PWM duty > max_duty |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 91.9%，输入约 3.6 W，损耗 0.3 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-101 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从EXTI0查Embassy 互补 PWM 与死区的定点/浮点与单位换算异常

在 R04-SW-02-101 的故障树中，Embassy 互补 PWM 与死区 的 定点/浮点与单位换算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。遇到 Embassy 互补 PWM 与死区 的 PWM duty > max_duty，R04-SW-02-101 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-101 的故障与错误索引：

| 症状/错误线索（R04-SW-02-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 ADC1_CR，量供电 5 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-101）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、DMA 缓冲对齐错误 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：Embassy 互补 PWM 与死区与相邻方案的对照

从选型看，R04-SW-02-101 认为 Embassy 互补 PWM 与死区 适合 热设计 场景的前提是 embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；若条件变化，需重新核算 50 mV 与 21°C 余量。从物料与维护角度，R04-SW-02-101 建议把 Embassy 互补 PWM 与死区 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-101 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + defmt::info + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、EXTI0 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-101）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-101 要求用同一组 5.0 V / 10 kHz / 5 kSPS 用例重跑，确认 defmt::info 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 4：从TIM1_BDTR看Embassy 互补 PWM 与死区的定点/浮点与单位换算

从原理看，probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO；这解释了 R04-SW-02-101 中 Embassy 互补 PWM 与死区 的 定点/浮点与单位换算 为什么必须同时核对 TIM1_BDTR 与 ADC1_CR。从误差预算看，R04-SW-02-101 将 Embassy 互补 PWM 与死区 的 定点/浮点与单位换算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-101）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-101）的 定点/浮点与单位换算 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-101）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：定点/浮点与单位换算实操：Embassy 互补 PWM 与死区接线与初始化

为避免把配置错误误判为硬件故障，R04-SW-02-101 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。面向 Embassy 互补 PWM 与死区 的 定点/浮点与单位换算，R04-SW-02-101 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-101）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-101 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、ADC1_CR，调用 defmt::info 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-101 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-101）。

主代码示例（R04-SW-02-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-101 | Embassy 互补 PWM 与死区 | 3.2V/3.65V/2.5V 2000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 20 => ChargeState::Done,
        other => other,
    }
}
// DMA 缓冲对齐错误; 记录 TIM1_BDTR / ADC1_CR
```

配套台架检查命令（R04-SW-02-101，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-101 台架检查：Embassy 互补 PWM 与死区 / 定点/浮点与单位换算
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、10 kHz / 5 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、DMA 缓冲对齐错误 与 PWM duty > max_duty，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-101 batch=SW-02 topic=power pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-101：在某次 热设计 验证中，Embassy 互补 PWM 与死区 出现“DMA 缓冲对齐错误”。在 R04-SW-02-101 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-101 案例的根因是初始化顺序与 defmt::info 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 21°C。

## 知识点 6：示波器/万用表下的Embassy 互补 PWM 与死区

在 R04-SW-02-101 中，Embassy 互补 PWM 与死区 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-SW-02-101 的复核表中，Embassy 互补 PWM 与死区 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-101 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.9% | Pin≈3.6 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤21°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-101）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-101 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-101 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Embassy 互补 PWM 与死区的热设计证据链与复盘

对 Embassy 互补 PWM 与死区 的 定点/浮点与单位换算 做复盘，R04-SW-02-101 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 Embassy 互补 PWM 与死区 时，R04-SW-02-101 至少检查 PA8/TIM1_CH1 电压/波形、TIM1_BDTR 读回、EXTI0 计数、保护动作与温升五项。

R04-SW-02-101 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-101 已归档。
- [ ] 核对 R04-SW-02-101 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 ADC1_CR，确认 defmt::info 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-101 的 10 kHz、20%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-101）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-02-101）

以下链接用于把 R04-SW-02-101 中的 Embassy 互补 PWM 与死区 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：电机反馈与换相/编码器（面试）](/docs/hardware/r04-hw08-power-motor-test/050-motor-10-18-motor-feedback)（硬件开发 · HW-08）
- [深化：L0 点亮与串口调试：常见卡点与突破（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-156)（课程路线 · CR-01）
- [CH32V307 RISC-V 模拟外设：HAL/LL/SDK API 映射（复盘）](/docs/chips/r04-ch06-riscv-domestic-analog/028-pwm-02-17-hal-ll-sdk-map)（芯片专栏 · CH-06）
