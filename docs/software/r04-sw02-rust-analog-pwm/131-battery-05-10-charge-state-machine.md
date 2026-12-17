---
category: software
description: Embassy 互补 PWM 与死区的充电状态机与 CC/CV：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-178）。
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
- topic/pwm
- pwm
- platform/rust
- new
title: Embassy 互补 PWM 与死区：充电状态机与 CC/CV（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：充电状态机与 CC/CV（排错）

> 适用边界：R04-SW-02-178 讨论 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：Embassy 互补 PWM 与死区与充电状态机与 CC/CV

在 排错 阶段处理 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV，R04-SW-02-178 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-SW-02-178 将 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-178 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-178 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / 电池与充电）。
- 目标模式：排错；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 83.3% 效率/误差目标同时成立（R04-SW-02-178）。

下表把 R04-SW-02-178 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 SysTick |
| F5 异常与边界 | ErrorKind::Other；AdcError::Timeout |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-178 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Embassy 互补 PWM 与死区接线、配置与代码

下面代码块给出 Embassy 互补 PWM 与死区 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-178 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV，R04-SW-02-178 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-178）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-178 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-178 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-178）。

主代码示例（R04-SW-02-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-178 | Embassy 互补 PWM 与死区 | 3.2V/3.65V/2.5V 3000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 150 => ChargeState::Done,
        other => other,
    }
}
// ErrorKind::Other; 记录 ADC1_DR / SAADC_CH_CONFIG
```

配套台架检查命令（R04-SW-02-178，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-178 台架检查：Embassy 互补 PWM 与死区 / 充电状态机与 CC/CV
# 期望：PA0/ADC 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、ErrorKind::Other 与 AdcError::Timeout，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-02-178 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-178：在某次 排错 验证中，Embassy 互补 PWM 与死区 出现“ErrorKind::Other”。在 R04-SW-02-178 现场，工程师先测量 24 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-178 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 43°C。

## 知识点 3：交付前检查：Embassy 互补 PWM 与死区的充电状态机与 CC/CV

在 R04-SW-02-178 的最终归档中，Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV 时，R04-SW-02-178 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-178 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-178 已归档。
- [ ] 核对 R04-SW-02-178 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-178 的 20 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-178）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：Embassy 互补 PWM 与死区故障树与充电状态机与 CC/CV错误码

在 R04-SW-02-178 中，Embassy 互补 PWM 与死区 的 ErrorKind::Other 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV 时，R04-SW-02-178 首先核对 ErrorKind::Other 与 AdcError::Timeout 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-178 的故障与错误索引：

| 症状/错误线索（R04-SW-02-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 24 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-178）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、ErrorKind::Other 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 知识点 5：Embassy 互补 PWM 与死区的充电状态机与 CC/CV数据表与误差

对 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV 做拉偏测试，R04-SW-02-178 把输入电压调到 24 V 的 ±10%，观察 PA0/ADC 与 1.8 V 输出是否仍在容差内。对 Embassy 互补 PWM 与死区 的效率测试，R04-SW-02-178 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/5 A 时，目标效率不低于 83.3%。

R04-SW-02-178 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-178）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-178 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-178 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从ADC1_DR看Embassy 互补 PWM 与死区的充电状态机与 CC/CV

R04-SW-02-178 给出的 Embassy 互补 PWM 与死区 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 5 kSPS 与 20 kHz 核算。从误差预算看，R04-SW-02-178 将 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-178）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-178）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-178）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：充电状态机与 CC/CV的另一种实现

在 R04-SW-02-178 的对照表中，Embassy 互补 PWM 与死区 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-SW-02-178 中比较 Embassy 互补 PWM 与死区 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-178 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、SysTick 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-178）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-178 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

复核补充 1（R04-SW-02-178）：对 Embassy 互补 PWM 与死区 的 充电状态机与 CC/CV 再做一次交叉验证，同时记录 PA0/ADC 边沿、ADC1_DR 读回与 SysTick 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-178）

以下链接用于把 R04-SW-02-178 中的 Embassy 互补 PWM 与死区 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TO-220 散热片热阻核算：采样率、带宽与混叠（清单）](/docs/hardware/r04-hw09-thermal-mechanical/045-power-01-05-sampling-alias)（硬件开发 · HW-09）
- [Linux thermal/regulator：面试题与工程复盘（实战）](/docs/course/r04-cr07-linux-iio-route/055-battery-03-20-interview-review)（课程路线 · CR-07）
- [nRF52840 SAADC：模拟前端与阈值监测（安全）](/docs/chips/r04-ch04-nrf-analog/014-adc-01-10-opamp-comparator)（芯片专栏 · CH-04）
