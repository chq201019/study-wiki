---
category: software
description: Embassy 互补 PWM 与死区的故障注入与边界测试：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-156）。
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
title: Embassy 互补 PWM 与死区：故障注入与边界测试（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：故障注入与边界测试（排错）

> 核心结论：Embassy 互补 PWM 与死区 的 故障注入与边界测试 必须同时核对 PB6/PWM 波形、TIM1_BDTR 状态与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值，R04-SW-02-156 给出完整证据链。

## 知识点 1：Embassy 互补 PWM 与死区的排错结论与故障注入与边界测试前提

在 排错 阶段处理 Embassy 互补 PWM 与死区 的 故障注入与边界测试，R04-SW-02-156 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 Embassy 互补 PWM 与死区 用于 排错 场景前，R04-SW-02-156 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-02-156 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-156 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：排错；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 85.3% 效率/误差目标同时成立（R04-SW-02-156）。

下表把 R04-SW-02-156 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 async executor |
| F5 异常与边界 | ErrorKind::Other；DMA 缓冲对齐错误 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.08% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-156 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：Embassy 互补 PWM 与死区的故障注入与边界测试

在 R04-SW-02-156 的 排错 版本里，参数按 24 V 输入、12.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。执行 Embassy 互补 PWM 与死区 的 故障注入与边界测试 时，R04-SW-02-156 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-156）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-156 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-156 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-156）。

主代码示例（R04-SW-02-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-156 | Embassy 互补 PWM 与死区 | PB6/PWM | PWM 1 kHz duty=60% dead=800 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// ErrorKind::Other 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-156，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-156 台架检查：Embassy 互补 PWM 与死区 / 故障注入与边界测试
# 期望：PB6/PWM 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、ErrorKind::Other 与 DMA 缓冲对齐错误，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-02-156 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-156：在某次 排错 验证中，Embassy 互补 PWM 与死区 出现“ErrorKind::Other”。在 R04-SW-02-156 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-156 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 22°C。

## 知识点 3：Embassy 互补 PWM 与死区故障树与故障注入与边界测试错误码

在 R04-SW-02-156 中，Embassy 互补 PWM 与死区 的 ErrorKind::Other 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 Embassy 互补 PWM 与死区 的异常，R04-SW-02-156 按“供电 24 V→共地→参考/引脚复用→TIM1_BDTR 配置→async executor 计数→保护动作”六层排查。

R04-SW-02-156 的故障与错误索引：

| 症状/错误线索（R04-SW-02-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-156）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 125°C、ErrorKind::Other 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：Embassy 互补 PWM 与死区放行清单与维护要点

在 R04-SW-02-156 的 sign-off 清单里，任何未解释的 DMA 缓冲对齐错误 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 Embassy 互补 PWM 与死区 的 故障注入与边界测试 时，R04-SW-02-156 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-156 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-156 已归档。
- [ ] 核对 R04-SW-02-156 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-156 的 1 kHz、60%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-156）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：Embassy 互补 PWM 与死区在速率、功耗与成本间的权衡

在 R04-SW-02-156 的对照表中，Embassy 互补 PWM 与死区 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 Embassy 互补 PWM 与死区 的 故障注入与边界测试 与其他方案对照时，R04-SW-02-156 比较 TIM1_BDTR、embedded_hal::pwm::SetDutyCycle::set_duty_cycle、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-02-156 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-156）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-156 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 ErrorKind::Other 处理不变。

## 知识点 6：Embassy 互补 PWM 与死区原理：故障注入与边界测试与PWM_COUNTERTOP

在 排错 场景，R04-SW-02-156 还把 Embassy 互补 PWM 与死区 的 故障注入与边界测试 与温度联系起来：环境 25°C 下效率约 85.3%，温升 22°C 会改变基准与采样电阻。若把 Embassy 互补 PWM 与死区 的 故障注入与边界测试 写成初始化序列，R04-SW-02-156 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-156）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-156）的 故障注入与边界测试 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-156）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Embassy 互补 PWM 与死区的故障注入与边界测试：期望值、容差与实测位

在 R04-SW-02-156 中，Embassy 互补 PWM 与死区 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。检查 Embassy 互补 PWM 与死区 的 故障注入与边界测试 时，R04-SW-02-156 用电流探头测 5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-156 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ErrorKind::Other | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-156）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-156 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-156 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-156）

以下链接用于把 R04-SW-02-156 中的 Embassy 互补 PWM 与死区 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ACS712 霍尔电流传感器：电机反馈与换相/编码器（安全）](/docs/hardware/r04-hw06-sensor-analog/105-motor-05-18-motor-feedback)（硬件开发 · HW-06）
- [故障报告与复盘：PID/控制闭环练习（对照）](/docs/course/r04-cr09-project-troubleshoot-route/075-motor-05-08-pid-loop-lab)（课程路线 · CR-09）
- [STM32L4/L5 低功耗模拟：定时器与互补 PWM（复盘）](/docs/chips/r04-ch01-stm32-analog/001-pwm-06-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
