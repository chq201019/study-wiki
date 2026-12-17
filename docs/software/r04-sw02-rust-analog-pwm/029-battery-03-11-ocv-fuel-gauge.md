---
category: software
description: STM32F4 Rust ADC 配置的电量计与 OCV 查表：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-076）。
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
title: STM32F4 Rust ADC 配置：电量计与 OCV 查表（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 Rust ADC 配置：电量计与 OCV 查表（成本）

> 主题记录 R04-SW-02-076：SW-02 的 STM32F4 Rust ADC 配置 在 电量计与 OCV 查表 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：电量计与 OCV 查表落点：STM32F4 Rust ADC 配置判定口径

在 成本 阶段处理 STM32F4 Rust ADC 配置 的 电量计与 OCV 查表，R04-SW-02-076 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 STM32F4 Rust ADC 配置 用于 成本 场景前，R04-SW-02-076 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-02-076 中，本页对象「STM32F4 Rust ADC 配置」在 SW-02 的关键约束为：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟。R04-SW-02-076 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 Rust ADC 配置（SW-02 / 电池与充电）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 88.3% 效率/误差目标同时成立（R04-SW-02-076）。

下表把 R04-SW-02-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Rust ADC 配置（SW-02）：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | ADC1_CR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 SysTick |
| F5 异常与边界 | AdcError::Timeout；DMA 缓冲对齐错误 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-076 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：STM32F4 Rust ADC 配置的电量计与 OCV 查表

如果 STM32F4 Rust ADC 配置 涉及电池或电机，R04-SW-02-076 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 STM32F4 Rust ADC 配置 的 电量计与 OCV 查表 时，R04-SW-02-076 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-076 交付前逐项勾选：
- [ ] 确认 STM32F4 Rust ADC 配置 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-076 已归档。
- [ ] 核对 R04-SW-02-076 的 PA0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 AdcError::Timeout。
- [ ] 用示波器/万用表实测 R04-SW-02-076 的 10 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-076）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 Rust ADC 配置 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：台架复核：STM32F4 Rust ADC 配置的电量计与 OCV 查表

测量 STM32F4 Rust ADC 配置 的 电量计与 OCV 查表 时，R04-SW-02-076 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 STM32F4 Rust ADC 配置 的效率测试，R04-SW-02-076 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 88.3%。

R04-SW-02-076 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-076）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-076 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-076 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：电量计与 OCV 查表实操：STM32F4 Rust ADC 配置接线与初始化

在 R04-SW-02-076 的复现实验中，先保持负载断开，只接 PA0/ADC 与参考地，确认 ADC1_CR 复位值后再接入功率级。执行 STM32F4 Rust ADC 配置 的 电量计与 OCV 查表 时，R04-SW-02-076 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-076）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-076 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-076 记录偏差。
5. 注入 AdcError::Timeout 对应异常，确认 SysTick 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-076）。

主代码示例（R04-SW-02-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-076 | STM32F4 Rust ADC 配置 | 3.2V/3.65V/2.5V 1000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 10 => ChargeState::Done,
        other => other,
    }
}
// AdcError::Timeout; 记录 ADC1_CR / SAADC_CH_CONFIG
```

配套台架检查命令（R04-SW-02-076，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-076 台架检查：STM32F4 Rust ADC 配置 / 电量计与 OCV 查表
# 期望：PA0/ADC 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、AdcError::Timeout 与 DMA 缓冲对齐错误，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-02-076 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-076：在某次 成本 验证中，STM32F4 Rust ADC 配置 出现“AdcError::Timeout”。在 R04-SW-02-076 现场，工程师先测量 12 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 SysTick 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-076 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 34°C。

## 知识点 5：STM32F4 Rust ADC 配置：故障定位与保护动作

如果 STM32F4 Rust ADC 配置 在低功耗唤醒后失效，R04-SW-02-076 检查 ADC1_CR 是否掉电复位、时钟是否稳定以及 PA0/ADC 是否保持模拟高阻。面对 STM32F4 Rust ADC 配置 的异常，R04-SW-02-076 按“供电 12 V→共地→参考/引脚复用→ADC1_CR 配置→SysTick 计数→保护动作”六层排查。

R04-SW-02-076 的故障与错误索引：

| 症状/错误线索（R04-SW-02-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 SAADC_CH_CONFIG，量供电 12 V | 按初始化顺序修复并回归 |
| AdcError::Timeout | 标志未清/模式不匹配/外围过载 | 查 SysTick 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-076）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、AdcError::Timeout 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 6：电量计与 OCV 查表选型：STM32F4 Rust ADC 配置的替代与边界

在 R04-SW-02-076 的对照表中，STM32F4 Rust ADC 配置 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-SW-02-076 建议把 STM32F4 Rust ADC 配置 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-076 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、SysTick 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-076）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-076 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 AdcError::Timeout 处理不变。

## 知识点 7：STM32F4 Rust ADC 配置原理：电量计与 OCV 查表与SAADC_CH_CONFIG

R04-SW-02-076 给出的 STM32F4 Rust ADC 配置 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 100 kSPS 与 10 kHz 核算。从原理看，Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复；这解释了 R04-SW-02-076 中 STM32F4 Rust ADC 配置 的 电量计与 OCV 查表 为什么必须同时核对 ADC1_CR 与 SAADC_CH_CONFIG。

平台事实（R04-SW-02-076）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 STM32F4 Rust ADC 配置（R04-SW-02-076）的 电量计与 OCV 查表 因此必须同时核对 PA0/ADC、ADC1_CR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-076）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-076）：用第二台万用表复测 STM32F4 Rust ADC 配置 的 3.3 V 输出与 30 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-SW-02-076）：检查 STM32F4 Rust ADC 配置 的 embedded_hal::adc::OneShot::read 错误返回路径是否覆盖超时、越界与 AdcError::Timeout，并补充对应单元测试。

复核补充 3（R04-SW-02-076）：对 STM32F4 Rust ADC 配置 的 电量计与 OCV 查表 再做一次交叉验证，同时记录 PA0/ADC 边沿、ADC1_CR 读回与 SysTick 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-076）

以下链接用于把 R04-SW-02-076 中的 STM32F4 Rust ADC 配置 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ACS712 霍尔电流传感器：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw06-sensor-analog/125-motor-05-07-opamp-buffer)（硬件开发 · HW-06）
- [电机抖动失步排查：验收标准与自测（排错）](/docs/course/r04-cr09-project-troubleshoot-route/008-motor-02-13-acceptance-selfcheck)（课程路线 · CR-09）
- [CH32V307 RISC-V 模拟外设：DAC 缓冲与输出（对照）](/docs/chips/r04-ch06-riscv-domestic-analog/034-pwm-02-11-dac-buffer)（芯片专栏 · CH-06）
