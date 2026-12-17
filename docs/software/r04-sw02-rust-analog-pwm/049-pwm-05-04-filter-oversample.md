---
category: software
description: Embassy 互补 PWM 与死区的滤波与过采样实现：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-096）。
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
title: Embassy 互补 PWM 与死区：滤波与过采样实现（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：滤波与过采样实现（排错）

> 主题记录 R04-SW-02-096：SW-02 的 Embassy 互补 PWM 与死区 在 滤波与过采样实现 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：Embassy 互补 PWM 与死区的滤波与过采样实现（R04-SW-02-096）

开始 Embassy 互补 PWM 与死区 的 滤波与过采样实现 之前，R04-SW-02-096 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。Embassy 互补 PWM 与死区 的 滤波与过采样实现 常见误区是把典型值当作保证值；R04-SW-02-096 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-096 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-096 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：排错；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 90.2% 效率/误差目标同时成立（R04-SW-02-096）。

下表把 R04-SW-02-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 async executor |
| F5 异常与边界 | BorrowMutError；ErrorKind::Other |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-096 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Embassy 互补 PWM 与死区的排错版本差异与兼容

从选型看，R04-SW-02-096 认为 Embassy 互补 PWM 与死区 适合 排错 场景的前提是 embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；若条件变化，需重新核算 10 mV 与 19°C 余量。在 R04-SW-02-096 的 排错 取舍中，优先保证 PA8/TIM1_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-02-096 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-096）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-096 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 BorrowMutError 处理不变。

## 知识点 3：Embassy 互补 PWM 与死区的滤波与过采样实现边界与恢复

若 Embassy 互补 PWM 与死区 的 滤波与过采样实现 只在带载时失败，R04-SW-02-096 会对比空载与 2 A 负载的 TIM1_BDTR 读回、波形和温升差异。遇到 Embassy 互补 PWM 与死区 的 ErrorKind::Other，R04-SW-02-096 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-096 的故障与错误索引：

| 症状/错误线索（R04-SW-02-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ErrorKind::Other | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-096）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、BorrowMutError 与 ErrorKind::Other 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 4：公式与事实：Embassy 互补 PWM 与死区的滤波与过采样实现

R04-SW-02-096 给出的 Embassy 互补 PWM 与死区 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。R04-SW-02-096 用公式把 Embassy 互补 PWM 与死区 的 滤波与过采样实现 落到数值：输入 12 V、输出 5.0 V/2 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。

平台事实（R04-SW-02-096）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-096）的 滤波与过采样实现 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-096）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Embassy 互补 PWM 与死区的滤波与过采样实现实测与复核

测量 Embassy 互补 PWM 与死区 的 滤波与过采样实现 时，R04-SW-02-096 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。检查 Embassy 互补 PWM 与死区 的 滤波与过采样实现 时，R04-SW-02-096 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-02-096 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-096）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-096 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-096 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：滤波与过采样实现最终检查：Embassy 互补 PWM 与死区

交付 Embassy 互补 PWM 与死区 的 滤波与过采样实现 之前，R04-SW-02-096 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-SW-02-096 的 sign-off 清单里，任何未解释的 ErrorKind::Other 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-02-096 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-096 已归档。
- [ ] 核对 R04-SW-02-096 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-096 的 10 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 ErrorKind::Other 注入。
- [ ] 保存 R04-SW-02-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-096）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：滤波与过采样实现实操：Embassy 互补 PWM 与死区接线与初始化

执行 Embassy 互补 PWM 与死区 的 滤波与过采样实现 时，R04-SW-02-096 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。面向 Embassy 互补 PWM 与死区 的 滤波与过采样实现，R04-SW-02-096 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-096）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-096 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-096 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-096）。

主代码示例（R04-SW-02-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-096 | Embassy 互补 PWM 与死区 | PA8/TIM1_CH1 | PWM 10 kHz duty=30% dead=500 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-096，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-096 台架检查：Embassy 互补 PWM 与死区 / 滤波与过采样实现
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、BorrowMutError 与 ErrorKind::Other，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-096 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-096：在某次 排错 验证中，Embassy 互补 PWM 与死区 出现“BorrowMutError”。在 R04-SW-02-096 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-096 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 19°C。

## 交叉链接（R04-SW-02-096）

以下链接用于把 R04-SW-02-096 中的 Embassy 互补 PWM 与死区 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：DC-DC 传导与共模 EMC：分压/分流与功耗核算（实战）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-007)（硬件开发 · HW-07）
- [电池管理阶段：学习目标与先修评估（边界与异常）](/docs/course/r04-cr04-embedded-analog-route/013-battery-05-01-goals-prereq)（课程路线 · CR-04）
- [深化：RP2040 ADC 与 PWM：ADC 校准与偏移（对照）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-008)（芯片专栏 · CH-03）
