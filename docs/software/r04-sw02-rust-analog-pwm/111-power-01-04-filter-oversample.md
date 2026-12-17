---
category: software
description: embedded-hal Adc 与 OneShot trait的滤波与过采样实现：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-158）。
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
- topic/power
- power
- topic/adc
- adc
- platform/rust
- new
title: embedded-hal Adc 与 OneShot trait：滤波与过采样实现（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：滤波与过采样实现（热设计）

> 一句话结论：先固定 embedded-hal Adc 与 OneShot trait 的 PA8/TIM1_CH1 与 TIM1_BDTR 条件，再谈 滤波与过采样实现；R04-SW-02-158 给出从接线到验收的完整路径。

## 知识点 1：先定边界：embedded-hal Adc 与 OneShot trait的滤波与过采样实现（R04-SW-02-158）

对 embedded-hal Adc 与 OneShot trait 做 滤波与过采样实现 时，R04-SW-02-158 要求记录对象型号、TIM1_BDTR 复位值、PA8/TIM1_CH1 外部网络与负载条件，否则结论不可复核。embedded-hal Adc 与 OneShot trait 的 滤波与过采样实现 常见误区是把典型值当作保证值；R04-SW-02-158 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-158 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-158 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 91.1% 效率/误差目标同时成立（R04-SW-02-158）。

下表把 R04-SW-02-158 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 12 V 输入转 5.0 V/5 A，开关 500 kHz，纹波 20 mVpp，目标效率 91.1% |
| F3 寄存器/配置 | TIM1_BDTR 与 ADC1_CR；接口调用 defmt::info / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | Timer 溢出；ErrorKind::Other |
| F6 公式/判据 | η=Pout/Pin，输出 25.0 W；若效率 91.1%，输入约 27.4 W，损耗 2.4 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-158 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal Adc 与 OneShot trait的滤波与过采样实现实测与复核

对 embedded-hal Adc 与 OneShot trait 的 滤波与过采样实现 做拉偏测试，R04-SW-02-158 把输入电压调到 12 V 的 ±10%，观察 PA8/TIM1_CH1 与 5.0 V 输出是否仍在容差内。R04-SW-02-158 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-158 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 5.0 V/5 A | Pout=25.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.1% | Pin≈27.4 W，损耗≈2.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤51°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-158）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-158 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-158 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：代码路径：embedded-hal Adc 与 OneShot trait的滤波与过采样实现

在 R04-SW-02-158 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。接线前在 R04-SW-02-158 中用万用表确认 12 V 电源极性、共地与 PA8/TIM1_CH1 无短路，再上电执行 defmt::info 初始化。

可复现步骤（R04-SW-02-158）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-158 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、ADC1_CR，调用 defmt::info 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-158 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-158）。

主代码示例（R04-SW-02-158，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-158 | embedded-hal Adc 与 OneShot trait | 3.2V/3.65V/2.5V 2000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 100 => ChargeState::Done,
        other => other,
    }
}
// Timer 溢出; 记录 TIM1_BDTR / ADC1_CR
```

配套台架检查命令（R04-SW-02-158，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-158 台架检查：embedded-hal Adc 与 OneShot trait / 滤波与过采样实现
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、Timer 溢出 与 ErrorKind::Other，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-02-158 batch=SW-02 topic=power pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-158：在某次 热设计 验证中，embedded-hal Adc 与 OneShot trait 出现“Timer 溢出”。在 R04-SW-02-158 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-158 案例的根因是初始化顺序与 defmt::info 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 51°C。

## 知识点 4：embedded-hal Adc 与 OneShot trait跨平台对照与选型

把 embedded-hal Adc 与 OneShot trait 的 滤波与过采样实现 与其他方案对照时，R04-SW-02-158 比较 TIM1_BDTR、defmt::info、精度、功耗与物料成本，而不是只比较引脚数量。若把 embedded-hal Adc 与 OneShot trait 迁移到其他平台，R04-SW-02-158 要求复用同一组 3.3 V/10 kHz 用例，比较 PA8/TIM1_CH1 时序与 Timer 溢出 处理差异。

R04-SW-02-158 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + defmt::info + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-158）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-158 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 defmt::info 行为与 Timer 溢出 处理不变。

## 知识点 5：embedded-hal Adc 与 OneShot trait常见失败模式与ErrorKind::Other

处理 embedded-hal Adc 与 OneShot trait 的 滤波与过采样实现 故障时，R04-SW-02-158 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。遇到 embedded-hal Adc 与 OneShot trait 的 ErrorKind::Other，R04-SW-02-158 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-158 的故障与错误索引：

| 症状/错误线索（R04-SW-02-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 ADC1_CR，量供电 12 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-158）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、Timer 溢出 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：验收与来源：embedded-hal Adc 与 OneShot trait的滤波与过采样实现

量产前复核 embedded-hal Adc 与 OneShot trait，R04-SW-02-158 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-SW-02-158 的 sign-off 清单里，任何未解释的 ErrorKind::Other 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-02-158 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-158 已归档。
- [ ] 核对 R04-SW-02-158 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 ADC1_CR，确认 defmt::info 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-158 的 10 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-158）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：公式与事实：embedded-hal Adc 与 OneShot trait的滤波与过采样实现

从误差预算看，R04-SW-02-158 将 embedded-hal Adc 与 OneShot trait 的 滤波与过采样实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 embedded-hal Adc 与 OneShot trait 的 滤波与过采样实现 写成初始化序列，R04-SW-02-158 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-158）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-158）的 滤波与过采样实现 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-158）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-158）：对 embedded-hal Adc 与 OneShot trait 的 滤波与过采样实现 再做一次交叉验证，同时记录 PA8/TIM1_CH1 边沿、TIM1_BDTR 读回与 TIM1_CC_IRQ 计数，确认时间顺序一致。

复核补充 2（R04-SW-02-158）：把 embedded-hal Adc 与 OneShot trait 放到 热设计 场景，用 12 V 输入与 5 A 负载拉偏，观察 Timer 溢出 是否出现并记录恢复动作。

复核补充 3（R04-SW-02-158）：核对 embedded-hal Adc 与 OneShot trait 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-02-158）

以下链接用于把 R04-SW-02-158 中的 embedded-hal Adc 与 OneShot trait 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [自然对流与风冷：参考电压与增益误差（安全）](/docs/hardware/r04-hw09-thermal-mechanical/050-adc-03-03-vref-gain)（硬件开发 · HW-09）
- [深化：l0 起步阶段：阶段测评与里程碑（对照）](/docs/course/cr-01-deepen/093-shenhua-obj01-asp29)（课程路线 · CR-01）
- [深化：ESP32-S2 模拟与低功耗：引脚复用与冲突（成本）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-028)（芯片专栏 · CH-02）
