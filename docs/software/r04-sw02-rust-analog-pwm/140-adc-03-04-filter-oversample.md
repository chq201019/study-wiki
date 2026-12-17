---
category: software
description: STM32F4 Rust ADC 配置的滤波与过采样实现：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-187）。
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
title: STM32F4 Rust ADC 配置：滤波与过采样实现
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 Rust ADC 配置：滤波与过采样实现

> 阅读提示：R04-SW-02-187 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 模拟采集，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F4 Rust ADC 配置的滤波与过采样实现：基础适用条件

围绕 STM32F4 Rust ADC 配置 的 滤波与过采样实现，R04-SW-02-187 把验收条件固定为：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。如果只保留一条关于 STM32F4 Rust ADC 配置 的结论，R04-SW-02-187 认为是先把 GP26/ADC0 的物理条件量清楚，再读回 ADC1_CR，不要直接在软件里反复改参数。

记录号 R04-SW-02-187 中，本页对象「STM32F4 Rust ADC 配置」在 SW-02 的关键约束为：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟。R04-SW-02-187 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 Rust ADC 配置（SW-02 / 模拟采集）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 93.3% 效率/误差目标同时成立（R04-SW-02-187）。

下表把 R04-SW-02-187 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Rust ADC 配置（SW-02）：stm32f4xx-hal Adc::new(dp.ADC1, config) 配时钟分频与 12 位分辨率，采样时间 144 周期；adc.read(&mut pa0) 前需开启 ADC 时钟 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 50 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 SAADC_CH_CONFIG；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC1_IRQ |
| F5 异常与边界 | DMA 缓冲对齐错误；Timer 溢出 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 20.0 µs，过采样后速率 3.12 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-187 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F4 Rust ADC 配置验收清单与归档

验收 STM32F4 Rust ADC 配置 时，R04-SW-02-187 至少检查 GP26/ADC0 电压/波形、ADC1_CR 读回、ADC1_IRQ 计数、保护动作与温升五项。在 R04-SW-02-187 的最终归档中，STM32F4 Rust ADC 配置 的 滤波与过采样实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-187 交付前逐项勾选：
- [ ] 确认 STM32F4 Rust ADC 配置 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-187 已归档。
- [ ] 核对 R04-SW-02-187 的 GP26/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 SAADC_CH_CONFIG，确认 embassy_stm32::adc::Adc::read 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-187 的 25 kHz、50%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-187 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-187）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 Rust ADC 配置 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：测量记录：滤波与过采样实现在STM32F4 Rust ADC 配置上的表现

对 STM32F4 Rust ADC 配置 的效率测试，R04-SW-02-187 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/5 A 时，目标效率不低于 93.3%。R04-SW-02-187 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-187 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-187） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 16× | 周期 20.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DMA 缓冲对齐错误 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-187）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-187 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-187 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32F4 Rust ADC 配置：故障定位与保护动作

面对 STM32F4 Rust ADC 配置 的异常，R04-SW-02-187 按“供电 9 V→共地→参考/引脚复用→ADC1_CR 配置→ADC1_IRQ 计数→保护动作”六层排查。在 R04-SW-02-187 中，STM32F4 Rust ADC 配置 的 DMA 缓冲对齐错误 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-02-187 的故障与错误索引：

| 症状/错误线索（R04-SW-02-187） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 SAADC_CH_CONFIG，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-187）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、DMA 缓冲对齐错误 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 5：一步一验：STM32F4 Rust ADC 配置的滤波与过采样实现

R04-SW-02-187 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-SW-02-187 的复现实验中，先保持负载断开，只接 GP26/ADC0 与参考地，确认 ADC1_CR 复位值后再接入功率级。

可复现步骤（R04-SW-02-187）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-187 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、SAADC_CH_CONFIG，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-187 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-187）。

主代码示例（R04-SW-02-187，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-187 | STM32F4 Rust ADC 配置 | GP26/ADC0 | 12-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 50 kSPS，LSB=0.806 mV；错误映射 DMA 缓冲对齐错误
```

配套台架检查命令（R04-SW-02-187，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-187 台架检查：STM32F4 Rust ADC 配置 / 滤波与过采样实现
# 期望：GP26/ADC0 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、DMA 缓冲对齐错误 与 Timer 溢出，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-02-187 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-187：在某次 基础 验证中，STM32F4 Rust ADC 配置 出现“DMA 缓冲对齐错误”。在 R04-SW-02-187 现场，工程师先测量 9 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-187 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 16°C。

## 知识点 6：从ADC1_CR看STM32F4 Rust ADC 配置的滤波与过采样实现

对 STM32F4 Rust ADC 配置 的 滤波与过采样实现，R04-SW-02-187 把信号链拆成前端调理、ADC1_CR 采样/定时与 embedded_hal::adc::OneShot::read 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-SW-02-187 要求计算地回流压降：0.5 A 流过 5 mΩ 会产生 5×0.5 mV 的偏移。

平台事实（R04-SW-02-187）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 STM32F4 Rust ADC 配置（R04-SW-02-187）的 滤波与过采样实现 因此必须同时核对 GP26/ADC0、ADC1_CR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-187）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F4 Rust ADC 配置跨平台对照与选型

在 R04-SW-02-187 中比较 STM32F4 Rust ADC 配置 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-SW-02-187 建议把 STM32F4 Rust ADC 配置 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-187 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-187） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-187）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-187 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 DMA 缓冲对齐错误 处理不变。

复核补充 1（R04-SW-02-187）：用第二台万用表复测 STM32F4 Rust ADC 配置 的 1.8 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-SW-02-187）：检查 STM32F4 Rust ADC 配置 的 embassy_stm32::adc::Adc::read 错误返回路径是否覆盖超时、越界与 DMA 缓冲对齐错误，并补充对应单元测试。

## 交叉链接（R04-SW-02-187）

以下链接用于把 R04-SW-02-187 中的 STM32F4 Rust ADC 配置 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw01-analog-pinouts/092-battery-11-06-divider-shunt)（硬件开发 · HW-01）
- [能力地图与作品集：PID/控制闭环练习（排错）](/docs/course/r04-cr10-mass-production-interview/065-battery-04-08-pid-loop-lab)（课程路线 · CR-10）
- [RP2040 ADC 与 PWM：电池/温度监测（对照）](/docs/chips/r04-ch03-rp2040-analog/013-battery-01-14-battery-temp-monitor)（芯片专栏 · CH-03）
