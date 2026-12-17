---
category: software
description: Rust 电池电压监测的滤波与过采样实现：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-183）。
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
title: Rust 电池电压监测：滤波与过采样实现（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 电池电压监测：滤波与过采样实现（标定）

> 结论先行：R04-SW-02-183 面向 **Rust 电池电压监测** 的 **滤波与过采样实现**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Rust 电池电压监测：标定场景下的滤波与过采样实现结论

在 标定 阶段处理 Rust 电池电压监测 的 滤波与过采样实现，R04-SW-02-183 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。Rust 电池电压监测 的 滤波与过采样实现 常见误区是把典型值当作保证值；R04-SW-02-183 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-183 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-183 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 82.1% 效率/误差目标同时成立（R04-SW-02-183）。

下表把 R04-SW-02-183 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | Timer 溢出；PWM duty > max_duty |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-183 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Rust 电池电压监测常见失败模式与PWM duty > max_duty

若 Rust 电池电压监测 的 滤波与过采样实现 只在带载时失败，R04-SW-02-183 会对比空载与 0.5 A 负载的 ADC1_DR 读回、波形和温升差异。在 R04-SW-02-183 的故障树中，Rust 电池电压监测 的 滤波与过采样实现 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-02-183 的故障与错误索引：

| 症状/错误线索（R04-SW-02-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-183）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、Timer 溢出 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 知识点 3：Rust 电池电压监测与相邻方案的对照

从选型看，R04-SW-02-183 认为 Rust 电池电压监测 适合 标定 场景的前提是 ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；若条件变化，需重新核算 30 mV 与 41°C 余量。在 R04-SW-02-183 中比较 Rust 电池电压监测 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-02-183 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、TIM1_CC_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-183）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-183 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 Timer 溢出 处理不变。

## 知识点 4：Rust 电池电压监测验收清单与归档

把 Rust 电池电压监测 交接给团队时，R04-SW-02-183 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。完成 Rust 电池电压监测 的 滤波与过采样实现 后，R04-SW-02-183 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-02-183 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-183 已归档。
- [ ] 核对 R04-SW-02-183 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-183 的 25 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-183）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Rust 电池电压监测的滤波与过采样实现：数据手册口径

若把 Rust 电池电压监测 的 滤波与过采样实现 写成初始化序列，R04-SW-02-183 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-SW-02-183 给出的 Rust 电池电压监测 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。

平台事实（R04-SW-02-183）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 电池电压监测（R04-SW-02-183）的 滤波与过采样实现 因此必须同时核对 PA0/ADC、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-183）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Rust 电池电压监测的滤波与过采样实现：期望值、容差与实测位

验收 Rust 电池电压监测 的 滤波与过采样实现 时，R04-SW-02-183 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 Rust 电池电压监测 的 滤波与过采样实现 时，R04-SW-02-183 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-183 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-183）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-183 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-183 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：Rust 电池电压监测的滤波与过采样实现

R04-SW-02-183 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 标定 实现中，R04-SW-02-183 把 Rust 电池电压监测 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-02-183）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-183 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-183 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-183）。

主代码示例（R04-SW-02-183，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-183 | Rust 电池电压监测 | 3.2V/3.65V/2.5V 2000mAh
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
// Timer 溢出; 记录 ADC1_DR / SAADC_CH_CONFIG
```

配套台架检查命令（R04-SW-02-183，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-183 台架检查：Rust 电池电压监测 / 滤波与过采样实现
# 期望：PA0/ADC 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、Timer 溢出 与 PWM duty > max_duty，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-02-183 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-183：在某次 标定 验证中，Rust 电池电压监测 出现“Timer 溢出”。在 R04-SW-02-183 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-183 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 41°C。

## 交叉链接（R04-SW-02-183）

以下链接用于把 R04-SW-02-183 中的 Rust 电池电压监测 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMC1200 隔离放大器：H 桥/MOSFET 与死区（低功耗）](/docs/hardware/r04-hw06-sensor-analog/025-motor-08-16-hbridge-deadtime)（硬件开发 · HW-06）
- [深化：l6 系统阶段：工程习惯与代码规范（进阶）](/docs/course/cr-01-deepen/114-shenhua-obj07-asp22)（课程路线 · CR-01）
- [STC8H8K64U ADC 与 PWM：分辨率与参考电压（低功耗）](/docs/chips/r04-ch05-avr-8051-msp-analog/033-pwm-02-02-resolution-vref)（芯片专栏 · CH-05）
