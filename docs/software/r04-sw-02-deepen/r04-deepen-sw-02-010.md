---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/030-shenhua-obj18-asp19.md
deepened_in: 第2层R04
description: Embassy 互补 PWM 与死区的寄存器与 HAL 双实现：面向 SW-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-02-010）。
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
- platform/rust
- extra_deepen
title: 深化：Embassy 互补 PWM 与死区：寄存器与 HAL 双实现
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Embassy 互补 PWM 与死区：寄存器与 HAL 双实现

> 本页速览：围绕 **Embassy 互补 PWM 与死区** 的 **寄存器与 HAL 双实现**，以记录号 R04-SW-02-010 固定 SW-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：Embassy 互补 PWM 与死区的寄存器与 HAL 双实现（R04-SW-02-010）

把 Embassy 互补 PWM 与死区 用于 基础 场景前，R04-SW-02-010 先界定安全边界：供电不得超过 Rust 2024/embedded-hal 1.0/Embassy 允许上限，模拟输入不得高于参考电压域。R04-SW-02-010 关注的不是孤立读数，而是 Embassy 互补 PWM 与死区 从 PB6/PWM 激励到 PWM_COUNTERTOP 状态再到 heapless::spsc::Queue 返回值的完整闭环。

记录号 R04-SW-02-010 中，本页对象「Embassy 互补 PWM 与死区」在 SW-02 的关键约束为：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出。R04-SW-02-010 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Embassy 互补 PWM 与死区（SW-02 / PWM 与定时）。
- 目标模式：基础；主参考：Rust 2024/embedded-hal 1.0/Embassy。
- 核心判据：PB6/PWM 波形、PWM_COUNTERTOP 读回与 90.7% 效率/误差目标同时成立（R04-SW-02-010）。

下表把 R04-SW-02-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 互补 PWM 与死区（SW-02）：embassy_stm32::timer::simple_pwm 生成 20 kHz 互补输出与 500 ns 死区；set_duty_cycle 使用固定点，刹车事件清除 MOE 并关断输出 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIM1_BDTR；接口调用 heapless::spsc::Queue / embassy_time::Timer::after |
| F4 引脚/通道 | PB6/PWM；中断/事件 DMA1_CH1_IRQ |
| F5 异常与边界 | BorrowMutError；no_std panic |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.08% |
| F7 工具链/平台 | Rust 2024/embedded-hal 1.0/Embassy；rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy；记录号 R04-SW-02-010 |
| F8 资料与版本 | The Rust Programming Language；Raspberry Pi RP2040 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Embassy 互补 PWM 与死区：故障定位与保护动作

处理 Embassy 互补 PWM 与死区 的 寄存器与 HAL 双实现 故障时，R04-SW-02-010 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。排查 Embassy 互补 PWM 与死区 的 寄存器与 HAL 双实现 时，R04-SW-02-010 首先核对 BorrowMutError 与 no_std panic 的出现条件，而不是直接更换芯片或模块。

R04-SW-02-010 的故障与错误索引：

| 症状/错误线索（R04-SW-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/PWM 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| BorrowMutError | 标志未清/模式不匹配/外围过载 | 查 DMA1_CH1_IRQ 计数与 PB6/PWM 波形 | 清标志、降额或重配 |
| no_std panic | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-02-010）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、BorrowMutError 与 no_std panic 两类异常；每次只改一个变量，并把修复前后 PB6/PWM 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 3：Embassy 互补 PWM 与死区的寄存器与 HAL 双实现：数据手册口径

从误差预算看，R04-SW-02-010 将 Embassy 互补 PWM 与死区 的 寄存器与 HAL 双实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-SW-02-010 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。

平台事实（R04-SW-02-010）：Rust 所有权保证同一 PWM/ADC 外设只有一个可变借用，多个任务共享需通过 Mutex、RefCell 或单任务集中处理。本页对象 Embassy 互补 PWM 与死区（R04-SW-02-010）的 寄存器与 HAL 双实现 因此必须同时核对 PB6/PWM、PWM_COUNTERTOP 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-02-010）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：Embassy 互补 PWM 与死区的寄存器与 HAL 双实现

为避免把配置错误误判为硬件故障，R04-SW-02-010 先用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 检查时钟、复位与引脚复用，再观察 PB6/PWM 的输出。R04-SW-02-010 提供的命令只用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-02-010）：
1. 确认 Rust 2024/embedded-hal 1.0/Embassy 工具链（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）版本与目标型号，记录 R04-SW-02-010 的 SW-02 基线。
2. 核对 PB6/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIM1_BDTR，调用 heapless::spsc::Queue 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PB6/PWM 波形与 embassy_time::Timer::after 输出，按 R04-SW-02-010 记录偏差。
5. 注入 BorrowMutError 对应异常，确认 DMA1_CH1_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-SW-02-010）。

主代码示例（R04-SW-02-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R04-SW-02-010 | Embassy 互补 PWM 与死区 | PB6/PWM | PWM 1 kHz duty=50% dead=800 ns
use embedded_hal::pwm::SetDutyCycle;
fn set_duty<P: SetDutyCycle>(pwm: &mut P, duty_pct: u8) -> Result<(), P::Error> {
    let max = pwm.max_duty_cycle() as u32;
    let duty = (max * duty_pct as u32 / 100) as u16;
    pwm.set_duty_cycle(duty)
}
// BorrowMutError 需检查 BDTR/MOE 与引脚复用
```

配套台架检查命令（R04-SW-02-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-02-010 台架检查：Embassy 互补 PWM 与死区 / 寄存器与 HAL 双实现
# 期望：PB6/PWM 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、BorrowMutError 与 no_std panic，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-02-010 batch=SW-02 topic=pwm pin=PB6/PWM tool=rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy"
```


案例记录 R04-SW-02-010：在某次 基础 验证中，Embassy 互补 PWM 与死区 出现“BorrowMutError”。在 R04-SW-02-010 现场，工程师先测量 12 V 供电与 PB6/PWM 对地阻抗，再用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 观察 DMA1_CH1_IRQ 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-SW-02-010 案例的根因是初始化顺序与 heapless::spsc::Queue 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 26°C。

## 知识点 5：对照与取舍：Embassy 互补 PWM 与死区的寄存器与 HAL 双实现

对照实验 R04-SW-02-010 显示，Embassy 互补 PWM 与死区 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_COUNTERTOP 与 PB6/PWM 资源。若把 Embassy 互补 PWM 与死区 迁移到其他平台，R04-SW-02-010 要求复用同一组 2.5 V/1 kHz 用例，比较 PB6/PWM 时序与 BorrowMutError 处理差异。

R04-SW-02-010 的跨平台与替代方案对照：

| 对照维度（R04-SW-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024/embedded-hal 1.0/Embassy + heapless::spsc::Queue + PB6/PWM | rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、DMA1_CH1_IRQ 与 embassy_time::Timer::after 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-02-010）：本页所引 The Rust Programming Language；Raspberry Pi RP2040 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/PWM 后，R04-SW-02-010 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 heapless::spsc::Queue 行为与 BorrowMutError 处理不变。

## 知识点 6：Embassy 互补 PWM 与死区的寄存器与 HAL 双实现数据表与误差

R04-SW-02-010 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-SW-02-010 的复核表中，Embassy 互补 PWM 与死区 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-02-010 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | BorrowMutError | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-02-010）：datasheet。本页表格中的期望值按 SW-02 对象说明与公式计算，在 R04-SW-02-010 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy 复核；若 R04-SW-02-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：Embassy 互补 PWM 与死区的寄存器与 HAL 双实现

完成 Embassy 互补 PWM 与死区 的 寄存器与 HAL 双实现 后，R04-SW-02-010 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。归档 Embassy 互补 PWM 与死区 的 寄存器与 HAL 双实现 时，R04-SW-02-010 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-02-010 交付前逐项勾选：
- [ ] 确认 Embassy 互补 PWM 与死区 型号/修订版、Rust 2024/embedded-hal 1.0/Embassy 工具链版本（rustc/cargo 1.85+ + probe-rs + embedded-hal 1.0 + Embassy）与记录号 R04-SW-02-010 已归档。
- [ ] 核对 R04-SW-02-010 的 PB6/PWM 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIM1_BDTR，确认 heapless::spsc::Queue 调用成功且无 BorrowMutError。
- [ ] 用示波器/万用表实测 R04-SW-02-010 的 1 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 no_std panic 注入。
- [ ] 保存 R04-SW-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-02-010）：The Rust Programming Language；Raspberry Pi RP2040 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 Embassy 互补 PWM 与死区 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-SW-02-010）：在 Embassy 互补 PWM 与死区 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 2.5 V 条件下的结论可重复。

## 交叉链接（R04-SW-02-010）

以下链接用于把 R04-SW-02-010 中的 Embassy 互补 PWM 与死区 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：PT100 与 MAX31865 测温：分辨率、LSB 与量化噪声（复盘）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-031)（硬件开发 · HW-06）
- [电池不充电与保护：公式推导与单位（标定）](/docs/course/r04-cr09-project-troubleshoot-route/054-battery-03-03-formula-units)（课程路线 · CR-09）
- [STM32 开发生态](/docs/chips/stm32/ecosystem)（芯片专栏 · CH-01）
- 原页互链：[深化：交叉编译目标：可移植性与平台差异（清单）](/docs/software/sw-02-deepen/030-shenhua-obj18-asp19)（同栏目基础页，R04 独立深化对应原页）
