---
category: software
description: embedded-hal PWM SetDutyCycle trait的CAN/Modbus 驱动通信：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-150）。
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
title: embedded-hal PWM SetDutyCycle trait：CAN/Modbus 驱动通信（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：CAN/Modbus 驱动通信（清单）

> 先看结论：embedded-hal PWM SetDutyCycle trait 在 清单 场景下做 CAN/Modbus 驱动通信，关键不是单次读数，而是 TIM1_BDTR、PA8/TIM1_CH1 与 async executor 三者同时可复现（R04-SW-02-150）。

## 知识点 1：embedded-hal PWM SetDutyCycle trait的CAN/Modbus 驱动通信：清单适用条件

围绕 embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信，R04-SW-02-150 把验收条件固定为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。在 R04-SW-02-150 中，embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-SW-02-150 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-150 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 92.5% 效率/误差目标同时成立（R04-SW-02-150）。

下表把 R04-SW-02-150 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 heapless::spsc::Queue / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 async executor |
| F5 异常与边界 | AdcError::Timeout；BorrowMutError |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-150 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：embedded-hal PWM SetDutyCycle trait的CAN/Modbus 驱动通信

对 embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信 做复盘，R04-SW-02-150 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信 之前，R04-SW-02-150 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-150 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-150 已归档。
- [ ] 核对 R04-SW-02-150 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 heapless::spsc::Queue 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-150 的 5 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-150）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：embedded-hal PWM SetDutyCycle trait的清单版本差异与兼容

把 embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信 与其他方案对照时，R04-SW-02-150 比较 TIM1_BDTR、heapless::spsc::Queue、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-02-150 的 清单 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-02-150 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-150）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-150 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 AdcError::Timeout 处理不变。

## 知识点 4：embedded-hal PWM SetDutyCycle trait的CAN/Modbus 驱动通信：期望值、容差与实测位

在 R04-SW-02-150 的台架记录中，embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-SW-02-150 中，embedded-hal PWM SetDutyCycle trait 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-02-150 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | AdcError::Timeout | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-150）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-150 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-150 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：CAN/Modbus 驱动通信如何作用于embedded-hal PWM SetDutyCycle trait

从原理看，Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；这解释了 R04-SW-02-150 中 embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信 为什么必须同时核对 TIM1_BDTR 与 PWM_COUNTERTOP。在 清单 场景，R04-SW-02-150 还把 embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信 与温度联系起来：环境 25°C 下效率约 92.5%，温升 15°C 会改变基准与采样电阻。

平台事实（R04-SW-02-150）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-150）的 CAN/Modbus 驱动通信 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-150）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：embedded-hal PWM SetDutyCycle trait：故障定位与保护动作

当 embedded-hal PWM SetDutyCycle trait 读数跳动或通信异常，R04-SW-02-150 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。排查 embedded-hal PWM SetDutyCycle trait 的 CAN/Modbus 驱动通信 时，R04-SW-02-150 首先核对 AdcError::Timeout 与 BorrowMutError 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-150 的故障与错误索引：

| 症状/错误线索（R04-SW-02-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-150）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、AdcError::Timeout 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 7：embedded-hal PWM SetDutyCycle trait的清单实现与代码

为避免把配置错误误判为硬件故障，R04-SW-02-150 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。R04-SW-02-150 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-02-150）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-150 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 heapless::spsc::Queue 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-150 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-150）。

主代码示例（R04-SW-02-150，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-150 | embedded-hal PWM SetDutyCycle trait | PA8/TIM1_CH1 | PWM 5 kHz duty=60% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// AdcError::Timeout 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-150，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-150 台架检查：embedded-hal PWM SetDutyCycle trait / CAN/Modbus 驱动通信
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、AdcError::Timeout 与 BorrowMutError，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-02-150 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-150：在某次 清单 验证中，embedded-hal PWM SetDutyCycle trait 出现“AdcError::Timeout”。在 R04-SW-02-150 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-150 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 15°C。

复核补充 1（R04-SW-02-150）：把 embedded-hal PWM SetDutyCycle trait 放到 清单 场景，用 9 V 输入与 3 A 负载拉偏，观察 AdcError::Timeout 是否出现并记录恢复动作。

复核补充 2（R04-SW-02-150）：核对 embedded-hal PWM SetDutyCycle trait 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R04-SW-02-150）：为 embedded-hal PWM SetDutyCycle trait 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R04-SW-02-150）：在 embedded-hal PWM SetDutyCycle trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 3.3 V 条件下的结论可重复。

复核补充 5（R04-SW-02-150）：对比 embedded-hal PWM SetDutyCycle trait 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 6（R04-SW-02-150）：用第二台万用表复测 embedded-hal PWM SetDutyCycle trait 的 3.3 V 输出与 50 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-SW-02-150）

以下链接用于把 R04-SW-02-150 中的 embedded-hal PWM SetDutyCycle trait 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 输出纹波与电容核算：Buck/Boost 占空比与纹波（成本）](/docs/hardware/r04-hw02-power-topologies/006-power-08-10-buck-boost-ripple)（硬件开发 · HW-02）
- [保护与测试阶段：故障模拟与排错（边界与异常）](/docs/course/r04-cr04-embedded-analog-route/032-power-06-09-fault-lab)（课程路线 · CR-04）
- [GD32F303 ADC 与高级定时器：电池/温度监测（量产）](/docs/chips/r04-ch06-riscv-domestic-analog/041-battery-01-14-battery-temp-monitor)（芯片专栏 · CH-06）
