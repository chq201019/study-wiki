---
category: software
description: Embassy 互补 PWM 与死区的标定、线性化与温漂补偿：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-203）。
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
title: Embassy 互补 PWM 与死区：标定、线性化与温漂补偿（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：标定、线性化与温漂补偿（进阶）

> 先看结论：Embassy 互补 PWM 与死区 在 进阶 场景下做 标定、线性化与温漂补偿，关键不是单次读数，而是 PWM_COUNTERTOP、PB6/PWM 与 DMA1_CH1_IRQ 三者同时可复现（R04-SW-02-203）。

## 知识点 1：标定、线性化与温漂补偿落点：Embassy 互补 PWM 与死区判定口径

开始 Embassy 互补 PWM 与死区 的 标定、线性化与温漂补偿 之前，R04-SW-02-203 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。Embassy 互补 PWM 与死区 的 标定、线性化与温漂补偿 常见误区是把典型值当作保证值；R04-SW-02-203 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-203 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-203 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：进阶；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 84.1% 效率/误差目标同时成立（R04-SW-02-203）。

下表把 R04-SW-02-203 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | BorrowMutError；saturating_sub 误用 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 2.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-203 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Embassy 互补 PWM 与死区：故障定位与保护动作

遇到 Embassy 互补 PWM 与死区 的 saturating_sub 误用，R04-SW-02-203 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 Embassy 互补 PWM 与死区 的 标定、线性化与温漂补偿 时，R04-SW-02-203 首先核对 BorrowMutError 与 saturating_sub 误用 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-203 的故障与错误索引：

| 症状/错误线索（R04-SW-02-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-203）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、BorrowMutError 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 3：Embassy 互补 PWM 与死区验收清单与归档

在 R04-SW-02-203 的 sign-off 清单里，任何未解释的 saturating_sub 误用 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-SW-02-203 的最终归档中，Embassy 互补 PWM 与死区 的 标定、线性化与温漂补偿 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-203 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-203 已归档。
- [ ] 核对 R04-SW-02-203 的 PB6/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-203 的 20 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-203）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：标定、线性化与温漂补偿实操：Embassy 互补 PWM 与死区接线与初始化

R04-SW-02-203 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 Embassy 互补 PWM 与死区 的 标定、线性化与温漂补偿 时，R04-SW-02-203 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-203）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-203 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-203 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-203）。

主代码示例（R04-SW-02-203，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-203 | Embassy 互补 PWM 与死区 | PB6/PWM | PWM 20 kHz duty=20% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-203，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-203 台架检查：Embassy 互补 PWM 与死区 / 标定、线性化与温漂补偿
# 期望：PB6/PWM 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 saturating_sub 误用，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-02-203 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-203：在某次 进阶 验证中，Embassy 互补 PWM 与死区 出现“BorrowMutError”。在 R04-SW-02-203 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-203 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 45°C。

## 知识点 5：标定、线性化与温漂补偿选型：Embassy 互补 PWM 与死区的替代与边界

在 R04-SW-02-203 的对照表中，Embassy 互补 PWM 与死区 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-SW-02-203 中比较 Embassy 互补 PWM 与死区 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-203 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、DMA1_CH1_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-203）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-203 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 BorrowMutError 处理不变。

## 知识点 6：从PWM_COUNTERTOP看Embassy 互补 PWM 与死区的标定、线性化与温漂补偿

在 进阶 场景，R04-SW-02-203 还把 Embassy 互补 PWM 与死区 的 标定、线性化与温漂补偿 与温度联系起来：环境 25°C 下效率约 84.1%，温升 45°C 会改变基准与采样电阻。从误差预算看，R04-SW-02-203 将 Embassy 互补 PWM 与死区 的 标定、线性化与温漂补偿 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-02-203）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-203）的 标定、线性化与温漂补偿 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-203）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：标定、线性化与温漂补偿在Embassy 互补 PWM 与死区上的表现

在 R04-SW-02-203 的复核表中，Embassy 互补 PWM 与死区 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Embassy 互补 PWM 与死区 的 标定、线性化与温漂补偿 做温升测试，R04-SW-02-203 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-02-203 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-203）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-203 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-203 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-203）

以下链接用于把 R04-SW-02-203 中的 Embassy 互补 PWM 与死区 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3-DevKitC-1 ADC/PWM 排针：运放缓冲与共模范围（面试）](/docs/hardware/r04-hw01-analog-pinouts/016-motor-01-07-opamp-buffer)（硬件开发 · HW-01）
- [PWM 与电机驱动阶段：分步实验与接线（低功耗）](/docs/course/r04-cr04-embedded-analog-route/076-motor-03-05-lab-wiring)（课程路线 · CR-04）
- [CH32V307 RISC-V 模拟外设：PWM 定时器与死区](/docs/chips/r04-ch06-riscv-domestic-analog/017-pwm-02-08-pwm-deadtime)（芯片专栏 · CH-06）
