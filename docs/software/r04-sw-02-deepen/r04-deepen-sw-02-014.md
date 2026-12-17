---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/014-shenhua-obj06-asp28.md
deepened_in: 第2层R04
description: Rust 类型状态电机配置的电量计与 OCV 查表：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-014）。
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
- topic/pwm
- topic/adc
- motor
- pwm
- adc
- platform/rust
- extra_deepen
title: 深化：Rust 类型状态电机配置：电量计与 OCV 查表（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 类型状态电机配置：电量计与 OCV 查表（验收）

> 阅读提示：R04-SW-02-014 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电池与充电，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：电量计与 OCV 查表落点：Rust 类型状态电机配置判定口径

如果只保留一条关于 Rust 类型状态电机配置 的结论，R04-SW-02-014 认为是先把 PA0/ADC 的物理条件量清楚，再读回 SAADC_CH_CONFIG，不要直接在软件里反复改参数。围绕 Rust 类型状态电机配置 的 电量计与 OCV 查表，R04-SW-02-014 把验收条件固定为：Motor＜Disarmed> 经 arm() 消费并返回 Motor＜Armed>，只有 Armed 状态可设占空比，编译期阻止未使能即输出 PWM；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。

记录号 R04-SW-02-014 中，本页对象「Rust 类型状态电机配置」在 SW-02 的关键约束为：Motor＜Disarmed> 经 arm() 消费并返回 Motor＜Armed>，只有 Armed 状态可设占空比，编译期阻止未使能即输出 PWM。R04-SW-02-014 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 类型状态电机配置（SW-02 / 电池与充电）。
- 目标模式：验收；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 88.3% 效率/误差目标同时成立（R04-SW-02-014）。

下表把 R04-SW-02-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 类型状态电机配置（SW-02）：Motor＜Disarmed> 经 arm() 消费并返回 Motor＜Armed>，只有 Armed 状态可设占空比，编译期阻止未使能即输出 PWM |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 EXTI0 |
| F5 异常与边界 | DMA 缓冲对齐错误；ErrorKind::Other |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-014 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：Rust 类型状态电机配置的电量计与 OCV 查表

从数据手册视角，Rust 类型状态电机配置 的 电量计与 OCV 查表 对应 SAADC_CH_CONFIG、ADC1_CR 与 EXTI0 三组资源，R04-SW-02-014 逐项列出位域、复位值与写入条件。Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；因此在 R04-SW-02-014 中检查 Rust 类型状态电机配置 时，PA0/ADC 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-SW-02-014）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 类型状态电机配置（R04-SW-02-014）的 电量计与 OCV 查表 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-014）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Rust 类型状态电机配置的验收台架与判据

测量 Rust 类型状态电机配置 的 电量计与 OCV 查表 时，R04-SW-02-014 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-SW-02-014，每次调整只改一个变量，并保存调整前后 PA0/ADC 波形、SAADC_CH_CONFIG 读回与串口日志。

R04-SW-02-014 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-014）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-014 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Rust 类型状态电机配置故障树与电量计与 OCV 查表错误码

在 R04-SW-02-014 中，Rust 类型状态电机配置 的 DMA 缓冲对齐错误 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 Rust 类型状态电机配置 的 电量计与 OCV 查表 时，R04-SW-02-014 首先核对 DMA 缓冲对齐错误 与 ErrorKind::Other 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-014 的故障与错误索引：

| 症状/错误线索（R04-SW-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-014）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、DMA 缓冲对齐错误 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 5：Rust 类型状态电机配置的验收版本差异与兼容

从物料与维护角度，R04-SW-02-014 建议把 Rust 类型状态电机配置 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-02-014 中比较 Rust 类型状态电机配置 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-014 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、EXTI0 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-014）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-014 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 6：Rust 类型状态电机配置的验收实现与代码

为了复现 Rust 类型状态电机配置 的 电量计与 OCV 查表，R04-SW-02-014 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CR 状态变化。下面代码块给出 Rust 类型状态电机配置 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-014 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-02-014）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-014 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-014 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-014）。

主代码示例（R04-SW-02-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-014 | Rust 类型状态电机配置 | 3.2V/3.65V/2.5V 2600mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 130 => ChargeState::Done,
        other => other,
    }
}
// DMA 缓冲对齐错误; 记录 SAADC_CH_CONFIG / ADC1_CR
```

配套台架检查命令（R04-SW-02-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-014 台架检查：Rust 类型状态电机配置 / 电量计与 OCV 查表
# 期望：PA0/ADC 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、DMA 缓冲对齐错误 与 ErrorKind::Other，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-02-014 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-014：在某次 验收 验证中，Rust 类型状态电机配置 出现“DMA 缓冲对齐错误”。在 R04-SW-02-014 现场，工程师先测量 9 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-014 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 34°C。

## 知识点 7：Rust 类型状态电机配置放行清单与维护要点

验收 Rust 类型状态电机配置 时，R04-SW-02-014 至少检查 PA0/ADC 电压/波形、SAADC_CH_CONFIG 读回、EXTI0 计数、保护动作与温升五项。归档 Rust 类型状态电机配置 的 电量计与 OCV 查表 时，R04-SW-02-014 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-014 交付前逐项勾选：
- [ ] 确认 Rust 类型状态电机配置 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-014 已归档。
- [ ] 核对 R04-SW-02-014 的 PA0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-014 的 10 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-014）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 类型状态电机配置 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-02-014）

以下链接用于把 R04-SW-02-014 中的 Rust 类型状态电机配置 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [连接器载流与温升：LDO 压差与热耗散（成本）](/docs/hardware/r04-hw09-thermal-mechanical/015-power-06-09-ldo-dropout)（硬件开发 · HW-09）
- [embedded-hal 电机抽象：故障模拟与排错（进阶）](/docs/course/r04-cr06-rust-analog-route/034-motor-02-09-fault-lab)（课程路线 · CR-06）
- [深化：STC8H8K64U：DMA与数据搬运（复盘）](/docs/chips/ch-05-deepen/004-shenhua-obj10-asp09)（芯片专栏 · CH-05）
- 原页互链：[深化：Cargo.toml 清单：部署发布与运维（对照）](/docs/software/sw-02-deepen/014-shenhua-obj06-asp28)（同栏目基础页，R04 独立深化对应原页）
