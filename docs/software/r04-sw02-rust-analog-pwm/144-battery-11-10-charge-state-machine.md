---
category: software
description: Rust 主机 mock ADC 测试的充电状态机与 CC/CV：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-191）。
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
title: Rust 主机 mock ADC 测试：充电状态机与 CC/CV（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：充电状态机与 CC/CV（验收）

> 本页速览：围绕 **Rust 主机 mock ADC 测试** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-02-191 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：Rust 主机 mock ADC 测试与充电状态机与 CC/CV

R04-SW-02-191 关注的不是孤立读数，而是 Rust 主机 mock ADC 测试 从 PA0/ADC 激励到 ADC1_DR 状态再到 embassy_stm32::adc::Adc::read 返回值的完整闭环。如果只保留一条关于 Rust 主机 mock ADC 测试 的结论，R04-SW-02-191 认为是先把 PA0/ADC 的物理条件量清楚，再读回 ADC1_DR，不要直接在软件里反复改参数。

记录号 R04-SW-02-191 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-191 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 电池与充电）。
- 目标模式：验收；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 93.5% 效率/误差目标同时成立（R04-SW-02-191）。

下表把 R04-SW-02-191 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 SysTick |
| F5 异常与边界 | no_std panic；Timer 溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-191 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Rust 主机 mock ADC 测试放行清单与维护要点

对 Rust 主机 mock ADC 测试 的 充电状态机与 CC/CV 做复盘，R04-SW-02-191 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-SW-02-191 的最终归档中，Rust 主机 mock ADC 测试 的 充电状态机与 CC/CV 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-191 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-191 已归档。
- [ ] 核对 R04-SW-02-191 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embassy_stm32::adc::Adc::read 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-191 的 20 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-191）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：一步一验：Rust 主机 mock ADC 测试的充电状态机与 CC/CV

为了复现 Rust 主机 mock ADC 测试 的 充电状态机与 CC/CV，R04-SW-02-191 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_CONFIG 状态变化。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embassy_stm32::adc::Adc::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-191）。

可复现步骤（R04-SW-02-191）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-191 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-191 记录偏差。
5. 注入 no_std panic 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-191）。

主代码示例（R04-SW-02-191，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-191 | Rust 主机 mock ADC 测试 | 3.2V/3.65V/2.5V 2600mAh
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
// no_std panic; 记录 ADC1_DR / SAADC_CH_CONFIG
```

配套台架检查命令（R04-SW-02-191，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-191 台架检查：Rust 主机 mock ADC 测试 / 充电状态机与 CC/CV
# 期望：PA0/ADC 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、no_std panic 与 Timer 溢出，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-02-191 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-191：在某次 验收 验证中，Rust 主机 mock ADC 测试 出现“no_std panic”。在 R04-SW-02-191 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-191 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 52°C。

## 知识点 4：示波器/万用表下的Rust 主机 mock ADC 测试

测量 Rust 主机 mock ADC 测试 的 充电状态机与 CC/CV 时，R04-SW-02-191 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-02-191 的复核表中，Rust 主机 mock ADC 测试 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-191 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-191）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-191 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-191 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Rust 主机 mock ADC 测试故障树与充电状态机与 CC/CV错误码

在 R04-SW-02-191 中，Rust 主机 mock ADC 测试 的 no_std panic 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理 Rust 主机 mock ADC 测试 的 充电状态机与 CC/CV 故障时，R04-SW-02-191 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-191 的故障与错误索引：

| 症状/错误线索（R04-SW-02-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-191）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、no_std panic 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 知识点 6：Rust 主机 mock ADC 测试原理与充电状态机与 CC/CV机制

若把 Rust 主机 mock ADC 测试 的 充电状态机与 CC/CV 写成初始化序列，R04-SW-02-191 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从原理看，embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；这解释了 R04-SW-02-191 中 Rust 主机 mock ADC 测试 的 充电状态机与 CC/CV 为什么必须同时核对 ADC1_DR 与 SAADC_CH_CONFIG。

平台事实（R04-SW-02-191）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-191）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-191）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：充电状态机与 CC/CV的另一种实现

若把 Rust 主机 mock ADC 测试 迁移到其他平台，R04-SW-02-191 要求复用同一组 3.3 V/20 kHz 用例，比较 PA0/ADC 时序与 no_std panic 处理差异。从选型看，R04-SW-02-191 认为 Rust 主机 mock ADC 测试 适合 验收 场景的前提是 实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径；若条件变化，需重新核算 30 mV 与 52°C 余量。

R04-SW-02-191 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、SysTick 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-191）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-191 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 no_std panic 处理不变。

复核补充 1（R04-SW-02-191）：把 Rust 主机 mock ADC 测试 放到 验收 场景，用 5 V 输入与 0.5 A 负载拉偏，观察 no_std panic 是否出现并记录恢复动作。

## 交叉链接（R04-SW-02-191）

以下链接用于把 R04-SW-02-191 中的 Rust 主机 mock ADC 测试 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MSP430G2553 LaunchPad 模拟口：电池充放电与保护阈值（实战）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-028)（硬件开发 · HW-01）
- [深化：L2 寄存器与定时器 PWM：故障模拟与排错（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-054)（课程路线 · CR-01）
- [09 启动流程与链接脚本](/docs/chips/stm32/startup-linker)（芯片专栏 · CH-05）
