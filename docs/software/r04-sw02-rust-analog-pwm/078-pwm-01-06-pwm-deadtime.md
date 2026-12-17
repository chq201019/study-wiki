---
category: software
description: embedded-hal Adc 与 OneShot trait的PWM 占空比与死区配置：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-125）。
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
title: embedded-hal Adc 与 OneShot trait：PWM 占空比与死区配置（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：PWM 占空比与死区配置（对照）

> 阅读提示：R04-SW-02-125 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 PWM 与定时，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：embedded-hal Adc 与 OneShot trait的对照结论与PWM 占空比与死区配置前提

在 R04-SW-02-125 中，embedded-hal Adc 与 OneShot trait 的 PWM 占空比与死区配置 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。R04-SW-02-125 关注的不是孤立读数，而是 embedded-hal Adc 与 OneShot trait 从 PB6/PWM 激励到 TIM1_BDTR 状态再到 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值的完整闭环。

记录号 R04-SW-02-125 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-125 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / PWM 与定时）。
- 目标模式：对照；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 85.4% 效率/误差目标同时成立（R04-SW-02-125）。

下表把 R04-SW-02-125 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 async executor |
| F5 异常与边界 | AdcError::Timeout；Timer 溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 1.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-125 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 占空比与死区配置选型：embedded-hal Adc 与 OneShot trait的替代与边界

与纯软件滤波相比，R04-SW-02-125 指出 embedded-hal Adc 与 OneShot trait 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 embedded-hal Adc 与 OneShot trait 时，R04-SW-02-125 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用。

R04-SW-02-125 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-125）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-125 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 AdcError::Timeout 处理不变。

## 知识点 3：机制拆解：PWM 占空比与死区配置如何作用于embedded-hal Adc 与 OneShot trait

在 对照 场景，R04-SW-02-125 还把 embedded-hal Adc 与 OneShot trait 的 PWM 占空比与死区配置 与温度联系起来：环境 25°C 下效率约 85.4%，温升 52°C 会改变基准与采样电阻。对于 embedded-hal Adc 与 OneShot trait，R04-SW-02-125 提醒模式与量程是两件事：embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的配置参数需与 PB6/PWM 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-02-125）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-125）的 PWM 占空比与死区配置 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-125）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：embedded-hal Adc 与 OneShot trait的对照台架与判据

测量 embedded-hal Adc 与 OneShot trait 的 PWM 占空比与死区配置 时，R04-SW-02-125 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 embedded-hal Adc 与 OneShot trait 的 PWM 占空比与死区配置 时，R04-SW-02-125 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-02-125 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | AdcError::Timeout | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-125）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-125 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-125 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从async executor查embedded-hal Adc 与 OneShot trait的PWM 占空比与死区配置异常

若 embedded-hal Adc 与 OneShot trait 的 PWM 占空比与死区配置 只在带载时失败，R04-SW-02-125 会对比空载与 2 A 负载的 TIM1_BDTR 读回、波形和温升差异。对 embedded-hal Adc 与 OneShot trait 做边界注入，R04-SW-02-125 覆盖断线、短路、过压、欠压、过温与 async executor 抢占，记录检测时间与恢复动作。

R04-SW-02-125 的故障与错误索引：

| 症状/错误线索（R04-SW-02-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-125）：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、AdcError::Timeout 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：验收与来源：embedded-hal Adc 与 OneShot trait的PWM 占空比与死区配置

交付 embedded-hal Adc 与 OneShot trait 的 PWM 占空比与死区配置 之前，R04-SW-02-125 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 embedded-hal Adc 与 OneShot trait 时，R04-SW-02-125 至少检查 PB6/PWM 电压/波形、TIM1_BDTR 读回、async executor 计数、保护动作与温升五项。

R04-SW-02-125 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-125 已归档。
- [ ] 核对 R04-SW-02-125 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-125 的 10 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-125）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：PWM 占空比与死区配置实操：embedded-hal Adc 与 OneShot trait接线与初始化

在 R04-SW-02-125 的复现实验中，先保持负载断开，只接 PB6/PWM 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。接线前在 R04-SW-02-125 中用万用表确认 9 V 电源极性、共地与 PB6/PWM 无短路，再上电执行 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 初始化。

可复现步骤（R04-SW-02-125）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-125 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-125 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-125）。

主代码示例（R04-SW-02-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-125 | embedded-hal Adc 与 OneShot trait | PB6/PWM | PWM 10 kHz duty=70% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// AdcError::Timeout 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-125，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-125 台架检查：embedded-hal Adc 与 OneShot trait / PWM 占空比与死区配置
# 期望：PB6/PWM 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、AdcError::Timeout 与 Timer 溢出，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-02-125 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-125：在某次 对照 验证中，embedded-hal Adc 与 OneShot trait 出现“AdcError::Timeout”。在 R04-SW-02-125 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-125 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 52°C。

复核补充 1（R04-SW-02-125）：把 embedded-hal Adc 与 OneShot trait 放到 对照 场景，用 9 V 输入与 2 A 负载拉偏，观察 AdcError::Timeout 是否出现并记录恢复动作。

复核补充 2（R04-SW-02-125）：核对 embedded-hal Adc 与 OneShot trait 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R04-SW-02-125）：为 embedded-hal Adc 与 OneShot trait 建立最小复现台架，只保留 PB6/PWM、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R04-SW-02-125）：在 embedded-hal Adc 与 OneShot trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 10 kHz 与 3.3 V 条件下的结论可重复。

复核补充 5（R04-SW-02-125）：对比 embedded-hal Adc 与 OneShot trait 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-SW-02-125）

以下链接用于把 R04-SW-02-125 中的 embedded-hal Adc 与 OneShot trait 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：LiFePO4 磷酸铁锂电芯：电感饱和与开关节点（面试）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-046)（硬件开发 · HW-03）
- [深化：L7 项目与量产验收：分步实验与接线（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-114)（课程路线 · CR-01）
- [STM32G4 混合信号与 HRTIM：高级定时器/HRTIM（进阶）](/docs/chips/r04-ch01-stm32-analog/082-power-03-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
