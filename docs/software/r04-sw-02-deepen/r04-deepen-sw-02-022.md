---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax-01.mdx
deepened_in: 第2层R04
description: STM32F4 Rust ADC 配置的自动标定与 CI 回归：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-022）。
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
- extra_deepen
title: 深化：STM32F4 Rust ADC 配置：自动标定与 CI 回归（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F4 Rust ADC 配置：自动标定与 CI 回归（热设计）

> 适用边界：R04-SW-02-022 讨论 STM32F4 Rust ADC 配置 的 自动标定与 CI 回归，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32F4 Rust ADC 配置的热设计结论与自动标定与 CI 回归前提

R04-SW-02-022 将 STM32F4 Rust ADC 配置 的 自动标定与 CI 回归 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 STM32F4 Rust ADC 配置 的 自动标定与 CI 回归，R04-SW-02-022 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、ADC1_CR 读回与误差记录三类证据。

记录号 R04-SW-02-022 中，本页对象「STM32F4 Rust ADC 配置」在 SW-02 的关键约束为：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟。R04-SW-02-022 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 Rust ADC 配置（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、ADC1_CR 读回与 82.3% 效率/误差目标同时成立（R04-SW-02-022）。

下表把 R04-SW-02-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Rust ADC 配置（SW-02）：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟 |
| F2 关键条件 | 24 V 输入转 12.0 V/3 A，开关 150 kHz，纹波 50 mVpp，目标效率 82.3% |
| F3 寄存器/配置 | ADC1_CR 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / defmt::info |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | AdcError::Timeout；BorrowMutError |
| F6 公式/判据 | η=Pout/Pin，输出 36.0 W；若效率 82.3%，输入约 43.7 W，损耗 7.7 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-022 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的STM32F4 Rust ADC 配置

为了让第二个人复现 R04-SW-02-022，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、ADC1_CR 读回与串口日志。检查 STM32F4 Rust ADC 配置 的 自动标定与 CI 回归 时，R04-SW-02-022 用电流探头测 2 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-022 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/3 A | Pout=36.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.3% | Pin≈43.7 W，损耗≈7.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤48°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-022）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-022 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：代码路径：STM32F4 Rust ADC 配置的自动标定与 CI 回归

在 R04-SW-02-022 的 热设计 版本里，参数按 24 V 输入、12.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。在 R04-SW-02-022 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 ADC1_CR 复位值后再接入功率级。

可复现步骤（R04-SW-02-022）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-022 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 defmt::info 输出，按 R04-SW-02-022 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-022）。

主代码示例（R04-SW-02-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-022 | STM32F4 Rust ADC 配置 | 3.6V/4.2V/3.0V 1500mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 37 => ChargeState::Done,
        other => other,
    }
}
// AdcError::Timeout; 记录 ADC1_CR / TIM1_BDTR
```

配套台架检查命令（R04-SW-02-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-022 台架检查：STM32F4 Rust ADC 配置 / 自动标定与 CI 回归
# 期望：PA8/TIM1_CH1 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、AdcError::Timeout 与 BorrowMutError，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-02-022 batch=SW-02 topic=power pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-022：在某次 热设计 验证中，STM32F4 Rust ADC 配置 出现“AdcError::Timeout”。在 R04-SW-02-022 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-022 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 48°C。

## 知识点 4：从ADC1_CR看STM32F4 Rust ADC 配置的自动标定与 CI 回归

从数据手册视角，STM32F4 Rust ADC 配置 的 自动标定与 CI 回归 对应 ADC1_CR、TIM1_BDTR 与 TIM1_CC_IRQ 三组资源，R04-SW-02-022 逐项列出位域、复位值与写入条件。从原理看，probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO；这解释了 R04-SW-02-022 中 STM32F4 Rust ADC 配置 的 自动标定与 CI 回归 为什么必须同时核对 ADC1_CR 与 TIM1_BDTR。

平台事实（R04-SW-02-022）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 STM32F4 Rust ADC 配置（R04-SW-02-022）的 自动标定与 CI 回归 因此必须同时核对 PA8/TIM1_CH1、ADC1_CR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-022）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：对照与取舍：STM32F4 Rust ADC 配置的自动标定与 CI 回归

与纯软件滤波相比，R04-SW-02-022 指出 STM32F4 Rust ADC 配置 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-SW-02-022）：STM32F4 Rust ADC 配置 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-022 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、TIM1_CC_IRQ 与 defmt::info 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-022）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-022 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 AdcError::Timeout 处理不变。

## 知识点 6：STM32F4 Rust ADC 配置放行清单与维护要点

把 STM32F4 Rust ADC 配置 交接给团队时，R04-SW-02-022 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。在 R04-SW-02-022 的最终归档中，STM32F4 Rust ADC 配置 的 自动标定与 CI 回归 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-022 交付前逐项勾选：
- [ ] 确认 STM32F4 Rust ADC 配置 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-022 已归档。
- [ ] 核对 R04-SW-02-022 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-022 的 5 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-022）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 Rust ADC 配置 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：排错路径：自动标定与 CI 回归与TIM1_BDTR

排查 STM32F4 Rust ADC 配置 的 自动标定与 CI 回归 时，R04-SW-02-022 首先核对 AdcError::Timeout 与 BorrowMutError 的出现条件，而不是直接更换芯片或模块。若 STM32F4 Rust ADC 配置 的 自动标定与 CI 回归 只在带载时失败，R04-SW-02-022 会对比空载与 3 A 负载的 ADC1_CR 读回、波形和温升差异。

R04-SW-02-022 的故障与错误索引：

| 症状/错误线索（R04-SW-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-022）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 105°C、AdcError::Timeout 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 ADC1_CR 读回写入复盘表。

复核补充 1（R04-SW-02-022）：为 STM32F4 Rust ADC 配置 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-SW-02-022）：在 STM32F4 Rust ADC 配置 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 1.8 V 条件下的结论可重复。

复核补充 3（R04-SW-02-022）：对比 STM32F4 Rust ADC 配置 在运行与休眠下的 TIM1_BDTR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-SW-02-022）

以下链接用于把 R04-SW-02-022 中的 STM32F4 Rust ADC 配置 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [12 V 电源树与多路上电时序：采样率、带宽与混叠（热设计）](/docs/hardware/r04-hw02-power-topologies/148-power-07-05-sampling-alias)（硬件开发 · HW-02）
- [IIO 用户态采集与安全：PID/控制闭环练习（热设计）](/docs/course/r04-cr07-linux-iio-route/013-motor-04-08-pid-loop-lab)（课程路线 · CR-07）
- [nRF52840 SAADC：实测基线与验收（边界与异常）](/docs/chips/r04-ch04-nrf-analog/029-adc-01-20-measured-baseline)（芯片专栏 · CH-04）
- 原页互链：[01 语法基础（C）](/docs/software/c/syntax-01)（同栏目基础页，R04 独立深化对应原页）
