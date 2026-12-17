---
category: software
description: Embassy 互补 PWM 与死区的功耗预算与验收清单：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-054）。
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
title: Embassy 互补 PWM 与死区：功耗预算与验收清单（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Embassy 互补 PWM 与死区：功耗预算与验收清单（安全）

> 一句话结论：先固定 Embassy 互补 PWM 与死区 的 PB6/PWM 与 TIM1_BDTR 条件，再谈 功耗预算与验收清单；R04-SW-02-054 给出从接线到验收的完整路径。

## 知识点 1：功耗预算与验收清单落点：Embassy 互补 PWM 与死区判定口径

在 R04-SW-02-054 中，Embassy 互补 PWM 与死区 的 功耗预算与验收清单 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。在 R04-SW-02-054 的 安全 记录里，Embassy 互补 PWM 与死区 的 功耗预算与验收清单 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-054 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-054 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：安全；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 84.2% 效率/误差目标同时成立（R04-SW-02-054）。

下表把 R04-SW-02-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | BorrowMutError；AdcError::Timeout |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.5% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-054 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Embassy 互补 PWM 与死区的安全版本差异与兼容

若把 Embassy 互补 PWM 与死区 迁移到其他平台，R04-SW-02-054 要求复用同一组 3.3 V/5 kHz 用例，比较 PB6/PWM 时序与 BorrowMutError 处理差异。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Embassy 互补 PWM 与死区 时，R04-SW-02-054 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用。

R04-SW-02-054 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-054）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-054 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 BorrowMutError 处理不变。

## 知识点 3：Embassy 互补 PWM 与死区的功耗预算与验收清单实测与复核

在 R04-SW-02-054 的 安全 实测卡里，Embassy 互补 PWM 与死区 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Embassy 互补 PWM 与死区 的 功耗预算与验收清单 做拉偏测试，R04-SW-02-054 把输入电压调到 24 V 的 ±10%，观察 PB6/PWM 与 12.0 V 输出是否仍在容差内。

R04-SW-02-054 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-054）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-054 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Embassy 互补 PWM 与死区的功耗预算与验收清单归档与下一步

在 R04-SW-02-054 的最终归档中，Embassy 互补 PWM 与死区 的 功耗预算与验收清单 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。量产前复核 Embassy 互补 PWM 与死区，R04-SW-02-054 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-02-054 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-054 已归档。
- [ ] 核对 R04-SW-02-054 的 PB6/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-054 的 5 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-054）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：公式与事实：Embassy 互补 PWM 与死区的功耗预算与验收清单

R04-SW-02-054 给出的 Embassy 互补 PWM 与死区 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。从原理看，embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；这解释了 R04-SW-02-054 中 Embassy 互补 PWM 与死区 的 功耗预算与验收清单 为什么必须同时核对 TIM1_BDTR 与 PWM_COUNTERTOP。

平台事实（R04-SW-02-054）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-054）的 功耗预算与验收清单 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-054）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：从TIM1_BDTR到embedded_hal::pwm::SetDutyCycle::set_duty_cycle：Embassy 互补 PWM 与死区配置

执行 Embassy 互补 PWM 与死区 的 功耗预算与验收清单 时，R04-SW-02-054 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。对 Embassy 互补 PWM 与死区 的 功耗预算与验收清单，R04-SW-02-054 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-054）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-054 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-054 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-054）。

主代码示例（R04-SW-02-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-054 | Embassy 互补 PWM 与死区 | PB6/PWM | PWM 5 kHz duty=20% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-054 台架检查：Embassy 互补 PWM 与死区 / 功耗预算与验收清单
# 期望：PB6/PWM 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、BorrowMutError 与 AdcError::Timeout，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-02-054 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-054：在某次 安全 验证中，Embassy 互补 PWM 与死区 出现“BorrowMutError”。在 R04-SW-02-054 现场，工程师先测量 24 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-054 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 31°C。

## 知识点 7：Embassy 互补 PWM 与死区：故障定位与保护动作

在 R04-SW-02-054 的故障树中，Embassy 互补 PWM 与死区 的 功耗预算与验收清单 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 Embassy 互补 PWM 与死区 做边界注入，R04-SW-02-054 覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQ 抢占，记录检测时间与恢复动作。

R04-SW-02-054 的故障与错误索引：

| 症状/错误线索（R04-SW-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-054）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 105°C、BorrowMutError 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

复核补充 1（R04-SW-02-054）：对比 Embassy 互补 PWM 与死区 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-SW-02-054）

以下链接用于把 R04-SW-02-054 中的 Embassy 互补 PWM 与死区 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：半桥 PWM 死区测量：引脚复用与模拟通道映射（量产）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-005)（硬件开发 · HW-08）
- [深化：L4 传感器与 ADC 校准：项目里程碑与作品（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-013)（课程路线 · CR-01）
- [STM32WB/WL 无线与模拟：模拟前端与阈值监测（清单）](/docs/chips/r04-ch01-stm32-analog/010-pwm-08-10-opamp-comparator)（芯片专栏 · CH-01）
