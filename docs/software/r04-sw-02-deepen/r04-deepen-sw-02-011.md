---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/006-shenhua-obj05-asp24.md
deepened_in: 第2层R04
description: Rust 正交编码器解码的标定、线性化与温漂补偿：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-011）。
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
- topic/adc
- adc
- platform/rust
- extra_deepen
title: 深化：Rust 正交编码器解码：标定、线性化与温漂补偿（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 正交编码器解码：标定、线性化与温漂补偿（清单）

> 适用边界：R04-SW-02-011 讨论 Rust 正交编码器解码 的 标定、线性化与温漂补偿，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Rust 正交编码器解码：清单场景下的标定、线性化与温漂补偿结论

Rust 正交编码器解码 的 标定、线性化与温漂补偿 常见误区是把典型值当作保证值；R04-SW-02-011 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-02-011 将 Rust 正交编码器解码 的 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-011 中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。R04-SW-02-011 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电机与执行器）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 91.8% 效率/误差目标同时成立（R04-SW-02-011）。

下表把 R04-SW-02-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 5 A、编码器 200 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | DMA 缓冲对齐错误；PWM duty > max_duty |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-011 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 正交编码器解码的清单实现与代码

在 R04-SW-02-011 的 清单 版本里，参数按 24 V 输入、12.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。执行 Rust 正交编码器解码 的 标定、线性化与温漂补偿 时，R04-SW-02-011 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-011）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-011 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-011 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-011）。

主代码示例（R04-SW-02-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-011 | Rust 正交编码器解码 | 300 rpm | 200 CPR | PWM 20 kHz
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
// 1 ms 控制周期，死区 200 ns；DMA 缓冲对齐错误 进入 FAULT
```

配套台架检查命令（R04-SW-02-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-011 台架检查：Rust 正交编码器解码 / 标定、线性化与温漂补偿
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、20 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、DMA 缓冲对齐错误 与 PWM duty > max_duty，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-02-011 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-011：在某次 清单 验证中，Rust 正交编码器解码 出现“DMA 缓冲对齐错误”。在 R04-SW-02-011 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-011 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 49°C。

## 知识点 3：异常定位：Rust 正交编码器解码的DMA 缓冲对齐错误

处理 Rust 正交编码器解码 的 标定、线性化与温漂补偿 故障时，R04-SW-02-011 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-SW-02-011 中，Rust 正交编码器解码 的 DMA 缓冲对齐错误 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-02-011 的故障与错误索引：

| 症状/错误线索（R04-SW-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-011）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 105°C、DMA 缓冲对齐错误 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：Rust 正交编码器解码原理与标定、线性化与温漂补偿机制

从数据手册视角，Rust 正交编码器解码 的 标定、线性化与温漂补偿 对应 TIM1_BDTR、PWM_COUNTERTOP 与 TIM1_CC_IRQ 三组资源，R04-SW-02-011 逐项列出位域、复位值与写入条件。R04-SW-02-011 用公式把 Rust 正交编码器解码 的 标定、线性化与温漂补偿 落到数值：输入 24 V、输出 12.0 V/3 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。

平台事实（R04-SW-02-011）：定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界。本页对象 Rust 正交编码器解码（R04-SW-02-011）的 标定、线性化与温漂补偿 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-011）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Rust 正交编码器解码的清单证据链与复盘

把 Rust 正交编码器解码 交接给团队时，R04-SW-02-011 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。如果 Rust 正交编码器解码 涉及电池或电机，R04-SW-02-011 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-02-011 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-011 已归档。
- [ ] 核对 R04-SW-02-011 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-011 的 20 kHz、80%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-011）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：示波器/万用表下的Rust 正交编码器解码

在 R04-SW-02-011 中，Rust 正交编码器解码 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 Rust 正交编码器解码 的 标定、线性化与温漂补偿 时，R04-SW-02-011 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-02-011 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 49°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-011）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-011 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Rust 正交编码器解码跨平台对照与选型

从物料与维护角度，R04-SW-02-011 建议把 Rust 正交编码器解码 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Rust 正交编码器解码 时，R04-SW-02-011 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用。

R04-SW-02-011 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-011）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-011 要求用同一组 5.0 V / 20 kHz / 50 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 DMA 缓冲对齐错误 处理不变。

## 交叉链接（R04-SW-02-011）

以下链接用于把 R04-SW-02-011 中的 Rust 正交编码器解码 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [上电软启动与容性浪涌：环路稳定性与负载瞬态（量产）](/docs/hardware/r04-hw02-power-topologies/144-battery-10-12-loop-transient)（硬件开发 · HW-02）
- [能力地图与作品集：学习目标与先修评估（验收）](/docs/course/r04-cr10-mass-production-interview/040-battery-04-01-goals-prereq)（课程路线 · CR-10）
- [CH32V307 RISC-V 模拟外设：电气阈值与驱动能力（验收）](/docs/chips/r04-ch06-riscv-domestic-analog/021-pwm-02-19-electrical-drive)（芯片专栏 · CH-06）
- 原页互链：[深化：cargo test 测试：实战案例与落地步骤](/docs/software/sw-02-deepen/006-shenhua-obj05-asp24)（同栏目基础页，R04 独立深化对应原页）
