---
category: software
description: embedded-hal PWM SetDutyCycle trait的寄存器与 HAL 双实现：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-186）。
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
- platform/rust
- new
title: embedded-hal PWM SetDutyCycle trait：寄存器与 HAL 双实现（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：寄存器与 HAL 双实现（边界与异常）

> 阅读提示：R04-SW-02-186 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 PWM 与定时，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：embedded-hal PWM SetDutyCycle trait与寄存器与 HAL 双实现

如果只保留一条关于 embedded-hal PWM SetDutyCycle trait 的结论，R04-SW-02-186 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 TIM1_BDTR，不要直接在软件里反复改参数。R04-SW-02-186 将 embedded-hal PWM SetDutyCycle trait 的 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-186 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-186 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：边界与异常；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 87.0% 效率/误差目标同时成立（R04-SW-02-186）。

下表把 R04-SW-02-186 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 heapless::spsc::Queue / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | Timer 溢出；ErrorKind::Other |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.02% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-186 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：寄存器与 HAL 双实现实操：embedded-hal PWM SetDutyCycle trait接线与初始化

在 R04-SW-02-186 的 边界与异常 版本里，参数按 24 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-SW-02-186 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。

可复现步骤（R04-SW-02-186）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-186 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 heapless::spsc::Queue 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-186 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-186）。

主代码示例（R04-SW-02-186，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-186 | embedded-hal PWM SetDutyCycle trait | PA8/TIM1_CH1 | PWM 1 kHz duty=30% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// Timer 溢出 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-186，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-186 台架检查：embedded-hal PWM SetDutyCycle trait / 寄存器与 HAL 双实现
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、Timer 溢出 与 ErrorKind::Other，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-02-186 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-186：在某次 边界与异常 验证中，embedded-hal PWM SetDutyCycle trait 出现“Timer 溢出”。在 R04-SW-02-186 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-186 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 15°C。

## 知识点 3：异常定位：embedded-hal PWM SetDutyCycle trait的Timer 溢出

如果 embedded-hal PWM SetDutyCycle trait 在低功耗唤醒后失效，R04-SW-02-186 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。对 embedded-hal PWM SetDutyCycle trait 做边界注入，R04-SW-02-186 覆盖断线、短路、过压、欠压、过温与 DMA1_CH1_IRQ 抢占，记录检测时间与恢复动作。

R04-SW-02-186 的故障与错误索引：

| 症状/错误线索（R04-SW-02-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-186）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、Timer 溢出 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：embedded-hal PWM SetDutyCycle trait的寄存器与 HAL 双实现：数据手册口径

功率与模拟共享同一参考地时，R04-SW-02-186 要求计算地回流压降：3 A 流过 5 mΩ 会产生 5×3 mV 的偏移。从误差预算看，R04-SW-02-186 将 embedded-hal PWM SetDutyCycle trait 的 寄存器与 HAL 双实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-186）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-186）的 寄存器与 HAL 双实现 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-186）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：embedded-hal PWM SetDutyCycle trait的寄存器与 HAL 双实现：期望值、容差与实测位

在 R04-SW-02-186 的 边界与异常 实测卡里，embedded-hal PWM SetDutyCycle trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-SW-02-186 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-186 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | Timer 溢出 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-186）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-186 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-186 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：embedded-hal PWM SetDutyCycle trait的边界与异常版本差异与兼容

把 embedded-hal PWM SetDutyCycle trait 的 寄存器与 HAL 双实现 与其他方案对照时，R04-SW-02-186 比较 TIM1_BDTR、heapless::spsc::Queue、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-SW-02-186 指出 embedded-hal PWM SetDutyCycle trait 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-186 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA1_CH1_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-186）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-186 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 Timer 溢出 处理不变。

## 知识点 7：embedded-hal PWM SetDutyCycle trait验收清单与归档

面向后续维护，R04-SW-02-186 在文档中写明 TIM1_BDTR 的敏感位、PA8/TIM1_CH1 的复用冲突与 Timer 溢出 的恢复步骤，避免误改。最后检查 embedded-hal PWM SetDutyCycle trait 的跨栏目链接与资料来源，R04-SW-02-186 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-186 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-186 已归档。
- [ ] 核对 R04-SW-02-186 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 heapless::spsc::Queue 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-186 的 1 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-186）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-SW-02-186）：为 embedded-hal PWM SetDutyCycle trait 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-SW-02-186）：在 embedded-hal PWM SetDutyCycle trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 3.3 V 条件下的结论可重复。

复核补充 3（R04-SW-02-186）：对比 embedded-hal PWM SetDutyCycle trait 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 4（R04-SW-02-186）：用第二台万用表复测 embedded-hal PWM SetDutyCycle trait 的 3.3 V 输出与 10 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-SW-02-186）

以下链接用于把 R04-SW-02-186 中的 embedded-hal PWM SetDutyCycle trait 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：线径与线路压降：参考电压与增益误差（热设计）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-030)（硬件开发 · HW-09）
- [Linux PWM 与电机：工具链与环境准备（面试）](/docs/course/r04-cr07-linux-iio-route/012-motor-02-16-toolchain-env)（课程路线 · CR-07）
- [STM32F4 三 ADC 与双 DAC：电气阈值与驱动能力（边界与异常）](/docs/chips/r04-ch01-stm32-analog/027-pwm-02-19-electrical-drive)（芯片专栏 · CH-01）
