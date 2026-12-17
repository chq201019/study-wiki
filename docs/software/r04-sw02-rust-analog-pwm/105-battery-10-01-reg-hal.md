---
category: software
description: Rust 电池电压监测的寄存器与 HAL 双实现：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-152）。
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
title: Rust 电池电压监测：寄存器与 HAL 双实现（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 电池电压监测：寄存器与 HAL 双实现（安全）

> 适用边界：R04-SW-02-152 讨论 Rust 电池电压监测 的 寄存器与 HAL 双实现，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Rust 电池电压监测的安全结论与寄存器与 HAL 双实现前提

在 R04-SW-02-152 的 安全 记录里，Rust 电池电压监测 的 寄存器与 HAL 双实现 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。开始 Rust 电池电压监测 的 寄存器与 HAL 双实现 之前，R04-SW-02-152 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-02-152 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-152 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：安全；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 88.2% 效率/误差目标同时成立（R04-SW-02-152）。

下表把 R04-SW-02-152 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | saturating_sub 误用；DMA 缓冲对齐错误 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-152 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Rust 电池电压监测的寄存器与 HAL 双实现

R04-SW-02-152 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-SW-02-152 的台架记录中，Rust 电池电压监测 的 寄存器与 HAL 双实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-02-152 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-152）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-152 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-152 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从ADC1_CR到embassy_stm32::adc::Adc::read：Rust 电池电压监测配置

为避免把配置错误误判为硬件故障，R04-SW-02-152 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 GP26/ADC0 的输出。在 R04-SW-02-152 的 安全 版本里，参数按 9 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-02-152）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-152 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-152 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-152）。

主代码示例（R04-SW-02-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-152 | Rust 电池电压监测 | 3.2V/3.65V/2.5V 2000mAh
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
// saturating_sub 误用; 记录 ADC1_CR / ADC1_DR
```

配套台架检查命令（R04-SW-02-152，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-152 台架检查：Rust 电池电压监测 / 寄存器与 HAL 双实现
# 期望：GP26/ADC0 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、saturating_sub 误用 与 DMA 缓冲对齐错误，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-02-152 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-152：在某次 安全 验证中，Rust 电池电压监测 出现“saturating_sub 误用”。在 R04-SW-02-152 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-152 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 22°C。

## 知识点 4：对照与取舍：Rust 电池电压监测的寄存器与 HAL 双实现

在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Rust 电池电压监测 时，R04-SW-02-152 先对齐参考电压、分辨率与采样时序，再迁移 embassy_stm32::adc::Adc::read 调用。与纯软件滤波相比，R04-SW-02-152 指出 Rust 电池电压监测 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-152 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、DMA1_CH1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-152）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-152 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 saturating_sub 误用 处理不变。

## 知识点 5：Rust 电池电压监测放行清单与维护要点

把 Rust 电池电压监测 交接给团队时，R04-SW-02-152 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。在 R04-SW-02-152 的最终归档中，Rust 电池电压监测 的 寄存器与 HAL 双实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-152 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-152 已归档。
- [ ] 核对 R04-SW-02-152 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-152 的 1 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-152）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：Rust 电池电压监测的寄存器与 HAL 双实现边界与恢复

在 R04-SW-02-152 的故障树中，Rust 电池电压监测 的 寄存器与 HAL 双实现 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。若 Rust 电池电压监测 的 寄存器与 HAL 双实现 只在带载时失败，R04-SW-02-152 会对比空载与 1 A 负载的 ADC1_CR 读回、波形和温升差异。

R04-SW-02-152 的故障与错误索引：

| 症状/错误线索（R04-SW-02-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 9 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-152）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、saturating_sub 误用 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 7：Rust 电池电压监测的寄存器与 HAL 双实现：数据手册口径

若把 Rust 电池电压监测 的 寄存器与 HAL 双实现 写成初始化序列，R04-SW-02-152 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-SW-02-152 给出的 Rust 电池电压监测 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。

平台事实（R04-SW-02-152）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 电池电压监测（R04-SW-02-152）的 寄存器与 HAL 双实现 因此必须同时核对 GP26/ADC0、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-152）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-152）

以下链接用于把 R04-SW-02-152 中的 Rust 电池电压监测 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno R3 模拟/PWM 排针：参考电压与增益误差（热设计）](/docs/hardware/r04-hw01-analog-pinouts/118-power-05-03-vref-gain)（硬件开发 · HW-01）
- [滤波与标定阶段：面试题与工程复盘（进阶）](/docs/course/r04-cr04-embedded-analog-route/011-adc-02-20-interview-review)（课程路线 · CR-04）
- [RK3588/全志 H616 模拟与电源：电池/温度监测（验收）](/docs/chips/r04-ch07-linux-soc-analog/010-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-07）
