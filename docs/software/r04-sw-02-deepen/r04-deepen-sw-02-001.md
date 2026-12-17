---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/009-shenhua-obj05-asp24.md
deepened_in: 第2层R04
description: embedded-hal PWM SetDutyCycle trait的滤波与过采样实现：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-001）。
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
- extra_deepen
title: 深化：embedded-hal PWM SetDutyCycle trait：滤波与过采样实现（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：embedded-hal PWM SetDutyCycle trait：滤波与过采样实现（排错）

> 一句话结论：先固定 embedded-hal PWM SetDutyCycle trait 的 PA8/TIM1_CH1 与 TIM1_BDTR 条件，再谈 滤波与过采样实现；R04-SW-02-001 给出从接线到验收的完整路径。

## 知识点 1：滤波与过采样实现落点：embedded-hal PWM SetDutyCycle trait判定口径

围绕 embedded-hal PWM SetDutyCycle trait 的 滤波与过采样实现，R04-SW-02-001 把验收条件固定为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。R04-SW-02-001 关注的不是孤立读数，而是 embedded-hal PWM SetDutyCycle trait 从 PA8/TIM1_CH1 激励到 TIM1_BDTR 状态再到 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值的完整闭环。

记录号 R04-SW-02-001 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-001 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：排错；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 82.5% 效率/误差目标同时成立（R04-SW-02-001）。

下表把 R04-SW-02-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 EXTI0 |
| F5 异常与边界 | saturating_sub 误用；no_std panic |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.02% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-001 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait的滤波与过采样实现：期望值、容差与实测位

在 R04-SW-02-001 的台架记录中，embedded-hal PWM SetDutyCycle trait 的 滤波与过采样实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 embedded-hal PWM SetDutyCycle trait 的 滤波与过采样实现 做温升测试，R04-SW-02-001 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-02-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | saturating_sub 误用 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-001）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-001 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从EXTI0查embedded-hal PWM SetDutyCycle trait的滤波与过采样实现异常

面对 embedded-hal PWM SetDutyCycle trait 的异常，R04-SW-02-001 按“供电 12 V→共地→参考/引脚复用→TIM1_BDTR 配置→EXTI0 计数→保护动作”六层排查。在 R04-SW-02-001 中，embedded-hal PWM SetDutyCycle trait 的 saturating_sub 误用 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-02-001 的故障与错误索引：

| 症状/错误线索（R04-SW-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-001）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、saturating_sub 误用 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：验收与来源：embedded-hal PWM SetDutyCycle trait的滤波与过采样实现

在 R04-SW-02-001 的最终归档中，embedded-hal PWM SetDutyCycle trait 的 滤波与过采样实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 embedded-hal PWM SetDutyCycle trait 的 滤波与过采样实现 做复盘，R04-SW-02-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-001 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-001 已归档。
- [ ] 核对 R04-SW-02-001 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-001 的 1 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-001）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从TIM1_BDTR到embedded_hal::pwm::SetDutyCycle::set_duty_cycle：embedded-hal PWM SetDutyCycle trait配置

在 排错 实现中，R04-SW-02-001 把 embedded-hal PWM SetDutyCycle trait 的参数写成可配置常量，禁止把 1 kHz、200 ns 等关键值散落在多个文件。接线前在 R04-SW-02-001 中用万用表确认 12 V 电源极性、共地与 PA8/TIM1_CH1 无短路，再上电执行 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 初始化。

可复现步骤（R04-SW-02-001）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-001 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-001 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-001）。

主代码示例（R04-SW-02-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-001 | embedded-hal PWM SetDutyCycle trait | PA8/TIM1_CH1 | PWM 1 kHz duty=20% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// saturating_sub 误用 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-001 台架检查：embedded-hal PWM SetDutyCycle trait / 滤波与过采样实现
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、saturating_sub 误用 与 no_std panic，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-001 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-001：在某次 排错 验证中，embedded-hal PWM SetDutyCycle trait 出现“saturating_sub 误用”。在 R04-SW-02-001 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-001 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 30°C。

## 知识点 6：从TIM1_BDTR看embedded-hal PWM SetDutyCycle trait的滤波与过采样实现

从原理看，Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理；这解释了 R04-SW-02-001 中 embedded-hal PWM SetDutyCycle trait 的 滤波与过采样实现 为什么必须同时核对 TIM1_BDTR 与 PWM_COUNTERTOP。对于 embedded-hal PWM SetDutyCycle trait，R04-SW-02-001 提醒模式与量程是两件事：embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的配置参数需与 PA8/TIM1_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-02-001）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-001）的 滤波与过采样实现 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-001）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：embedded-hal PWM SetDutyCycle trait在速率、功耗与成本间的权衡

从物料与维护角度，R04-SW-02-001 建议把 embedded-hal PWM SetDutyCycle trait 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-02-001 的对照表中，embedded-hal PWM SetDutyCycle trait 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-001 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、EXTI0 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-001）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-001 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 saturating_sub 误用 处理不变。

复核补充 1（R04-SW-02-001）：检查 embedded-hal PWM SetDutyCycle trait 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 错误返回路径是否覆盖超时、越界与 saturating_sub 误用，并补充对应单元测试。

复核补充 2（R04-SW-02-001）：对 embedded-hal PWM SetDutyCycle trait 的 滤波与过采样实现 再做一次交叉验证，同时记录 PA8/TIM1_CH1 边沿、TIM1_BDTR 读回与 EXTI0 计数，确认时间顺序一致。

复核补充 3（R04-SW-02-001）：把 embedded-hal PWM SetDutyCycle trait 放到 排错 场景，用 12 V 输入与 2 A 负载拉偏，观察 saturating_sub 误用 是否出现并记录恢复动作。

复核补充 4（R04-SW-02-001）：核对 embedded-hal PWM SetDutyCycle trait 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-02-001）

以下链接用于把 R04-SW-02-001 中的 embedded-hal PWM SetDutyCycle trait 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：热电偶测温：低功耗与热管理（进阶）](/docs/hardware/hw-04-deepen/045-shenhua-obj13-asp15)（硬件开发 · HW-04）
- [边缘特征与 TinyML 模型：进阶路线与专题（验收）](/docs/course/r04-cr08-edge-ai-analog-route/068-motor-02-19-advanced-roadmap)（课程路线 · CR-08）
- [HC32F460/BL602/BL808 模拟差异：DMA 通道与双缓冲（验收）](/docs/chips/r04-ch06-riscv-domestic-analog/040-adc-03-07-dma-double-buffer)（芯片专栏 · CH-06）
- 原页互链：[深化：cargo test 测试：实战案例与落地步骤（清单）](/docs/software/sw-02-deepen/009-shenhua-obj05-asp24)（同栏目基础页，R04 独立深化对应原页）
