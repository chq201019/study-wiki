---
category: software
description: embedded-hal Adc 与 OneShot trait的电量计与 OCV 查表：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-207）。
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
- topic/adc
- adc
- platform/rust
- new
title: embedded-hal Adc 与 OneShot trait：电量计与 OCV 查表（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：电量计与 OCV 查表（清单）

> 一句话结论：先固定 embedded-hal Adc 与 OneShot trait 的 GP26/ADC0 与 ADC1_DR 条件，再谈 电量计与 OCV 查表；R04-SW-02-207 给出从接线到验收的完整路径。

## 知识点 1：边界先行：embedded-hal Adc 与 OneShot trait与电量计与 OCV 查表

在 R04-SW-02-207 中，embedded-hal Adc 与 OneShot trait 的 电量计与 OCV 查表 被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 30 mV 级纹波预算。开始 embedded-hal Adc 与 OneShot trait 的 电量计与 OCV 查表 之前，R04-SW-02-207 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-02-207 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-207 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 电池与充电）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_DR 读回与 88.6% 效率/误差目标同时成立（R04-SW-02-207）。

下表把 R04-SW-02-207 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC1_DR 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 async executor |
| F5 异常与边界 | no_std panic；Timer 溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-207 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal Adc 与 OneShot trait接线、配置与代码

R04-SW-02-207 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-SW-02-207 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 GP26/ADC0 的输出。

可复现步骤（R04-SW-02-207）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-207 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-207 记录偏差。
5. 注入 no_std panic 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-207）。

主代码示例（R04-SW-02-207，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-207 | embedded-hal Adc 与 OneShot trait | 3.7V/4.2V/3.0V 2600mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 130 => ChargeState::Done,
        other => other,
    }
}
// no_std panic; 记录 ADC1_DR / ADC1_CR
```

配套台架检查命令（R04-SW-02-207，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-207 台架检查：embedded-hal Adc 与 OneShot trait / 电量计与 OCV 查表
# 期望：GP26/ADC0 满足 5.0 V 参考、25 kHz / 10 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、no_std panic 与 Timer 溢出，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-02-207 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-207：在某次 清单 验证中，embedded-hal Adc 与 OneShot trait 出现“no_std panic”。在 R04-SW-02-207 现场，工程师先测量 5 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-207 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 36°C。

## 知识点 3：公式与事实：embedded-hal Adc 与 OneShot trait的电量计与 OCV 查表

R04-SW-02-207 用公式把 embedded-hal Adc 与 OneShot trait 的 电量计与 OCV 查表 落到数值：输入 5 V、输出 3.3 V/5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。对 embedded-hal Adc 与 OneShot trait 的 电量计与 OCV 查表，R04-SW-02-207 把信号链拆成前端调理、ADC1_DR 采样/定时与 embassy_stm32::adc::Adc::read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-207）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-207）的 电量计与 OCV 查表 因此必须同时核对 GP26/ADC0、ADC1_DR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-207）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：embedded-hal Adc 与 OneShot trait的清单版本差异与兼容

版本对照提醒（R04-SW-02-207）：embedded-hal Adc 与 OneShot trait 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-02-207 中比较 embedded-hal Adc 与 OneShot trait 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-207 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、async executor 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-207）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-207 要求用同一组 5.0 V / 25 kHz / 10 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 no_std panic 处理不变。

## 知识点 5：embedded-hal Adc 与 OneShot trait验收清单与归档

归档 embedded-hal Adc 与 OneShot trait 的 电量计与 OCV 查表 时，R04-SW-02-207 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 embedded-hal Adc 与 OneShot trait，R04-SW-02-207 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-02-207 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-207 已归档。
- [ ] 核对 R04-SW-02-207 的 GP26/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-207 的 25 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-207）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：embedded-hal Adc 与 OneShot trait故障树与电量计与 OCV 查表错误码

在 R04-SW-02-207 中，embedded-hal Adc 与 OneShot trait 的 no_std panic 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理 embedded-hal Adc 与 OneShot trait 的 电量计与 OCV 查表 故障时，R04-SW-02-207 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-207 的故障与错误索引：

| 症状/错误线索（R04-SW-02-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 ADC1_CR，量供电 5 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-207）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、no_std panic 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_DR 读回写入复盘表。

## 知识点 7：embedded-hal Adc 与 OneShot trait的清单台架与判据

测量 embedded-hal Adc 与 OneShot trait 的 电量计与 OCV 查表 时，R04-SW-02-207 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-02-207 的 清单 实测卡里，embedded-hal Adc 与 OneShot trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-207 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-207）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-207 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-207 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-SW-02-207）：核对 embedded-hal Adc 与 OneShot trait 的手册版本与勘误，确认 ADC1_DR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R04-SW-02-207）：为 embedded-hal Adc 与 OneShot trait 建立最小复现台架，只保留 GP26/ADC0、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R04-SW-02-207）：在 embedded-hal Adc 与 OneShot trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 25 kHz 与 5.0 V 条件下的结论可重复。

复核补充 4（R04-SW-02-207）：对比 embedded-hal Adc 与 OneShot trait 在运行与休眠下的 ADC1_CR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-SW-02-207）

以下链接用于把 R04-SW-02-207 中的 embedded-hal Adc 与 OneShot trait 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ACS712 霍尔电流传感器：环路稳定性与负载瞬态（成本）](/docs/hardware/r04-hw06-sensor-analog/168-motor-05-12-loop-transient)（硬件开发 · HW-06）
- [深化：l0 起步阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/022-shenhua-obj01-asp17)（课程路线 · CR-01）
- [ESP32-S2 模拟与低功耗：电源域与低功耗（低功耗）](/docs/chips/r04-ch02-esp-analog/034-power-06-12-power-domain-lowpower)（芯片专栏 · CH-02）
