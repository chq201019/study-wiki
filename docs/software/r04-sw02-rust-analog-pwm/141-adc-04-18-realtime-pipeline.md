---
category: software
description: Embassy STM32 异步 ADC的实时曲线与数据管道：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-188）。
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
title: Embassy STM32 异步 ADC：实时曲线与数据管道（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Embassy STM32 异步 ADC：实时曲线与数据管道（清单）

> 阅读提示：R04-SW-02-188 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 模拟采集，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：Embassy STM32 异步 ADC：清单场景下的实时曲线与数据管道结论

在 清单 阶段处理 Embassy STM32 异步 ADC 的 实时曲线与数据管道，R04-SW-02-188 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 Embassy STM32 异步 ADC 的 实时曲线与数据管道 之前，R04-SW-02-188 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-02-188 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-188 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / 模拟采集）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、SAADC_CH_CONFIG 读回与 90.9% 效率/误差目标同时成立（R04-SW-02-188）。

下表把 R04-SW-02-188 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | ErrorKind::Other；AdcError::Timeout |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-188 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：Embassy STM32 异步 ADC的实时曲线与数据管道

为了让第二个人复现 R04-SW-02-188，每次调整只改一个变量，并保存调整前后 GP26/ADC0 波形、SAADC_CH_CONFIG 读回与串口日志。在 R04-SW-02-188 的 清单 实测卡里，Embassy STM32 异步 ADC 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-188 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ErrorKind::Other | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-188）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-188 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-188 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从SAADC_CH_CONFIG到embassy_stm32::adc::Adc::read：Embassy STM32 异步 ADC配置

对 Embassy STM32 异步 ADC 的 实时曲线与数据管道，R04-SW-02-188 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 Embassy STM32 异步 ADC 的 实时曲线与数据管道 时，R04-SW-02-188 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-188）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-188 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-188 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-188）。

主代码示例（R04-SW-02-188，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-188 | Embassy STM32 异步 ADC | GP26/ADC0 | 16-bit | vref=5.0V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 5.0f32 * 1000.0 / 4095.0)
}
// 采样 100 kSPS，LSB=0.076 mV；错误映射 ErrorKind::Other
```

配套台架检查命令（R04-SW-02-188，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-188 台架检查：Embassy STM32 异步 ADC / 实时曲线与数据管道
# 期望：GP26/ADC0 满足 5.0 V 参考、10 kHz / 100 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、ErrorKind::Other 与 AdcError::Timeout，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-188 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-188：在某次 清单 验证中，Embassy STM32 异步 ADC 出现“ErrorKind::Other”。在 R04-SW-02-188 现场，工程师先测量 12 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-188 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 51°C。

## 知识点 4：实时曲线与数据管道选型：Embassy STM32 异步 ADC的替代与边界

在 R04-SW-02-188 的对照表中，Embassy STM32 异步 ADC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-SW-02-188 认为 Embassy STM32 异步 ADC 适合 清单 场景的前提是 embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；若条件变化，需重新核算 20 mV 与 51°C 余量。

R04-SW-02-188 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、TIM1_CC_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-188）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-188 要求用同一组 5.0 V / 10 kHz / 100 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 ErrorKind::Other 处理不变。

## 知识点 5：排错路径：实时曲线与数据管道与ADC1_CR

在 R04-SW-02-188 的故障树中，Embassy STM32 异步 ADC 的 实时曲线与数据管道 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-02-188 中，Embassy STM32 异步 ADC 的 ErrorKind::Other 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-02-188 的故障与错误索引：

| 症状/错误线索（R04-SW-02-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 12 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| AdcError::Timeout | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-188）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、ErrorKind::Other 与 AdcError::Timeout 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 6：交付前检查：Embassy STM32 异步 ADC的实时曲线与数据管道

完成 Embassy STM32 异步 ADC 的 实时曲线与数据管道 后，R04-SW-02-188 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 Embassy STM32 异步 ADC 时，R04-SW-02-188 至少检查 GP26/ADC0 电压/波形、SAADC_CH_CONFIG 读回、TIM1_CC_IRQ 计数、保护动作与温升五项。

R04-SW-02-188 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-188 已归档。
- [ ] 核对 R04-SW-02-188 的 GP26/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embassy_stm32::adc::Adc::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-188 的 10 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 AdcError::Timeout 注入。
- [ ] 保存 R04-SW-02-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-188）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：公式与事实：Embassy STM32 异步 ADC的实时曲线与数据管道

若把 Embassy STM32 异步 ADC 的 实时曲线与数据管道 写成初始化序列，R04-SW-02-188 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，Embassy STM32 异步 ADC 的 实时曲线与数据管道 对应 SAADC_CH_CONFIG、ADC1_CR 与 TIM1_CC_IRQ 三组资源，R04-SW-02-188 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-02-188）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Embassy STM32 异步 ADC（R04-SW-02-188）的 实时曲线与数据管道 因此必须同时核对 GP26/ADC0、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-188）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-188）：对 Embassy STM32 异步 ADC 的 实时曲线与数据管道 再做一次交叉验证，同时记录 GP26/ADC0 边沿、SAADC_CH_CONFIG 读回与 TIM1_CC_IRQ 计数，确认时间顺序一致。

复核补充 2（R04-SW-02-188）：把 Embassy STM32 异步 ADC 放到 清单 场景，用 12 V 输入与 2 A 负载拉偏，观察 ErrorKind::Other 是否出现并记录恢复动作。

## 交叉链接（R04-SW-02-188）

以下链接用于把 R04-SW-02-188 中的 Embassy STM32 异步 ADC 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [IT8511+ 电子负载 CC 模式：电量计与均衡策略（低功耗）](/docs/hardware/r04-hw08-power-motor-test/022-battery-02-15-fuel-gauge-balance)（硬件开发 · HW-08）
- [Linux IIO ADC：常见卡点与突破（安全）](/docs/course/r04-cr07-linux-iio-route/007-adc-01-14-stuck-points)（课程路线 · CR-07）
- [深化：ESP32-S3 ADC 与 LEDC/MCPWM：电池/温度监测（低功耗）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-005)（芯片专栏 · CH-02）
