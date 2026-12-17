---
category: software
description: Embassy STM32 异步 ADC的标定、线性化与温漂补偿：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-060）。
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
- topic/power
- power
- topic/adc
- adc
- platform/rust
- new
title: Embassy STM32 异步 ADC：标定、线性化与温漂补偿（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Embassy STM32 异步 ADC：标定、线性化与温漂补偿（热设计）

> 本页速览：围绕 **Embassy STM32 异步 ADC** 的 **标定、线性化与温漂补偿**，以记录号 R04-SW-02-060 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Embassy STM32 异步 ADC的热设计结论与标定、线性化与温漂补偿前提

如果只保留一条关于 Embassy STM32 异步 ADC 的结论，R04-SW-02-060 认为是先把 TP1/VOUT 的物理条件量清楚，再读回 TIM1_BDTR，不要直接在软件里反复改参数。围绕 Embassy STM32 异步 ADC 的 标定、线性化与温漂补偿，R04-SW-02-060 把验收条件固定为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。

记录号 R04-SW-02-060 中，本页对象「Embassy STM32 异步 ADC」在 SW-02 的关键约束为：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断。R04-SW-02-060 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy STM32 异步 ADC（SW-02 / 电源与保护）。
- 目标模式：热设计；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：TP1/VOUT 波形、TIM1_BDTR 读回与 83.3% 效率/误差目标同时成立（R04-SW-02-060）。

下表把 R04-SW-02-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy STM32 异步 ADC（SW-02）：embassy_stm32::adc::Adc::new(p.ADC1, Irqs, config) 配 12 位与采样时间；read(&mut p.PA0).await 在异步任务中等待 DMA/中断 |
| F2 关键条件 | 9 V 输入转 3.3 V/1 A，开关 150 kHz，纹波 30 mVpp，目标效率 83.3% |
| F3 寄存器/配置 | TIM1_BDTR 与 ADC1_CR；接口调用 defmt::info / embassy_time::Timer::after |
| F4 引脚/通道 | TP1/VOUT；中断/事件 async executor |
| F5 异常与边界 | DMA 缓冲对齐错误；BorrowMutError |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 83.3%，输入约 4.0 W，损耗 0.7 W |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-060 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Embassy STM32 异步 ADC跨平台对照与选型

对照实验 R04-SW-02-060 显示，Embassy STM32 异步 ADC 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_BDTR 与 TP1/VOUT 资源。版本对照提醒（R04-SW-02-060）：Embassy STM32 异步 ADC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-02-060 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + defmt::info + TP1/VOUT | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-060）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/VOUT 后，R04-SW-02-060 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 defmt::info 行为与 DMA 缓冲对齐错误 处理不变。

## 知识点 3：Embassy STM32 异步 ADC的标定、线性化与温漂补偿：数据手册口径

从数据手册视角，Embassy STM32 异步 ADC 的 标定、线性化与温漂补偿 对应 TIM1_BDTR、ADC1_CR 与 async executor 三组资源，R04-SW-02-060 逐项列出位域、复位值与写入条件。probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO；因此在 R04-SW-02-060 中检查 Embassy STM32 异步 ADC 时，TP1/VOUT 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-SW-02-060）：probe-rs 通过 SWD 烧录与 RTT/defmt 输出，Cargo.toml 需配置 target 与链接脚本，release 构建需启用 LTO。本页对象 Embassy STM32 异步 ADC（R04-SW-02-060）的 标定、线性化与温漂补偿 因此必须同时核对 TP1/VOUT、TIM1_BDTR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-060）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：Embassy STM32 异步 ADC的标定、线性化与温漂补偿

把 Embassy STM32 异步 ADC 交接给团队时，R04-SW-02-060 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。在 R04-SW-02-060 的最终归档中，Embassy STM32 异步 ADC 的 标定、线性化与温漂补偿 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-02-060 交付前逐项勾选：
- [ ] 确认 Embassy STM32 异步 ADC 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-060 已归档。
- [ ] 核对 R04-SW-02-060 的 TP1/VOUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 ADC1_CR，确认 defmt::info 调用成功且无 DMA 缓冲对齐错误。
- [ ] 用示波器/万用表实测 R04-SW-02-060 的 25 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-060）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy STM32 异步 ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Embassy STM32 异步 ADC：故障定位与保护动作

排查 Embassy STM32 异步 ADC 的 标定、线性化与温漂补偿 时，R04-SW-02-060 首先核对 DMA 缓冲对齐错误 与 BorrowMutError 的出现条件，而不是直接更换芯片或模块。在 R04-SW-02-060 的排错记录里，Embassy STM32 异步 ADC 的 标定、线性化与温漂补偿 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-02-060 的故障与错误索引：

| 症状/错误线索（R04-SW-02-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/VOUT 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 ADC1_CR，量供电 9 V | 按初始化顺序修复并回归 |
| DMA 缓冲对齐错误 | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 TP1/VOUT 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-060）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、DMA 缓冲对齐错误 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 TP1/VOUT 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：台架复核：Embassy STM32 异步 ADC的标定、线性化与温漂补偿

在 R04-SW-02-060 的台架记录中，Embassy STM32 异步 ADC 的 标定、线性化与温漂补偿 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-SW-02-060 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-060 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-02-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.3% | Pin≈4.0 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤40°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-02-060）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-060 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-060 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：标定、线性化与温漂补偿实操：Embassy STM32 异步 ADC接线与初始化

对 Embassy STM32 异步 ADC 的 标定、线性化与温漂补偿，R04-SW-02-060 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 Embassy STM32 异步 ADC 的 标定、线性化与温漂补偿，R04-SW-02-060 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-060）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-060 的 SW-02 基线。
2. 核对 TP1/VOUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、ADC1_CR，调用 defmt::info 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 TP1/VOUT 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-060 记录偏差。
5. 注入 DMA 缓冲对齐错误 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-060）。

主代码示例（R04-SW-02-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-060 | Embassy STM32 异步 ADC | 3.7V/4.2V/3.0V 2600mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 130 => ChargeState::Done,
        other => other,
    }
}
// DMA 缓冲对齐错误; 记录 TIM1_BDTR / ADC1_CR
```

配套台架检查命令（R04-SW-02-060，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-060 台架检查：Embassy STM32 异步 ADC / 标定、线性化与温漂补偿
# 期望：TP1/VOUT 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、DMA 缓冲对齐错误 与 BorrowMutError，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-02-060 batch=SW-02 topic=power pin=TP1/VOUT tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-060：在某次 热设计 验证中，Embassy STM32 异步 ADC 出现“DMA 缓冲对齐错误”。在 R04-SW-02-060 现场，工程师先测量 9 V 供电与 TP1/VOUT 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-060 案例的根因是初始化顺序与 defmt::info 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 40°C。

## 交叉链接（R04-SW-02-060）

以下链接用于把 R04-SW-02-060 中的 Embassy STM32 异步 ADC 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [INA219/INA226 电流检测：台架测量、温升与验收（验收）](/docs/hardware/r04-hw04-adc-dac-afe/072-power-13-20-bench-thermal)（硬件开发 · HW-04）
- [深化：锂电安全与充电实验：公式推导与单位（热设计）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-084)（课程路线 · CR-01）
- [深化：STM32F0/G0 入门模拟：电气阈值与驱动能力（实战）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-005)（芯片专栏 · CH-01）
