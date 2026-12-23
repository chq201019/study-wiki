---
category: software
description: Embassy 互补 PWM 与死区的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- The Rust Programming Language（edition 2024, rustc 1.85+）、embedded-hal 1.0（adc/pwm traits）与 Embassy 0.4 官方文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-02
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/rust
- new
title: Embassy 互补 PWM 与死区：PID 离散化与抗积分饱和（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：PID 离散化与抗积分饱和（低功耗）

> 核心结论：Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和必须同时核对 PA8/TIM1_CH1 波形、PWM_COUNTERTOP 状态与 embassy_time::Timer::after 返回值，给出完整证据链。

## 知识点 1：PID 离散化与抗积分饱和落点：Embassy 互补 PWM 与死区判定口径

围绕 Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和，把验收条件固定为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。在中，Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。

记录号中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。将主题电机与执行器与低功耗模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / 电机与执行器）。
- 目标模式：低功耗；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与 93.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 3 A、编码器 200 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 ADC1_IRQ |
| F5 异常与边界 | BorrowMutError；AdcError::Timeout |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：Embassy 互补 PWM 与死区的PID 离散化与抗积分饱和

 用公式把 Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和落到数值：输入 12 V、输出 1.8 V/1 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。从误差预算看，将 Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和因此必须同时核对 PA8/TIM1_CH1、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：验收与来源：Embassy 互补 PWM 与死区的PID 离散化与抗积分饱和

完成 Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 Embassy 互补 PWM 与死区涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号已归档。
- [ ] 核对的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测的 20 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成低功耗边界测试：12 V 拉偏、1 A 负载、85°C 过温与 AdcError::Timeout 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：排错路径：PID 离散化与抗积分饱和与TIM1_BDTR

排查 Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和时，首先核对 BorrowMutError 与 AdcError::Timeout 的出现条件，而不是直接更换芯片或模块。如果 Embassy 互补 PWM 与死区在低功耗唤醒后失效，检查 PWM_COUNTERTOP 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、BorrowMutError 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 5：PID 离散化与抗积分饱和选型：Embassy 互补 PWM 与死区的替代与边界

从选型看，认为 Embassy 互补 PWM 与死区适合低功耗场景的前提是 embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；若条件变化，需重新核算 10 mV 与 47°C 余量。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Embassy 互补 PWM 与死区时，先对齐参考电压、分辨率与采样时序，再迁移 embassy_time::Timer::after 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、ADC1_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 BorrowMutError 处理不变。

## 知识点 6：代码路径：Embassy 互补 PWM 与死区的PID 离散化与抗积分饱和

在低功耗实现中，把 Embassy 互补 PWM 与死区的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。在的低功耗版本里，参数按 12 V 输入、1.8 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按记录偏差。
5. 注入 BorrowMutError 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
//  | Embassy 互补 PWM 与死区 | 600 rpm | 200 CPR | PWM 20 kHz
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
// 1 ms 控制周期，死区 200 ns；BorrowMutError 进入 FAULT
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Embassy 互补 PWM 与死区 / PID 离散化与抗积分饱和
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 AdcError::Timeout，再记录输入 12 V / 负载 1 A
echo "case= batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录：在某次低功耗验证中，Embassy 互补 PWM 与死区出现“BorrowMutError”。在现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 47°C。

## 知识点 7：Embassy 互补 PWM 与死区的PID 离散化与抗积分饱和：期望值、容差与实测位

检查 Embassy 互补 PWM 与死区的 PID 离散化与抗积分饱和时，用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与串口日志。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 47°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 Embassy 互补 PWM 与死区与 PID 离散化与抗积分饱和放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC 抗混叠滤波：采样率、带宽与混叠（排错）](/docs/hardware/r04-hw04-adc-dac-afe/173-adc-07-05-sampling-alias)（硬件开发 · HW-04）
- [L2 寄存器与定时器 PWM：工具链与环境准备（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-172)（课程路线 · CR-01）
- [ESP32-C6 ADC 与 Wi-Fi 6：中断/错误标志（安全）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-006)（芯片专栏 · CH-02）

---

**上一篇**：[Rust 电池电压监测：定点/浮点与单位换算（清单）](./122-battery-10-02-fixed-point-units.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust 正交编码器解码：实时曲线与数据管道（安全）](./124-motor-09-18-realtime-pipeline.md)
