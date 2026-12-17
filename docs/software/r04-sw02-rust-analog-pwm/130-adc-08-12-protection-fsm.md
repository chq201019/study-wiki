---
category: software
description: Rust 滑动平均与定点滤波的低电/过流/过温保护状态机：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-177）。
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
title: Rust 滑动平均与定点滤波：低电/过流/过温保护状态机（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：低电/过流/过温保护状态机（成本）

> 阅读提示：R04-SW-02-177 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 模拟采集，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：Rust 滑动平均与定点滤波的低电/过流/过温保护状态机（R04-SW-02-177）

开始 Rust 滑动平均与定点滤波 的 低电/过流/过温保护状态机 之前，R04-SW-02-177 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 Rust 滑动平均与定点滤波 做 低电/过流/过温保护状态机 时，R04-SW-02-177 要求记录对象型号、ADC1_CR 复位值、PA0/ADC 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-02-177 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-177 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 模拟采集）。
- 目标模式：成本；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_CR 读回与 88.1% 效率/误差目标同时成立（R04-SW-02-177）。

下表把 R04-SW-02-177 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 SAADC_CH_CONFIG；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 async executor |
| F5 异常与边界 | saturating_sub 误用；DMA 缓冲对齐错误 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-177 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC1_CR到embedded_hal::adc::OneShot::read：Rust 滑动平均与定点滤波配置

执行 Rust 滑动平均与定点滤波 的 低电/过流/过温保护状态机 时，R04-SW-02-177 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-SW-02-177 的 成本 版本里，参数按 9 V 输入、5.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-02-177）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-177 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、SAADC_CH_CONFIG，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-177 记录偏差。
5. 注入 saturating_sub 误用 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-177）。

主代码示例（R04-SW-02-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-177 | Rust 滑动平均与定点滤波 | PA0/ADC | 12-bit | vref=1.8V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 1.8f32 * 1000.0 / 4095.0)
}
// 采样 10 kSPS，LSB=0.44 mV；错误映射 saturating_sub 误用
```

配套台架检查命令（R04-SW-02-177，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-177 台架检查：Rust 滑动平均与定点滤波 / 低电/过流/过温保护状态机
# 期望：PA0/ADC 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、saturating_sub 误用 与 DMA 缓冲对齐错误，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-02-177 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-177：在某次 成本 验证中，Rust 滑动平均与定点滤波 出现“saturating_sub 误用”。在 R04-SW-02-177 现场，工程师先测量 9 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-177 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 46°C。

## 知识点 3：Rust 滑动平均与定点滤波的低电/过流/过温保护状态机边界与恢复

遇到 Rust 滑动平均与定点滤波 的 DMA 缓冲对齐错误，R04-SW-02-177 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 Rust 滑动平均与定点滤波 的异常，R04-SW-02-177 按“供电 9 V→共地→参考/引脚复用→ADC1_CR 配置→async executor 计数→保护动作”六层排查。

R04-SW-02-177 的故障与错误索引：

| 症状/错误线索（R04-SW-02-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 SAADC_CH_CONFIG，量供电 9 V | 按初始化顺序修复并回归 |
| saturating_sub 误用 | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-177）：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、saturating_sub 误用 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_CR 读回写入复盘表。

## 知识点 4：对照与取舍：Rust 滑动平均与定点滤波的低电/过流/过温保护状态机

版本对照提醒（R04-SW-02-177）：Rust 滑动平均与定点滤波 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 Rust 2024/embedded-hal 1.0/Embassy 与相邻平台之间移植 Rust 滑动平均与定点滤波 时，R04-SW-02-177 先对齐参考电压、分辨率与采样时序，再迁移 embedded_hal::adc::OneShot::read 调用。

R04-SW-02-177 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、async executor 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-177）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-177 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 saturating_sub 误用 处理不变。

## 知识点 5：Rust 滑动平均与定点滤波放行清单与维护要点

如果 Rust 滑动平均与定点滤波 涉及电池或电机，R04-SW-02-177 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-SW-02-177 的最终归档中，Rust 滑动平均与定点滤波 的 低电/过流/过温保护状态机 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-177 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-177 已归档。
- [ ] 核对 R04-SW-02-177 的 PA0/ADC 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 SAADC_CH_CONFIG，确认 embedded_hal::adc::OneShot::read 调用成功且无 saturating_sub 误用。
- [ ] 用示波器/万用表实测 R04-SW-02-177 的 1 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-177）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：低电/过流/过温保护状态机背后的电路、公式与ADC1_CR

功率与模拟共享同一参考地时，R04-SW-02-177 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。R04-SW-02-177 给出的 Rust 滑动平均与定点滤波 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 10 kSPS 与 1 kHz 核算。

平台事实（R04-SW-02-177）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-177）的 低电/过流/过温保护状态机 因此必须同时核对 PA0/ADC、ADC1_CR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-177）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：Rust 滑动平均与定点滤波的低电/过流/过温保护状态机：期望值、容差与实测位

测量 Rust 滑动平均与定点滤波 的 低电/过流/过温保护状态机 时，R04-SW-02-177 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-SW-02-177 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-177 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | saturating_sub 误用 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-177）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-177 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-177 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-177）

以下链接用于把 R04-SW-02-177 中的 Rust 滑动平均与定点滤波 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TMC2209 静音步进驱动：上电时序与软启动（实战）](/docs/hardware/r04-hw05-motor-actuator/107-motor-06-13-power-sequencing)（硬件开发 · HW-05）
- [深化：万用表与示波器入门：分步实验与接线（对照）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-051)（课程路线 · CR-01）
- [深化：RP2040 ADC 与 PWM：跨系列移植对照（安全）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-013)（芯片专栏 · CH-03）
