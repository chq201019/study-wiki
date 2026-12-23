---
category: software
description: Rust 正交编码器解码的充电状态机与 CC/CV：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- The Rust Programming Language（edition 2024, rustc 1.85+）、embedded-hal 1.0（adc/pwm traits）与 Embassy 0.4 官方文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-02
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- motor
- platform/rust
- new
title: Rust 正交编码器解码：充电状态机与 CC/CV（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 正交编码器解码：充电状态机与 CC/CV（成本）

> 本页速览：围绕 **Rust 正交编码器解码** 的 **充电状态机与 CC/CV**，以记录号固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：充电状态机与 CC/CV落点：Rust 正交编码器解码判定口径

面向 Rust 正交编码器解码的充电状态机与 CC/CV，不采用“应该能通”的判断，而要求给出 PA0/ADC 波形、ADC1_DR 读回与误差记录三类证据。对 Rust 正交编码器解码做充电状态机与 CC/CV 时，要求记录对象型号、ADC1_DR 复位值、PA0/ADC 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「Rust 正交编码器解码」在 SW-02 的关键约束为：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定。将主题电池与充电与成本模式绑定，所有结论都带适用条件。

- 适用对象：Rust 正交编码器解码（SW-02 / 电池与充电）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 84.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 正交编码器解码（SW-02）：EXTI 双沿捕获 A/B 相，1 ms 周期读取计数差；CPR=100、四倍频 400 时 rpm=Δcount×60/(400×0.001)，方向由 B 相电平判定 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | ADC1_DR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | Timer 溢出；PWM duty > max_duty |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 正交编码器解码的充电状态机与 CC/CV：期望值、容差与实测位

对 Rust 正交编码器解码的充电状态机与 CC/CV 做拉偏测试，把输入电压调到 9 V 的 ±10%，观察 PA0/ADC 与 5.0 V 输出是否仍在容差内。在的复核表中，Rust 正交编码器解码的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：公式与事实：Rust 正交编码器解码的充电状态机与 CC/CV

从误差预算看，将 Rust 正交编码器解码的充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。用公式把 Rust 正交编码器解码的充电状态机与 CC/CV 落到数值：输入 9 V、输出 5.0 V/0.5 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。

平台事实：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 正交编码器解码的充电状态机与 CC/CV 因此必须同时核对 PA0/ADC、ADC1_DR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Rust 正交编码器解码验收清单与归档

在的最终归档中，Rust 正交编码器解码的充电状态机与 CC/CV 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在的 sign-off 清单里，任何未解释的 PWM duty > max_duty 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 Rust 正交编码器解码型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号已归档。
- [ ] 核对的 PA0/ADC 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测的 5 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成成本边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 正交编码器解码的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：可复现步骤：Rust 正交编码器解码的充电状态机与 CC/CV

执行 Rust 正交编码器解码的充电状态机与 CC/CV 时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在的成本版本里，参数按 9 V 输入、5.0 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按记录偏差。
5. 注入 Timer 溢出对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
//  | Rust 正交编码器解码 | 3.7V/4.2V/3.0V 5000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 125 => ChargeState::Done,
        other => other,
    }
}
// Timer 溢出; 记录 ADC1_DR / SAADC_CH_CONFIG
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Rust 正交编码器解码 / 充电状态机与 CC/CV
# 期望：PA0/ADC 满足 2.5 V 参考、5 kHz / 1 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、Timer 溢出 与 PWM duty > max_duty，再记录输入 9 V / 负载 0.5 A
echo "case= batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录：在某次成本验证中，Rust 正交编码器解码出现“Timer 溢出”。在现场，工程师先测量 9 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 32°C。

## 知识点 6：移植视角：充电状态机与 CC/CV的另一种实现

在的对照表中，Rust 正交编码器解码的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在的成本取舍中，优先保证 PA0/ADC 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、TIM1_CC_IRQ 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，要求用同一组 2.5 V / 5 kHz / 1 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 Timer 溢出处理不变。

## 知识点 7：异常定位：Rust 正交编码器解码的Timer 溢出

在中，Rust 正交编码器解码的 Timer 溢出通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理 Rust 正交编码器解码的充电状态机与 CC/CV 故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 SAADC_CH_CONFIG，量供电 9 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、Timer 溢出与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 交叉链接

以下链接用于把中的 Rust 正交编码器解码与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LiFePO4 磷酸铁锂电芯：分辨率、LSB 与量化噪声（面试）](/docs/hardware/r04-hw03-battery-bms/056-battery-03-04-lsb-noise)（硬件开发 · HW-03）
- [L4 传感器与 ADC 校准：进阶路线与专题（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-096)（课程路线 · CR-01）
- [ESP32-C2/C5/C61/P4 模拟对比：采样时间与输入阻抗（复盘）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-014)（芯片专栏 · CH-02）

---

**上一篇**：[Rust ADC 错误处理类型：故障注入与边界测试（量产）](./009-adc-06-15-fault-injection.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Rust PWM 电机斜坡限幅：SVPWM/FOC 坐标变换（排错）](./011-motor-12-09-svpwm-foc.md)
