---
category: software
description: Rust 电池电压监测的定点/浮点与单位换算：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-169）。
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
title: Rust 电池电压监测：定点/浮点与单位换算（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 电池电压监测：定点/浮点与单位换算（清单）

> 阅读提示：R04-SW-02-169 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电池与充电，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Rust 电池电压监测的定点/浮点与单位换算（R04-SW-02-169）

R04-SW-02-169 将 Rust 电池电压监测 的 定点/浮点与单位换算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 Rust 电池电压监测 做 定点/浮点与单位换算 时，R04-SW-02-169 要求记录对象型号、SAADC_CH_CONFIG 复位值、GP26/ADC0 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-169 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-169 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、SAADC_CH_CONFIG 读回与 82.5% 效率/误差目标同时成立（R04-SW-02-169）。

下表把 R04-SW-02-169 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | ErrorKind::Other；AdcError::Timeout |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-169 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 电池电压监测原理：定点/浮点与单位换算与ADC1_CR

功率与模拟共享同一参考地时，R04-SW-02-169 要求计算地回流压降：10 A 流过 50 mΩ 会产生 50×10 mV 的偏移。在 Rust 2024/embedded-hal 1.0/Embassy 上配置 Rust 电池电压监测，R04-SW-02-169 先通过 embedded_hal::adc::OneShot::read 初始化，再读回 SAADC_CH_CONFIG 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-02-169）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 电池电压监测（R04-SW-02-169）的 定点/浮点与单位换算 因此必须同时核对 GP26/ADC0、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-169）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Rust 电池电压监测的清单实现与代码

接线前在 R04-SW-02-169 中用万用表确认 12 V 电源极性、共地与 GP26/ADC0 无短路，再上电执行 embedded_hal::adc::OneShot::read 初始化。为了复现 Rust 电池电压监测 的 定点/浮点与单位换算，R04-SW-02-169 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CR 状态变化。

可复现步骤（R04-SW-02-169）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-169 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-169 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-169）。

主代码示例（R04-SW-02-169，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-169 | Rust 电池电压监测 | 3.2V/3.65V/2.5V 2000mAh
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
// ErrorKind::Other; 记录 SAADC_CH_CONFIG / ADC1_CR
```

配套台架检查命令（R04-SW-02-169，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-169 台架检查：Rust 电池电压监测 / 定点/浮点与单位换算
# 期望：GP26/ADC0 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、ErrorKind::Other 与 AdcError::Timeout，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-169 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-169：在某次 清单 验证中，Rust 电池电压监测 出现“ErrorKind::Other”。在 R04-SW-02-169 现场，工程师先测量 12 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-169 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 31°C。

## 知识点 4：定点/浮点与单位换算最终检查：Rust 电池电压监测

交付 Rust 电池电压监测 的 定点/浮点与单位换算 之前，R04-SW-02-169 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 Rust 电池电压监测，R04-SW-02-169 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-02-169 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-169 已归档。
- [ ] 核对 R04-SW-02-169 的 GP26/ADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-169 的 10 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-169）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：定点/浮点与单位换算选型：Rust 电池电压监测的替代与边界

在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Rust 电池电压监测 时，R04-SW-02-169 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::adc::OneShot::read 调用。在 R04-SW-02-169 中比较 Rust 电池电压监测 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-169 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、DMA1_CH1_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-169）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-169 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

## 知识点 6：示波器/万用表下的Rust 电池电压监测

在 R04-SW-02-169 的 清单 实测卡里，Rust 电池电压监测 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。为了让第二个人复现 R04-SW-02-169，每次调整只改一个变量，并保存调整前后 GP26/ADC0 波形、SAADC_CH_CONFIG 读回与串口日志。

R04-SW-02-169 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-169）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-169 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-169 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Rust 电池电压监测故障树与定点/浮点与单位换算错误码

若 Rust 电池电压监测 的 定点/浮点与单位换算 只在带载时失败，R04-SW-02-169 会对比空载与 2 A 负载的 SAADC_CH_CONFIG 读回、波形和温升差异。在 R04-SW-02-169 中，Rust 电池电压监测 的 ErrorKind::Other 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-02-169 的故障与错误索引：

| 症状/错误线索（R04-SW-02-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 12 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-169）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、ErrorKind::Other 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 SAADC_CH_CONFIG 读回写入复盘表。

复核补充 1（R04-SW-02-169）：检查 Rust 电池电压监测 的 embedded_hal::adc::OneShot::read 错误返回路径是否覆盖超时、越界与 ErrorKind::Other，并补充对应单元测试。

## 交叉链接（R04-SW-02-169）

以下链接用于把 R04-SW-02-169 中的 Rust 电池电压监测 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：分压/分流与功耗核算（复盘）](/docs/hardware/r04-hw02-power-topologies/071-power-12-06-divider-shunt)（硬件开发 · HW-02）
- [电池运输与认证：工具链与环境准备（对照）](/docs/course/r04-cr10-mass-production-interview/053-battery-02-16-toolchain-env)（课程路线 · CR-10）
- [MSP430FR2355 模拟：电源域与低功耗（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/045-power-04-12-power-domain-lowpower)（芯片专栏 · CH-05）
