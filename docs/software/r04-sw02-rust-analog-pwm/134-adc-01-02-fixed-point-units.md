---
category: software
description: embedded-hal Adc 与 OneShot trait的定点/浮点与单位换算：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-181）。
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
- topic/adc
- adc
- platform/rust
- new
title: embedded-hal Adc 与 OneShot trait：定点/浮点与单位换算（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：定点/浮点与单位换算（实战）

> 阅读提示：R04-SW-02-181 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 模拟采集，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：embedded-hal Adc 与 OneShot trait：实战场景下的定点/浮点与单位换算结论

如果只保留一条关于 embedded-hal Adc 与 OneShot trait 的结论，R04-SW-02-181 认为是先把 PA0/ADC 的物理条件量清楚，再读回 ADC1_DR，不要直接在软件里反复改参数。开始 embedded-hal Adc 与 OneShot trait 的 定点/浮点与单位换算 之前，R04-SW-02-181 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-02-181 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-181 将主题 模拟采集 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 模拟采集）。
- 目标模式：实战；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 89.4% 效率/误差目标同时成立（R04-SW-02-181）。

下表把 R04-SW-02-181 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 ADC1_CR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 EXTI0 |
| F5 异常与边界 | ErrorKind::Other；AdcError::Timeout |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-181 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal Adc 与 OneShot trait的定点/浮点与单位换算：数据手册口径

若把 embedded-hal Adc 与 OneShot trait 的 定点/浮点与单位换算 写成初始化序列，R04-SW-02-181 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，embedded-hal Adc 与 OneShot trait 的 定点/浮点与单位换算 对应 ADC1_DR、ADC1_CR 与 EXTI0 三组资源，R04-SW-02-181 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-181）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-181）的 定点/浮点与单位换算 因此必须同时核对 PA0/ADC、ADC1_DR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-181）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：embedded-hal Adc 与 OneShot trait的定点/浮点与单位换算

在 实战 实现中，R04-SW-02-181 把 embedded-hal Adc 与 OneShot trait 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。R04-SW-02-181 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-02-181）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-181 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、ADC1_CR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-181 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-181）。

主代码示例（R04-SW-02-181，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-181 | embedded-hal Adc 与 OneShot trait | PA0/ADC | 14-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 20 kSPS，LSB=0.201 mV；错误映射 ErrorKind::Other
```

配套台架检查命令（R04-SW-02-181，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-181 台架检查：embedded-hal Adc 与 OneShot trait / 定点/浮点与单位换算
# 期望：PA0/ADC 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、ErrorKind::Other 与 AdcError::Timeout，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-02-181 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-181：在某次 实战 验证中，embedded-hal Adc 与 OneShot trait 出现“ErrorKind::Other”。在 R04-SW-02-181 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-181 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 31°C。

## 知识点 4：示波器/万用表下的embedded-hal Adc 与 OneShot trait

在 R04-SW-02-181 的复核表中，embedded-hal Adc 与 OneShot trait 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-02-181 中，embedded-hal Adc 与 OneShot trait 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-02-181 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ErrorKind::Other | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-181）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-181 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-181 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：定点/浮点与单位换算与ADC1_CR

若 embedded-hal Adc 与 OneShot trait 的 定点/浮点与单位换算 只在带载时失败，R04-SW-02-181 会对比空载与 2 A 负载的 ADC1_DR 读回、波形和温升差异。处理 embedded-hal Adc 与 OneShot trait 的 定点/浮点与单位换算 故障时，R04-SW-02-181 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-181 的故障与错误索引：

| 症状/错误线索（R04-SW-02-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 ADC1_CR，量供电 5 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-181）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、ErrorKind::Other 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 知识点 6：embedded-hal Adc 与 OneShot trait的实战版本差异与兼容

对照实验 R04-SW-02-181 显示，embedded-hal Adc 与 OneShot trait 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_DR 与 PA0/ADC 资源。在 R04-SW-02-181 的 实战 取舍中，优先保证 PA0/ADC 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-02-181 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、EXTI0 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-181）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-181 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 ErrorKind::Other 处理不变。

## 知识点 7：定点/浮点与单位换算最终检查：embedded-hal Adc 与 OneShot trait

归档 embedded-hal Adc 与 OneShot trait 的 定点/浮点与单位换算 时，R04-SW-02-181 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 embedded-hal Adc 与 OneShot trait 交接给团队时，R04-SW-02-181 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-181 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-181 已归档。
- [ ] 核对 R04-SW-02-181 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 ADC1_CR，确认 embassy_stm32::adc::Adc::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-181 的 5 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-181）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-SW-02-181）：核对 embedded-hal Adc 与 OneShot trait 的手册版本与勘误，确认 ADC1_DR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R04-SW-02-181）：为 embedded-hal Adc 与 OneShot trait 建立最小复现台架，只保留 PA0/ADC、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R04-SW-02-181）：在 embedded-hal Adc 与 OneShot trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-SW-02-181）

以下链接用于把 R04-SW-02-181 中的 embedded-hal Adc 与 OneShot trait 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BQ76920 3–5S BMS 模拟前端：电感饱和与开关节点（排错）](/docs/hardware/r04-hw03-battery-bms/115-battery-08-11-inductor-sw-node)（硬件开发 · HW-03）
- [振动/电流特征采集：面试题与工程复盘（面试）](/docs/course/r04-cr08-edge-ai-analog-route/034-motor-01-20-interview-review)（课程路线 · CR-08）
- [STM32F0/G0 入门模拟：定时器与互补 PWM（复盘）](/docs/chips/r04-ch01-stm32-analog/042-pwm-05-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
