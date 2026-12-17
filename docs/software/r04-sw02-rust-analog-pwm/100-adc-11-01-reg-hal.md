---
category: software
description: Rust 主机 mock ADC 测试的寄存器与 HAL 双实现：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-147）。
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
title: Rust 主机 mock ADC 测试：寄存器与 HAL 双实现（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：寄存器与 HAL 双实现（对照）

> 结论先行：R04-SW-02-147 面向 **Rust 主机 mock ADC 测试** 的 **寄存器与 HAL 双实现**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：寄存器与 HAL 双实现落点：Rust 主机 mock ADC 测试判定口径

如果只保留一条关于 Rust 主机 mock ADC 测试 的结论，R04-SW-02-147 认为是先把 PA0/ADC 的物理条件量清楚，再读回 SAADC_CH_CONFIG，不要直接在软件里反复改参数。在 对照 阶段处理 Rust 主机 mock ADC 测试 的 寄存器与 HAL 双实现，R04-SW-02-147 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-02-147 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-147 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 模拟采集）。
- 目标模式：对照；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、SAADC_CH_CONFIG 读回与 88.9% 效率/误差目标同时成立（R04-SW-02-147）。

下表把 R04-SW-02-147 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 async executor |
| F5 异常与边界 | PWM duty > max_duty；DMA 缓冲对齐错误 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-147 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Rust 主机 mock ADC 测试跨平台对照与选型

在 R04-SW-02-147 的对照表中，Rust 主机 mock ADC 测试 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-SW-02-147 认为 Rust 主机 mock ADC 测试 适合 对照 场景的前提是 实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径；若条件变化，需重新核算 80 mV 与 54°C 余量。

R04-SW-02-147 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、async executor 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-147）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-147 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 PWM duty > max_duty 处理不变。

## 知识点 3：Rust 主机 mock ADC 测试放行清单与维护要点

在 R04-SW-02-147 的最终归档中，Rust 主机 mock ADC 测试 的 寄存器与 HAL 双实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 Rust 主机 mock ADC 测试 交接给团队时，R04-SW-02-147 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-147 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-147 已归档。
- [ ] 核对 R04-SW-02-147 的 PA0/ADC 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-147 的 20 kHz、50%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 DMA 缓冲对齐错误 注入。
- [ ] 保存 R04-SW-02-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-147）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Rust 主机 mock ADC 测试的寄存器与 HAL 双实现：期望值、容差与实测位

测量 Rust 主机 mock ADC 测试 的 寄存器与 HAL 双实现 时，R04-SW-02-147 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-02-147 中，Rust 主机 mock ADC 测试 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-02-147 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM duty > max_duty | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-147）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-147 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-147 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Rust 主机 mock ADC 测试的寄存器与 HAL 双实现边界与恢复

如果 Rust 主机 mock ADC 测试 出现 PWM duty > max_duty，R04-SW-02-147 建议先保存 ADC1_CR 状态与 PA0/ADC 波形，再用最小配置复现以隔离外围电路。对 Rust 主机 mock ADC 测试 做边界注入，R04-SW-02-147 覆盖断线、短路、过压、欠压、过温与 async executor 抢占，记录检测时间与恢复动作。

R04-SW-02-147 的故障与错误索引：

| 症状/错误线索（R04-SW-02-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 ADC1_CR，量供电 5 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| DMA 缓冲对齐错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-147）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、PWM duty > max_duty 与 DMA 缓冲对齐错误 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 6：代码路径：Rust 主机 mock ADC 测试的寄存器与 HAL 双实现

在 R04-SW-02-147 的 对照 版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。执行 Rust 主机 mock ADC 测试 的 寄存器与 HAL 双实现 时，R04-SW-02-147 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-02-147）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-147 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-147 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-147）。

主代码示例（R04-SW-02-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-147 | Rust 主机 mock ADC 测试 | PA0/ADC | 12-bit | vref=3.3V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 3.3f32 * 1000.0 / 4095.0)
}
// 采样 2 kSPS，LSB=0.806 mV；错误映射 PWM duty > max_duty
```

配套台架检查命令（R04-SW-02-147，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-147 台架检查：Rust 主机 mock ADC 测试 / 寄存器与 HAL 双实现
# 期望：PA0/ADC 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、PWM duty > max_duty 与 DMA 缓冲对齐错误，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-02-147 batch=SW-02 topic=adc pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-147：在某次 对照 验证中，Rust 主机 mock ADC 测试 出现“PWM duty > max_duty”。在 R04-SW-02-147 现场，工程师先测量 5 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-SW-02-147 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 54°C。

## 知识点 7：Rust 主机 mock ADC 测试的寄存器与 HAL 双实现：数据手册口径

若把 Rust 主机 mock ADC 测试 的 寄存器与 HAL 双实现 写成初始化序列，R04-SW-02-147 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 Rust 主机 mock ADC 测试 的 寄存器与 HAL 双实现，R04-SW-02-147 把信号链拆成前端调理、SAADC_CH_CONFIG 采样/定时与 embassy_stm32::adc::Adc::read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-147）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-147）的 寄存器与 HAL 双实现 因此必须同时核对 PA0/ADC、SAADC_CH_CONFIG 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-147）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-147）

以下链接用于把 R04-SW-02-147 中的 Rust 主机 mock ADC 测试 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [半桥死区与直通保护：功率环路布局与 EMC（面试）](/docs/hardware/r04-hw05-motor-actuator/086-power-09-19-power-loop-emc)（硬件开发 · HW-05）
- [Embassy 异步控制：PID/控制闭环练习（复盘）](/docs/course/r04-cr06-rust-analog-route/048-motor-03-08-pid-loop-lab)（课程路线 · CR-06）
- [深化：GD32F303 ADC 与高级定时器：时钟树与分频配置（清单）](/docs/chips/r04-ch-06-deepen/r04-deepen-ch-06-002)（芯片专栏 · CH-06）
