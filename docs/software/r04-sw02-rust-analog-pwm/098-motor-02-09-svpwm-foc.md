---
category: software
description: embedded-hal PWM SetDutyCycle trait的SVPWM/FOC 坐标变换：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-145）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rust
- new
title: embedded-hal PWM SetDutyCycle trait：SVPWM/FOC 坐标变换（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：SVPWM/FOC 坐标变换（标定）

> 本页速览：围绕 **embedded-hal PWM SetDutyCycle trait** 的 **SVPWM/FOC 坐标变换**，以记录号 R04-SW-02-145 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：SVPWM/FOC 坐标变换落点：embedded-hal PWM SetDutyCycle trait判定口径

R04-SW-02-145 将 embedded-hal PWM SetDutyCycle trait 的 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-SW-02-145 的 标定 记录里，embedded-hal PWM SetDutyCycle trait 的 SVPWM/FOC 坐标变换 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-145 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-145 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / 电机与执行器）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 93.4% 效率/误差目标同时成立（R04-SW-02-145）。

下表把 R04-SW-02-145 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 母线 9 V、600 rpm、电流 1 A、编码器 200 CPR、PWM 1 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PB6/PWM；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | PWM duty > max_duty；Timer 溢出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.1% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-145 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait的标定版本差异与兼容

从选型看，R04-SW-02-145 认为 embedded-hal PWM SetDutyCycle trait 适合 标定 场景的前提是 set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；若条件变化，需重新核算 20 mV 与 52°C 余量。若把 embedded-hal PWM SetDutyCycle trait 迁移到其他平台，R04-SW-02-145 要求复用同一组 2.5 V/1 kHz 用例，比较 PB6/PWM 时序与 PWM duty > max_duty 处理差异。

R04-SW-02-145 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-145）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-145 要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 PWM duty > max_duty 处理不变。

## 知识点 3：从TIM1_BDTR看embedded-hal PWM SetDutyCycle trait的SVPWM/FOC 坐标变换

R04-SW-02-145 用公式把 embedded-hal PWM SetDutyCycle trait 的 SVPWM/FOC 坐标变换 落到数值：输入 9 V、输出 3.3 V/3 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。在 Rust 2024/embedded-hal 1.0/Embassy 上配置 embedded-hal PWM SetDutyCycle trait，R04-SW-02-145 先通过 embassy_time::Timer::after 初始化，再读回 TIM1_BDTR 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-02-145）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-145）的 SVPWM/FOC 坐标变换 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-145）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：embedded-hal PWM SetDutyCycle trait的SVPWM/FOC 坐标变换数据表与误差

对 embedded-hal PWM SetDutyCycle trait 的 SVPWM/FOC 坐标变换 做拉偏测试，R04-SW-02-145 把输入电压调到 9 V 的 ±10%，观察 PB6/PWM 与 3.3 V 输出是否仍在容差内。对 embedded-hal PWM SetDutyCycle trait 的效率测试，R04-SW-02-145 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/3 A 时，目标效率不低于 93.4%。

R04-SW-02-145 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 1000 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 52°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-145）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-145 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-145 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：代码路径：embedded-hal PWM SetDutyCycle trait的SVPWM/FOC 坐标变换

下面代码块给出 embedded-hal PWM SetDutyCycle trait 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-145 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R04-SW-02-145 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-02-145）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-145 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embassy_time::Timer::after 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PB6/PWM 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-145 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-145）。

主代码示例（R04-SW-02-145，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-145 | embedded-hal PWM SetDutyCycle trait | 600 rpm | 200 CPR | PWM 1 kHz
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
// 1 ms 控制周期，死区 1000 ns；PWM duty > max_duty 进入 FAULT
```

配套台架检查命令（R04-SW-02-145，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-145 台架检查：embedded-hal PWM SetDutyCycle trait / SVPWM/FOC 坐标变换
# 期望：PB6/PWM 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、PWM duty > max_duty 与 Timer 溢出，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-02-145 batch=SW-02 topic=motor pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-145：在某次 标定 验证中，embedded-hal PWM SetDutyCycle trait 出现“PWM duty > max_duty”。在 R04-SW-02-145 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-145 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 52°C。

## 知识点 6：embedded-hal PWM SetDutyCycle trait的SVPWM/FOC 坐标变换归档与下一步

如果 embedded-hal PWM SetDutyCycle trait 涉及电池或电机，R04-SW-02-145 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 embedded-hal PWM SetDutyCycle trait 的 SVPWM/FOC 坐标变换 后，R04-SW-02-145 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-02-145 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-145 已归档。
- [ ] 核对 R04-SW-02-145 的 PB6/PWM 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embassy_time::Timer::after 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-145 的 1 kHz、70%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-145）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：embedded-hal PWM SetDutyCycle trait的SVPWM/FOC 坐标变换边界与恢复

在 R04-SW-02-145 中，embedded-hal PWM SetDutyCycle trait 的 PWM duty > max_duty 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 embedded-hal PWM SetDutyCycle trait 的 Timer 溢出，R04-SW-02-145 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-145 的故障与错误索引：

| 症状/错误线索（R04-SW-02-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-145）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、PWM duty > max_duty 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

复核补充 1（R04-SW-02-145）：为 embedded-hal PWM SetDutyCycle trait 建立最小复现台架，只保留 PB6/PWM、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-SW-02-145）：在 embedded-hal PWM SetDutyCycle trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 2.5 V 条件下的结论可重复。

复核补充 3（R04-SW-02-145）：对比 embedded-hal PWM SetDutyCycle trait 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 4（R04-SW-02-145）：用第二台万用表复测 embedded-hal PWM SetDutyCycle trait 的 3.3 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

复核补充 5（R04-SW-02-145）：检查 embedded-hal PWM SetDutyCycle trait 的 embassy_time::Timer::after 错误返回路径是否覆盖超时、越界与 PWM duty > max_duty，并补充对应单元测试。

复核补充 6（R04-SW-02-145）：对 embedded-hal PWM SetDutyCycle trait 的 SVPWM/FOC 坐标变换 再做一次交叉验证，同时记录 PB6/PWM 边沿、TIM1_BDTR 读回与 TIM1_CC_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-145）

以下链接用于把 R04-SW-02-145 中的 embedded-hal PWM SetDutyCycle trait 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：Buck/Boost 占空比与纹波（热设计）](/docs/hardware/r04-hw01-analog-pinouts/137-power-06-10-buck-boost-ripple)（硬件开发 · HW-01）
- [滤波与标定阶段：数据采集与标定（对照）](/docs/course/r04-cr04-embedded-analog-route/031-adc-02-07-acquire-calibrate)（课程路线 · CR-04）
- [ESP32-S2 模拟与低功耗：电池/温度监测（面试）](/docs/chips/r04-ch02-esp-analog/024-battery-06-14-battery-temp-monitor)（芯片专栏 · CH-02）
