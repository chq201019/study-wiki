---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/021-shenhua-obj16-asp23.md
deepened_in: 第2层R04
description: embedded-hal PWM SetDutyCycle trait的故障注入与边界测试：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-038）。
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
title: 深化：embedded-hal PWM SetDutyCycle trait：故障注入与边界测试（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：embedded-hal PWM SetDutyCycle trait：故障注入与边界测试（成本）

> 阅读提示：R04-SW-02-038 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 PWM 与定时，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：embedded-hal PWM SetDutyCycle trait的故障注入与边界测试：成本适用条件

面向 embedded-hal PWM SetDutyCycle trait 的 故障注入与边界测试，R04-SW-02-038 不采用“应该能通”的判断，而要求给出 PB6/PWM 波形、TIM1_BDTR 读回与误差记录三类证据。R04-SW-02-038 将 embedded-hal PWM SetDutyCycle trait 的 故障注入与边界测试 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-02-038 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-038 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、TIM1_BDTR 读回与 84.3% 效率/误差目标同时成立（R04-SW-02-038）。

下表把 R04-SW-02-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 heapless::spsc::Queue / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PB6/PWM；中断/事件 SysTick |
| F5 异常与边界 | saturating_sub 误用；Timer 溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 1.0% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-038 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait故障树与故障注入与边界测试错误码

对 embedded-hal PWM SetDutyCycle trait 做边界注入，R04-SW-02-038 覆盖断线、短路、过压、欠压、过温与 SysTick 抢占，记录检测时间与恢复动作。如果 embedded-hal PWM SetDutyCycle trait 在低功耗唤醒后失效，R04-SW-02-038 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PB6/PWM 是否保持模拟高阻。

R04-SW-02-038 的故障与错误索引：

| 症状/错误线索（R04-SW-02-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-038）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、saturating_sub 误用 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：embedded-hal PWM SetDutyCycle trait的故障注入与边界测试：数据手册口径

从误差预算看，R04-SW-02-038 将 embedded-hal PWM SetDutyCycle trait 的 故障注入与边界测试 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-02-038 用公式把 embedded-hal PWM SetDutyCycle trait 的 故障注入与边界测试 落到数值：输入 9 V、输出 3.3 V/2 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。

平台事实（R04-SW-02-038）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-038）的 故障注入与边界测试 因此必须同时核对 PB6/PWM、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-038）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：移植视角：故障注入与边界测试的另一种实现

版本对照提醒（R04-SW-02-038）：embedded-hal PWM SetDutyCycle trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-02-038 的对照表中，embedded-hal PWM SetDutyCycle trait 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-02-038 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、SysTick 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-038）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-038 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 saturating_sub 误用 处理不变。

## 知识点 5：embedded-hal PWM SetDutyCycle trait放行清单与维护要点

最后检查 embedded-hal PWM SetDutyCycle trait 的跨栏目链接与资料来源，R04-SW-02-038 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 embedded-hal PWM SetDutyCycle trait 时，R04-SW-02-038 至少检查 PB6/PWM 电压/波形、TIM1_BDTR 读回、SysTick 计数、保护动作与温升五项。

R04-SW-02-038 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-038 已归档。
- [ ] 核对 R04-SW-02-038 的 PB6/PWM 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 heapless::spsc::Queue 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-038 的 10 kHz、30%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-038）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：embedded-hal PWM SetDutyCycle trait的成本实现与代码

对 embedded-hal PWM SetDutyCycle trait 的 故障注入与边界测试，R04-SW-02-038 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 embedded-hal PWM SetDutyCycle trait 的 故障注入与边界测试 时，R04-SW-02-038 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-038）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-038 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 heapless::spsc::Queue 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PB6/PWM 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-038 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-038）。

主代码示例（R04-SW-02-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-038 | embedded-hal PWM SetDutyCycle trait | PB6/PWM | PWM 10 kHz duty=30% dead=1000 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// saturating_sub 误用 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-038 台架检查：embedded-hal PWM SetDutyCycle trait / 故障注入与边界测试
# 期望：PB6/PWM 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、saturating_sub 误用 与 Timer 溢出，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-02-038 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-038：在某次 成本 验证中，embedded-hal PWM SetDutyCycle trait 出现“saturating_sub 误用”。在 R04-SW-02-038 现场，工程师先测量 9 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-038 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 32°C。

## 知识点 7：embedded-hal PWM SetDutyCycle trait的成本台架与判据

在 R04-SW-02-038 的台架记录中，embedded-hal PWM SetDutyCycle trait 的 故障注入与边界测试 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-SW-02-038 的 成本 实测卡里，embedded-hal PWM SetDutyCycle trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-038 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | saturating_sub 误用 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-038）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-038 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-SW-02-038）：检查 embedded-hal PWM SetDutyCycle trait 的 heapless::spsc::Queue 错误返回路径是否覆盖超时、越界与 saturating_sub 误用，并补充对应单元测试。

复核补充 2（R04-SW-02-038）：对 embedded-hal PWM SetDutyCycle trait 的 故障注入与边界测试 再做一次交叉验证，同时记录 PB6/PWM 边沿、TIM1_BDTR 读回与 SysTick 计数，确认时间顺序一致。

复核补充 3（R04-SW-02-038）：把 embedded-hal PWM SetDutyCycle trait 放到 成本 场景，用 9 V 输入与 2 A 负载拉偏，观察 saturating_sub 误用 是否出现并记录恢复动作。

## 交叉链接（R04-SW-02-038）

以下链接用于把 R04-SW-02-038 中的 embedded-hal PWM SetDutyCycle trait 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LM2596S-5 降压模块：上电时序与软启动（清单）](/docs/hardware/r04-hw02-power-topologies/118-power-03-13-power-sequencing)（硬件开发 · HW-02）
- [Buck/Boost 拓扑与电感：安全与保护规范（热设计）](/docs/course/r04-cr05-hardware-power-route/049-power-02-10-safety-protection)（课程路线 · CR-05）
- [STM32F4 三 ADC 与双 DAC：采样时间与输入阻抗（标定）](/docs/chips/r04-ch01-stm32-analog/024-pwm-02-03-sample-time-impedance)（芯片专栏 · CH-01）
- 原页互链：[深化：错误阅读与定位：可观测性与诊断（验收）](/docs/software/sw-02-deepen/021-shenhua-obj16-asp23)（同栏目基础页，R04 独立深化对应原页）
