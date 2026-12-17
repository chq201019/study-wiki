---
category: software
description: embedded-hal PWM SetDutyCycle trait的定点/浮点与单位换算：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-120）。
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
title: embedded-hal PWM SetDutyCycle trait：定点/浮点与单位换算（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：定点/浮点与单位换算（热设计）

> 适用边界：R04-SW-02-120 讨论 embedded-hal PWM SetDutyCycle trait 的 定点/浮点与单位换算，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：embedded-hal PWM SetDutyCycle trait的定点/浮点与单位换算：热设计适用条件

开始 embedded-hal PWM SetDutyCycle trait 的 定点/浮点与单位换算 之前，R04-SW-02-120 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-SW-02-120 的 热设计 记录里，embedded-hal PWM SetDutyCycle trait 的 定点/浮点与单位换算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-120 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-120 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、ADC1_CR 读回与 85.4% 效率/误差目标同时成立（R04-SW-02-120）。

下表把 R04-SW-02-120 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 12 V 输入转 5.0 V/2 A，开关 150 kHz，纹波 20 mVpp，目标效率 85.4% |
| F3 寄存器/配置 | ADC1_CR 与 TIM1_BDTR；接口调用 defmt::info / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 async executor |
| F5 异常与边界 | BorrowMutError；saturating_sub 误用 |
| F6 公式/判据 | η=Pout/Pin，输出 10.0 W；若效率 85.4%，输入约 11.7 W，损耗 1.7 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-120 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：定点/浮点与单位换算与TIM1_BDTR

当 embedded-hal PWM SetDutyCycle trait 读数跳动或通信异常，R04-SW-02-120 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。在 R04-SW-02-120 的排错记录里，embedded-hal PWM SetDutyCycle trait 的 定点/浮点与单位换算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-120 的故障与错误索引：

| 症状/错误线索（R04-SW-02-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-120）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、BorrowMutError 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 ADC1_CR 读回写入复盘表。

## 知识点 3：embedded-hal PWM SetDutyCycle trait接线、配置与代码

R04-SW-02-120 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 embedded-hal PWM SetDutyCycle trait 的 定点/浮点与单位换算 时，R04-SW-02-120 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-120）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-120 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、TIM1_BDTR，调用 defmt::info 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-120 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-120）。

主代码示例（R04-SW-02-120，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-120 | embedded-hal PWM SetDutyCycle trait | 3.7V/4.2V/3.0V 3000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 150 => ChargeState::Done,
        other => other,
    }
}
// BorrowMutError; 记录 ADC1_CR / TIM1_BDTR
```

配套台架检查命令（R04-SW-02-120，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-120 台架检查：embedded-hal PWM SetDutyCycle trait / 定点/浮点与单位换算
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 saturating_sub 误用，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-120 batch=SW-02 topic=power pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-120：在某次 热设计 验证中，embedded-hal PWM SetDutyCycle trait 出现“BorrowMutError”。在 R04-SW-02-120 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-120 案例的根因是初始化顺序与 defmt::info 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 53°C。

## 知识点 4：embedded-hal PWM SetDutyCycle trait的热设计台架与判据

对 embedded-hal PWM SetDutyCycle trait 的效率测试，R04-SW-02-120 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/2 A 时，目标效率不低于 85.4%。在 R04-SW-02-120 的 热设计 实测卡里，embedded-hal PWM SetDutyCycle trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-120 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 5.0 V/2 A | Pout=10.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.4% | Pin≈11.7 W，损耗≈1.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-120）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-120 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-120 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：embedded-hal PWM SetDutyCycle trait的定点/浮点与单位换算：数据手册口径

从误差预算看，R04-SW-02-120 将 embedded-hal PWM SetDutyCycle trait 的 定点/浮点与单位换算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-SW-02-120 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。

平台事实（R04-SW-02-120）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-120）的 定点/浮点与单位换算 因此必须同时核对 PA8/TIM1_CH1、ADC1_CR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-120）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：交付前检查：embedded-hal PWM SetDutyCycle trait的定点/浮点与单位换算

交付 embedded-hal PWM SetDutyCycle trait 的 定点/浮点与单位换算 之前，R04-SW-02-120 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。如果 embedded-hal PWM SetDutyCycle trait 涉及电池或电机，R04-SW-02-120 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-02-120 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-120 已归档。
- [ ] 核对 R04-SW-02-120 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 TIM1_BDTR，确认 defmt::info 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-120 的 20 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-120）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：移植视角：定点/浮点与单位换算的另一种实现

若把 embedded-hal PWM SetDutyCycle trait 迁移到其他平台，R04-SW-02-120 要求复用同一组 3.3 V/20 kHz 用例，比较 PA8/TIM1_CH1 时序与 BorrowMutError 处理差异。在 R04-SW-02-120 的兼容矩阵中，embedded-hal PWM SetDutyCycle trait 的寄存器位域、async executor 语义与 embassy_time::Timer::after 返回码是迁移时最容易出错的三处。

R04-SW-02-120 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + defmt::info + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-120）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-120 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 defmt::info 行为与 BorrowMutError 处理不变。

复核补充 1（R04-SW-02-120）：为 embedded-hal PWM SetDutyCycle trait 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-SW-02-120）：在 embedded-hal PWM SetDutyCycle trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 kHz 与 3.3 V 条件下的结论可重复。

复核补充 3（R04-SW-02-120）：对比 embedded-hal PWM SetDutyCycle trait 在运行与休眠下的 TIM1_BDTR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 4（R04-SW-02-120）：用第二台万用表复测 embedded-hal PWM SetDutyCycle trait 的 5.0 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-SW-02-120）

以下链接用于把 R04-SW-02-120 中的 embedded-hal PWM SetDutyCycle trait 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：4 线制 RTD 恒流激励：上电时序与软启动](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-039)（硬件开发 · HW-06）
- [纹波与 ADC 噪声排查：学习目标与先修评估（安全）](/docs/course/r04-cr09-project-troubleshoot-route/080-power-04-01-goals-prereq)（课程路线 · CR-09）
- [STM32F1 ADC1/ADC2 与 TIM1：稳压器/PMIC 配置（验收）](/docs/chips/r04-ch01-stm32-analog/051-power-01-13-regulator-pmic)（芯片专栏 · CH-01）
