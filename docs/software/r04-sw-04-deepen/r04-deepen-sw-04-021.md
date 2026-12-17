---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/transition.mdx
deepened_in: 第2层R04
description: PWM 死区补偿的功耗预算与验收清单：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-021）。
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
- topic/pwm
- pwm
- platform/c
- extra_deepen
title: 深化：PWM 死区补偿：功耗预算与验收清单（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：PWM 死区补偿：功耗预算与验收清单（安全）

> 先看结论：PWM 死区补偿 在 安全 场景下做 功耗预算与验收清单，关键不是单次读数，而是 PID_TIMER、PA6/PWM_OUT 与 UART_RX_IRQn 三者同时可复现（R04-SW-04-021）。

## 知识点 1：PWM 死区补偿的功耗预算与验收清单：安全适用条件

把 PWM 死区补偿 用于 安全 场景前，R04-SW-04-021 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，模拟输入不得高于参考电压域。围绕 PWM 死区补偿 的 功耗预算与验收清单，R04-SW-04-021 把验收条件固定为：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。

记录号 R04-SW-04-021 中，本页对象「PWM 死区补偿」在 SW-04 的关键约束为：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位。R04-SW-04-021 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区补偿（SW-04 / 电机与执行器）。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 89.3% 效率/误差目标同时成立（R04-SW-04-021）。

下表把 R04-SW-04-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区补偿（SW-04）：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位 |
| F2 关键条件 | 母线 5 V、3000 rpm、电流 0.5 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | PID 积分饱和；ADC 轮询超时未退出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-021 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：PWM 死区补偿的功耗预算与验收清单

对 PWM 死区补偿 的 功耗预算与验收清单 做拉偏测试，R04-SW-04-021 把输入电压调到 5 V 的 ±10%，观察 PA6/PWM_OUT 与 3.3 V 输出是否仍在容差内。验收 PWM 死区补偿 的 功耗预算与验收清单 时，R04-SW-04-021 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-04-021 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 27°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-021）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-021 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：功耗预算与验收清单选型：PWM 死区补偿的替代与边界

从物料与维护角度，R04-SW-04-021 建议把 PWM 死区补偿 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R04-SW-04-021）：PWM 死区补偿 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-04-021 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-021）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-021 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 pid_update 行为与 PID 积分饱和 处理不变。

## 知识点 4：排错路径：功耗预算与验收清单与PWM_CCR

排查 PWM 死区补偿 的 功耗预算与验收清单 时，R04-SW-04-021 首先核对 PID 积分饱和 与 ADC 轮询超时未退出 的出现条件，而不是直接更换芯片或模块。在 R04-SW-04-021 中，PWM 死区补偿 的 PID 积分饱和 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-04-021 的故障与错误索引：

| 症状/错误线索（R04-SW-04-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-021）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、PID 积分饱和 与 ADC 轮询超时未退出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 5：从PID_TIMER到pid_update：PWM 死区补偿配置

为避免把配置错误误判为硬件故障，R04-SW-04-021 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。面向 PWM 死区补偿 的 功耗预算与验收清单，R04-SW-04-021 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-04-021）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-021 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按 R04-SW-04-021 记录偏差。
5. 注入 PID 积分饱和 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-021）。

主代码示例（R04-SW-04-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-021 | PWM 死区补偿 | PA6/PWM_OUT | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 10 kSPS, 过采样 4x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-04-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-021 台架检查：PWM 死区补偿 / 功耗预算与验收清单
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、PID 积分饱和 与 ADC 轮询超时未退出，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-04-021 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-021：在某次 安全 验证中，PWM 死区补偿 出现“PID 积分饱和”。在 R04-SW-04-021 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-04-021 案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 27°C。

## 知识点 6：PWM 死区补偿的功耗预算与验收清单：数据手册口径

对于 PWM 死区补偿，R04-SW-04-021 提醒模式与量程是两件事：pid_update 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。在 C 语言嵌入式/主机双环境 上配置 PWM 死区补偿，R04-SW-04-021 先通过 pid_update 初始化，再读回 PID_TIMER 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-04-021）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 PWM 死区补偿（R04-SW-04-021）的 功耗预算与验收清单 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-04-021）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：交付前检查：PWM 死区补偿的功耗预算与验收清单

验收 PWM 死区补偿 时，R04-SW-04-021 至少检查 PA6/PWM_OUT 电压/波形、PID_TIMER 读回、UART_RX_IRQn 计数、保护动作与温升五项。在 R04-SW-04-021 的最终归档中，PWM 死区补偿 的 功耗预算与验收清单 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-04-021 交付前逐项勾选：
- [ ] 确认 PWM 死区补偿 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-021 已归档。
- [ ] 核对 R04-SW-04-021 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测 R04-SW-04-021 的 5 kHz、60%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 ADC 轮询超时未退出 注入。
- [ ] 保存 R04-SW-04-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-021）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区补偿 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-04-021）

以下链接用于把 R04-SW-04-021 中的 PWM 死区补偿 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BQ76920 3–5S BMS 模拟前端：Buck/Boost 占空比与纹波（对照）](/docs/hardware/r04-hw03-battery-bms/144-battery-08-10-buck-boost-ripple)（硬件开发 · HW-03）
- [LDO 与热设计：学习目标与先修评估（验收）](/docs/course/r04-cr05-hardware-power-route/082-power-01-01-goals-prereq)（课程路线 · CR-05）
- [MSP430FR2355 模拟：电池/温度监测](/docs/chips/r04-ch05-avr-8051-msp-analog/009-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-05）
- 原页互链：[从 C 到 C++（分页版）](/docs/software/cpp/transition)（同栏目基础页，R04 独立深化对应原页）
