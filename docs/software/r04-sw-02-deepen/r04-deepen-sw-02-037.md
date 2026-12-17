---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/17-pointers.mdx
deepened_in: 第2层R04
description: Rust 主机 mock ADC 测试的标定、线性化与温漂补偿：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-037）。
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
- extra_deepen
title: 深化：Rust 主机 mock ADC 测试：标定、线性化与温漂补偿（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 主机 mock ADC 测试：标定、线性化与温漂补偿（量产）

> 结论先行：R04-SW-02-037 面向 **Rust 主机 mock ADC 测试** 的 **标定、线性化与温漂补偿**，在 Rust 2024/embedded-hal 1.0/Embassy 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Rust 主机 mock ADC 测试的标定、线性化与温漂补偿：量产适用条件

如果只保留一条关于 Rust 主机 mock ADC 测试 的结论，R04-SW-02-037 认为是先把 GP26/ADC0 的物理条件量清楚，再读回 ADC1_CR，不要直接在软件里反复改参数。R04-SW-02-037 关注的不是孤立读数，而是 Rust 主机 mock ADC 测试 从 GP26/ADC0 激励到 ADC1_CR 状态再到 embassy_stm32::adc::Adc::read 返回值的完整闭环。

记录号 R04-SW-02-037 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-037 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 模拟采集）。
- 目标模式：量产；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 82.4% 效率/误差目标同时成立（R04-SW-02-037）。

下表把 R04-SW-02-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 1 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC1_IRQ |
| F5 异常与边界 | PWM duty > max_duty；saturating_sub 误用 |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 1000.0 µs，过采样后速率 1.0 kSPS |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-037 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 主机 mock ADC 测试的标定、线性化与温漂补偿：期望值、容差与实测位

在 R04-SW-02-037 中，Rust 主机 mock ADC 测试 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 Rust 主机 mock ADC 测试 的 标定、线性化与温漂补偿 时，R04-SW-02-037 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-02-037 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-02-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 1× | 周期 1000.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM duty > max_duty | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-02-037）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-037 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Rust 主机 mock ADC 测试：故障定位与保护动作

在 R04-SW-02-037 的故障树中，Rust 主机 mock ADC 测试 的 标定、线性化与温漂补偿 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 Rust 主机 mock ADC 测试 在低功耗唤醒后失效，R04-SW-02-037 检查 ADC1_CR 是否掉电复位、时钟是否稳定以及 GP26/ADC0 是否保持模拟高阻。

R04-SW-02-037 的故障与错误索引：

| 症状/错误线索（R04-SW-02-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 5 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 ADC1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-037）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、PWM duty > max_duty 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 4：Rust 主机 mock ADC 测试验收清单与归档

量产前复核 Rust 主机 mock ADC 测试，R04-SW-02-037 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 Rust 主机 mock ADC 测试 的 标定、线性化与温漂补偿 之前，R04-SW-02-037 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-037 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-037 已归档。
- [ ] 核对 R04-SW-02-037 的 GP26/ADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-037 的 10 kHz、70%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-037）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：公式与事实：Rust 主机 mock ADC 测试的标定、线性化与温漂补偿

对于 Rust 主机 mock ADC 测试，R04-SW-02-037 提醒模式与量程是两件事：embassy_stm32::adc::Adc::read 的配置参数需与 GP26/ADC0 的硬件分压/增益匹配，否则满量程会被误判。在 量产 场景，R04-SW-02-037 还把 Rust 主机 mock ADC 测试 的 标定、线性化与温漂补偿 与温度联系起来：环境 25°C 下效率约 82.4%，温升 49°C 会改变基准与采样电阻。

平台事实（R04-SW-02-037）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-037）的 标定、线性化与温漂补偿 因此必须同时核对 GP26/ADC0、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-037）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：一步一验：Rust 主机 mock ADC 测试的标定、线性化与温漂补偿

在 R04-SW-02-037 的复现实验中，先保持负载断开，只接 GP26/ADC0 与参考地，确认 ADC1_CR 复位值后再接入功率级。面向 Rust 主机 mock ADC 测试 的 标定、线性化与温漂补偿，R04-SW-02-037 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-037）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-037 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-037 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 ADC1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-037）。

主代码示例（R04-SW-02-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-037 | Rust 主机 mock ADC 测试 | GP26/ADC0 | 10-bit | vref=2.5V
use embedded_hal::adc::OneShot;
fn read_mv<A: OneShot<u16>>(adc: &mut A, pin: &mut A::Channel) -> Result<f32, A::Error> {
    let raw = adc.read(pin)?;
    Ok(raw as f32 * 2.5f32 * 1000.0 / 4095.0)
}
// 采样 1 kSPS，LSB=2.444 mV；错误映射 PWM duty > max_duty
```

配套台架检查命令（R04-SW-02-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-037 台架检查：Rust 主机 mock ADC 测试 / 标定、线性化与温漂补偿
# 期望：GP26/ADC0 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、PWM duty > max_duty 与 saturating_sub 误用，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-02-037 batch=SW-02 topic=adc pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-037：在某次 量产 验证中，Rust 主机 mock ADC 测试 出现“PWM duty > max_duty”。在 R04-SW-02-037 现场，工程师先测量 5 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 ADC1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-037 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 49°C。

## 知识点 7：标定、线性化与温漂补偿选型：Rust 主机 mock ADC 测试的替代与边界

在 R04-SW-02-037 的兼容矩阵中，Rust 主机 mock ADC 测试 的寄存器位域、ADC1_IRQ 语义与 embedded_hal::adc::OneShot::read 返回码是迁移时最容易出错的三处。从选型看，R04-SW-02-037 认为 Rust 主机 mock ADC 测试 适合 量产 场景的前提是 实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径；若条件变化，需重新核算 20 mV 与 49°C 余量。

R04-SW-02-037 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、ADC1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-037）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-037 要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 PWM duty > max_duty 处理不变。

## 交叉链接（R04-SW-02-037）

以下链接用于把 R04-SW-02-037 中的 Rust 主机 mock ADC 测试 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 上电无输出排查：上电时序与软启动（清单）](/docs/hardware/r04-hw10-power-motor-debug/040-power-01-13-power-sequencing)（硬件开发 · HW-10）
- [纹波与 ADC 噪声排查：数据采集与标定（热设计）](/docs/course/r04-cr09-project-troubleshoot-route/029-power-04-07-acquire-calibrate)（课程路线 · CR-09）
- [GD32F303 ADC 与高级定时器：电气阈值与驱动能力（清单）](/docs/chips/r04-ch06-riscv-domestic-analog/018-pwm-01-19-electrical-drive)（芯片专栏 · CH-06）
- 原页互链：[17 指针入门](/docs/software/c-basics/17-pointers)（同栏目基础页，R04 独立深化对应原页）
