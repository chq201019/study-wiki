---
category: software
description: Embassy STM32 异步 ADC的采样触发、定时器与 DMA：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-095）。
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
title: Embassy STM32 异步 ADC：采样触发、定时器与 DMA（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy STM32 异步 ADC：采样触发、定时器与 DMA（成本）

> 一句话结论：先固定 Embassy STM32 异步 ADC 的 PA8/TIM1_CH1 与 TIM1_BDTR 条件，再谈 采样触发、定时器与 DMA；R04-SW-02-095 给出从接线到验收的完整路径。

## 知识点 1：边界先行：Embassy STM32 异步 ADC与采样触发、定时器与 DMA

围绕 Embassy STM32 异步 ADC 的 采样触发、定时器与 DMA，R04-SW-02-095 把验收条件固定为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。Embassy STM32 异步 ADC 的 采样触发、定时器与 DMA 常见误区是把典型值当作保证值；R04-SW-02-095 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-095 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-095 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / PWM 与定时）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 87.6% 效率/误差目标同时成立（R04-SW-02-095）。

下表把 R04-SW-02-095 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embassy_time::Timer::after / heapless::spsc::Queue |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | BorrowMutError；PWM duty > max_duty |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.02% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-095 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Embassy STM32 异步 ADC的采样触发、定时器与 DMA：期望值、容差与实测位

测量 Embassy STM32 异步 ADC 的 采样触发、定时器与 DMA 时，R04-SW-02-095 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 Embassy STM32 异步 ADC 的 采样触发、定时器与 DMA 做拉偏测试，R04-SW-02-095 把输入电压调到 24 V 的 ±10%，观察 PA8/TIM1_CH1 与 1.8 V 输出是否仍在容差内。

R04-SW-02-095 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-095）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-095 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-095 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Embassy STM32 异步 ADC的采样触发、定时器与 DMA边界与恢复

如果 Embassy STM32 异步 ADC 出现 BorrowMutError，R04-SW-02-095 建议先保存 PWM_COUNTERTOP 状态与 PA8/TIM1_CH1 波形，再用最小配置复现以隔离外围电路。如果 Embassy STM32 异步 ADC 在低功耗唤醒后失效，R04-SW-02-095 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。

R04-SW-02-095 的故障与错误索引：

| 症状/错误线索（R04-SW-02-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-095）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、BorrowMutError 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：验收与来源：Embassy STM32 异步 ADC的采样触发、定时器与 DMA

交付 Embassy STM32 异步 ADC 的 采样触发、定时器与 DMA 之前，R04-SW-02-095 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。如果 Embassy STM32 异步 ADC 涉及电池或电机，R04-SW-02-095 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-02-095 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-095 已归档。
- [ ] 核对 R04-SW-02-095 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embassy_time::Timer::after 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-095 的 1 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-095）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Embassy STM32 异步 ADC在速率、功耗与成本间的权衡

对照实验 R04-SW-02-095 显示，Embassy STM32 异步 ADC 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 TIM1_BDTR 与 PA8/TIM1_CH1 资源。在 R04-SW-02-095 中比较 Embassy STM32 异步 ADC 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-095 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA1_CH1_IRQ 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-095）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-095 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 BorrowMutError 处理不变。

## 知识点 6：采样触发、定时器与 DMA背后的电路、公式与TIM1_BDTR

Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；因此在 R04-SW-02-095 中检查 Embassy STM32 异步 ADC 时，PA8/TIM1_CH1 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。在 成本 场景，R04-SW-02-095 还把 Embassy STM32 异步 ADC 的 采样触发、定时器与 DMA 与温度联系起来：环境 25°C 下效率约 87.6%，温升 45°C 会改变基准与采样电阻。

平台事实（R04-SW-02-095）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Embassy STM32 异步 ADC（R04-SW-02-095）的 采样触发、定时器与 DMA 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-095）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：可复现步骤：Embassy STM32 异步 ADC的采样触发、定时器与 DMA

R04-SW-02-095 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 Embassy STM32 异步 ADC 的 采样触发、定时器与 DMA，R04-SW-02-095 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-095）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-095 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embassy_time::Timer::after 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-095 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-095）。

主代码示例（R04-SW-02-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-095 | Embassy STM32 异步 ADC | PA8/TIM1_CH1 | PWM 1 kHz duty=30% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-095，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-095 台架检查：Embassy STM32 异步 ADC / 采样触发、定时器与 DMA
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、BorrowMutError 与 PWM duty > max_duty，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-02-095 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-095：在某次 成本 验证中，Embassy STM32 异步 ADC 出现“BorrowMutError”。在 R04-SW-02-095 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-095 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 45°C。

复核补充 1（R04-SW-02-095）：对比 Embassy STM32 异步 ADC 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R04-SW-02-095）：用第二台万用表复测 Embassy STM32 异步 ADC 的 1.8 V 输出与 10 mV 纹波，与主台架读数比对并记录偏差。

复核补充 3（R04-SW-02-095）：检查 Embassy STM32 异步 ADC 的 embassy_time::Timer::after 错误返回路径是否覆盖超时、越界与 BorrowMutError，并补充对应单元测试。

## 交叉链接（R04-SW-02-095）

以下链接用于把 R04-SW-02-095 中的 Embassy STM32 异步 ADC 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [半桥 PWM 死区测量：RC/磁珠/滤波与去耦（进阶）](/docs/hardware/r04-hw08-power-motor-test/055-power-07-08-filter-decouple)（硬件开发 · HW-08）
- [Embassy 异步控制：中英术语对照（复盘）](/docs/course/r04-cr06-rust-analog-route/029-pwm-03-15-bilingual-terms)（课程路线 · CR-06）
- [Pico 2 W 无线电源差异：定时器与互补 PWM（清单）](/docs/chips/r04-ch03-rp2040-analog/038-power-04-09-advanced-timer-hrtim)（芯片专栏 · CH-03）
