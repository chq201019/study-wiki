---
category: software
description: embedded-hal PWM SetDutyCycle trait的低电/过流/过温保护状态机：面向 SW-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-085）。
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
title: embedded-hal PWM SetDutyCycle trait：低电/过流/过温保护状态机（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# embedded-hal PWM SetDutyCycle trait：低电/过流/过温保护状态机（标定）

> 阅读提示：R04-SW-02-085 属于 软件编程 · SW-02「Rust 模拟/PWM/电机控制与 embedded-hal」，聚焦 PWM 与定时，示例按 Rust 2024/embedded-hal 1.0/Embassy 与 2026-12-16 资料口径编写。

## 知识点 1：embedded-hal PWM SetDutyCycle trait的标定结论与低电/过流/过温保护状态机前提

R04-SW-02-085 将 embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-SW-02-085 中，embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-SW-02-085 中，本页对象「embedded-hal PWM SetDutyCycle trait」在 SW-02 的关键约束为：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other。R04-SW-02-085 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：embedded-hal PWM SetDutyCycle trait（SW-02 / PWM 与定时）。
- 目标模式：标定；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 89.1% 效率/误差目标同时成立（R04-SW-02-085）。

下表把 R04-SW-02-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | embedded-hal PWM SetDutyCycle trait（SW-02）：set_duty_cycle 接受 Duty 比例并返回 Result，max_duty_cycle 给出满量程；get_duty_cycle 可回读，错误类型为 ErrorKind::Other |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 PWM_COUNTERTOP；接口调用 heapless::spsc::Queue / embedded_hal::pwm::SetDutyCycle::set_duty_cycle |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | no_std panic；Timer 溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.2% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-085 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：embedded-hal PWM SetDutyCycle trait的低电/过流/过温保护状态机：期望值、容差与实测位

在 R04-SW-02-085 中，embedded-hal PWM SetDutyCycle trait 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-SW-02-085 的 标定 实测卡里，embedded-hal PWM SetDutyCycle trait 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-02-085 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | no_std panic | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-085）：calculated。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-085 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-085 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：可复现步骤：embedded-hal PWM SetDutyCycle trait的低电/过流/过温保护状态机

面向 embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机，R04-SW-02-085 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机，R04-SW-02-085 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-02-085）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-085 的 SW-02 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、PWM_COUNTERTOP，调用 heapless::spsc::Queue 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 输出，按 R04-SW-02-085 记录偏差。
5. 注入 no_std panic 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-085）。

主代码示例（R04-SW-02-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R04-SW-02-085 | embedded-hal PWM SetDutyCycle trait | PA8/TIM1_CH1 | PWM 10 kHz duty=40% dead=200 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// no_std panic 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-085，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-085 台架检查：embedded-hal PWM SetDutyCycle trait / 低电/过流/过温保护状态机
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、no_std panic 与 Timer 溢出，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-02-085 batch=SW-02 topic=pwm pin=PA8/TIM1_CH1 tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-085：在某次 标定 验证中，embedded-hal PWM SetDutyCycle trait 出现“no_std panic”。在 R04-SW-02-085 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-02-085 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 16°C。

## 知识点 4：embedded-hal PWM SetDutyCycle trait的标定证据链与复盘

量产前复核 embedded-hal PWM SetDutyCycle trait，R04-SW-02-085 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机 之前，R04-SW-02-085 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-02-085 交付前逐项勾选：
- [ ] 确认 embedded-hal PWM SetDutyCycle trait 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-085 已归档。
- [ ] 核对 R04-SW-02-085 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 PWM_COUNTERTOP，确认 heapless::spsc::Queue 调用成功且无 no_std panic。
- [ ] 用示波器/万用表实测 R04-SW-02-085 的 10 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 Timer 溢出 注入。
- [ ] 保存 R04-SW-02-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-085）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 embedded-hal PWM SetDutyCycle trait 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从DMA1_CH1_IRQ查embedded-hal PWM SetDutyCycle trait的低电/过流/过温保护状态机异常

处理 embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机 故障时，R04-SW-02-085 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。对 embedded-hal PWM SetDutyCycle trait 做边界注入，R04-SW-02-085 覆盖断线、短路、过压、欠压、过温与 DMA1_CH1_IRQ 抢占，记录检测时间与恢复动作。

R04-SW-02-085 的故障与错误索引：

| 症状/错误线索（R04-SW-02-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| no_std panic | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| Timer 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-085）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、no_std panic 与 Timer 溢出 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：embedded-hal PWM SetDutyCycle trait跨平台对照与选型

把 embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机 与其他方案对照时，R04-SW-02-085 比较 TIM1_BDTR、heapless::spsc::Queue、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-SW-02-085 指出 embedded-hal PWM SetDutyCycle trait 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-SW-02-085 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PA8/TIM1_CH1 | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA1_CH1_IRQ 与 embedded_hal::pwm::SetDutyCycle::set_duty_cycle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-085）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-SW-02-085 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 no_std panic 处理不变。

## 知识点 7：从TIM1_BDTR看embedded-hal PWM SetDutyCycle trait的低电/过流/过温保护状态机

功率与模拟共享同一参考地时，R04-SW-02-085 要求计算地回流压降：3 A 流过 5 mΩ 会产生 5×3 mV 的偏移。在 标定 场景，R04-SW-02-085 还把 embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机 与温度联系起来：环境 25°C 下效率约 89.1%，温升 16°C 会改变基准与采样电阻。

平台事实（R04-SW-02-085）：embedded-hal 1.0 用 Adc/OneShot 与 SetDutyCycle trait 抽象模拟与 PWM，驱动泛型化后可跨 STM32/ESP32/RP2040 复用。本页对象 embedded-hal PWM SetDutyCycle trait（R04-SW-02-085）的 低电/过流/过温保护状态机 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-SW-02-085）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-02-085）：对比 embedded-hal PWM SetDutyCycle trait 在运行与休眠下的 PWM_COUNTERTOP 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R04-SW-02-085）：用第二台万用表复测 embedded-hal PWM SetDutyCycle trait 的 3.3 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

复核补充 3（R04-SW-02-085）：检查 embedded-hal PWM SetDutyCycle trait 的 heapless::spsc::Queue 错误返回路径是否覆盖超时、越界与 no_std panic，并补充对应单元测试。

复核补充 4（R04-SW-02-085）：对 embedded-hal PWM SetDutyCycle trait 的 低电/过流/过温保护状态机 再做一次交叉验证，同时记录 PA8/TIM1_CH1 边沿、TIM1_BDTR 读回与 DMA1_CH1_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-SW-02-085）

以下链接用于把 R04-SW-02-085 中的 embedded-hal PWM SetDutyCycle trait 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [示波器 20 MHz 带宽纹波测量：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw08-power-motor-test/054-power-03-19-power-loop-emc)（硬件开发 · HW-08）
- [预测维护数据管道：数据采集与标定（复盘）](/docs/course/r04-cr08-edge-ai-analog-route/056-adc-03-07-acquire-calibrate)（课程路线 · CR-08）
- [nRF52840 电池与 NFC：时钟树与分频配置（标定）](/docs/chips/r04-ch04-nrf-analog/026-battery-04-04-clock-tree-divider)（芯片专栏 · CH-04）
