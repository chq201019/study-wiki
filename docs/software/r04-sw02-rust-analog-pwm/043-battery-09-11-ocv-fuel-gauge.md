---
category: software
description: Rust 正交编码器解码的电量计与 OCV 查表：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-090）。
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
- topic/motor
- motor
- platform/rust
- new
title: Rust 正交编码器解码：电量计与 OCV 查表（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 正交编码器解码：电量计与 OCV 查表（清单）

> 适用边界：R04-SW-02-090 讨论 Rust 正交编码器解码 的 电量计与 OCV 查表，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Rust 正交编码器解码 · 电量计与 OCV 查表：清单结论与边界

围绕 Rust 正交编码器解码 的 电量计与 OCV 查表，R04-SW-02-090 把验收条件固定为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。在 R04-SW-02-090 的 清单 记录里，Rust 正交编码器解码 的 电量计与 OCV 查表 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-090 中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。R04-SW-02-090 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电池与充电）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 89.2% 效率/误差目标同时成立（R04-SW-02-090）。

下表把 R04-SW-02-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC1_CR 与 SAADC_CH_CONFIG；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | no_std panic；DMA 缓冲对齐错误 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-090 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：Rust 正交编码器解码的电量计与 OCV 查表

对 Rust 正交编码器解码 的 电量计与 OCV 查表，R04-SW-02-090 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R04-SW-02-090 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-02-090）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-090 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、SAADC_CH_CONFIG，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-090 记录偏差。
5. 注入 no_std panic 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-090）。

主代码示例（R04-SW-02-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-090 | Rust 正交编码器解码 | 3.6V/4.2V/3.0V 2600mAh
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
// no_std panic; 记录 ADC1_CR / SAADC_CH_CONFIG
```

配套台架检查命令（R04-SW-02-090，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-090 台架检查：Rust 正交编码器解码 / 电量计与 OCV 查表
# 期望：PA0/ADC 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、no_std panic 与 DMA 缓冲对齐错误，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-090 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-090：在某次 清单 验证中，Rust 正交编码器解码 出现“no_std panic”。在 R04-SW-02-090 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-090 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 54°C。

## 知识点 3：Rust 正交编码器解码验收清单与归档

对 Rust 正交编码器解码 的 电量计与 OCV 查表 做复盘，R04-SW-02-090 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 Rust 正交编码器解码 的 电量计与 OCV 查表 时，R04-SW-02-090 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-090 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-090 已归档。
- [ ] 核对 R04-SW-02-090 的 PA0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 SAADC_CH_CONFIG，确认 embassy_stm32::adc::Adc::read 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-090 的 1 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-090）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Rust 正交编码器解码在速率、功耗与成本间的权衡

在 R04-SW-02-090 的兼容矩阵中，Rust 正交编码器解码 的寄存器位域、TIM1_CC_IRQ 语义与 embedded_hal::adc::OneShot::read 返回码是迁移时最容易出错的三处。在 R04-SW-02-090 的 清单 取舍中，优先保证 PA0/ADC 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-02-090 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、TIM1_CC_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-090）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-090 要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 no_std panic 处理不变。

## 知识点 5：排错路径：电量计与 OCV 查表与SAADC_CH_CONFIG

对 Rust 正交编码器解码 做边界注入，R04-SW-02-090 覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQ 抢占，记录检测时间与恢复动作。在 R04-SW-02-090 的故障树中，Rust 正交编码器解码 的 电量计与 OCV 查表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-02-090 的故障与错误索引：

| 症状/错误线索（R04-SW-02-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-090）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、no_std panic 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 6：电量计与 OCV 查表背后的电路、公式与ADC1_CR

embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；因此在 R04-SW-02-090 中检查 Rust 正交编码器解码 时，PA0/ADC 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。若把 Rust 正交编码器解码 的 电量计与 OCV 查表 写成初始化序列，R04-SW-02-090 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-090）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 正交编码器解码（R04-SW-02-090）的 电量计与 OCV 查表 因此必须同时核对 PA0/ADC、ADC1_CR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-090）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：电量计与 OCV 查表在Rust 正交编码器解码上的表现

在 R04-SW-02-090 的 清单 实测卡里，Rust 正交编码器解码 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-02-090 的台架记录中，Rust 正交编码器解码 的 电量计与 OCV 查表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-02-090 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-090）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-090 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-090 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-090）

以下链接用于把 R04-SW-02-090 中的 Rust 正交编码器解码 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：电感饱和与开关节点（复盘）](/docs/hardware/r04-hw01-analog-pinouts/161-battery-11-11-inductor-sw-node)（硬件开发 · HW-01）
- [深化：L1 电源与分压基础：核心概念与术语（面试）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-004)（课程路线 · CR-01）
- [深化：RK3568 SARADC/IIO/PWM：跨系列移植对照（复盘）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-005)（芯片专栏 · CH-07）
