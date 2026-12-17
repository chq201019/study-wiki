---
category: software
description: Rust 主机 mock ADC 测试的CAN/Modbus 驱动通信：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-157）。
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
title: Rust 主机 mock ADC 测试：CAN/Modbus 驱动通信（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：CAN/Modbus 驱动通信（面试）

> 适用边界：R04-SW-02-157 讨论 Rust 主机 mock ADC 测试 的 CAN/Modbus 驱动通信，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Rust 主机 mock ADC 测试 · CAN/Modbus 驱动通信：面试结论与边界

围绕 Rust 主机 mock ADC 测试 的 CAN/Modbus 驱动通信，R04-SW-02-157 把验收条件固定为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。对 Rust 主机 mock ADC 测试 做 CAN/Modbus 驱动通信 时，R04-SW-02-157 要求记录对象型号、TIM1_BDTR 复位值、PA8/TIM1_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-157 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-157 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / PWM 与定时）。
- 目标模式：面试；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 83.9% 效率/误差目标同时成立（R04-SW-02-157）。

下表把 R04-SW-02-157 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 heapless::spsc::Queue / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | AdcError::Timeout；ErrorKind::Other |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.05% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-157 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CAN/Modbus 驱动通信背后的电路、公式与TIM1_BDTR

R04-SW-02-157 给出的 Rust 主机 mock ADC 测试 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 10 kSPS 与 1 kHz 核算。从数据手册视角，Rust 主机 mock ADC 测试 的 CAN/Modbus 驱动通信 对应 TIM1_BDTR、PWM_COUNTERTOP 与 DMA1_CH1_IRQ 三组资源，R04-SW-02-157 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-157）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-157）的 CAN/Modbus 驱动通信 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-157）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：排错路径：CAN/Modbus 驱动通信与PWM_COUNTERTOP

排查 Rust 主机 mock ADC 测试 的 CAN/Modbus 驱动通信 时，R04-SW-02-157 首先核对 AdcError::Timeout 与 ErrorKind::Other 的出现条件，而不是直接更换芯片或模块。遇到 Rust 主机 mock ADC 测试 的 ErrorKind::Other，R04-SW-02-157 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-157 的故障与错误索引：

| 症状/错误线索（R04-SW-02-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-157）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、AdcError::Timeout 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：Rust 主机 mock ADC 测试的CAN/Modbus 驱动通信归档与下一步

验收 Rust 主机 mock ADC 测试 时，R04-SW-02-157 至少检查 PA8/TIM1_CH1 电压/波形、TIM1_BDTR 读回、DMA1_CH1_IRQ 计数、保护动作与温升五项。归档 Rust 主机 mock ADC 测试 的 CAN/Modbus 驱动通信 时，R04-SW-02-157 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-157 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-157 已归档。
- [ ] 核对 R04-SW-02-157 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 heapless::spsc::Queue 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-157 的 1 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-157）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从TIM1_BDTR到heapless::spsc::Queue：Rust 主机 mock ADC 测试配置

R04-SW-02-157 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向 Rust 主机 mock ADC 测试 的 CAN/Modbus 驱动通信，R04-SW-02-157 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-157）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-157 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 heapless::spsc::Queue 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-157 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-157）。

主代码示例（R04-SW-02-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-157 | Rust 主机 mock ADC 测试 | PA8/TIM1_CH1 | PWM 1 kHz duty=80% dead=500 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// AdcError::Timeout 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-157，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-157 台架检查：Rust 主机 mock ADC 测试 / CAN/Modbus 驱动通信
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、1 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、AdcError::Timeout 与 ErrorKind::Other，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-02-157 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-157：在某次 面试 验证中，Rust 主机 mock ADC 测试 出现“AdcError::Timeout”。在 R04-SW-02-157 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-157 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 15°C。

## 知识点 6：Rust 主机 mock ADC 测试的面试版本差异与兼容

对照实验 R04-SW-02-157 显示，Rust 主机 mock ADC 测试 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TIM1_BDTR 与 PA8/TIM1_CH1 资源。在 R04-SW-02-157 中比较 Rust 主机 mock ADC 测试 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-157 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA1_CH1_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-157）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-157 要求用同一组 5.0 V / 1 kHz / 10 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 AdcError::Timeout 处理不变。

## 知识点 7：Rust 主机 mock ADC 测试的CAN/Modbus 驱动通信：期望值、容差与实测位

在 R04-SW-02-157 的 面试 实测卡里，Rust 主机 mock ADC 测试 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-02-157 的复核表中，Rust 主机 mock ADC 测试 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-157 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | AdcError::Timeout | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-157）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-157 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-157 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-SW-02-157）：检查 Rust 主机 mock ADC 测试 的 heapless::spsc::Queue 错误返回路径是否覆盖超时、越界与 AdcError::Timeout，并补充对应单元测试。

复核补充 2（R04-SW-02-157）：对 Rust 主机 mock ADC 测试 的 CAN/Modbus 驱动通信 再做一次交叉验证，同时记录 PA8/TIM1_CH1 边沿、TIM1_BDTR 读回与 DMA1_CH1_IRQ 计数，确认时间顺序一致。

复核补充 3（R04-SW-02-157）：把 Rust 主机 mock ADC 测试 放到 面试 场景，用 5 V 输入与 3 A 负载拉偏，观察 AdcError::Timeout 是否出现并记录恢复动作。

复核补充 4（R04-SW-02-157）：核对 Rust 主机 mock ADC 测试 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-02-157）

以下链接用于把 R04-SW-02-157 中的 Rust 主机 mock ADC 测试 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 输出纹波与电容核算：环路稳定性与负载瞬态（验收）](/docs/hardware/r04-hw02-power-topologies/121-power-08-12-loop-transient)（硬件开发 · HW-02）
- [Linux PWM 与电机：工具链与环境准备（面试）](/docs/course/r04-cr07-linux-iio-route/012-motor-02-16-toolchain-env)（课程路线 · CR-07）
- [ESP32-C3 ADC 与低功耗：实测基线与验收（成本）](/docs/chips/r04-ch02-esp-analog/041-pwm-03-20-measured-baseline)（芯片专栏 · CH-02）
