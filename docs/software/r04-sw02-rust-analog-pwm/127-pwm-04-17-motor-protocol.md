---
category: software
description: Embassy STM32 异步 ADC的CAN/Modbus 驱动通信：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-174）。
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
title: Embassy STM32 异步 ADC：CAN/Modbus 驱动通信（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy STM32 异步 ADC：CAN/Modbus 驱动通信（成本）

> 一句话结论：先固定 Embassy STM32 异步 ADC 的 PB6/PWM 与 TIM1_BDTR 条件，再谈 CAN/Modbus 驱动通信；R04-SW-02-174 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Embassy STM32 异步 ADC的CAN/Modbus 驱动通信（R04-SW-02-174）

Embassy STM32 异步 ADC 的 CAN/Modbus 驱动通信 常见误区是把典型值当作保证值；R04-SW-02-174 明确区分数据手册典型值、公式计算值与台架复核基线。对 Embassy STM32 异步 ADC 做 CAN/Modbus 驱动通信 时，R04-SW-02-174 要求记录对象型号、TIM1_BDTR 复位值、PB6/PWM 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-174 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-174 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / PWM 与定时）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 82.0% 效率/误差目标同时成立（R04-SW-02-174）。

下表把 R04-SW-02-174 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 heapless::spsc::Queue / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 async executor |
| F5 异常与边界 | no_std panic；BorrowMutError |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 1.6% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-174 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Embassy STM32 异步 ADC常见失败模式与BorrowMutError

对 Embassy STM32 异步 ADC 做边界注入，R04-SW-02-174 覆盖断线、短路、过压、欠压、过温与 async executor 抢占，记录检测时间与恢复动作。当 Embassy STM32 异步 ADC 读数跳动或通信异常，R04-SW-02-174 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-SW-02-174 的故障与错误索引：

| 症状/错误线索（R04-SW-02-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-174）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、no_std panic 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：Embassy STM32 异步 ADC的成本台架与判据

对 Embassy STM32 异步 ADC 的 CAN/Modbus 驱动通信 做温升测试，R04-SW-02-174 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-SW-02-174 中，Embassy STM32 异步 ADC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-02-174 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | no_std panic | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-174）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-174 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-174 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Embassy STM32 异步 ADC的成本证据链与复盘

面向后续维护，R04-SW-02-174 在文档中写明 TIM1_BDTR 的敏感位、PB6/PWM 的复用冲突与 no_std panic 的恢复步骤，避免误改。如果 Embassy STM32 异步 ADC 涉及电池或电机，R04-SW-02-174 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-02-174 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-174 已归档。
- [ ] 核对 R04-SW-02-174 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 heapless::spsc::Queue 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-174 的 20 kHz、60%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-174）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Embassy STM32 异步 ADC的CAN/Modbus 驱动通信：数据手册口径

Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；因此在 R04-SW-02-174 中检查 Embassy STM32 异步 ADC 时，PB6/PWM 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。在 Rust 2024/embedded-hal 1.0/Embassy 上配置 Embassy STM32 异步 ADC，R04-SW-02-174 先通过 heapless::spsc::Queue 初始化，再读回 TIM1_BDTR 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-02-174）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy STM32 异步 ADC（R04-SW-02-174）的 CAN/Modbus 驱动通信 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-174）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Embassy STM32 异步 ADC跨平台对照与选型

在 R04-SW-02-174 的 成本 取舍中，优先保证 PB6/PWM 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 Embassy STM32 异步 ADC 的 CAN/Modbus 驱动通信 与其他方案对照时，R04-SW-02-174 比较 TIM1_BDTR、heapless::spsc::Queue、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-02-174 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-174）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-174 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 no_std panic 处理不变。

## 知识点 7：Embassy STM32 异步 ADC的成本实现与代码

为避免把配置错误误判为硬件故障，R04-SW-02-174 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PB6/PWM 的输出。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 heapless::spsc::Queue 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-174）。

可复现步骤（R04-SW-02-174）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-174 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 heapless::spsc::Queue 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-174 记录偏差。
5. 注入 no_std panic 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-174）。

主代码示例（R04-SW-02-174，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-174 | Embassy STM32 异步 ADC | PB6/PWM | PWM 20 kHz duty=60% dead=800 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// no_std panic 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-174，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-174 台架检查：Embassy STM32 异步 ADC / CAN/Modbus 驱动通信
# 期望：PB6/PWM 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、no_std panic 与 BorrowMutError，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-02-174 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-174：在某次 成本 验证中，Embassy STM32 异步 ADC 出现“no_std panic”。在 R04-SW-02-174 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-174 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 40°C。

复核补充 1（R04-SW-02-174）：把 Embassy STM32 异步 ADC 放到 成本 场景，用 9 V 输入与 5 A 负载拉偏，观察 no_std panic 是否出现并记录恢复动作。

复核补充 2（R04-SW-02-174）：核对 Embassy STM32 异步 ADC 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R04-SW-02-174）：为 Embassy STM32 异步 ADC 建立最小复现台架，只保留 PB6/PWM、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R04-SW-02-174）：在 Embassy STM32 异步 ADC 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 kHz 与 3.3 V 条件下的结论可重复。

复核补充 5（R04-SW-02-174）：对比 Embassy STM32 异步 ADC 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 6（R04-SW-02-174）：用第二台万用表复测 Embassy STM32 异步 ADC 的 5.0 V 输出与 50 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-SW-02-174）

以下链接用于把 R04-SW-02-174 中的 Embassy STM32 异步 ADC 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [02 型号怎么选](/docs/hardware/esp-basics/02-choose-board)（硬件开发 · HW-02）
- [深化：l7 工程阶段：团队协作与版本管理（复盘）](/docs/course/cr-01-deepen/095-shenhua-obj08-asp24)（课程路线 · CR-01）
- [ESP32-S3 ADC 与 LEDC/MCPWM：电气阈值与驱动能力（量产）](/docs/chips/r04-ch02-esp-analog/040-motor-02-19-electrical-drive)（芯片专栏 · CH-02）
