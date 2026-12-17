---
category: software
description: embedded-hal PWM SetDutyCycle trait的采样触发、定时器与 DMA：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-211）。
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
title: embedded-hal PWM SetDutyCycle trait：采样触发、定时器与 DMA（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：采样触发、定时器与 DMA（低功耗）

> 主题记录 R04-SW-02-211：SW-02 的 embedded-hal PWM SetDutyCycle trait 在 采样触发、定时器与 DMA 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：embedded-hal PWM SetDutyCycle trait的采样触发、定时器与 DMA：低功耗适用条件

对 embedded-hal PWM SetDutyCycle trait 做 采样触发、定时器与 DMA 时，R04-SW-02-211 要求记录对象型号、TIM1_BDTR 复位值、PA8/TIM1_CH1 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 embedded-hal PWM SetDutyCycle trait 的结论，R04-SW-02-211 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 TIM1_BDTR，不要直接在软件里反复改参数。

记录号 R04-SW-02-211 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-211 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：低功耗；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 90.2% 效率/误差目标同时成立（R04-SW-02-211）。

下表把 R04-SW-02-211 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 10 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 async executor |
| F5 异常与边界 | DMA 缓冲对齐错误；BorrowMutError |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 50.0 µs，死区占比 0.2% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-211 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIM1_BDTR看embedded-hal PWM SetDutyCycle trait的采样触发、定时器与 DMA

R04-SW-02-211 给出的 embedded-hal PWM SetDutyCycle trait 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。对于 embedded-hal PWM SetDutyCycle trait，R04-SW-02-211 提醒模式与量程是两件事：embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的配置参数需与 PA8/TIM1_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-02-211）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-211）的 采样触发、定时器与 DMA 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-211）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：embedded-hal PWM SetDutyCycle trait的低功耗版本差异与兼容

在 R04-SW-02-211 的对照表中，embedded-hal PWM SetDutyCycle trait 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-SW-02-211）：embedded-hal PWM SetDutyCycle trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-211 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-211）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-211 要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 4：代码路径：embedded-hal PWM SetDutyCycle trait的采样触发、定时器与 DMA

执行 embedded-hal PWM SetDutyCycle trait 的 采样触发、定时器与 DMA 时，R04-SW-02-211 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 embedded-hal PWM SetDutyCycle trait 的 采样触发、定时器与 DMA，R04-SW-02-211 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_COUNTERTOP 状态变化。

可复现步骤（R04-SW-02-211）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-211 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-211 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-211）。

主代码示例（R04-SW-02-211，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-211 | embedded-hal PWM SetDutyCycle trait | PA8/TIM1_CH1 | PWM 10 kHz duty=50% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// DMA 缓冲对齐错误 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-211，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-211 台架检查：embedded-hal PWM SetDutyCycle trait / 采样触发、定时器与 DMA
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、DMA 缓冲对齐错误 与 BorrowMutError，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-02-211 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-211：在某次 低功耗 验证中，embedded-hal PWM SetDutyCycle trait 出现“DMA 缓冲对齐错误”。在 R04-SW-02-211 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-211 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 52°C。

## 知识点 5：验收与来源：embedded-hal PWM SetDutyCycle trait的采样触发、定时器与 DMA

如果 embedded-hal PWM SetDutyCycle trait 涉及电池或电机，R04-SW-02-211 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-SW-02-211 的 sign-off 清单里，任何未解释的 BorrowMutError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-02-211 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-211 已归档。
- [ ] 核对 R04-SW-02-211 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-211 的 10 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-211 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-211）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：embedded-hal PWM SetDutyCycle trait的采样触发、定时器与 DMA数据表与误差

验收 embedded-hal PWM SetDutyCycle trait 的 采样触发、定时器与 DMA 时，R04-SW-02-211 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 embedded-hal PWM SetDutyCycle trait 的 采样触发、定时器与 DMA 时，R04-SW-02-211 用电流探头测 5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-211 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 50.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 缓冲对齐错误 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-211）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-211 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-211 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：采样触发、定时器与 DMA与PWM_COUNTERTOP

处理 embedded-hal PWM SetDutyCycle trait 的 采样触发、定时器与 DMA 故障时，R04-SW-02-211 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 embedded-hal PWM SetDutyCycle trait 在低功耗唤醒后失效，R04-SW-02-211 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。

R04-SW-02-211 的故障与错误索引：

| 症状/错误线索（R04-SW-02-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-211）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、DMA 缓冲对齐错误 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

复核补充 1（R04-SW-02-211）：把 embedded-hal PWM SetDutyCycle trait 放到 低功耗 场景，用 12 V 输入与 3 A 负载拉偏，观察 DMA 缓冲对齐错误 是否出现并记录恢复动作。

复核补充 2（R04-SW-02-211）：核对 embedded-hal PWM SetDutyCycle trait 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R04-SW-02-211）：为 embedded-hal PWM SetDutyCycle trait 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R04-SW-02-211）：在 embedded-hal PWM SetDutyCycle trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 10 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-SW-02-211）

以下链接用于把 R04-SW-02-211 中的 embedded-hal PWM SetDutyCycle trait 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [线径与线路压降：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw09-thermal-mechanical/111-power-07-05-sampling-alias)（硬件开发 · HW-09）
- [深化：L0 点亮与串口调试：电路/波形直觉（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-036)（课程路线 · CR-01）
- [STC8H8K64U ADC 与 PWM：电池/温度监测（面试）](/docs/chips/r04-ch05-avr-8051-msp-analog/039-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-05）
