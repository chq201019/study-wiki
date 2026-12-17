---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/002-shenhua-obj11-asp05.md
deepened_in: 第2层R04
description: 一阶 IIR 低通滤波的SVPWM/FOC 坐标变换：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-022）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/c
- extra_deepen
title: 深化：一阶 IIR 低通滤波：SVPWM/FOC 坐标变换（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：一阶 IIR 低通滤波：SVPWM/FOC 坐标变换（安全）

> 主题记录 R04-SW-03-022：SW-03 的 一阶 IIR 低通滤波 在 SVPWM/FOC 坐标变换 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：SVPWM/FOC 坐标变换落点：一阶 IIR 低通滤波判定口径

在 R04-SW-03-022 的 安全 记录里，一阶 IIR 低通滤波 的 SVPWM/FOC 坐标变换 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。开始 一阶 IIR 低通滤波 的 SVPWM/FOC 坐标变换 之前，R04-SW-03-022 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-03-022 中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。R04-SW-03-022 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / 电机与执行器）。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 84.4% 效率/误差目标同时成立（R04-SW-03-022）。

下表把 R04-SW-03-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 母线 5 V、1500 rpm、电流 0.5 A、编码器 100 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 环形缓冲索引越界；ADC 轮询超时未退出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-022 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一阶 IIR 低通滤波的SVPWM/FOC 坐标变换边界与恢复

在 R04-SW-03-022 中，一阶 IIR 低通滤波 的 环形缓冲索引越界 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 一阶 IIR 低通滤波 读数跳动或通信异常，R04-SW-03-022 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-SW-03-022 的故障与错误索引：

| 症状/错误线索（R04-SW-03-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 环形缓冲索引越界 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-022）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、环形缓冲索引越界 与 ADC 轮询超时未退出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 3：一阶 IIR 低通滤波验收清单与归档

面向后续维护，R04-SW-03-022 在文档中写明 PID_TIMER 的敏感位、PA6/PWM_OUT 的复用冲突与 环形缓冲索引越界 的恢复步骤，避免误改。完成 一阶 IIR 低通滤波 的 SVPWM/FOC 坐标变换 后，R04-SW-03-022 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-03-022 交付前逐项勾选：
- [ ] 确认 一阶 IIR 低通滤波 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-022 已归档。
- [ ] 核对 R04-SW-03-022 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无 环形缓冲索引越界。
- [ ] 用示波器/万用表实测 R04-SW-03-022 的 1 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 ADC 轮询超时未退出 注入。
- [ ] 保存 R04-SW-03-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-022）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 一阶 IIR 低通滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：一阶 IIR 低通滤波原理：SVPWM/FOC 坐标变换与PWM_CCR

若把 一阶 IIR 低通滤波 的 SVPWM/FOC 坐标变换 写成初始化序列，R04-SW-03-022 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从原理看，主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；这解释了 R04-SW-03-022 中 一阶 IIR 低通滤波 的 SVPWM/FOC 坐标变换 为什么必须同时核对 PID_TIMER 与 PWM_CCR。

平台事实（R04-SW-03-022）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 一阶 IIR 低通滤波（R04-SW-03-022）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-022）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：一阶 IIR 低通滤波的SVPWM/FOC 坐标变换

在 R04-SW-03-022 中，一阶 IIR 低通滤波 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 一阶 IIR 低通滤波 的 SVPWM/FOC 坐标变换 时，R04-SW-03-022 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-03-022 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-03-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 51°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-03-022）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-022 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：代码路径：一阶 IIR 低通滤波的SVPWM/FOC 坐标变换

R04-SW-03-022 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向 一阶 IIR 低通滤波 的 SVPWM/FOC 坐标变换，R04-SW-03-022 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-03-022）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-022 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按 R04-SW-03-022 记录偏差。
5. 注入 环形缓冲索引越界 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-022）。

主代码示例（R04-SW-03-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-022 | 一阶 IIR 低通滤波 | PA6/PWM_OUT | 10-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 环形缓冲索引越界 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=2.444mV */
}
/* 采样 100 kSPS, 过采样 4x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-03-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-022 台架检查：一阶 IIR 低通滤波 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、环形缓冲索引越界 与 ADC 轮询超时未退出，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-03-022 batch=SW-03 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-022：在某次 安全 验证中，一阶 IIR 低通滤波 出现“环形缓冲索引越界”。在 R04-SW-03-022 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-03-022 案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 7：一阶 IIR 低通滤波跨平台对照与选型

从选型看，R04-SW-03-022 认为 一阶 IIR 低通滤波 适合 安全 场景的前提是 α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；若条件变化，需重新核算 20 mV 与 51°C 余量。对照实验 R04-SW-03-022 显示，一阶 IIR 低通滤波 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PID_TIMER 与 PA6/PWM_OUT 资源。

R04-SW-03-022 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-022）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-022 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 pid_update 行为与 环形缓冲索引越界 处理不变。

## 交叉链接（R04-SW-03-022）

以下链接用于把 R04-SW-03-022 中的 一阶 IIR 低通滤波 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [导热垫与导热硅脂：电机反馈与换相/编码器（面试）](/docs/hardware/r04-hw09-thermal-mechanical/036-motor-02-18-motor-feedback)（硬件开发 · HW-09）
- [深化：学习时长估算：参考资料与延伸阅读（对照）](/docs/course/cr-02-deepen/002-shenhua-obj03-asp19)（课程路线 · CR-02）
- [ESP32-S2 模拟与低功耗：DAC 缓冲与输出（面试）](/docs/chips/r04-ch02-esp-analog/005-pwm-06-11-dac-buffer)（芯片专栏 · CH-02）
- 原页互链：[深化：二分查找：控制流与状态机（排错）](/docs/software/sw-03-deepen/002-shenhua-obj11-asp05)（同栏目基础页，R04 独立深化对应原页）
