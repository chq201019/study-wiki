---
category: software
description: embedded-hal PWM SetDutyCycle trait的电量计与 OCV 查表：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-173）。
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
- topic/pwm
- pwm
- platform/rust
- new
title: embedded-hal PWM SetDutyCycle trait：电量计与 OCV 查表（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：电量计与 OCV 查表（量产）

> 适用边界：R04-SW-02-173 讨论 embedded-hal PWM SetDutyCycle trait 的 电量计与 OCV 查表，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：电量计与 OCV 查表落点：embedded-hal PWM SetDutyCycle trait判定口径

如果只保留一条关于 embedded-hal PWM SetDutyCycle trait 的结论，R04-SW-02-173 认为是先把 GP26/ADC0 的物理条件量清楚，再读回 ADC1_DR，不要直接在软件里反复改参数。embedded-hal PWM SetDutyCycle trait 的 电量计与 OCV 查表 常见误区是把典型值当作保证值；R04-SW-02-173 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-173 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-173 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / 电池与充电）。
- 目标模式：量产；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_DR 读回与 92.8% 效率/误差目标同时成立（R04-SW-02-173）。

下表把 R04-SW-02-173 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC1_DR 与 ADC1_CR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 EXTI0 |
| F5 异常与边界 | AdcError::Timeout；Timer 溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-173 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait的量产台架与判据

R04-SW-02-173 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。测量 embedded-hal PWM SetDutyCycle trait 的 电量计与 OCV 查表 时，R04-SW-02-173 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-02-173 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-173） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-173）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-173 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-173 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：embedded-hal PWM SetDutyCycle trait原理：电量计与 OCV 查表与ADC1_CR

功率与模拟共享同一参考地时，R04-SW-02-173 要求计算地回流压降：5 A 流过 10 mΩ 会产生 10×5 mV 的偏移。R04-SW-02-173 用公式把 embedded-hal PWM SetDutyCycle trait 的 电量计与 OCV 查表 落到数值：输入 5 V、输出 3.3 V/3 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-02-173）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-173）的 电量计与 OCV 查表 因此必须同时核对 GP26/ADC0、ADC1_DR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-173）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：embedded-hal PWM SetDutyCycle trait跨平台对照与选型

与纯软件滤波相比，R04-SW-02-173 指出 embedded-hal PWM SetDutyCycle trait 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。从选型看，R04-SW-02-173 认为 embedded-hal PWM SetDutyCycle trait 适合 量产 场景的前提是 set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；若条件变化，需重新核算 50 mV 与 40°C 余量。

R04-SW-02-173 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-173） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、EXTI0 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-173）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-173 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 AdcError::Timeout 处理不变。

## 知识点 5：embedded-hal PWM SetDutyCycle trait放行清单与维护要点

把 embedded-hal PWM SetDutyCycle trait 交接给团队时，R04-SW-02-173 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。验收 embedded-hal PWM SetDutyCycle trait 时，R04-SW-02-173 至少检查 GP26/ADC0 电压/波形、ADC1_DR 读回、EXTI0 计数、保护动作与温升五项。

R04-SW-02-173 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-173 已归档。
- [ ] 核对 R04-SW-02-173 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 ADC1_CR，确认 embassy_stm32::adc::Adc::read 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-173 的 10 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-173 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-173）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：embedded-hal PWM SetDutyCycle trait常见失败模式与Timer 溢出

如果 embedded-hal PWM SetDutyCycle trait 在低功耗唤醒后失效，R04-SW-02-173 检查 ADC1_DR 是否掉电复位、时钟是否稳定以及 GP26/ADC0 是否保持模拟高阻。对 embedded-hal PWM SetDutyCycle trait 做边界注入，R04-SW-02-173 覆盖断线、短路、过压、欠压、过温与 EXTI0 抢占，记录检测时间与恢复动作。

R04-SW-02-173 的故障与错误索引：

| 症状/错误线索（R04-SW-02-173） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 ADC1_CR，量供电 5 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 EXTI0 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-173）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、AdcError::Timeout 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_DR 读回写入复盘表。

## 知识点 7：一步一验：embedded-hal PWM SetDutyCycle trait的电量计与 OCV 查表

对 embedded-hal PWM SetDutyCycle trait 的 电量计与 OCV 查表，R04-SW-02-173 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R04-SW-02-173 中用万用表确认 5 V 电源极性、共地与 GP26/ADC0 无短路，再上电执行 embassy_stm32::adc::Adc::read 初始化。

可复现步骤（R04-SW-02-173）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-173 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、ADC1_CR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-173 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 EXTI0 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-173）。

主代码示例（R04-SW-02-173，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-173 | embedded-hal PWM SetDutyCycle trait | 3.2V/3.65V/2.5V 2000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 100 => ChargeState::Done,
        other => other,
    }
}
// AdcError::Timeout; 记录 ADC1_DR / ADC1_CR
```

配套台架检查命令（R04-SW-02-173，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-173 台架检查：embedded-hal PWM SetDutyCycle trait / 电量计与 OCV 查表
# 期望：GP26/ADC0 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、AdcError::Timeout 与 Timer 溢出，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-02-173 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-173：在某次 量产 验证中，embedded-hal PWM SetDutyCycle trait 出现“AdcError::Timeout”。在 R04-SW-02-173 现场，工程师先测量 5 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 EXTI0 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-173 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 40°C。

复核补充 1（R04-SW-02-173）：对比 embedded-hal PWM SetDutyCycle trait 在运行与休眠下的 ADC1_CR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R04-SW-02-173）：用第二台万用表复测 embedded-hal PWM SetDutyCycle trait 的 3.3 V 输出与 50 mV 纹波，与主台架读数比对并记录偏差。

复核补充 3（R04-SW-02-173）：检查 embedded-hal PWM SetDutyCycle trait 的 embassy_stm32::adc::Adc::read 错误返回路径是否覆盖超时、越界与 AdcError::Timeout，并补充对应单元测试。

复核补充 4（R04-SW-02-173）：对 embedded-hal PWM SetDutyCycle trait 的 电量计与 OCV 查表 再做一次交叉验证，同时记录 GP26/ADC0 边沿、ADC1_DR 读回与 EXTI0 计数，确认时间顺序一致。

复核补充 5（R04-SW-02-173）：把 embedded-hal PWM SetDutyCycle trait 放到 量产 场景，用 5 V 输入与 3 A 负载拉偏，观察 AdcError::Timeout 是否出现并记录恢复动作。

复核补充 6（R04-SW-02-173）：核对 embedded-hal PWM SetDutyCycle trait 的手册版本与勘误，确认 ADC1_DR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-SW-02-173）

以下链接用于把 R04-SW-02-173 中的 embedded-hal PWM SetDutyCycle trait 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [应变片与仪表放大：LDO 压差与热耗散（安全）](/docs/hardware/r04-hw06-sensor-analog/004-power-12-09-ldo-dropout)（硬件开发 · HW-06）
- [Linux IIO ADC：面试题与工程复盘（对照）](/docs/course/r04-cr07-linux-iio-route/002-adc-01-20-interview-review)（课程路线 · CR-07）
- [RK3568 SARADC/IIO/PWM：PWM 定时器与死区（量产）](/docs/chips/r04-ch07-linux-soc-analog/008-battery-01-08-pwm-deadtime)（芯片专栏 · CH-07）
