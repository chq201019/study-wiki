---
category: software
description: embedded-hal Adc 与 OneShot trait的控制周期抖动与看门狗：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-165）。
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
title: embedded-hal Adc 与 OneShot trait：控制周期抖动与看门狗（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：控制周期抖动与看门狗（进阶）

> 一句话结论：先固定 embedded-hal Adc 与 OneShot trait 的 PA0/ADC 与 ADC1_CR 条件，再谈 控制周期抖动与看门狗；R04-SW-02-165 给出从接线到验收的完整路径。

## 知识点 1：边界先行：embedded-hal Adc 与 OneShot trait与控制周期抖动与看门狗

围绕 embedded-hal Adc 与 OneShot trait 的 控制周期抖动与看门狗，R04-SW-02-165 把验收条件固定为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。如果只保留一条关于 embedded-hal Adc 与 OneShot trait 的结论，R04-SW-02-165 认为是先把 PA0/ADC 的物理条件量清楚，再读回 ADC1_CR，不要直接在软件里反复改参数。

记录号 R04-SW-02-165 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-165 将主题 模拟采集 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / 模拟采集）。
- 目标模式：进阶；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 88.6% 效率/误差目标同时成立（R04-SW-02-165）。

下表把 R04-SW-02-165 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | ErrorKind::Other；AdcError::Timeout |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-165 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：控制周期抖动与看门狗的另一种实现

在 R04-SW-02-165 中比较 embedded-hal Adc 与 OneShot trait 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 embedded-hal Adc 与 OneShot trait 的 控制周期抖动与看门狗 与其他方案对照时，R04-SW-02-165 比较 ADC1_CR、embedded_hal::adc::OneShot::read、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-02-165 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、TIM1_CC_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-165）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-165 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

## 知识点 3：控制周期抖动与看门狗实操：embedded-hal Adc 与 OneShot trait接线与初始化

对 embedded-hal Adc 与 OneShot trait 的 控制周期抖动与看门狗，R04-SW-02-165 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 进阶 实现中，R04-SW-02-165 把 embedded-hal Adc 与 OneShot trait 的参数写成可配置常量，禁止把 5 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-165）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-165 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-165 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-165）。

主代码示例（R04-SW-02-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-165 | embedded-hal Adc 与 OneShot trait | PA0/ADC | 10-bit | vref=5.0V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 5.0f32 * 1000.0 / 4095.0)
}
// 采样 100 kSPS，LSB=4.888 mV；错误映射 ErrorKind::Other
```

配套台架检查命令（R04-SW-02-165，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-165 台架检查：embedded-hal Adc 与 OneShot trait / 控制周期抖动与看门狗
# 期望：PA0/ADC 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、ErrorKind::Other 与 AdcError::Timeout，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-02-165 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-165：在某次 进阶 验证中，embedded-hal Adc 与 OneShot trait 出现“ErrorKind::Other”。在 R04-SW-02-165 现场，工程师先测量 9 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-165 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 51°C。

## 知识点 4：验收与来源：embedded-hal Adc 与 OneShot trait的控制周期抖动与看门狗

对 embedded-hal Adc 与 OneShot trait 的 控制周期抖动与看门狗 做复盘，R04-SW-02-165 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 embedded-hal Adc 与 OneShot trait 时，R04-SW-02-165 至少检查 PA0/ADC 电压/波形、ADC1_CR 读回、TIM1_CC_IRQ 计数、保护动作与温升五项。

R04-SW-02-165 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-165 已归档。
- [ ] 核对 R04-SW-02-165 的 PA0/ADC 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-165 的 5 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-165）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：测量记录：控制周期抖动与看门狗在embedded-hal Adc 与 OneShot trait上的表现

在 R04-SW-02-165 的复核表中，embedded-hal Adc 与 OneShot trait 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-02-165 的 进阶 实测卡里，embedded-hal Adc 与 OneShot trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-165 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ErrorKind::Other | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-165）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-165 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-165 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：排错路径：控制周期抖动与看门狗与SAADC_CH_CONFIG

若 embedded-hal Adc 与 OneShot trait 的 控制周期抖动与看门狗 只在带载时失败，R04-SW-02-165 会对比空载与 2 A 负载的 ADC1_CR 读回、波形和温升差异。排查 embedded-hal Adc 与 OneShot trait 的 控制周期抖动与看门狗 时，R04-SW-02-165 首先核对 ErrorKind::Other 与 AdcError::Timeout 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-165 的故障与错误索引：

| 症状/错误线索（R04-SW-02-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 SAADC_CH_CONFIG，量供电 9 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-165）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、ErrorKind::Other 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 7：控制周期抖动与看门狗背后的电路、公式与ADC1_CR

R04-SW-02-165 给出的 embedded-hal Adc 与 OneShot trait 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 100 kSPS 与 5 kHz 核算。若把 embedded-hal Adc 与 OneShot trait 的 控制周期抖动与看门狗 写成初始化序列，R04-SW-02-165 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-02-165）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-165）的 控制周期抖动与看门狗 因此必须同时核对 PA0/ADC、ADC1_CR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-165）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-165）：对比 embedded-hal Adc 与 OneShot trait 在运行与休眠下的 SAADC_CH_CONFIG 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R04-SW-02-165）：用第二台万用表复测 embedded-hal Adc 与 OneShot trait 的 3.3 V 输出与 80 mV 纹波，与主台架读数比对并记录偏差。

复核补充 3（R04-SW-02-165）：检查 embedded-hal Adc 与 OneShot trait 的 embedded_hal::adc::OneShot::read 错误返回路径是否覆盖超时、越界与 ErrorKind::Other，并补充对应单元测试。

## 交叉链接（R04-SW-02-165）

以下链接用于把 R04-SW-02-165 中的 embedded-hal Adc 与 OneShot trait 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DRV8833 双 H 桥有刷驱动：分辨率、LSB 与量化噪声（热设计）](/docs/hardware/r04-hw05-motor-actuator/008-motor-01-04-lsb-noise)（硬件开发 · HW-05）
- [电源不起振台架排查：安全与保护规范（量产）](/docs/course/r04-cr09-project-troubleshoot-route/066-power-01-10-safety-protection)（课程路线 · CR-09）
- [深化：ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（芯片专栏 · CH-02）
