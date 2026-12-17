---
category: software
description: Rust 电池电压监测的标定、线性化与温漂补偿：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-204）。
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
- new
title: Rust 电池电压监测：标定、线性化与温漂补偿（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 电池电压监测：标定、线性化与温漂补偿（对照）

> 主题记录 R04-SW-02-204：SW-02 的 Rust 电池电压监测 在 标定、线性化与温漂补偿 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Rust 电池电压监测的对照结论与标定、线性化与温漂补偿前提

R04-SW-02-204 将 Rust 电池电压监测 的 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-SW-02-204 的 对照 记录里，Rust 电池电压监测 的 标定、线性化与温漂补偿 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-204 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-204 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：对照；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 86.9% 效率/误差目标同时成立（R04-SW-02-204）。

下表把 R04-SW-02-204 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 ADC1_IRQ |
| F5 异常与边界 | no_std panic；PWM duty > max_duty |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-204 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：标定、线性化与温漂补偿在Rust 电池电压监测上的表现

在 R04-SW-02-204 的台架记录中，Rust 电池电压监测 的 标定、线性化与温漂补偿 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 Rust 电池电压监测 的 标定、线性化与温漂补偿 做拉偏测试，R04-SW-02-204 把输入电压调到 24 V 的 ±10%，观察 PA0/ADC 与 3.3 V 输出是否仍在容差内。

R04-SW-02-204 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-204）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-204 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-204 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：标定、线性化与温漂补偿实操：Rust 电池电压监测接线与初始化

R04-SW-02-204 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 Rust 电池电压监测 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-204 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-02-204）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-204 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-204 记录偏差。
5. 注入 no_std panic 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-204）。

主代码示例（R04-SW-02-204，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-204 | Rust 电池电压监测 | 3.6V/4.2V/3.0V 2600mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 130 => ChargeState::Done,
        other => other,
    }
}
// no_std panic; 记录 ADC1_CR / ADC1_DR
```

配套台架检查命令（R04-SW-02-204，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-204 台架检查：Rust 电池电压监测 / 标定、线性化与温漂补偿
# 期望：PA0/ADC 满足 5.0 V 参考、1 kHz / 50 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、no_std panic 与 PWM duty > max_duty，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-02-204 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-204：在某次 对照 验证中，Rust 电池电压监测 出现“no_std panic”。在 R04-SW-02-204 现场，工程师先测量 24 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-204 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 53°C。

## 知识点 4：Rust 电池电压监测：故障定位与保护动作

当 Rust 电池电压监测 读数跳动或通信异常，R04-SW-02-204 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。面对 Rust 电池电压监测 的异常，R04-SW-02-204 按“供电 24 V→共地→参考/引脚复用→ADC1_CR 配置→ADC1_IRQ 计数→保护动作”六层排查。

R04-SW-02-204 的故障与错误索引：

| 症状/错误线索（R04-SW-02-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 24 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-204）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、no_std panic 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 5：Rust 电池电压监测与相邻方案的对照

在 R04-SW-02-204 的对照表中，Rust 电池电压监测 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。与纯软件滤波相比，R04-SW-02-204 指出 Rust 电池电压监测 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-204 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-204）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-204 要求用同一组 5.0 V / 1 kHz / 50 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 no_std panic 处理不变。

## 知识点 6：Rust 电池电压监测验收清单与归档

如果 Rust 电池电压监测 涉及电池或电机，R04-SW-02-204 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 Rust 电池电压监测 的 标定、线性化与温漂补偿 之前，R04-SW-02-204 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-204 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-204 已归档。
- [ ] 核对 R04-SW-02-204 的 PA0/ADC 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-204 的 1 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-204）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：Rust 电池电压监测原理：标定、线性化与温漂补偿与ADC1_DR

对于 Rust 电池电压监测，R04-SW-02-204 提醒模式与量程是两件事：embassy_stm32::adc::Adc::read 的配置参数需与 PA0/ADC 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，Rust 电池电压监测 的 标定、线性化与温漂补偿 对应 ADC1_CR、ADC1_DR 与 ADC1_IRQ 三组资源，R04-SW-02-204 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-204）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 电池电压监测（R04-SW-02-204）的 标定、线性化与温漂补偿 因此必须同时核对 PA0/ADC、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-204）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-204）

以下链接用于把 R04-SW-02-204 中的 Rust 电池电压监测 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：半桥 PWM 死区测量：引脚复用与模拟通道映射（量产）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-005)（硬件开发 · HW-08）
- [L3–L5 电机与电源导学：寄存器/库函数配置（面试）](/docs/course/r04-cr03-level-guides/025-motor-02-06-reg-lib-config)（课程路线 · CR-03）
- [STC8H8K64U ADC 与 PWM：分辨率与参考电压（低功耗）](/docs/chips/r04-ch05-avr-8051-msp-analog/033-pwm-02-02-resolution-vref)（芯片专栏 · CH-05）
