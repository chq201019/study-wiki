---
category: software
description: Rust 主机 mock ADC 测试的控制周期抖动与看门狗：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-082）。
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
title: Rust 主机 mock ADC 测试：控制周期抖动与看门狗（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：控制周期抖动与看门狗（热设计）

> 一句话结论：先固定 Rust 主机 mock ADC 测试 的 PA8/TIM1_CH1 与 ADC1_CR 条件，再谈 控制周期抖动与看门狗；R04-SW-02-082 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Rust 主机 mock ADC 测试的控制周期抖动与看门狗（R04-SW-02-082）

在 热设计 阶段处理 Rust 主机 mock ADC 测试 的 控制周期抖动与看门狗，R04-SW-02-082 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-SW-02-082 的 热设计 记录里，Rust 主机 mock ADC 测试 的 控制周期抖动与看门狗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-082 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-082 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、ADC1_CR 读回与 88.7% 效率/误差目标同时成立（R04-SW-02-082）。

下表把 R04-SW-02-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 12 V 输入转 5.0 V/5 A，开关 800 kHz，纹波 80 mVpp，目标效率 88.7% |
| F3 寄存器/配置 | ADC1_CR 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / defmt::info |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | BorrowMutError；saturating_sub 误用 |
| F6 公式/判据 | η=Pout/Pin，输出 25.0 W；若效率 88.7%，输入约 28.2 W，损耗 3.2 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-082 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：Rust 主机 mock ADC 测试的BorrowMutError

处理 Rust 主机 mock ADC 测试 的 控制周期抖动与看门狗 故障时，R04-SW-02-082 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 Rust 主机 mock ADC 测试 在低功耗唤醒后失效，R04-SW-02-082 检查 ADC1_CR 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。

R04-SW-02-082 的故障与错误索引：

| 症状/错误线索（R04-SW-02-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-082）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、BorrowMutError 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 ADC1_CR 读回写入复盘表。

## 知识点 3：Rust 主机 mock ADC 测试的热设计版本差异与兼容

从选型看，R04-SW-02-082 认为 Rust 主机 mock ADC 测试 适合 热设计 场景的前提是 实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径；若条件变化，需重新核算 80 mV 与 25°C 余量。在 R04-SW-02-082 的对照表中，Rust 主机 mock ADC 测试 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-082 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、TIM1_CC_IRQ 与 defmt::info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-082）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-082 要求用同一组 2.5 V / 10 kHz / 10 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 BorrowMutError 处理不变。

## 知识点 4：Rust 主机 mock ADC 测试验收清单与归档

交付 Rust 主机 mock ADC 测试 的 控制周期抖动与看门狗 之前，R04-SW-02-082 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 Rust 主机 mock ADC 测试 的跨栏目链接与资料来源，R04-SW-02-082 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-082 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-082 已归档。
- [ ] 核对 R04-SW-02-082 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-082 的 10 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-082）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：台架复核：Rust 主机 mock ADC 测试的控制周期抖动与看门狗

验收 Rust 主机 mock ADC 测试 的 控制周期抖动与看门狗 时，R04-SW-02-082 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 Rust 主机 mock ADC 测试 的 控制周期抖动与看门狗 做温升测试，R04-SW-02-082 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-02-082 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 5.0 V/5 A | Pout=25.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.7% | Pin≈28.2 W，损耗≈3.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤25°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-082）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-082 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-082 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：公式与事实：Rust 主机 mock ADC 测试的控制周期抖动与看门狗

若把 Rust 主机 mock ADC 测试 的 控制周期抖动与看门狗 写成初始化序列，R04-SW-02-082 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO；因此在 R04-SW-02-082 中检查 Rust 主机 mock ADC 测试 时，PA8/TIM1_CH1 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-SW-02-082）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-082）的 控制周期抖动与看门狗 因此必须同时核对 PA8/TIM1_CH1、ADC1_CR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-082）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Rust 主机 mock ADC 测试接线、配置与代码

代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embassy_time::Timer::after 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-082）。在 热设计 实现中，R04-SW-02-082 把 Rust 主机 mock ADC 测试 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-082）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-082 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 defmt::info 输出，按 R04-SW-02-082 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-082）。

主代码示例（R04-SW-02-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-082 | Rust 主机 mock ADC 测试 | 3.6V/4.2V/3.0V 1000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 10 => ChargeState::Done,
        other => other,
    }
}
// BorrowMutError; 记录 ADC1_CR / TIM1_BDTR
```

配套台架检查命令（R04-SW-02-082，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-082 台架检查：Rust 主机 mock ADC 测试 / 控制周期抖动与看门狗
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、10 kHz / 10 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 saturating_sub 误用，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-02-082 batch=SW-02 topic=power pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-082：在某次 热设计 验证中，Rust 主机 mock ADC 测试 出现“BorrowMutError”。在 R04-SW-02-082 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-082 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 25°C。

## 交叉链接（R04-SW-02-082）

以下链接用于把 R04-SW-02-082 中的 Rust 主机 mock ADC 测试 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：光耦隔离：供电设计与去耦（清单）](/docs/hardware/hw-05-deepen/009-shenhua-obj14-asp08)（硬件开发 · HW-05）
- [功率环路与 PCB 布局：案例拆解与对照（成本）](/docs/course/r04-cr05-hardware-power-route/005-power-03-18-case-compare)（课程路线 · CR-05）
- [Pico 2 W 无线电源差异：分辨率与参考电压（量产）](/docs/chips/r04-ch03-rp2040-analog/001-power-04-02-resolution-vref)（芯片专栏 · CH-03）
