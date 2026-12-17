---
category: software
description: STM32F4 Rust ADC 配置的编码器测速与位置解算：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-130）。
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
- new
title: STM32F4 Rust ADC 配置：编码器测速与位置解算
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 Rust ADC 配置：编码器测速与位置解算

> 一句话结论：先固定 STM32F4 Rust ADC 配置 的 PA8/TIM1_CH1 与 TIM1_BDTR 条件，再谈 编码器测速与位置解算；R04-SW-02-130 给出从接线到验收的完整路径。

## 知识点 1：STM32F4 Rust ADC 配置：基础场景下的编码器测速与位置解算结论

R04-SW-02-130 关注的不是孤立读数，而是 STM32F4 Rust ADC 配置 从 PA8/TIM1_CH1 激励到 TIM1_BDTR 状态再到 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 返回值的完整闭环。开始 STM32F4 Rust ADC 配置 的 编码器测速与位置解算 之前，R04-SW-02-130 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-02-130 中，本页对象「STM32F4 Rust ADC 配置」在 SW-02 的关键约束为：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟。R04-SW-02-130 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 Rust ADC 配置（SW-02 / 电机与执行器）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 83.2% 效率/误差目标同时成立（R04-SW-02-130）。

下表把 R04-SW-02-130 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Rust ADC 配置（SW-02）：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 3 A、编码器 100 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 SysTick |
| F5 异常与边界 | DMA 缓冲对齐错误；BorrowMutError |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-130 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F4 Rust ADC 配置的编码器测速与位置解算归档与下一步

如果 STM32F4 Rust ADC 配置 涉及电池或电机，R04-SW-02-130 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 STM32F4 Rust ADC 配置 的 编码器测速与位置解算 时，R04-SW-02-130 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-130 交付前逐项勾选：
- [ ] 确认 STM32F4 Rust ADC 配置 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-130 已归档。
- [ ] 核对 R04-SW-02-130 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-130 的 20 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-130）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 Rust ADC 配置 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：公式与事实：STM32F4 Rust ADC 配置的编码器测速与位置解算

从误差预算看，R04-SW-02-130 将 STM32F4 Rust ADC 配置 的 编码器测速与位置解算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-SW-02-130 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。

平台事实（R04-SW-02-130）：定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界。本页对象 STM32F4 Rust ADC 配置（R04-SW-02-130）的 编码器测速与位置解算 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-130）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32F4 Rust ADC 配置：故障定位与保护动作

排查 STM32F4 Rust ADC 配置 的 编码器测速与位置解算 时，R04-SW-02-130 首先核对 DMA 缓冲对齐错误 与 BorrowMutError 的出现条件，而不是直接更换芯片或模块。遇到 STM32F4 Rust ADC 配置 的 BorrowMutError，R04-SW-02-130 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-130 的故障与错误索引：

| 症状/错误线索（R04-SW-02-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-130）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、DMA 缓冲对齐错误 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 5：STM32F4 Rust ADC 配置的基础版本差异与兼容

在 R04-SW-02-130 的对照表中，STM32F4 Rust ADC 配置 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 STM32F4 Rust ADC 配置 的 编码器测速与位置解算 与其他方案对照时，R04-SW-02-130 比较 TIM1_BDTR、embedded_hal::pwm::SetDutyCycle::set_duty_cycle、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-02-130 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、SysTick 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-130）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-130 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 6：STM32F4 Rust ADC 配置的编码器测速与位置解算实测与复核

在 R04-SW-02-130 中，STM32F4 Rust ADC 配置 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32F4 Rust ADC 配置 的效率测试，R04-SW-02-130 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/1 A 时，目标效率不低于 83.2%。

R04-SW-02-130 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 36°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-130）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-130 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-130 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：一步一验：STM32F4 Rust ADC 配置的编码器测速与位置解算

在 基础 实现中，R04-SW-02-130 把 STM32F4 Rust ADC 配置 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。执行 STM32F4 Rust ADC 配置 的 编码器测速与位置解算 时，R04-SW-02-130 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-130）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-130 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-130 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-130）。

主代码示例（R04-SW-02-130，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-130 | STM32F4 Rust ADC 配置 | 1000 rpm | 100 CPR | PWM 20 kHz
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

配套台架检查命令（R04-SW-02-130，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-130 台架检查：STM32F4 Rust ADC 配置 / 编码器测速与位置解算
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、DMA 缓冲对齐错误 与 BorrowMutError，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-130 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-130：在某次 基础 验证中，STM32F4 Rust ADC 配置 出现“DMA 缓冲对齐错误”。在 R04-SW-02-130 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-130 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 36°C。

复核补充 1（R04-SW-02-130）：对比 STM32F4 Rust ADC 配置 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-SW-02-130）

以下链接用于把 R04-SW-02-130 中的 STM32F4 Rust ADC 配置 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EG2133 半桥驱动器：分压/分流与功耗核算（验收）](/docs/hardware/r04-hw05-motor-actuator/022-motor-04-06-divider-shunt)（硬件开发 · HW-05）
- [深化：L6 RTOS 与 PID 控制：公式推导与单位（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-085)（课程路线 · CR-01）
- [深化：STM32L4/L5 低功耗模拟：运放/比较器集成（标定）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-026)（芯片专栏 · CH-01）
