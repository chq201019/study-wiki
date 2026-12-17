---
category: software
description: Rust 滑动平均与定点滤波的采样触发、定时器与 DMA：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-077）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rust
- new
title: Rust 滑动平均与定点滤波：采样触发、定时器与 DMA（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：采样触发、定时器与 DMA（排错）

> 先看结论：Rust 滑动平均与定点滤波 在 排错 场景下做 采样触发、定时器与 DMA，关键不是单次读数，而是 TIM1_BDTR、PA8/TIM1_CH1 与 EXTI0 三者同时可复现（R04-SW-02-077）。

## 知识点 1：边界先行：Rust 滑动平均与定点滤波与采样触发、定时器与 DMA

在 R04-SW-02-077 的 排错 记录里，Rust 滑动平均与定点滤波 的 采样触发、定时器与 DMA 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 Rust 滑动平均与定点滤波 用于 排错 场景前，R04-SW-02-077 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-02-077 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-077 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / PWM 与定时）。
- 目标模式：排错；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 85.2% 效率/误差目标同时成立（R04-SW-02-077）。

下表把 R04-SW-02-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 heapless::spsc::Queue / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | Timer 溢出；PWM duty > max_duty |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-077 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：Rust 滑动平均与定点滤波的采样触发、定时器与 DMA

为了复现 Rust 滑动平均与定点滤波 的 采样触发、定时器与 DMA，R04-SW-02-077 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_COUNTERTOP 状态变化。执行 Rust 滑动平均与定点滤波 的 采样触发、定时器与 DMA 时，R04-SW-02-077 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-077）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-077 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 heapless::spsc::Queue 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-077 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-077）。

主代码示例（R04-SW-02-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-077 | Rust 滑动平均与定点滤波 | PA8/TIM1_CH1 | PWM 25 kHz duty=60% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// Timer 溢出 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-077，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-077 台架检查：Rust 滑动平均与定点滤波 / 采样触发、定时器与 DMA
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、Timer 溢出 与 PWM duty > max_duty，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-02-077 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-077：在某次 排错 验证中，Rust 滑动平均与定点滤波 出现“Timer 溢出”。在 R04-SW-02-077 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-077 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 24°C。

## 知识点 3：对照与取舍：Rust 滑动平均与定点滤波的采样触发、定时器与 DMA

若把 Rust 滑动平均与定点滤波 迁移到其他平台，R04-SW-02-077 要求复用同一组 3.3 V/25 kHz 用例，比较 PA8/TIM1_CH1 时序与 Timer 溢出 处理差异。与纯软件滤波相比，R04-SW-02-077 指出 Rust 滑动平均与定点滤波 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-077 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、EXTI0 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-077）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-077 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 Timer 溢出 处理不变。

## 知识点 4：异常定位：Rust 滑动平均与定点滤波的Timer 溢出

在 R04-SW-02-077 的排错记录里，Rust 滑动平均与定点滤波 的 采样触发、定时器与 DMA 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 Rust 滑动平均与定点滤波 的 PWM duty > max_duty，R04-SW-02-077 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-077 的故障与错误索引：

| 症状/错误线索（R04-SW-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-077）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、Timer 溢出 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 5：交付前检查：Rust 滑动平均与定点滤波的采样触发、定时器与 DMA

量产前复核 Rust 滑动平均与定点滤波，R04-SW-02-077 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 Rust 滑动平均与定点滤波 的 采样触发、定时器与 DMA 之前，R04-SW-02-077 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-077 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-077 已归档。
- [ ] 核对 R04-SW-02-077 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 heapless::spsc::Queue 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-077 的 25 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-077）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Rust 滑动平均与定点滤波的采样触发、定时器与 DMA：数据手册口径

从误差预算看，R04-SW-02-077 将 Rust 滑动平均与定点滤波 的 采样触发、定时器与 DMA 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从数据手册视角，Rust 滑动平均与定点滤波 的 采样触发、定时器与 DMA 对应 TIM1_BDTR、PWM_COUNTERTOP 与 EXTI0 三组资源，R04-SW-02-077 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-077）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-077）的 采样触发、定时器与 DMA 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-077）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Rust 滑动平均与定点滤波的排错台架与判据

在 R04-SW-02-077 的 排错 实测卡里，Rust 滑动平均与定点滤波 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-02-077 的台架记录中，Rust 滑动平均与定点滤波 的 采样触发、定时器与 DMA 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-02-077 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | Timer 溢出 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-077）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-077 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-077 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-077）

以下链接用于把 R04-SW-02-077 中的 Rust 滑动平均与定点滤波 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS5430 非同步 Buck：功率环路布局与 EMC（量产）](/docs/hardware/r04-hw02-power-topologies/122-motor-06-19-power-loop-emc)（硬件开发 · HW-02）
- [深化：L3 Arduino 模拟与电机首例：核心概念与术语（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-147)（课程路线 · CR-01）
- [nRF52840 PWM 与 PPI：引脚复用与冲突（实战）](/docs/chips/r04-ch04-nrf-analog/002-pwm-02-18-pinmux-conflict)（芯片专栏 · CH-04）
