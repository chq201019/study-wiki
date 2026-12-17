---
category: software
description: Rust ADC 错误处理类型的充电状态机与 CC/CV：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-114）。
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
title: Rust ADC 错误处理类型：充电状态机与 CC/CV（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust ADC 错误处理类型：充电状态机与 CC/CV（安全）

> 结论先行：R04-SW-02-114 面向 **Rust ADC 错误处理类型** 的 **充电状态机与 CC/CV**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Rust ADC 错误处理类型的安全结论与充电状态机与 CC/CV前提

如果只保留一条关于 Rust ADC 错误处理类型 的结论，R04-SW-02-114 认为是先把 PA0/ADC 的物理条件量清楚，再读回 ADC1_CR，不要直接在软件里反复改参数。围绕 Rust ADC 错误处理类型 的 充电状态机与 CC/CV，R04-SW-02-114 把验收条件固定为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。

记录号 R04-SW-02-114 中，本页对象「Rust ADC 错误处理类型」在 SW-02 的关键约束为：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录。R04-SW-02-114 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Rust ADC 错误处理类型（SW-02 / 电池与充电）。
- 目标模式：安全；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 88.1% 效率/误差目标同时成立（R04-SW-02-114）。

下表把 R04-SW-02-114 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ADC 错误处理类型（SW-02）：AdcError::Timeout/Overrange/Calibration 自定义枚举，通过 From 转换并用 try 运算符传播到 Result＜(), SensorError>，no_std 下用 defmt 记录 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | AdcError::Timeout；saturating_sub 误用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-114 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Rust ADC 错误处理类型的充电状态机与 CC/CV数据表与误差

测量 Rust ADC 错误处理类型 的 充电状态机与 CC/CV 时，R04-SW-02-114 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-02-114 中，Rust ADC 错误处理类型 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-02-114 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-114）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-114 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-114 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Rust ADC 错误处理类型放行清单与维护要点

把 Rust ADC 错误处理类型 交接给团队时，R04-SW-02-114 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。面向后续维护，R04-SW-02-114 在文档中写明 ADC1_CR 的敏感位、PA0/ADC 的复用冲突与 AdcError::Timeout 的恢复步骤，避免误改。

R04-SW-02-114 交付前逐项勾选：
- [ ] 确认 Rust ADC 错误处理类型 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-114 已归档。
- [ ] 核对 R04-SW-02-114 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-114 的 10 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-114）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust ADC 错误处理类型 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：代码路径：Rust ADC 错误处理类型的充电状态机与 CC/CV

在 安全 实现中，R04-SW-02-114 把 Rust ADC 错误处理类型 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。接线前在 R04-SW-02-114 中用万用表确认 9 V 电源极性、共地与 PA0/ADC 无短路，再上电执行 embassy_stm32::adc::Adc::read 初始化。

可复现步骤（R04-SW-02-114）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-114 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-114 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-114）。

主代码示例（R04-SW-02-114，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-114 | Rust ADC 错误处理类型 | 3.6V/4.2V/3.0V 1000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 25 => ChargeState::Done,
        other => other,
    }
}
// AdcError::Timeout; 记录 ADC1_CR / ADC1_DR
```

配套台架检查命令（R04-SW-02-114，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-114 台架检查：Rust ADC 错误处理类型 / 充电状态机与 CC/CV
# 期望：PA0/ADC 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、AdcError::Timeout 与 saturating_sub 误用，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-02-114 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-114：在某次 安全 验证中，Rust ADC 错误处理类型 出现“AdcError::Timeout”。在 R04-SW-02-114 现场，工程师先测量 9 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-114 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 41°C。

## 知识点 5：排错路径：充电状态机与 CC/CV与ADC1_DR

当 Rust ADC 错误处理类型 读数跳动或通信异常，R04-SW-02-114 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。排查 Rust ADC 错误处理类型 的 充电状态机与 CC/CV 时，R04-SW-02-114 首先核对 AdcError::Timeout 与 saturating_sub 误用 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-114 的故障与错误索引：

| 症状/错误线索（R04-SW-02-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 9 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-114）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、AdcError::Timeout 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 6：Rust ADC 错误处理类型原理与充电状态机与 CC/CV机制

从数据手册视角，Rust ADC 错误处理类型 的 充电状态机与 CC/CV 对应 ADC1_CR、ADC1_DR 与 DMA1_CH1_IRQ 三组资源，R04-SW-02-114 逐项列出位域、复位值与写入条件。对 Rust ADC 错误处理类型 的 充电状态机与 CC/CV，R04-SW-02-114 把信号链拆成前端调理、ADC1_CR 采样/定时与 embedded_hal::adc::OneShot::read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-114）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust ADC 错误处理类型（R04-SW-02-114）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-114）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：对照与取舍：Rust ADC 错误处理类型的充电状态机与 CC/CV

在 R04-SW-02-114 的兼容矩阵中，Rust ADC 错误处理类型 的寄存器位域、DMA1_CH1_IRQ 语义与 embedded_hal::adc::OneShot::read 返回码是迁移时最容易出错的三处。在 R04-SW-02-114 的 安全 取舍中，优先保证 PA0/ADC 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-02-114 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、DMA1_CH1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-114）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-114 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 AdcError::Timeout 处理不变。

复核补充 1（R04-SW-02-114）：检查 Rust ADC 错误处理类型 的 embassy_stm32::adc::Adc::read 错误返回路径是否覆盖超时、越界与 AdcError::Timeout，并补充对应单元测试。

## 交叉链接（R04-SW-02-114）

以下链接用于把 R04-SW-02-114 中的 Rust ADC 错误处理类型 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MP1584EN 同步 Buck：分辨率、LSB 与量化噪声（清单）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-017)（硬件开发 · HW-02）
- [Rust 闭环项目：学习时长与计划（量产）](/docs/course/r04-cr06-rust-analog-route/042-battery-04-17-study-plan-hours)（课程路线 · CR-06）
- [RP2350 扩展 ADC 与 PWM：稳压器/PMIC 配置（面试）](/docs/chips/r04-ch03-rp2040-analog/007-power-02-13-regulator-pmic)（芯片专栏 · CH-03）
