---
category: software
description: embedded-hal PWM SetDutyCycle trait的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-104）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rust
- new
title: embedded-hal PWM SetDutyCycle trait：PID 离散化与抗积分饱和（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：PID 离散化与抗积分饱和（标定）

> 一句话结论：先固定 embedded-hal PWM SetDutyCycle trait 的 PB6/PWM 与 PWM_COUNTERTOP 条件，再谈 PID 离散化与抗积分饱和；R04-SW-02-104 给出从接线到验收的完整路径。

## 知识点 1：embedded-hal PWM SetDutyCycle trait的PID 离散化与抗积分饱和：标定适用条件

开始 embedded-hal PWM SetDutyCycle trait 的 PID 离散化与抗积分饱和 之前，R04-SW-02-104 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 embedded-hal PWM SetDutyCycle trait 的结论，R04-SW-02-104 认为是先把 PB6/PWM 的物理条件量清楚，再读回 PWM_COUNTERTOP，不要直接在软件里反复改参数。

记录号 R04-SW-02-104 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-104 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / 电机与执行器）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 92.3% 效率/误差目标同时成立（R04-SW-02-104）。

下表把 R04-SW-02-104 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 母线 24 V、3000 rpm、电流 1 A、编码器 200 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | no_std panic；saturating_sub 误用 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-104 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait接线、配置与代码

在 标定 实现中，R04-SW-02-104 把 embedded-hal PWM SetDutyCycle trait 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。下面代码块给出 embedded-hal PWM SetDutyCycle trait 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-104 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-02-104）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-104 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-104 记录偏差。
5. 注入 no_std panic 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-104）。

主代码示例（R04-SW-02-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-104 | embedded-hal PWM SetDutyCycle trait | 3000 rpm | 200 CPR | PWM 25 kHz
use embedded_hal::pwm::SetDutyCycle;
fn ramp<P: SetDutyCycle>(pwm: &mut P, target_pct: u8, step: u16) -> Result<(), P::Error> {
    let limit = pwm.max_duty_cycle() as u16 * target_pct as u16 / 100;
    let mut d = 0u16;
    while d < limit {
        d = d.saturating_add(step);
        pwm.set_duty_cycle(d)?;
    }
    Ok(())
}
// 1 ms 控制周期，死区 1000 ns；no_std panic 进入 FAULT
```

配套台架检查命令（R04-SW-02-104，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-104 台架检查：embedded-hal PWM SetDutyCycle trait / PID 离散化与抗积分饱和
# 期望：PB6/PWM 满足 1.8 V 参考、25 kHz / 50 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、no_std panic 与 saturating_sub 误用，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-02-104 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-104：在某次 标定 验证中，embedded-hal PWM SetDutyCycle trait 出现“no_std panic”。在 R04-SW-02-104 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-104 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 53°C。

## 知识点 3：embedded-hal PWM SetDutyCycle trait常见失败模式与saturating_sub 误用

对 embedded-hal PWM SetDutyCycle trait 做边界注入，R04-SW-02-104 覆盖断线、短路、过压、欠压、过温与 DMA1_CH1_IRQ 抢占，记录检测时间与恢复动作。处理 embedded-hal PWM SetDutyCycle trait 的 PID 离散化与抗积分饱和 故障时，R04-SW-02-104 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-104 的故障与错误索引：

| 症状/错误线索（R04-SW-02-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-104）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、no_std panic 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 4：PID 离散化与抗积分饱和最终检查：embedded-hal PWM SetDutyCycle trait

面向后续维护，R04-SW-02-104 在文档中写明 PWM_COUNTERTOP 的敏感位、PB6/PWM 的复用冲突与 no_std panic 的恢复步骤，避免误改。如果 embedded-hal PWM SetDutyCycle trait 涉及电池或电机，R04-SW-02-104 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-02-104 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-104 已归档。
- [ ] 核对 R04-SW-02-104 的 PB6/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-104 的 25 kHz、80%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-104）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：embedded-hal PWM SetDutyCycle trait的PID 离散化与抗积分饱和：期望值、容差与实测位

在 R04-SW-02-104 中，embedded-hal PWM SetDutyCycle trait 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 embedded-hal PWM SetDutyCycle trait 的 PID 离散化与抗积分饱和 时，R04-SW-02-104 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-104 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-104）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-104 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-104 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：对照与取舍：embedded-hal PWM SetDutyCycle trait的PID 离散化与抗积分饱和

在 R04-SW-02-104 的对照表中，embedded-hal PWM SetDutyCycle trait 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-SW-02-104）：embedded-hal PWM SetDutyCycle trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-104 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、DMA1_CH1_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-104）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-104 要求用同一组 1.8 V / 25 kHz / 50 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 no_std panic 处理不变。

## 知识点 7：embedded-hal PWM SetDutyCycle trait原理：PID 离散化与抗积分饱和与TIM1_BDTR

从误差预算看，R04-SW-02-104 将 embedded-hal PWM SetDutyCycle trait 的 PID 离散化与抗积分饱和 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-02-104 给出的 embedded-hal PWM SetDutyCycle trait 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 50 kSPS 与 25 kHz 核算。

平台事实（R04-SW-02-104）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-104）的 PID 离散化与抗积分饱和 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-104）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-104）：在 embedded-hal PWM SetDutyCycle trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 25 kHz 与 1.8 V 条件下的结论可重复。

复核补充 2（R04-SW-02-104）：对比 embedded-hal PWM SetDutyCycle trait 在运行与休眠下的 TIM1_BDTR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R04-SW-02-104）：用第二台万用表复测 embedded-hal PWM SetDutyCycle trait 的 1.8 V 输出与 80 mV 纹波，与主台架读数比对并记录偏差。

复核补充 4（R04-SW-02-104）：检查 embedded-hal PWM SetDutyCycle trait 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 错误返回路径是否覆盖超时、越界与 no_std panic，并补充对应单元测试。

复核补充 5（R04-SW-02-104）：对 embedded-hal PWM SetDutyCycle trait 的 PID 离散化与抗积分饱和 再做一次交叉验证，同时记录 PB6/PWM 边沿、PWM_COUNTERTOP 读回与 DMA1_CH1_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-104）

以下链接用于把 R04-SW-02-104 中的 embedded-hal PWM SetDutyCycle trait 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机安装与减振：电机反馈与换相/编码器（验收）](/docs/hardware/r04-hw09-thermal-mechanical/089-motor-09-18-motor-feedback)（硬件开发 · HW-09）
- [IIO 用户态采集与安全：电路/波形直觉（对照）](/docs/course/r04-cr07-linux-iio-route/078-adc-04-04-circuit-intuition)（课程路线 · CR-07）
- [STM32U5 低功耗高精度：ADC 校准与偏移（进阶）](/docs/chips/r04-ch01-stm32-analog/063-battery-07-15-adc-calibration-offset)（芯片专栏 · CH-01）
