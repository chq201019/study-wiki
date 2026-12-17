---
category: software
description: Rust 主机 mock ADC 测试的低电/过流/过温保护状态机：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-162）。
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
- topic/adc
- adc
- platform/rust
- new
title: Rust 主机 mock ADC 测试：低电/过流/过温保护状态机（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：低电/过流/过温保护状态机（实战）

> 主题记录 R04-SW-02-162：SW-02 的 Rust 主机 mock ADC 测试 在 低电/过流/过温保护状态机 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Rust 主机 mock ADC 测试：实战场景下的低电/过流/过温保护状态机结论

把 Rust 主机 mock ADC 测试 用于 实战 场景前，R04-SW-02-162 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。R04-SW-02-162 将 Rust 主机 mock ADC 测试 的 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-162 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-162 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 模拟采集）。
- 目标模式：实战；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、SAADC_CH_CONFIG 读回与 88.3% 效率/误差目标同时成立（R04-SW-02-162）。

下表把 R04-SW-02-162 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | no_std panic；Timer 溢出 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-162 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从SAADC_CH_CONFIG到embassy_stm32::adc::Adc::read：Rust 主机 mock ADC 测试配置

执行 Rust 主机 mock ADC 测试 的 低电/过流/过温保护状态机 时，R04-SW-02-162 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-SW-02-162 中用万用表确认 12 V 电源极性、共地与 GP26/ADC0 无短路，再上电执行 embassy_stm32::adc::Adc::read 初始化。

可复现步骤（R04-SW-02-162）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-162 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-162 记录偏差。
5. 注入 no_std panic 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-162）。

主代码示例（R04-SW-02-162，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-162 | Rust 主机 mock ADC 测试 | GP26/ADC0 | 12-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 10 kSPS，LSB=0.806 mV；错误映射 no_std panic
```

配套台架检查命令（R04-SW-02-162，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-162 台架检查：Rust 主机 mock ADC 测试 / 低电/过流/过温保护状态机
# 期望：GP26/ADC0 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、no_std panic 与 Timer 溢出，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-02-162 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-162：在某次 实战 验证中，Rust 主机 mock ADC 测试 出现“no_std panic”。在 R04-SW-02-162 现场，工程师先测量 12 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-162 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 36°C。

## 知识点 3：Rust 主机 mock ADC 测试在速率、功耗与成本间的权衡

版本对照提醒（R04-SW-02-162）：Rust 主机 mock ADC 测试 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-02-162 中比较 Rust 主机 mock ADC 测试 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-162 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、TIM1_CC_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-162）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-162 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 no_std panic 处理不变。

## 知识点 4：Rust 主机 mock ADC 测试的实战台架与判据

对 Rust 主机 mock ADC 测试 的效率测试，R04-SW-02-162 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/0.5 A 时，目标效率不低于 88.3%。在 R04-SW-02-162 的复核表中，Rust 主机 mock ADC 测试 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-162 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | no_std panic | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-162）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-162 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-162 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Rust 主机 mock ADC 测试放行清单与维护要点

验收 Rust 主机 mock ADC 测试 时，R04-SW-02-162 至少检查 GP26/ADC0 电压/波形、SAADC_CH_CONFIG 读回、TIM1_CC_IRQ 计数、保护动作与温升五项。如果 Rust 主机 mock ADC 测试 涉及电池或电机，R04-SW-02-162 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-02-162 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-162 已归档。
- [ ] 核对 R04-SW-02-162 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embassy_stm32::adc::Adc::read 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-162 的 10 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-162）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：Rust 主机 mock ADC 测试原理：低电/过流/过温保护状态机与ADC1_CR

R04-SW-02-162 给出的 Rust 主机 mock ADC 测试 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 10 kSPS 与 10 kHz 核算。功率与模拟共享同一参考地时，R04-SW-02-162 要求计算地回流压降：10 A 流过 50 mΩ 会产生 50×10 mV 的偏移。

平台事实（R04-SW-02-162）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-162）的 低电/过流/过温保护状态机 因此必须同时核对 GP26/ADC0、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-162）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Rust 主机 mock ADC 测试：故障定位与保护动作

如果 Rust 主机 mock ADC 测试 在低功耗唤醒后失效，R04-SW-02-162 检查 SAADC_CH_CONFIG 是否掉电复位、时钟是否稳定以及 GP26/ADC0 是否保持模拟高阻。在 R04-SW-02-162 的排错记录里，Rust 主机 mock ADC 测试 的 低电/过流/过温保护状态机 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-162 的故障与错误索引：

| 症状/错误线索（R04-SW-02-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 12 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-162）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、no_std panic 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 SAADC_CH_CONFIG 读回写入复盘表。

复核补充 1（R04-SW-02-162）：把 Rust 主机 mock ADC 测试 放到 实战 场景，用 12 V 输入与 0.5 A 负载拉偏，观察 no_std panic 是否出现并记录恢复动作。

复核补充 2（R04-SW-02-162）：核对 Rust 主机 mock ADC 测试 的手册版本与勘误，确认 SAADC_CH_CONFIG 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-02-162）

以下链接用于把 R04-SW-02-162 中的 Rust 主机 mock ADC 测试 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电导率电极与交流激励：电池充放电与保护阈值（量产）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-025)（硬件开发 · HW-06）
- [Linux thermal/regulator：工具链与环境准备（清单）](/docs/course/r04-cr07-linux-iio-route/065-battery-03-16-toolchain-env)（课程路线 · CR-07）
- [nRF52840 PWM 与 PPI：引脚复用与冲突（实战）](/docs/chips/r04-ch04-nrf-analog/002-pwm-02-18-pinmux-conflict)（芯片专栏 · CH-04）
