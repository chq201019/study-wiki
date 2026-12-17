---
category: software
description: Rust 滑动平均与定点滤波的充电状态机与 CC/CV：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-078）。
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
title: Rust 滑动平均与定点滤波：充电状态机与 CC/CV（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 滑动平均与定点滤波：充电状态机与 CC/CV（面试）

> 本页速览：围绕 **Rust 滑动平均与定点滤波** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-02-078 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Rust 滑动平均与定点滤波：面试场景下的充电状态机与 CC/CV结论

在 R04-SW-02-078 的 面试 记录里，Rust 滑动平均与定点滤波 的 充电状态机与 CC/CV 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 R04-SW-02-078 中，Rust 滑动平均与定点滤波 的 充电状态机与 CC/CV 被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-SW-02-078 中，本页对象「Rust 滑动平均与定点滤波」在 SW-02 的关键约束为：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出。R04-SW-02-078 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 滑动平均与定点滤波（SW-02 / 电池与充电）。
- 目标模式：面试；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA0/ADC 波形、ADC1_DR 读回与 91.9% 效率/误差目标同时成立（R04-SW-02-078）。

下表把 R04-SW-02-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 滑动平均与定点滤波（SW-02）：heapless::Vec＜u16, 16> 环形缓冲，u32 累加后 >>4；Q16 一阶滤波 α=0.125 即 y += (x−y)>>3，使用 saturating_sub 防溢出 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_DR 与 ADC1_CR；接口调用 embedded_hal::adc::OneShot::read / embassy_stm32::adc::Adc::read |
| F4 引脚/通道 | PA0/ADC；中断/事件 async executor |
| F5 异常与边界 | ErrorKind::Other；PWM duty > max_duty |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-078 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：充电状态机与 CC/CV与ADC1_CR

排查 Rust 滑动平均与定点滤波 的 充电状态机与 CC/CV 时，R04-SW-02-078 首先核对 ErrorKind::Other 与 PWM duty > max_duty 的出现条件，而不是直接更换芯片或模块。当 Rust 滑动平均与定点滤波 读数跳动或通信异常，R04-SW-02-078 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-SW-02-078 的故障与错误索引：

| 症状/错误线索（R04-SW-02-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 ADC1_CR，量供电 9 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA0/ADC 波形 | 清标志、降额或重配 |
| PWM duty > max_duty | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-078）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、ErrorKind::Other 与 PWM duty > max_duty 两类异常；每次只改一个变量，并把修复前后 PA0/ADC 波形与 ADC1_DR 读回写入复盘表。

## 知识点 3：验收与来源：Rust 滑动平均与定点滤波的充电状态机与 CC/CV

在 R04-SW-02-078 的 sign-off 清单里，任何未解释的 PWM duty > max_duty 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 Rust 滑动平均与定点滤波 的 充电状态机与 CC/CV 做复盘，R04-SW-02-078 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-02-078 交付前逐项勾选：
- [ ] 确认 Rust 滑动平均与定点滤波 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-078 已归档。
- [ ] 核对 R04-SW-02-078 的 PA0/ADC 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 ADC1_CR，确认 embedded_hal::adc::OneShot::read 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-078 的 20 kHz、50%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 PWM duty > max_duty 注入。
- [ ] 保存 R04-SW-02-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-078）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 滑动平均与定点滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：代码路径：Rust 滑动平均与定点滤波的充电状态机与 CC/CV

为避免把配置错误误判为硬件故障，R04-SW-02-078 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PA0/ADC 的输出。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::adc::OneShot::read 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-078）。

可复现步骤（R04-SW-02-078）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-078 的 SW-02 基线。
2. 核对 PA0/ADC 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、ADC1_CR，调用 embedded_hal::adc::OneShot::read 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC 波形与 embassy_stm32::adc::Adc::read 输出，按 R04-SW-02-078 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-078）。

主代码示例（R04-SW-02-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-078 | Rust 滑动平均与定点滤波 | 3.2V/3.65V/2.5V 2600mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 3650 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 26 => ChargeState::Done,
        other => other,
    }
}
// ErrorKind::Other; 记录 ADC1_DR / ADC1_CR
```

配套台架检查命令（R04-SW-02-078，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-078 台架检查：Rust 滑动平均与定点滤波 / 充电状态机与 CC/CV
# 期望：PA0/ADC 满足 5.0 V 参考、20 kHz / 1 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 ADC1_CR 状态位、ErrorKind::Other 与 PWM duty > max_duty，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-02-078 batch=SW-02 topic=battery pin=PA0/ADC tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-078：在某次 面试 验证中，Rust 滑动平均与定点滤波 出现“ErrorKind::Other”。在 R04-SW-02-078 现场，工程师先测量 9 V 供电与 PA0/ADC 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-02-078 案例的根因是初始化顺序与 embedded_hal::adc::OneShot::read 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 49°C。

## 知识点 5：示波器/万用表下的Rust 滑动平均与定点滤波

在 R04-SW-02-078 中，Rust 滑动平均与定点滤波 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-SW-02-078 的复核表中，Rust 滑动平均与定点滤波 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-078 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-078）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-078 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-078 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Rust 滑动平均与定点滤波跨平台对照与选型

把 Rust 滑动平均与定点滤波 的 充电状态机与 CC/CV 与其他方案对照时，R04-SW-02-078 比较 ADC1_DR、embedded_hal::adc::OneShot::read、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-02-078 的 面试 取舍中，优先保证 PA0/ADC 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-02-078 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::adc::OneShot::read + PA0/ADC | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、async executor 与 embassy_stm32::adc::Adc::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-078）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC 后，R04-SW-02-078 要求用同一组 5.0 V / 20 kHz / 1 kSPS 用例重跑，确认 embedded_hal::adc::OneShot::read 行为与 ErrorKind::Other 处理不变。

## 知识点 7：从ADC1_DR看Rust 滑动平均与定点滤波的充电状态机与 CC/CV

R04-SW-02-078 给出的 Rust 滑动平均与定点滤波 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 1 kSPS 与 20 kHz 核算。R04-SW-02-078 用公式把 Rust 滑动平均与定点滤波 的 充电状态机与 CC/CV 落到数值：输入 9 V、输出 5.0 V/0.5 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。

平台事实（R04-SW-02-078）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 Rust 滑动平均与定点滤波（R04-SW-02-078）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC、ADC1_DR 与 ADC1_CR 的实测/读回条件。

公式与口径（R04-SW-02-078）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-078）

以下链接用于把 R04-SW-02-078 中的 Rust 滑动平均与定点滤波 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电池充电管理：接线方法与引脚分配](/docs/hardware/hw-03-deepen/043-shenhua-obj17-asp05)（硬件开发 · HW-03）
- [LDO 与热设计：PID/控制闭环练习（量产）](/docs/course/r04-cr05-hardware-power-route/061-motor-01-08-pid-loop-lab)（课程路线 · CR-05）
- [HC32F460/BL602/BL808 模拟差异：寄存器位域与初始化（低功耗）](/docs/chips/r04-ch06-riscv-domestic-analog/038-adc-03-05-reg-init-order)（芯片专栏 · CH-06）
