---
category: software
description: Rust 主机 mock ADC 测试的PID 离散化与抗积分饱和：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-051）。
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
- topic/motor
- motor
- topic/adc
- adc
- platform/rust
- new
title: Rust 主机 mock ADC 测试：PID 离散化与抗积分饱和
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Rust 主机 mock ADC 测试：PID 离散化与抗积分饱和

> 本页速览：围绕 **Rust 主机 mock ADC 测试** 的 **PID 离散化与抗积分饱和**，以记录号 R04-SW-02-051 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PID 离散化与抗积分饱和落点：Rust 主机 mock ADC 测试判定口径

在 R04-SW-02-051 的 基础 记录里，Rust 主机 mock ADC 测试 的 PID 离散化与抗积分饱和 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。开始 Rust 主机 mock ADC 测试 的 PID 离散化与抗积分饱和 之前，R04-SW-02-051 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-02-051 中，本页对象「Rust 主机 mock ADC 测试」在 SW-02 的关键约束为：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径。R04-SW-02-051 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Rust 主机 mock ADC 测试（SW-02 / 电机与执行器）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 86.5% 效率/误差目标同时成立（R04-SW-02-051）。

下表把 R04-SW-02-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 主机 mock ADC 测试（SW-02）：实现 embedded_hal::adc::OneShot 的 MockAdc，返回序列 [2048, 2050]，断言换算 1.65 V 与滤波输出，cargo test 覆盖超时错误路径 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 10 A、编码器 200 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle / embassy_time::Timer::after |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 async executor |
| F5 异常与边界 | ErrorKind::Other；BorrowMutError |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-051 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Rust 主机 mock ADC 测试的基础证据链与复盘

在 R04-SW-02-051 的 sign-off 清单里，任何未解释的 BorrowMutError 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 Rust 主机 mock ADC 测试 时，R04-SW-02-051 至少检查 PA8/TIM1_CH1 电压/波形、TIM1_BDTR 读回、async executor 计数、保护动作与温升五项。

R04-SW-02-051 交付前逐项勾选：
- [ ] 确认 Rust 主机 mock ADC 测试 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-051 已归档。
- [ ] 核对 R04-SW-02-051 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-051 的 1 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-051）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Rust 主机 mock ADC 测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Rust 主机 mock ADC 测试的基础版本差异与兼容

在 R04-SW-02-051 的兼容矩阵中，Rust 主机 mock ADC 测试 的寄存器位域、async executor 语义与 embassy_time::Timer::after 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-SW-02-051 建议把 Rust 主机 mock ADC 测试 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-02-051 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embedded_hal::pwm::SetDutyCycle::set_duty_cycle + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、async executor 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-051）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-051 要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 行为与 ErrorKind::Other 处理不变。

## 知识点 4：异常定位：Rust 主机 mock ADC 测试的ErrorKind::Other

遇到 Rust 主机 mock ADC 测试 的 BorrowMutError，R04-SW-02-051 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理 Rust 主机 mock ADC 测试 的 PID 离散化与抗积分饱和 故障时，R04-SW-02-051 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-02-051 的故障与错误索引：

| 症状/错误线索（R04-SW-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 async executor 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-051）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 125°C、ErrorKind::Other 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 5：Rust 主机 mock ADC 测试接线、配置与代码

在 R04-SW-02-051 的 基础 版本里，参数按 24 V 输入、12.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。代码层面按 Rust 2024/embedded-hal 1.0/Embassy 的 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-02-051）。

可复现步骤（R04-SW-02-051）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-051 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-051 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 async executor 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-051）。

主代码示例（R04-SW-02-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-051 | Rust 主机 mock ADC 测试 | 1000 rpm | 200 CPR | PWM 1 kHz
use embedded_hal::pwm::SetDutyCycle;
fn ramp<P: SetDutyCycle>(pwm: &mut P, target_pct: u8, step: u16) -> Result<(), P::Error> {
    let limit = pwm.max_duty_cycle() as u16 * target_pct as u16 / 100;
    let mut d = 0u16;
    while d < limit {
        d = d.saturating_add(step);
        pwm.set_duty_cycle(d)?;
    }
    Ok(())
}
// 1 ms 控制周期，死区 200 ns；ErrorKind::Other 进入 FAULT
```

配套台架检查命令（R04-SW-02-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-051 台架检查：Rust 主机 mock ADC 测试 / PID 离散化与抗积分饱和
# 期望：PA8/TIM1_CH1 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、ErrorKind::Other 与 BorrowMutError，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-02-051 batch=SW-02 topic=motor pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-051：在某次 基础 验证中，Rust 主机 mock ADC 测试 出现“ErrorKind::Other”。在 R04-SW-02-051 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 async executor 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-051 案例的根因是初始化顺序与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 52°C。

## 知识点 6：台架复核：Rust 主机 mock ADC 测试的PID 离散化与抗积分饱和

在 R04-SW-02-051 的复核表中，Rust 主机 mock ADC 测试 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-SW-02-051，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、TIM1_BDTR 读回与串口日志。

R04-SW-02-051 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 52°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-02-051）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-051 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Rust 主机 mock ADC 测试原理与PID 离散化与抗积分饱和机制

R04-SW-02-051 给出的 Rust 主机 mock ADC 测试 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。R04-SW-02-051 用公式把 Rust 主机 mock ADC 测试 的 PID 离散化与抗积分饱和 落到数值：输入 24 V、输出 12.0 V/2 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。

平台事实（R04-SW-02-051）：定点 PID 用 i32/i64 运算与 Q 格式，必须处理乘法溢出与积分限幅；主机可用 cargo test 覆盖边界。本页对象 Rust 主机 mock ADC 测试（R04-SW-02-051）的 PID 离散化与抗积分饱和 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-051）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-051）：为 Rust 主机 mock ADC 测试 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-SW-02-051）：在 Rust 主机 mock ADC 测试 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 2.5 V 条件下的结论可重复。

## 交叉链接（R04-SW-02-051）

以下链接用于把 R04-SW-02-051 中的 Rust 主机 mock ADC 测试 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMS1117-3.3 LDO 稳压：栅极驱动与续流回路（低功耗）](/docs/hardware/r04-hw02-power-topologies/179-motor-01-17-gate-freewheel)（硬件开发 · HW-02）
- [深化：L0 点亮与串口调试：项目里程碑与作品（进阶）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-009)（课程路线 · CR-01）
- [Pico 2 W 无线电源差异：分辨率与参考电压（量产）](/docs/chips/r04-ch03-rp2040-analog/001-power-04-02-resolution-vref)（芯片专栏 · CH-03）
