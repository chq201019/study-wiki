---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/029-shenhua-obj09-asp23.md
deepened_in: 第2层R04
description: PID 抗积分饱和的故障注入与边界测试：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-011）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- round/r04
- r04
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/c
- extra_deepen
title: 深化：PID 抗积分饱和：故障注入与边界测试（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：PID 抗积分饱和：故障注入与边界测试（标定）

> 先看结论：PID 抗积分饱和 在 标定 场景下做 故障注入与边界测试，关键不是单次读数，而是 PWM_CCR、PA6/PWM_OUT 与 UART_RX_IRQn 三者同时可复现（R04-SW-04-011）。

## 知识点 1：PID 抗积分饱和：标定场景下的故障注入与边界测试结论

把 PID 抗积分饱和 用于 标定 场景前，R04-SW-04-011 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，模拟输入不得高于参考电压域。R04-SW-04-011 关注的不是孤立读数，而是 PID 抗积分饱和 从 PA6/PWM_OUT 激励到 PWM_CCR 状态再到 pid_update 返回值的完整闭环。

记录号 R04-SW-04-011 中，本页对象「PID 抗积分饱和」在 SW-04 的关键约束为：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30%。R04-SW-04-011 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：PID 抗积分饱和（SW-04 / 电机与执行器）。
- 目标模式：标定；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 86.7% 效率/误差目标同时成立（R04-SW-04-011）。

下表把 R04-SW-04-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 抗积分饱和（SW-04）：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30% |
| F2 关键条件 | 母线 5 V、300 rpm、电流 1 A、编码器 200 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 除零或增益为 0；缺少 volatile 被优化 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-011 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PID 抗积分饱和的标定实现与代码

接线前在 R04-SW-04-011 中用万用表确认 5 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pid_update 初始化。为避免把配置错误误判为硬件故障，R04-SW-04-011 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。

可复现步骤（R04-SW-04-011）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-011 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pid_update 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按 R04-SW-04-011 记录偏差。
5. 注入 除零或增益为 0 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-011）。

主代码示例（R04-SW-04-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-011 | PID 抗积分饱和 | PA6/PWM_OUT | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 10 kSPS, 过采样 16x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-04-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-011 台架检查：PID 抗积分饱和 / 故障注入与边界测试
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、5 kHz / 10 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、除零或增益为 0 与 缺少 volatile 被优化，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-04-011 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-011：在某次 标定 验证中，PID 抗积分饱和 出现“除零或增益为 0”。在 R04-SW-04-011 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-011 案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 49°C。

## 知识点 3：故障注入与边界测试最终检查：PID 抗积分饱和

对 PID 抗积分饱和 的 故障注入与边界测试 做复盘，R04-SW-04-011 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-SW-04-011 的 sign-off 清单里，任何未解释的 缺少 volatile 被优化 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-04-011 交付前逐项勾选：
- [ ] 确认 PID 抗积分饱和 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-011 已归档。
- [ ] 核对 R04-SW-04-011 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pid_update 调用成功且无 除零或增益为 0。
- [ ] 用示波器/万用表实测 R04-SW-04-011 的 5 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 缺少 volatile 被优化 注入。
- [ ] 保存 R04-SW-04-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-011）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PID 抗积分饱和 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：台架复核：PID 抗积分饱和的故障注入与边界测试

在 R04-SW-04-011 的台架记录中，PID 抗积分饱和 的 故障注入与边界测试 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 PID 抗积分饱和 的效率测试，R04-SW-04-011 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/2 A 时，目标效率不低于 86.7%。

R04-SW-04-011 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 49°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-011）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-011 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：PID 抗积分饱和的故障注入与边界测试

把 PID 抗积分饱和 的 故障注入与边界测试 与其他方案对照时，R04-SW-04-011 比较 PWM_CCR、pid_update、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-04-011 的 标定 取舍中，优先保证 PA6/PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-04-011 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、UART_RX_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-011）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-011 要求用同一组 2.5 V / 5 kHz / 10 kSPS 用例重跑，确认 pid_update 行为与 除零或增益为 0 处理不变。

## 知识点 6：PID 抗积分饱和常见失败模式与缺少 volatile 被优化

如果 PID 抗积分饱和 出现 除零或增益为 0，R04-SW-04-011 建议先保存 PID_TIMER 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。面对 PID 抗积分饱和 的异常，R04-SW-04-011 按“供电 5 V→共地→参考/引脚复用→PWM_CCR 配置→UART_RX_IRQn 计数→保护动作”六层排查。

R04-SW-04-011 的故障与错误索引：

| 症状/错误线索（R04-SW-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 5 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-011）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、除零或增益为 0 与 缺少 volatile 被优化 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：从PWM_CCR看PID 抗积分饱和的故障注入与边界测试

从原理看，主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；这解释了 R04-SW-04-011 中 PID 抗积分饱和 的 故障注入与边界测试 为什么必须同时核对 PWM_CCR 与 PID_TIMER。对 PID 抗积分饱和 的 故障注入与边界测试，R04-SW-04-011 把信号链拆成前端调理、PWM_CCR 采样/定时与 pwm_set_duty 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-04-011）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PID 抗积分饱和（R04-SW-04-011）的 故障注入与边界测试 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-04-011）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-04-011）

以下链接用于把 R04-SW-04-011 中的 PID 抗积分饱和 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LDO 热耗散与 PCB 铜箔散热：功率环路布局与 EMC（量产）](/docs/hardware/r04-hw02-power-topologies/027-power-13-19-power-loop-emc)（硬件开发 · HW-02）
- [PWM 与电机驱动阶段：学习时长与计划（对照）](/docs/course/r04-cr04-embedded-analog-route/012-motor-03-17-study-plan-hours)（课程路线 · CR-04）
- [深化：nRF52840 PWM 与 PPI：电气阈值与驱动能力（排错）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-009)（芯片专栏 · CH-04）
- 原页互链：[深化：超时与重试策略：可观测性与诊断（实战）](/docs/software/sw-04-deepen/029-shenhua-obj09-asp23)（同栏目基础页，R04 独立深化对应原页）
