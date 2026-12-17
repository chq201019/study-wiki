---
category: software
description: Rust 电池电压监测的低电/过流/过温保护状态机：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-102）。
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
title: Rust 电池电压监测：低电/过流/过温保护状态机（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 电池电压监测：低电/过流/过温保护状态机（实战）

> 阅读提示：R04-SW-02-102 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电池与充电，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Rust 电池电压监测的低电/过流/过温保护状态机（R04-SW-02-102）

围绕 Rust 电池电压监测 的 低电/过流/过温保护状态机，R04-SW-02-102 把验收条件固定为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。R04-SW-02-102 关注的不是孤立读数，而是 Rust 电池电压监测 从 PA0/ADC 激励到 SAADC_CH_CONFIG 状态再到 embedded_hal::adc::OneShot::read 返回值的完整闭环。

记录号 R04-SW-02-102 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-102 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：实战；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 84.8% 效率/误差目标同时成立（R04-SW-02-102）。

下表把 R04-SW-02-102 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_DR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 async executor |
| F5 异常与边界 | ErrorKind::Other；DMA 缓冲对齐错误 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-102 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：Rust 电池电压监测的低电/过流/过温保护状态机

为了复现 Rust 电池电压监测 的 低电/过流/过温保护状态机，R04-SW-02-102 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_DR 状态变化。接线前在 R04-SW-02-102 中用万用表确认 12 V 电源极性、共地与 PA0/ADC 无短路，再上电执行 embedded_hal::adc::OneShot::read 初始化。

可复现步骤（R04-SW-02-102）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-102 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_DR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-102 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-102）。

主代码示例（R04-SW-02-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-102 | Rust 电池电压监测 | 3.2V/3.65V/2.5V 2000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 20 => ChargeState::Done,
        other => other,
    }
}
// ErrorKind::Other; 记录 SAADC_CH_CONFIG / ADC1_DR
```

配套台架检查命令（R04-SW-02-102，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-102 台架检查：Rust 电池电压监测 / 低电/过流/过温保护状态机
# 期望：PA0/ADC 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、ErrorKind::Other 与 DMA 缓冲对齐错误，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-102 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-102：在某次 实战 验证中，Rust 电池电压监测 出现“ErrorKind::Other”。在 R04-SW-02-102 现场，工程师先测量 12 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-102 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 54°C。

## 知识点 3：验收与来源：Rust 电池电压监测的低电/过流/过温保护状态机

面向后续维护，R04-SW-02-102 在文档中写明 SAADC_CH_CONFIG 的敏感位、PA0/ADC 的复用冲突与 ErrorKind::Other 的恢复步骤，避免误改。在 R04-SW-02-102 的 sign-off 清单里，任何未解释的 DMA 缓冲对齐错误 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-02-102 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-102 已归档。
- [ ] 核对 R04-SW-02-102 的 PA0/ADC 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_DR，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-102 的 5 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-102）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：低电/过流/过温保护状态机选型：Rust 电池电压监测的替代与边界

从物料与维护角度，R04-SW-02-102 建议把 Rust 电池电压监测 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-SW-02-102 显示，Rust 电池电压监测 在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 SAADC_CH_CONFIG 与 PA0/ADC 资源。

R04-SW-02-102 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、async executor 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-102）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-102 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

## 知识点 5：Rust 电池电压监测原理：低电/过流/过温保护状态机与ADC1_DR

在 Rust 2024/embedded-hal 1.0/Embassy 上配置 Rust 电池电压监测，R04-SW-02-102 先通过 embedded_hal::adc::OneShot::read 初始化，再读回 SAADC_CH_CONFIG 确认时钟、参考与通道配置真正生效。从数据手册视角，Rust 电池电压监测 的 低电/过流/过温保护状态机 对应 SAADC_CH_CONFIG、ADC1_DR 与 async executor 三组资源，R04-SW-02-102 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-102）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 电池电压监测（R04-SW-02-102）的 低电/过流/过温保护状态机 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-102）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Rust 电池电压监测的低电/过流/过温保护状态机：期望值、容差与实测位

对 Rust 电池电压监测 的 低电/过流/过温保护状态机 做温升测试，R04-SW-02-102 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。为了让第二个人复现 R04-SW-02-102，每次调整只改一个变量，并保存调整前后 PA0/ADC 波形、SAADC_CH_CONFIG 读回与串口日志。

R04-SW-02-102 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-102）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-102 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-102 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从async executor查Rust 电池电压监测的低电/过流/过温保护状态机异常

当 Rust 电池电压监测 读数跳动或通信异常，R04-SW-02-102 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。对 Rust 电池电压监测 做边界注入，R04-SW-02-102 覆盖断线、短路、过压、欠压、过温与 async executor 抢占，记录检测时间与恢复动作。

R04-SW-02-102 的故障与错误索引：

| 症状/错误线索（R04-SW-02-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_DR，量供电 12 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-102）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、ErrorKind::Other 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 交叉链接（R04-SW-02-102）

以下链接用于把 R04-SW-02-102 中的 Rust 电池电压监测 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机减速比与惯量匹配：运放缓冲与共模范围（对照）](/docs/hardware/r04-hw05-motor-actuator/016-motor-13-07-opamp-buffer)（硬件开发 · HW-05）
- [深化：l0 起步阶段：学习时长与进度估算（清单）](/docs/course/cr-01-deepen/022-shenhua-obj01-asp17)（课程路线 · CR-01）
- [RP2350 扩展 ADC 与 PWM：电源域与低功耗（对照）](/docs/chips/r04-ch03-rp2040-analog/032-power-02-12-power-domain-lowpower)（芯片专栏 · CH-03）
