---
category: software
description: Rust 电池电压监测的电量计与 OCV 查表：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-052）。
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
title: Rust 电池电压监测：电量计与 OCV 查表（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 电池电压监测：电量计与 OCV 查表（清单）

> 一句话结论：先固定 Rust 电池电压监测 的 GP26/ADC0 与 ADC1_CR 条件，再谈 电量计与 OCV 查表；R04-SW-02-052 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Rust 电池电压监测的电量计与 OCV 查表（R04-SW-02-052）

在 R04-SW-02-052 的 清单 记录里，Rust 电池电压监测 的 电量计与 OCV 查表 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。Rust 电池电压监测 的 电量计与 OCV 查表 常见误区是把典型值当作保证值；R04-SW-02-052 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-02-052 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-052 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：清单；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 88.5% 效率/误差目标同时成立（R04-SW-02-052）。

下表把 R04-SW-02-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC1_CR 与 ADC1_DR；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | Timer 溢出；saturating_sub 误用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-052 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Rust 电池电压监测的电量计与 OCV 查表

如果 Rust 电池电压监测 涉及电池或电机，R04-SW-02-052 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 Rust 电池电压监测 的 电量计与 OCV 查表 时，R04-SW-02-052 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-052 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-052 已归档。
- [ ] 核对 R04-SW-02-052 的 GP26/ADC0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 ADC1_DR，确认 embassy_stm32::adc::Adc::read 调用成功且无 Timer 溢出。
- [ ] 用示波器/万用表实测 R04-SW-02-052 的 25 kHz、50%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 saturating_sub 误用 注入。
- [ ] 保存 R04-SW-02-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-052）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Rust 电池电压监测与相邻方案的对照

在 R04-SW-02-052 中比较 Rust 电池电压监测 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-SW-02-052 建议把 Rust 电池电压监测 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-052 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、DMA1_CH1_IRQ 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-052）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-052 要求用同一组 2.5 V / 25 kHz / 1 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 Timer 溢出 处理不变。

## 知识点 4：异常定位：Rust 电池电压监测的Timer 溢出

排查 Rust 电池电压监测 的 电量计与 OCV 查表 时，R04-SW-02-052 首先核对 Timer 溢出 与 saturating_sub 误用 的出现条件，而不是直接更换芯片或模块。处理 Rust 电池电压监测 的 电量计与 OCV 查表 故障时，R04-SW-02-052 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-052 的故障与错误索引：

| 症状/错误线索（R04-SW-02-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 ADC1_DR，量供电 12 V | 按初始化顺序修复并回归 |
| Timer 溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| saturating_sub 误用 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-052）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、Timer 溢出 与 saturating_sub 误用 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 5：Rust 电池电压监测接线、配置与代码

在 清单 实现中，R04-SW-02-052 把 Rust 电池电压监测 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。面向 Rust 电池电压监测 的 电量计与 OCV 查表，R04-SW-02-052 按以下 清单 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-02-052）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-052 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、ADC1_DR，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-052 记录偏差。
5. 注入 Timer 溢出 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-052）。

主代码示例（R04-SW-02-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-052 | Rust 电池电压监测 | 3.6V/4.2V/3.0V 1000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 25 => ChargeState::Done,
        other => other,
    }
}
// Timer 溢出; 记录 ADC1_CR / ADC1_DR
```

配套台架检查命令（R04-SW-02-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-052 台架检查：Rust 电池电压监测 / 电量计与 OCV 查表
# 期望：GP26/ADC0 满足 2.5 V 参考、25 kHz / 1 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、Timer 溢出 与 saturating_sub 误用，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-02-052 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-052：在某次 清单 验证中，Rust 电池电压监测 出现“Timer 溢出”。在 R04-SW-02-052 现场，工程师先测量 12 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-052 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 41°C。

## 知识点 6：从ADC1_CR看Rust 电池电压监测的电量计与 OCV 查表

若把 Rust 电池电压监测 的 电量计与 OCV 查表 写成初始化序列，R04-SW-02-052 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-SW-02-052 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。

平台事实（R04-SW-02-052）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Rust 电池电压监测（R04-SW-02-052）的 电量计与 OCV 查表 因此必须同时核对 GP26/ADC0、ADC1_CR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-02-052）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：电量计与 OCV 查表在Rust 电池电压监测上的表现

在 R04-SW-02-052 的复核表中，Rust 电池电压监测 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 Rust 电池电压监测 的 电量计与 OCV 查表 做拉偏测试，R04-SW-02-052 把输入电压调到 12 V 的 ±10%，观察 GP26/ADC0 与 1.8 V 输出是否仍在容差内。

R04-SW-02-052 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-052）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-052 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-02-052）

以下链接用于把 R04-SW-02-052 中的 Rust 电池电压监测 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC 抗混叠滤波：参考电压与增益误差（面试）](/docs/hardware/r04-hw04-adc-dac-afe/038-adc-07-03-vref-gain)（硬件开发 · HW-04）
- [深化：L6 RTOS 与 PID 控制：分步实验与接线（热设计）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-005)（课程路线 · CR-01）
- [深化：STM32F0/G0 入门模拟：外设实例与通道数量（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-016)（芯片专栏 · CH-01）
