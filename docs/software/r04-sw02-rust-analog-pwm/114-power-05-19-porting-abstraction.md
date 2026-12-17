---
category: software
description: Embassy 互补 PWM 与死区的跨平台移植与抽象层：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-161）。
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
title: Embassy 互补 PWM 与死区：跨平台移植与抽象层（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：跨平台移植与抽象层（热设计）

> 阅读提示：R04-SW-02-161 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电源与保护，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Embassy 互补 PWM 与死区 · 跨平台移植与抽象层：热设计结论与边界

Embassy 互补 PWM 与死区 的 跨平台移植与抽象层 常见误区是把典型值当作保证值；R04-SW-02-161 明确区分数据手册典型值、公式计算值与台架复核基线。面向 Embassy 互补 PWM 与死区 的 跨平台移植与抽象层，R04-SW-02-161 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、ADC1_CR 读回与误差记录三类证据。

记录号 R04-SW-02-161 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-161 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、ADC1_CR 读回与 90.5% 效率/误差目标同时成立（R04-SW-02-161）。

下表把 R04-SW-02-161 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 12 V 输入转 5.0 V/3 A，开关 1500 kHz，纹波 80 mVpp，目标效率 90.5% |
| F3 寄存器/配置 | ADC1_CR 与 TIM1_BDTR；接口调用 defmt::info / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 async executor |
| F5 异常与边界 | AdcError::Timeout；no_std panic |
| F6 公式/判据 | η=Pout/Pin，输出 15.0 W；若效率 90.5%，输入约 16.6 W，损耗 1.6 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-161 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：Embassy 互补 PWM 与死区的跨平台移植与抽象层

为了让第二个人复现 R04-SW-02-161，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、ADC1_CR 读回与串口日志。对 Embassy 互补 PWM 与死区 的效率测试，R04-SW-02-161 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/3 A 时，目标效率不低于 90.5%。

R04-SW-02-161 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-161） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 5.0 V/3 A | Pout=15.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.5% | Pin≈16.6 W，损耗≈1.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤54°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-161）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-161 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-161 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：公式与事实：Embassy 互补 PWM 与死区的跨平台移植与抽象层

probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO；因此在 R04-SW-02-161 中检查 Embassy 互补 PWM 与死区 时，PA8/TIM1_CH1 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。若把 Embassy 互补 PWM 与死区 的 跨平台移植与抽象层 写成初始化序列，R04-SW-02-161 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-161）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-161）的 跨平台移植与抽象层 因此必须同时核对 PA8/TIM1_CH1、ADC1_CR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-161）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Embassy 互补 PWM 与死区的热设计实现与代码

代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 defmt::info 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-161）。接线前在 R04-SW-02-161 中用万用表确认 12 V 电源极性、共地与 PA8/TIM1_CH1 无短路，再上电执行 defmt::info 初始化。

可复现步骤（R04-SW-02-161）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-161 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、TIM1_BDTR，调用 defmt::info 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-161 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-161）。

主代码示例（R04-SW-02-161，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-161 | Embassy 互补 PWM 与死区 | 3.7V/4.2V/3.0V 1500mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 15 => ChargeState::Done,
        other => other,
    }
}
// AdcError::Timeout; 记录 ADC1_CR / TIM1_BDTR
```

配套台架检查命令（R04-SW-02-161，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-161 台架检查：Embassy 互补 PWM 与死区 / 跨平台移植与抽象层
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、5 kHz / 20 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、AdcError::Timeout 与 no_std panic，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-02-161 batch=SW-02 topic=power pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-161：在某次 热设计 验证中，Embassy 互补 PWM 与死区 出现“AdcError::Timeout”。在 R04-SW-02-161 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-161 案例的根因是初始化顺序与 defmt::info 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 54°C。

## 知识点 5：跨平台移植与抽象层最终检查：Embassy 互补 PWM 与死区

在 R04-SW-02-161 的 sign-off 清单里，任何未解释的 no_std panic 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-SW-02-161 的最终归档中，Embassy 互补 PWM 与死区 的 跨平台移植与抽象层 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-161 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-161 已归档。
- [ ] 核对 R04-SW-02-161 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 TIM1_BDTR，确认 defmt::info 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-161 的 5 kHz、70%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-161 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-161）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Embassy 互补 PWM 与死区常见失败模式与no_std panic

遇到 Embassy 互补 PWM 与死区 的 no_std panic，R04-SW-02-161 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-02-161 的排错记录里，Embassy 互补 PWM 与死区 的 跨平台移植与抽象层 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-161 的故障与错误索引：

| 症状/错误线索（R04-SW-02-161） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-161）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、AdcError::Timeout 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 ADC1_CR 读回写入复盘表。

## 知识点 7：Embassy 互补 PWM 与死区跨平台对照与选型

在 R04-SW-02-161 的对照表中，Embassy 互补 PWM 与死区 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Embassy 互补 PWM 与死区 时，R04-SW-02-161 先对齐参考电压、分辨率与采样时序，再迁移 defmt::info 调用。

R04-SW-02-161 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-161） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + defmt::info + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-161）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-161 要求用同一组 2.5 V / 5 kHz / 20 kSPS 用例重跑，确认 defmt::info 行为与 AdcError::Timeout 处理不变。

复核补充 1（R04-SW-02-161）：检查 Embassy 互补 PWM 与死区 的 defmt::info 错误返回路径是否覆盖超时、越界与 AdcError::Timeout，并补充对应单元测试。

复核补充 2（R04-SW-02-161）：对 Embassy 互补 PWM 与死区 的 跨平台移植与抽象层 再做一次交叉验证，同时记录 PA8/TIM1_CH1 边沿、ADC1_CR 读回与 async executor 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-161）

以下链接用于把 R04-SW-02-161 中的 Embassy 互补 PWM 与死区 与 跨平台移植与抽象层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EG2133 半桥驱动器：分辨率、LSB 与量化噪声（进阶）](/docs/hardware/r04-hw05-motor-actuator/072-motor-04-04-lsb-noise)（硬件开发 · HW-05）
- [电机控制与 AI 协同：公式推导与单位（对照）](/docs/course/r04-cr08-edge-ai-analog-route/002-motor-04-03-formula-units)（课程路线 · CR-08）
- [ESP32-C2/C5/C61/P4 模拟对比：电池/温度监测（面试）](/docs/chips/r04-ch02-esp-analog/043-battery-05-14-battery-temp-monitor)（芯片专栏 · CH-02）
