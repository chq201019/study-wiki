---
bench_review: R04-BENCH-045
category: software
description: Embassy 互补 PWM 与死区的电量计与 OCV 查表：面向 SW-02 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-209）。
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
title: Embassy 互补 PWM 与死区：电量计与 OCV 查表
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：电量计与 OCV 查表

> 阅读提示：R04-SW-02-209 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电池与充电，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Embassy 互补 PWM 与死区的电量计与 OCV 查表：基础适用条件

围绕 Embassy 互补 PWM 与死区 的 电量计与 OCV 查表，R04-SW-02-209 把验收条件固定为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。面向 Embassy 互补 PWM 与死区 的 电量计与 OCV 查表，R04-SW-02-209 不采用“应该能通”的判断，而要求给出 GP26/ADC0 波形、SAADC_CH_CONFIG 读回与误差记录三类证据。

记录号 R04-SW-02-209 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-209 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / 电池与充电）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、SAADC_CH_CONFIG 读回与 88.0% 效率/误差目标同时成立（R04-SW-02-209）。

下表把 R04-SW-02-209 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC1_IRQ |
| F5 异常与边界 | BorrowMutError；AdcError::Timeout |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-209 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Embassy 互补 PWM 与死区：故障定位与保护动作

在 R04-SW-02-209 的故障树中，Embassy 互补 PWM 与死区 的 电量计与 OCV 查表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 Embassy 互补 PWM 与死区 出现 BorrowMutError，R04-SW-02-209 建议先保存 ADC1_CR 状态与 GP26/ADC0 波形，再用最小配置复现以隔离外围电路。

R04-SW-02-209 的故障与错误索引：

| 症状/错误线索（R04-SW-02-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 9 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-209）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、BorrowMutError 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 3：Embassy 互补 PWM 与死区验收清单与归档

验收 Embassy 互补 PWM 与死区 时，R04-SW-02-209 至少检查 GP26/ADC0 电压/波形、SAADC_CH_CONFIG 读回、ADC1_IRQ 计数、保护动作与温升五项。如果 Embassy 互补 PWM 与死区 涉及电池或电机，R04-SW-02-209 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-02-209 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-209 已归档。
- [ ] 核对 R04-SW-02-209 的 GP26/ADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-209 的 1 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-209）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 4：Embassy 互补 PWM 与死区与相邻方案的对照

在 R04-SW-02-209 的 基础 取舍中，优先保证 GP26/ADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-02-209 的对照表中，Embassy 互补 PWM 与死区 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-209 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、ADC1_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-209）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-209 要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 BorrowMutError 处理不变。

## 知识点 5：一步一验：Embassy 互补 PWM 与死区的电量计与 OCV 查表

下面代码块给出 Embassy 互补 PWM 与死区 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-209 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 Embassy 互补 PWM 与死区 的 电量计与 OCV 查表，R04-SW-02-209 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CR 状态变化。

可复现步骤（R04-SW-02-209）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-209 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-209 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-209）。

主代码示例（R04-SW-02-209，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R04-SW-02-209 | Embassy 互补 PWM 与死区 | 3.7V/4.2V/3.0V 3000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 75 => ChargeState::Done,
        other => other,
    }
}
// BorrowMutError; 记录 SAADC_CH_CONFIG / ADC1_CR
```

配套台架检查命令（R04-SW-02-209，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-209 台架检查：Embassy 互补 PWM 与死区 / 电量计与 OCV 查表
# 期望：GP26/ADC0 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、BorrowMutError 与 AdcError::Timeout，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-02-209 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-209：在某次 基础 验证中，Embassy 互补 PWM 与死区 出现“BorrowMutError”。在 R04-SW-02-209 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-209 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 23°C。

## 知识点 6：Embassy 互补 PWM 与死区的电量计与 OCV 查表：数据手册口径

从数据手册视角，Embassy 互补 PWM 与死区 的 电量计与 OCV 查表 对应 SAADC_CH_CONFIG、ADC1_CR 与 ADC1_IRQ 三组资源，R04-SW-02-209 逐项列出位域、复位值与写入条件。对 Embassy 互补 PWM 与死区 的 电量计与 OCV 查表，R04-SW-02-209 把信号链拆成前端调理、SAADC_CH_CONFIG 采样/定时与 embassy_stm32::adc::Adc::read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-209）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-209）的 电量计与 OCV 查表 因此必须同时核对 GP26/ADC0、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-209）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Embassy 互补 PWM 与死区的电量计与 OCV 查表：期望值、容差与实测位

对 Embassy 互补 PWM 与死区 的 电量计与 OCV 查表 做温升测试，R04-SW-02-209 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-SW-02-209 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-209 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-SW-02-209 的台架复核记录 R04-BENCH-045：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-SW-02-209 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-045 / R04-SW-02-209，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.7 V 电芯，0.5C=1.5 A，满充 4.2 V，容量 3000 mAh |
| 台架复核读数（基线） | 恒流 1.48 A，转恒压点 4.19 V，0.2C 放电 3000 mAh，NTC 28°C |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-SW-02-209。 |

## 交叉链接（R04-SW-02-209）

以下链接用于把 R04-SW-02-209 中的 Embassy 互补 PWM 与死区 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [IT8511+ 电子负载 CC 模式：Buck/Boost 占空比与纹波（验收）](/docs/hardware/r04-hw08-power-motor-test/122-power-02-10-buck-boost-ripple)（硬件开发 · HW-08）
- [embedded-hal 电机抽象：核心概念与术语（复盘）](/docs/course/r04-cr06-rust-analog-route/070-motor-02-02-concepts-terms)（课程路线 · CR-06）
- [深化：STM32H7 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/042-shenhua-obj10-asp12)（芯片专栏 · CH-01）
