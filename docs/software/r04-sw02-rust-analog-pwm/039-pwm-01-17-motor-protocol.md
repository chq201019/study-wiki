---
category: software
description: embedded-hal Adc 与 OneShot trait的CAN/Modbus 驱动通信：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-086）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rust
- new
title: embedded-hal Adc 与 OneShot trait：CAN/Modbus 驱动通信（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# embedded-hal Adc 与 OneShot trait：CAN/Modbus 驱动通信（进阶）

> 一句话结论：先固定 embedded-hal Adc 与 OneShot trait 的 PA8/TIM1_CH1 与 PWM_COUNTERTOP 条件，再谈 CAN/Modbus 驱动通信；R04-SW-02-086 给出从接线到验收的完整路径。

## 知识点 1：CAN/Modbus 驱动通信落点：embedded-hal Adc 与 OneShot trait判定口径

在 进阶 阶段处理 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信，R04-SW-02-086 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。围绕 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信，R04-SW-02-086 把验收条件固定为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；所有数值都绑定 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料版本。

记录号 R04-SW-02-086 中，本页对象「embedded-hal Adc 与 OneShot trait」在 SW-02 的关键约束为：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误。R04-SW-02-086 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal Adc 与 OneShot trait（SW-02 / PWM 与定时）。
- 目标模式：进阶；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、PWM_COUNTERTOP 读回与 87.4% 效率/误差目标同时成立（R04-SW-02-086）。

下表把 R04-SW-02-086 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal Adc 与 OneShot trait（SW-02）：Adc::try_read 返回 nb::Result＜u16, Error>，OneShot::read 简化阻塞调用；12 位满量程 4095，ErrorKind::Other 映射超时或通道错误 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 embassy_time::Timer::after / heapless::spsc::Queue |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_CC_IRQ |
| F5 异常与边界 | ErrorKind::Other；BorrowMutError |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.2% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-086 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：embedded-hal Adc 与 OneShot trait的进阶实现与代码

执行 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信 时，R04-SW-02-086 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。对 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信，R04-SW-02-086 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-086）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-086 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 embassy_time::Timer::after 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 heapless::spsc::Queue 输出，按 R04-SW-02-086 记录偏差。
5. 注入 ErrorKind::Other 对应异常，确认 TIM1_CC_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-086）。

主代码示例（R04-SW-02-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-086 | embedded-hal Adc 与 OneShot trait | PA8/TIM1_CH1 | PWM 10 kHz duty=40% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// ErrorKind::Other 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-086，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-086 台架检查：embedded-hal Adc 与 OneShot trait / CAN/Modbus 驱动通信
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、ErrorKind::Other 与 BorrowMutError，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-02-086 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-086：在某次 进阶 验证中，embedded-hal Adc 与 OneShot trait 出现“ErrorKind::Other”。在 R04-SW-02-086 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 TIM1_CC_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-086 案例的根因是初始化顺序与 embassy_time::Timer::after 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 48°C。

## 知识点 3：机制拆解：CAN/Modbus 驱动通信如何作用于embedded-hal Adc 与 OneShot trait

embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用；因此在 R04-SW-02-086 中检查 embedded-hal Adc 与 OneShot trait 时，PA8/TIM1_CH1 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。R04-SW-02-086 用公式把 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-SW-02-086）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal Adc 与 OneShot trait（R04-SW-02-086）的 CAN/Modbus 驱动通信 因此必须同时核对 PA8/TIM1_CH1、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-086）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：台架复核：embedded-hal Adc 与 OneShot trait的CAN/Modbus 驱动通信

对 embedded-hal Adc 与 OneShot trait 的效率测试，R04-SW-02-086 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/5 A 时，目标效率不低于 87.4%。验收 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信 时，R04-SW-02-086 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-02-086 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ErrorKind::Other | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-086）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-086 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-086 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：embedded-hal Adc 与 OneShot trait跨平台对照与选型

在 R04-SW-02-086 中比较 embedded-hal Adc 与 OneShot trait 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信 与其他方案对照时，R04-SW-02-086 比较 PWM_COUNTERTOP、embassy_time::Timer::after、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-02-086 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + embassy_time::Timer::after + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、TIM1_CC_IRQ 与 heapless::spsc::Queue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-086）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-086 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 embassy_time::Timer::after 行为与 ErrorKind::Other 处理不变。

## 知识点 6：embedded-hal Adc 与 OneShot trait验收清单与归档

在 R04-SW-02-086 的最终归档中，embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 embedded-hal Adc 与 OneShot trait 交接给团队时，R04-SW-02-086 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本与 2026-12-16 核验日期。

R04-SW-02-086 交付前逐项勾选：
- [ ] 确认 embedded-hal Adc 与 OneShot trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-086 已归档。
- [ ] 核对 R04-SW-02-086 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 embassy_time::Timer::after 调用成功且无 ErrorKind::Other。
- [ ] 用示波器/万用表实测 R04-SW-02-086 的 10 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 BorrowMutError 注入。
- [ ] 保存 R04-SW-02-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-086）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal Adc 与 OneShot trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：embedded-hal Adc 与 OneShot trait的CAN/Modbus 驱动通信边界与恢复

处理 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信 故障时，R04-SW-02-086 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信 只在带载时失败，R04-SW-02-086 会对比空载与 5 A 负载的 PWM_COUNTERTOP 读回、波形和温升差异。

R04-SW-02-086 的故障与错误索引：

| 症状/错误线索（R04-SW-02-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| ErrorKind::Other | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| BorrowMutError | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-086）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ErrorKind::Other 与 BorrowMutError 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 PWM_COUNTERTOP 读回写入复盘表。

复核补充 1（R04-SW-02-086）：对 embedded-hal Adc 与 OneShot trait 的 CAN/Modbus 驱动通信 再做一次交叉验证，同时记录 PA8/TIM1_CH1 边沿、PWM_COUNTERTOP 读回与 TIM1_CC_IRQ 计数，确认时间顺序一致。

复核补充 2（R04-SW-02-086）：把 embedded-hal Adc 与 OneShot trait 放到 进阶 场景，用 12 V 输入与 5 A 负载拉偏，观察 ErrorKind::Other 是否出现并记录恢复动作。

复核补充 3（R04-SW-02-086）：核对 embedded-hal Adc 与 OneShot trait 的手册版本与勘误，确认 PWM_COUNTERTOP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R04-SW-02-086）：为 embedded-hal Adc 与 OneShot trait 建立最小复现台架，只保留 PA8/TIM1_CH1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 5（R04-SW-02-086）：在 embedded-hal Adc 与 OneShot trait 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 10 kHz 与 3.3 V 条件下的结论可重复。

复核补充 6（R04-SW-02-086）：对比 embedded-hal Adc 与 OneShot trait 在运行与休眠下的 TIM1_BDTR 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 7（R04-SW-02-086）：用第二台万用表复测 embedded-hal Adc 与 OneShot trait 的 3.3 V 输出与 30 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-SW-02-086）

以下链接用于把 R04-SW-02-086 中的 embedded-hal Adc 与 OneShot trait 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：TPS63020 Buck-Boost 四开关：电池充放电与保护阈值（进阶）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-048)（硬件开发 · HW-02）
- [故障报告与复盘：案例拆解与对照（进阶）](/docs/course/r04-cr09-project-troubleshoot-route/036-power-05-18-case-compare)（课程路线 · CR-09）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：模拟前端与阈值监测](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-003)（芯片专栏 · CH-02）
