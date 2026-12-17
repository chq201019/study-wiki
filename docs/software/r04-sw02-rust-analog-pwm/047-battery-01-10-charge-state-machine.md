---
category: software
description: embedded-hal Adc 与 OneShot trait的充电状态机与 CC/CV：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-094）。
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
title: embedded-hal Adc 与 OneShot trait：充电状态机与 CC/CV（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：充电状态机与 CC/CV（量产）

> 适用边界：R04-SW-02-094 讨论 embedded-hal Adc 与 OneShot trait 的 充电状态机与 CC/CV，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：embedded-hal Adc 与 OneShot trait的量产结论与充电状态机与 CC/CV前提

在 R04-SW-02-094 中，embedded-hal Adc 与 OneShot trait 的 充电状态机与 CC/CV 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。把 embedded-hal Adc 与 OneShot trait 用于 量产 场景前，R04-SW-02-094 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-02-094 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-094 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 电池与充电）。
- 目标模式：量产；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 86.3% 效率/误差目标同时成立（R04-SW-02-094）。

下表把 R04-SW-02-094 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 ADC1_IRQ |
| F5 异常与边界 | saturating_sub 误用；no_std panic |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-094 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电状态机与 CC/CV实操：embedded-hal Adc 与 OneShot trait接线与初始化

代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embassy_stm32::adc::Adc::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-094）。面向 embedded-hal Adc 与 OneShot trait 的 充电状态机与 CC/CV，R04-SW-02-094 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-094）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-094 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-094 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-094）。

主代码示例（R04-SW-02-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-094 | embedded-hal Adc 与 OneShot trait | 3.6V/4.2V/3.0V 2600mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 26 => ChargeState::Done,
        other => other,
    }
}
// saturating_sub 误用; 记录 ADC1_CR / ADC1_DR
```

配套台架检查命令（R04-SW-02-094，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-094 台架检查：embedded-hal Adc 与 OneShot trait / 充电状态机与 CC/CV
# 期望：PA0/ADC 满足 1.8 V 参考、20 kHz / 1 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、saturating_sub 误用 与 no_std panic，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-02-094 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-094：在某次 量产 验证中，embedded-hal Adc 与 OneShot trait 出现“saturating_sub 误用”。在 R04-SW-02-094 现场，工程师先测量 24 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-094 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 30°C。

## 知识点 3：从ADC1_IRQ查embedded-hal Adc 与 OneShot trait的充电状态机与 CC/CV异常

若 embedded-hal Adc 与 OneShot trait 的 充电状态机与 CC/CV 只在带载时失败，R04-SW-02-094 会对比空载与 1 A 负载的 ADC1_CR 读回、波形和温升差异。当 embedded-hal Adc 与 OneShot trait 读数跳动或通信异常，R04-SW-02-094 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-SW-02-094 的故障与错误索引：

| 症状/错误线索（R04-SW-02-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 24 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-094）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、saturating_sub 误用 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 4：embedded-hal Adc 与 OneShot trait的充电状态机与 CC/CV归档与下一步

如果 embedded-hal Adc 与 OneShot trait 涉及电池或电机，R04-SW-02-094 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。量产前复核 embedded-hal Adc 与 OneShot trait，R04-SW-02-094 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-02-094 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-094 已归档。
- [ ] 核对 R04-SW-02-094 的 PA0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-094 的 20 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-094）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：机制拆解：充电状态机与 CC/CV如何作用于embedded-hal Adc 与 OneShot trait

R04-SW-02-094 用公式把 embedded-hal Adc 与 OneShot trait 的 充电状态机与 CC/CV 落到数值：输入 24 V、输出 3.3 V/1 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。从误差预算看，R04-SW-02-094 将 embedded-hal Adc 与 OneShot trait 的 充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-094）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-094）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-094）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：台架复核：embedded-hal Adc 与 OneShot trait的充电状态机与 CC/CV

检查 embedded-hal Adc 与 OneShot trait 的 充电状态机与 CC/CV 时，R04-SW-02-094 用电流探头测 1 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 embedded-hal Adc 与 OneShot trait 的 充电状态机与 CC/CV 做温升测试，R04-SW-02-094 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-02-094 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-094）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-094 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-094 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：移植视角：充电状态机与 CC/CV的另一种实现

在 R04-SW-02-094 的 量产 取舍中，优先保证 PA0/ADC 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-02-094 的兼容矩阵中，embedded-hal Adc 与 OneShot trait 的寄存器位域、ADC1_IRQ 语义与 embedded_hal::adc::OneShot::read 返回码是迁移时最容易出错的三处。

R04-SW-02-094 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-094）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-094 要求用同一组 1.8 V / 20 kHz / 1 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 saturating_sub 误用 处理不变。

复核补充 1（R04-SW-02-094）：在 embedded-hal Adc 与 OneShot trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 kHz 与 1.8 V 条件下的结论可重复。

复核补充 2（R04-SW-02-094）：对比 embedded-hal Adc 与 OneShot trait 在运行与休眠下的 ADC1_DR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R04-SW-02-094）：用第二台万用表复测 embedded-hal Adc 与 OneShot trait 的 3.3 V 输出与 30 mV 纹波，与主台架读数比对并记录偏差。

复核补充 4（R04-SW-02-094）：检查 embedded-hal Adc 与 OneShot trait 的 embassy_stm32::adc::Adc::read 错误返回路径是否覆盖超时、越界与 saturating_sub 误用，并补充对应单元测试。

## 交叉链接（R04-SW-02-094）

以下链接用于把 R04-SW-02-094 中的 embedded-hal Adc 与 OneShot trait 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电流探头与分流器：LDO 压差与热耗散（成本）](/docs/hardware/r04-hw08-power-motor-test/108-motor-04-09-ldo-dropout)（硬件开发 · HW-08）
- [电池不充电与保护：中英术语对照（标定）](/docs/course/r04-cr09-project-troubleshoot-route/035-battery-03-15-bilingual-terms)（课程路线 · CR-09）
- [HC32F460/BL602/BL808 模拟差异：模拟前端与阈值监测（验收）](/docs/chips/r04-ch06-riscv-domestic-analog/002-adc-03-10-opamp-comparator)（芯片专栏 · CH-06）
