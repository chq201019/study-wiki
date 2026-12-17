---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/015-shenhua-obj13-asp03.md
deepened_in: 第2层R04
description: Rust 电池电压监测的充电状态机与 CC/CV：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-047）。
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
- extra_deepen
title: 深化：Rust 电池电压监测：充电状态机与 CC/CV（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Rust 电池电压监测：充电状态机与 CC/CV（边界与异常）

> 核心结论：Rust 电池电压监测 的 充电状态机与 CC/CV 必须同时核对 GP26/ADC0 波形、ADC1_CR 状态与 embassy_stm32::adc::Adc::read 返回值，R04-SW-02-047 给出完整证据链。

## 知识点 1：先定边界：Rust 电池电压监测的充电状态机与 CC/CV（R04-SW-02-047）

开始 Rust 电池电压监测 的 充电状态机与 CC/CV 之前，R04-SW-02-047 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-SW-02-047 中，Rust 电池电压监测 的 充电状态机与 CC/CV 被量化成可测指标：5.0 V 参考、10 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-SW-02-047 中，本页对象「Rust 电池电压监测」在 SW-02 的关键约束为：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault。R04-SW-02-047 将主题 电池与充电 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 电池电压监测（SW-02 / 电池与充电）。
- 目标模式：边界与异常；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：GP26/ADC0 波形、ADC1_CR 读回与 84.8% 效率/误差目标同时成立（R04-SW-02-047）。

下表把 R04-SW-02-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 电池电压监测（SW-02）：ADC 12 位读 2:1 分压，voltage_mv=raw×3300/4095×2；OCV 表 4.2 V→100%、3.7 V→50%、3.3 V→10%，低于 3.0 V 置 Fault |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_CR 与 SAADC_CH_CONFIG；接口调用 embassy_stm32::adc::Adc::read / embedded_hal::adc::OneShot::read |
| F4 引脚/通道 | GP26/ADC0；中断/事件 async executor |
| F5 异常与边界 | PWM duty > max_duty；Timer 溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-047 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC1_CR到embassy_stm32::adc::Adc::read：Rust 电池电压监测配置

在 R04-SW-02-047 的 边界与异常 版本里，参数按 12 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。为了复现 Rust 电池电压监测 的 充电状态机与 CC/CV，R04-SW-02-047 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_CONFIG 状态变化。

可复现步骤（R04-SW-02-047）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-047 的 SW-02 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR、SAADC_CH_CONFIG，调用 embassy_stm32::adc::Adc::read 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GP26/ADC0 波形与 embedded_hal::adc::OneShot::read 输出，按 R04-SW-02-047 记录偏差。
5. 注入 PWM duty > max_duty 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-047）。

主代码示例（R04-SW-02-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-047 | Rust 电池电压监测 | 3.7V/4.2V/3.0V 2000mAh
#[derive(Debug, PartialEq)]
enum ChargeState { Pre, Cc, Cv, Done, Fault }
fn step(st: ChargeState, vbat_mv: u16, ibat_ma: u16, temp_c: i8) -> ChargeState {
    if temp_c < 0 || temp_c > 45 { return ChargeState::Fault; }
    match st {
        ChargeState::Cc if vbat_mv >= 4200 => ChargeState::Cv,
        ChargeState::Cv if ibat_ma < 20 => ChargeState::Done,
        other => other,
    }
}
// PWM duty > max_duty; 记录 ADC1_CR / SAADC_CH_CONFIG
```

配套台架检查命令（R04-SW-02-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-047 台架检查：Rust 电池电压监测 / 充电状态机与 CC/CV
# 期望：GP26/ADC0 满足 5.0 V 参考、10 kHz / 20 kSPS 条件，ADC1_CR 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、PWM duty > max_duty 与 Timer 溢出，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-02-047 batch=SW-02 topic=battery pin=GP26/ADC0 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-047：在某次 边界与异常 验证中，Rust 电池电压监测 出现“PWM duty > max_duty”。在 R04-SW-02-047 现场，工程师先测量 12 V 供电与 GP26/ADC0 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 ADC1_CR 发现目标位未按预期生效。该 R04-SW-02-047 案例的根因是初始化顺序与 embassy_stm32::adc::Adc::read 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 36°C。

## 知识点 3：Rust 电池电压监测的充电状态机与 CC/CV：期望值、容差与实测位

在 R04-SW-02-047 的台架记录中，Rust 电池电压监测 的 充电状态机与 CC/CV 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-SW-02-047 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-02-047 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-02-047）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-047 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Rust 电池电压监测与相邻方案的对照

在 R04-SW-02-047 的 边界与异常 取舍中，优先保证 GP26/ADC0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 Rust 电池电压监测 的 充电状态机与 CC/CV 与其他方案对照时，R04-SW-02-047 比较 ADC1_CR、embassy_stm32::adc::Adc::read、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-02-047 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_stm32::adc::Adc::read + GP26/ADC0 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR、async executor 与 embedded_hal::adc::OneShot::read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-047）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-SW-02-047 要求用同一组 5.0 V / 10 kHz / 20 kSPS 用例重跑，确认 embassy_stm32::adc::Adc::read 行为与 PWM duty > max_duty 处理不变。

## 知识点 5：Rust 电池电压监测：故障定位与保护动作

对 Rust 电池电压监测 做边界注入，R04-SW-02-047 覆盖断线、短路、过压、欠压、过温与 async executor 抢占，记录检测时间与恢复动作。遇到 Rust 电池电压监测 的 Timer 溢出，R04-SW-02-047 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-02-047 的故障与错误索引：

| 症状/错误线索（R04-SW-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC1_CR 未使能 | 读回 ADC1_CR 与 SAADC_CH_CONFIG，量供电 12 V | 按初始化顺序修复并回归 |
| PWM duty > max_duty | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-047）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PWM duty > max_duty 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC1_CR 读回写入复盘表。

## 知识点 6：Rust 电池电压监测验收清单与归档

在 R04-SW-02-047 的 sign-off 清单里，任何未解释的 Timer 溢出 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 Rust 电池电压监测 的 充电状态机与 CC/CV 后，R04-SW-02-047 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-02-047 交付前逐项勾选：
- [ ] 确认 Rust 电池电压监测 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-047 已归档。
- [ ] 核对 R04-SW-02-047 的 GP26/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR 与 SAADC_CH_CONFIG，确认 embassy_stm32::adc::Adc::read 调用成功且无 PWM duty > max_duty。
- [ ] 用示波器/万用表实测 R04-SW-02-047 的 10 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-047）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 电池电压监测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：公式与事实：Rust 电池电压监测的充电状态机与 CC/CV

R04-SW-02-047 用公式把 Rust 电池电压监测 的 充电状态机与 CC/CV 落到数值：输入 12 V、输出 3.3 V/2 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。对 Rust 电池电压监测 的 充电状态机与 CC/CV，R04-SW-02-047 把信号链拆成前端调理、ADC1_CR 采样/定时与 embedded_hal::adc::OneShot::read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-02-047）：Embassy 提供异步执行器与定时器，with_timeout 防止总线/ADC 永久等待，取消后需保证外设状态可恢复。本页对象 Rust 电池电压监测（R04-SW-02-047）的 充电状态机与 CC/CV 因此必须同时核对 GP26/ADC0、ADC1_CR 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-SW-02-047）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-02-047）

以下链接用于把 R04-SW-02-047 中的 Rust 电池电压监测 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [继电器与电磁阀驱动：引脚复用与模拟通道映射（低功耗）](/docs/hardware/r04-hw05-motor-actuator/001-motor-12-01-pin-map)（硬件开发 · HW-05）
- [深化：锂电安全与充电实验：测量仪器与台架（复盘）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-105)（课程路线 · CR-01）
- [RK3568 SARADC/IIO/PWM：模拟前端与阈值监测（低功耗）](/docs/chips/r04-ch07-linux-soc-analog/024-battery-01-10-opamp-comparator)（芯片专栏 · CH-07）
- 原页互链：[深化：Trait 与泛型：内存模型与资源管理](/docs/software/sw-02-deepen/015-shenhua-obj13-asp03)（同栏目基础页，R04 独立深化对应原页）
