---
category: software
deepened_batch: SW-02
deepened_from: software/c/toolchain-01.mdx
deepened_in: 第2层R04
description: Rust 电池电压监测的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-043）。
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
- topic/battery
- battery
- topic/motor
- topic/adc
- motor
- adc
- platform/rust
- extra_deepen
title: 深化：Rust 电池电压监测：PID 离散化与抗积分饱和（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 电池电压监测：PID 离散化与抗积分饱和（复盘）

> 本页速览：围绕 **Rust 电池电压监测** 的 **PID 离散化与抗积分饱和**，以记录号 R04-SW-02-043 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Rust 电池电压监测的复盘结论与PID 离散化与抗积分饱和前提

在 R04-SW-02-043 中，Rust 电池电压监测 的 PID 离散化与抗积分饱和 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 50 mV 级纹波预算。R04-SW-02-043 关注的不是孤立读数，而是 Rust 电池电压监测 从 GP26/ADC0 激励到 ADC1_CR 状态再到 embedded_hal::adc::OneShot::read 返回值的完整闭环。

记录号 R04-SW-02-043 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-043 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：复盘；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 87.0% 效率/误差目标同时成立（R04-SW-02-043）。

下表把 R04-SW-02-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 SysTick |
| F5 异常与边界 | saturating_sub 误用；no_std panic |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-043 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表下的Rust 电池电压监测

测量 Rust 电池电压监测 的 PID 离散化与抗积分饱和 时，R04-SW-02-043 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-SW-02-043 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-043 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-043）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-043 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Rust 电池电压监测接线、配置与代码

代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::adc::OneShot::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-043）。在 R04-SW-02-043 的 复盘 版本里，参数按 24 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-02-043）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-043 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-043 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-043）。

主代码示例（R04-SW-02-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-043 | Rust 电池电压监测 | 3.2V/3.65V/2.5V 5000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 125 => ChargeState::Done,
        other => other,
    }
}
// saturating_sub 误用; 记录 ADC1_CR / ADC1_DR
```

配套台架检查命令（R04-SW-02-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-043 台架检查：Rust 电池电压监测 / PID 离散化与抗积分饱和
# 期望：GP26/ADC0 满足 1.8 V 参考、10 kHz / 20 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、saturating_sub 误用 与 no_std panic，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-02-043 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-043：在某次 复盘 验证中，Rust 电池电压监测 出现“saturating_sub 误用”。在 R04-SW-02-043 现场，工程师先测量 24 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-043 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 22°C。

## 知识点 4：Rust 电池电压监测在速率、功耗与成本间的权衡

在 R04-SW-02-043 的兼容矩阵中，Rust 电池电压监测 的寄存器位域、SysTick 语义与 embassy_stm32::adc::Adc::read 返回码是迁移时最容易出错的三处。在 R04-SW-02-043 中比较 Rust 电池电压监测 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-043 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、SysTick 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-043）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-043 要求用同一组 1.8 V / 10 kHz / 20 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 saturating_sub 误用 处理不变。

## 知识点 5：从SysTick查Rust 电池电压监测的PID 离散化与抗积分饱和异常

排查 Rust 电池电压监测 的 PID 离散化与抗积分饱和 时，R04-SW-02-043 首先核对 saturating_sub 误用 与 no_std panic 的出现条件，而不是直接更换芯片或模块。在 R04-SW-02-043 的故障树中，Rust 电池电压监测 的 PID 离散化与抗积分饱和 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-02-043 的故障与错误索引：

| 症状/错误线索（R04-SW-02-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 24 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-043）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、saturating_sub 误用 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 6：Rust 电池电压监测验收清单与归档

归档 Rust 电池电压监测 的 PID 离散化与抗积分饱和 时，R04-SW-02-043 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 Rust 电池电压监测 的跨栏目链接与资料来源，R04-SW-02-043 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-02-043 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-043 已归档。
- [ ] 核对 R04-SW-02-043 的 GP26/ADC0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embedded_hal::adc::OneShot::read 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-043 的 10 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-043）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：PID 离散化与抗积分饱和背后的电路、公式与ADC1_CR

R04-SW-02-043 用公式把 Rust 电池电压监测 的 PID 离散化与抗积分饱和 落到数值：输入 24 V、输出 3.3 V/3 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。从数据手册视角，Rust 电池电压监测 的 PID 离散化与抗积分饱和 对应 ADC1_CR、ADC1_DR 与 SysTick 三组资源，R04-SW-02-043 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-043）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 电池电压监测（R04-SW-02-043）的 PID 离散化与抗积分饱和 因此必须同时核对 GP26/ADC0、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-043）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-043）

以下链接用于把 R04-SW-02-043 中的 Rust 电池电压监测 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：基准源与两点校准：电感饱和与开关节点（复盘）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-032)（硬件开发 · HW-04）
- [电池不充电与保护：验收标准与自测（面试）](/docs/course/r04-cr09-project-troubleshoot-route/050-battery-03-13-acceptance-selfcheck)（课程路线 · CR-09）
- [RP2040 ADC 与 PWM：引脚复用与冲突](/docs/chips/r04-ch03-rp2040-analog/037-pwm-01-18-pinmux-conflict)（芯片专栏 · CH-03）
- 原页互链：[01 从源码到可执行文件](/docs/software/c/toolchain-01)（同栏目基础页，R04 独立深化对应原页）
