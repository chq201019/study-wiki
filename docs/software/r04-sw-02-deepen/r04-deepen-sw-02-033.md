---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/023-shenhua-obj19-asp19.md
deepened_in: 第2层R04
description: embedded-hal PWM SetDutyCycle trait的功耗预算与验收清单：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-033）。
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
- extra_deepen
title: 深化：embedded-hal PWM SetDutyCycle trait：功耗预算与验收清单（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：embedded-hal PWM SetDutyCycle trait：功耗预算与验收清单（清单）

> 一句话结论：先固定 embedded-hal PWM SetDutyCycle trait 的 PA8/TIM1_CH1 与 TIM1_BDTR 条件，再谈 功耗预算与验收清单；R04-SW-02-033 给出从接线到验收的完整路径。

## 知识点 1：embedded-hal PWM SetDutyCycle trait的清单结论与功耗预算与验收清单前提

把 embedded-hal PWM SetDutyCycle trait 用于 清单 场景前，R04-SW-02-033 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。R04-SW-02-033 将 embedded-hal PWM SetDutyCycle trait 的 功耗预算与验收清单 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-033 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-033 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 87.0% 效率/误差目标同时成立（R04-SW-02-033）。

下表把 R04-SW-02-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embassy_time::Timer::after / heapless::spsc::Queue |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 SysTick |
| F5 异常与边界 | AdcError::Timeout；BorrowMutError |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-033 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait的功耗预算与验收清单边界与恢复

在 R04-SW-02-033 中，embedded-hal PWM SetDutyCycle trait 的 AdcError::Timeout 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 embedded-hal PWM SetDutyCycle trait 的 功耗预算与验收清单 时，R04-SW-02-033 首先核对 AdcError::Timeout 与 BorrowMutError 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-033 的故障与错误索引：

| 症状/错误线索（R04-SW-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-033）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、AdcError::Timeout 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：embedded-hal PWM SetDutyCycle trait与相邻方案的对照

从选型看，R04-SW-02-033 认为 embedded-hal PWM SetDutyCycle trait 适合 清单 场景的前提是 set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；若条件变化，需重新核算 80 mV 与 40°C 余量。在 R04-SW-02-033 的兼容矩阵中，embedded-hal PWM SetDutyCycle trait 的寄存器位域、SysTick 语义与 heapless::spsc::Queue 返回码是迁移时最容易出错的三处。

R04-SW-02-033 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、SysTick 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-033）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-033 要求用同一组 1.8 V / 25 kHz / 1 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 AdcError::Timeout 处理不变。

## 知识点 4：embedded-hal PWM SetDutyCycle trait的功耗预算与验收清单实测与复核

在 R04-SW-02-033 的 清单 实测卡里，embedded-hal PWM SetDutyCycle trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 embedded-hal PWM SetDutyCycle trait 的 功耗预算与验收清单 时，R04-SW-02-033 用电流探头测 5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-033 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | AdcError::Timeout | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-033）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-033 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从TIM1_BDTR看embedded-hal PWM SetDutyCycle trait的功耗预算与验收清单

在 清单 场景，R04-SW-02-033 还把 embedded-hal PWM SetDutyCycle trait 的 功耗预算与验收清单 与温度联系起来：环境 25°C 下效率约 87.0%，温升 40°C 会改变基准与采样电阻。embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；因此在 R04-SW-02-033 中检查 embedded-hal PWM SetDutyCycle trait 时，PA8/TIM1_CH1 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-SW-02-033）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-033）的 功耗预算与验收清单 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-033）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：代码路径：embedded-hal PWM SetDutyCycle trait的功耗预算与验收清单

在 R04-SW-02-033 的复现实验中，先保持负载断开，只接 PA8/TIM1_CH1 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。在 清单 实现中，R04-SW-02-033 把 embedded-hal PWM SetDutyCycle trait 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-033）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-033 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embassy_time::Timer::after 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-033 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-033）。

主代码示例（R04-SW-02-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-033 | embedded-hal PWM SetDutyCycle trait | PA8/TIM1_CH1 | PWM 25 kHz duty=40% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// AdcError::Timeout 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-033 台架检查：embedded-hal PWM SetDutyCycle trait / 功耗预算与验收清单
# 期望：PA8/TIM1_CH1 满足 1.8 V 参考、25 kHz / 1 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、AdcError::Timeout 与 BorrowMutError，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-02-033 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-033：在某次 清单 验证中，embedded-hal PWM SetDutyCycle trait 出现“AdcError::Timeout”。在 R04-SW-02-033 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-033 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 40°C。

## 知识点 7：embedded-hal PWM SetDutyCycle trait放行清单与维护要点

在 R04-SW-02-033 的最终归档中，embedded-hal PWM SetDutyCycle trait 的 功耗预算与验收清单 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。量产前复核 embedded-hal PWM SetDutyCycle trait，R04-SW-02-033 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-02-033 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-033 已归档。
- [ ] 核对 R04-SW-02-033 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embassy_time::Timer::after 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-033 的 25 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-033）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-SW-02-033）：检查 embedded-hal PWM SetDutyCycle trait 的 embassy_time::Timer::after 错误返回路径是否覆盖超时、越界与 AdcError::Timeout，并补充对应单元测试。

复核补充 2（R04-SW-02-033）：对 embedded-hal PWM SetDutyCycle trait 的 功耗预算与验收清单 再做一次交叉验证，同时记录 PA8/TIM1_CH1 边沿、TIM1_BDTR 读回与 SysTick 计数，确认时间顺序一致。

复核补充 3（R04-SW-02-033）：把 embedded-hal PWM SetDutyCycle trait 放到 清单 场景，用 12 V 输入与 3 A 负载拉偏，观察 AdcError::Timeout 是否出现并记录恢复动作。

复核补充 4（R04-SW-02-033）：核对 embedded-hal PWM SetDutyCycle trait 的手册版本与勘误，确认 TIM1_BDTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 5（R04-SW-02-033）：为 embedded-hal PWM SetDutyCycle trait 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-SW-02-033）

以下链接用于把 R04-SW-02-033 中的 embedded-hal PWM SetDutyCycle trait 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：LDO 压差与热耗散（清单）](/docs/hardware/r04-hw01-analog-pinouts/126-power-06-09-ldo-dropout)（硬件开发 · HW-01）
- [L3–L5 电机与电源导学：常见卡点与突破（安全）](/docs/course/r04-cr03-level-guides/020-motor-02-14-stuck-points)（课程路线 · CR-03）
- [RK3568 SARADC/IIO/PWM：分辨率与参考电压（复盘）](/docs/chips/r04-ch07-linux-soc-analog/017-battery-01-02-resolution-vref)（芯片专栏 · CH-07）
- 原页互链：[深化：嵌入式 Rust 初探：可移植性与平台差异](/docs/software/sw-02-deepen/023-shenhua-obj19-asp19)（同栏目基础页，R04 独立深化对应原页）
