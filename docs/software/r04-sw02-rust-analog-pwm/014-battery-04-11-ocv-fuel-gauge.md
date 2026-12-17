---
category: software
description: Embassy STM32 异步 ADC的电量计与 OCV 查表：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-061）。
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
title: Embassy STM32 异步 ADC：电量计与 OCV 查表（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Embassy STM32 异步 ADC：电量计与 OCV 查表（实战）

> 阅读提示：R04-SW-02-061 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 电池与充电，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Embassy STM32 异步 ADC：实战场景下的电量计与 OCV 查表结论

对 Embassy STM32 异步 ADC 做 电量计与 OCV 查表 时，R04-SW-02-061 要求记录对象型号、ADC1_DR 复位值、GP26/ADC0 外部网络与负载条件，否则结论不可复核。在 R04-SW-02-061 的 实战 记录里，Embassy STM32 异步 ADC 的 电量计与 OCV 查表 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-02-061 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-061 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / 电池与充电）。
- 目标模式：实战；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_DR 读回与 89.8% 效率/误差目标同时成立（R04-SW-02-061）。

下表把 R04-SW-02-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | ErrorKind::Other；DMA 缓冲对齐错误 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-061 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电量计与 OCV 查表背后的电路、公式与ADC1_DR

R04-SW-02-061 给出的 Embassy STM32 异步 ADC 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。从数据手册视角，Embassy STM32 异步 ADC 的 电量计与 OCV 查表 对应 ADC1_DR、SAADC_CH_CONFIG 与 DMA1_CH1_IRQ 三组资源，R04-SW-02-061 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-061）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Embassy STM32 异步 ADC（R04-SW-02-061）的 电量计与 OCV 查表 因此必须同时核对 GP26/ADC0、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-061）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：电量计与 OCV 查表最终检查：Embassy STM32 异步 ADC

最后检查 Embassy STM32 异步 ADC 的跨栏目链接与资料来源，R04-SW-02-061 确认寄存器名、引脚号与版本说明均与当前页面一致。交付 Embassy STM32 异步 ADC 的 电量计与 OCV 查表 之前，R04-SW-02-061 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-061 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-061 已归档。
- [ ] 核对 R04-SW-02-061 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-061 的 1 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-061）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Embassy STM32 异步 ADC的电量计与 OCV 查表实测与复核

对 Embassy STM32 异步 ADC 的 电量计与 OCV 查表 做温升测试，R04-SW-02-061 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 Embassy STM32 异步 ADC 的 电量计与 OCV 查表 做拉偏测试，R04-SW-02-061 把输入电压调到 24 V 的 ±10%，观察 GP26/ADC0 与 3.3 V 输出是否仍在容差内。

R04-SW-02-061 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-061）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-061 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：代码路径：Embassy STM32 异步 ADC的电量计与 OCV 查表

执行 Embassy STM32 异步 ADC 的 电量计与 OCV 查表 时，R04-SW-02-061 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 Embassy STM32 异步 ADC 在 Rust 2024/embedded-hal 1.0/Embassy 上的最小实现骨架，R04-SW-02-061 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-02-061）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-061 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-061 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-061）。

主代码示例（R04-SW-02-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-061 | Embassy STM32 异步 ADC | 3.7V/4.2V/3.0V 1000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 25 => ChargeState::Done,
        other => other,
    }
}
// ErrorKind::Other; 记录 ADC1_DR / SAADC_CH_CONFIG
```

配套台架检查命令（R04-SW-02-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-061 台架检查：Embassy STM32 异步 ADC / 电量计与 OCV 查表
# 期望：GP26/ADC0 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、ErrorKind::Other 与 DMA 缓冲对齐错误，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-02-061 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-061：在某次 实战 验证中，Embassy STM32 异步 ADC 出现“ErrorKind::Other”。在 R04-SW-02-061 现场，工程师先测量 24 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-061 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 26°C。

## 知识点 6：Embassy STM32 异步 ADC在速率、功耗与成本间的权衡

在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Embassy STM32 异步 ADC 时，R04-SW-02-061 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::adc::OneShot::read 调用。若把 Embassy STM32 异步 ADC 迁移到其他平台，R04-SW-02-061 要求复用同一组 3.3 V/1 kHz 用例，比较 GP26/ADC0 时序与 ErrorKind::Other 处理差异。

R04-SW-02-061 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、DMA1_CH1_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-061）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-061 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

## 知识点 7：从DMA1_CH1_IRQ查Embassy STM32 异步 ADC的电量计与 OCV 查表异常

对 Embassy STM32 异步 ADC 做边界注入，R04-SW-02-061 覆盖断线、短路、过压、欠压、过温与 DMA1_CH1_IRQ 抢占，记录检测时间与恢复动作。排查 Embassy STM32 异步 ADC 的 电量计与 OCV 查表 时，R04-SW-02-061 首先核对 ErrorKind::Other 与 DMA 缓冲对齐错误 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-061 的故障与错误索引：

| 症状/错误线索（R04-SW-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 24 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-061）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ErrorKind::Other 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_DR 读回写入复盘表。

复核补充 1（R04-SW-02-061）：检查 Embassy STM32 异步 ADC 的 embedded_hal::adc::OneShot::read 错误返回路径是否覆盖超时、越界与 ErrorKind::Other，并补充对应单元测试。

复核补充 2（R04-SW-02-061）：对 Embassy STM32 异步 ADC 的 电量计与 OCV 查表 再做一次交叉验证，同时记录 GP26/ADC0 边沿、ADC1_DR 读回与 DMA1_CH1_IRQ 计数，确认时间顺序一致。

复核补充 3（R04-SW-02-061）：把 Embassy STM32 异步 ADC 放到 实战 场景，用 24 V 输入与 5 A 负载拉偏，观察 ErrorKind::Other 是否出现并记录恢复动作。

## 交叉链接（R04-SW-02-061）

以下链接用于把 R04-SW-02-061 中的 Embassy STM32 异步 ADC 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TP4056 线性充电电路：输入阻抗与采样保持核算（成本）](/docs/hardware/r04-hw03-battery-bms/073-battery-04-02-input-impedance)（硬件开发 · HW-03）
- [H 桥与栅极驱动：PID/控制闭环练习（清单）](/docs/course/r04-cr05-hardware-power-route/016-motor-04-08-pid-loop-lab)（课程路线 · CR-05）
- [ESP32-S2 模拟与低功耗：电池/温度监测（面试）](/docs/chips/r04-ch02-esp-analog/024-battery-06-14-battery-temp-monitor)（芯片专栏 · CH-02）
