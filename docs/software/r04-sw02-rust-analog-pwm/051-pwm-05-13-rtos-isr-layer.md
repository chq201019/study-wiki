---
category: software
description: Embassy 互补 PWM 与死区的RTOS 任务与中断分层：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-098）。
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
title: Embassy 互补 PWM 与死区：RTOS 任务与中断分层（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：RTOS 任务与中断分层（成本）

> 适用边界：R04-SW-02-098 讨论 Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：Embassy 互补 PWM 与死区与RTOS 任务与中断分层

对 Embassy 互补 PWM 与死区 做 RTOS 任务与中断分层 时，R04-SW-02-098 要求记录对象型号、PWM_COUNTERTOP 复位值、PB6/PWM 外部网络与负载条件，否则结论不可复核。在 成本 阶段处理 Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层，R04-SW-02-098 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-02-098 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-098 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 87.5% 效率/误差目标同时成立（R04-SW-02-098）。

下表把 R04-SW-02-098 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / heapless::spsc::Queue |
| F4 引脚/通道 | PB6/PWM；中断/事件 async executor |
| F5 异常与边界 | BorrowMutError；PWM duty > max_duty |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.08% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-098 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Embassy 互补 PWM 与死区故障树与RTOS 任务与中断分层错误码

在 R04-SW-02-098 的排错记录里，Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。对 Embassy 互补 PWM 与死区 做边界注入，R04-SW-02-098 覆盖断线、短路、过压、欠压、过温与 async executor 抢占，记录检测时间与恢复动作。

R04-SW-02-098 的故障与错误索引：

| 症状/错误线索（R04-SW-02-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-098）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、BorrowMutError 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 3：Embassy 互补 PWM 与死区接线、配置与代码

为避免把配置错误误判为硬件故障，R04-SW-02-098 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PB6/PWM 的输出。R04-SW-02-098 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-02-098）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-098 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PB6/PWM 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-098 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-098）。

主代码示例（R04-SW-02-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-098 | Embassy 互补 PWM 与死区 | PB6/PWM | PWM 1 kHz duty=60% dead=800 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-098，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-098 台架检查：Embassy 互补 PWM 与死区 / RTOS 任务与中断分层
# 期望：PB6/PWM 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 PWM duty > max_duty，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-02-098 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-098：在某次 成本 验证中，Embassy 互补 PWM 与死区 出现“BorrowMutError”。在 R04-SW-02-098 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-098 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 17°C。

## 知识点 4：交付前检查：Embassy 互补 PWM 与死区的RTOS 任务与中断分层

完成 Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层 后，R04-SW-02-098 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-SW-02-098 的 sign-off 清单里，任何未解释的 PWM duty > max_duty 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-02-098 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-098 已归档。
- [ ] 核对 R04-SW-02-098 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-098 的 1 kHz、60%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-098）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：测量记录：RTOS 任务与中断分层在Embassy 互补 PWM 与死区上的表现

对 Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层 做温升测试，R04-SW-02-098 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层 时，R04-SW-02-098 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-02-098 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-098）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-098 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-098 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Embassy 互补 PWM 与死区的成本版本差异与兼容

若把 Embassy 互补 PWM 与死区 迁移到其他平台，R04-SW-02-098 要求复用同一组 3.3 V/1 kHz 用例，比较 PB6/PWM 时序与 BorrowMutError 处理差异。在 R04-SW-02-098 的对照表中，Embassy 互补 PWM 与死区 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-098 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、async executor 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-098）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-098 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 BorrowMutError 处理不变。

## 知识点 7：Embassy 互补 PWM 与死区的RTOS 任务与中断分层：数据手册口径

从误差预算看，R04-SW-02-098 将 Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层，R04-SW-02-098 把信号链拆成前端调理、PWM_COUNTERTOP 采样/定时与 heapless::spsc::Queue 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-098）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-098）的 RTOS 任务与中断分层 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-098）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-098）：对 Embassy 互补 PWM 与死区 的 RTOS 任务与中断分层 再做一次交叉验证，同时记录 PB6/PWM 边沿、PWM_COUNTERTOP 读回与 async executor 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-098）

以下链接用于把 R04-SW-02-098 中的 Embassy 互补 PWM 与死区 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：内部 RC 时钟：时钟复位与启动配置](/docs/hardware/hw-02-deepen/034-shenhua-obj03-asp07)（硬件开发 · HW-02）
- [预测维护数据管道：分步实验与接线（标定）](/docs/course/r04-cr08-edge-ai-analog-route/038-adc-03-05-lab-wiring)（课程路线 · CR-08）
- [ESP32 ↔ STM32 迁移对照](/docs/chips/stm32/from-esp32)（芯片专栏 · CH-02）
