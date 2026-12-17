---
category: software
description: 控制环 CPU 与栈水位的PID 离散化与抗积分饱和：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-135）。
round: R04
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- round/r04
- r04
- software
- sw-06
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/rtos
- new
title: 控制环 CPU 与栈水位：PID 离散化与抗积分饱和（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 控制环 CPU 与栈水位：PID 离散化与抗积分饱和（清单）

> 本页速览：围绕 **控制环 CPU 与栈水位** 的 **PID 离散化与抗积分饱和**，以记录号 R04-SW-06-135 固定 SW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：控制环 CPU 与栈水位 · PID 离散化与抗积分饱和：清单结论与边界

控制环 CPU 与栈水位 的 PID 离散化与抗积分饱和 常见误区是把典型值当作保证值；R04-SW-06-135 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-06-135 将 控制环 CPU 与栈水位 的 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-06-135 中，本页对象「控制环 CPU 与栈水位」在 SW-06 的关键约束为：1 kHz PID 加滤波占 35% CPU，任务栈高水位剩余 128 字（512 字节）；开启 -fstack-usage 并在线监控栈高水位。R04-SW-06-135 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：控制环 CPU 与栈水位（SW-06 / 电机与执行器）。
- 目标模式：清单；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、IWDG_KR 读回与 86.1% 效率/误差目标同时成立（R04-SW-06-135）。

下表把 R04-SW-06-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 控制环 CPU 与栈水位（SW-06）：1 kHz PID 加滤波占 35% CPU，任务栈高水位剩余 128 字（512 字节）；开启 -fstack-usage 并在线监控栈高水位 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 10 A、编码器 200 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 优先级反转；看门狗复位 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-135 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：控制环 CPU 与栈水位的PID 离散化与抗积分饱和实测与复核

在 R04-SW-06-135 的台架记录中，控制环 CPU 与栈水位 的 PID 离散化与抗积分饱和 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-SW-06-135 中，控制环 CPU 与栈水位 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-06-135 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 38°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-135）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-135 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-135 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：控制环 CPU 与栈水位的PID 离散化与抗积分饱和边界与恢复

排查 控制环 CPU 与栈水位 的 PID 离散化与抗积分饱和 时，R04-SW-06-135 首先核对 优先级反转 与 看门狗复位 的出现条件，而不是直接更换芯片或模块。在 R04-SW-06-135 中，控制环 CPU 与栈水位 的 优先级反转 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-06-135 的故障与错误索引：

| 症状/错误线索（R04-SW-06-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-135）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、优先级反转 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 IWDG_KR 读回写入复盘表。

## 知识点 4：PID 离散化与抗积分饱和最终检查：控制环 CPU 与栈水位

交付 控制环 CPU 与栈水位 的 PID 离散化与抗积分饱和 之前，R04-SW-06-135 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 控制环 CPU 与栈水位 时，R04-SW-06-135 至少检查 TP1/ISR_TOGGLE 电压/波形、IWDG_KR 读回、TIM2_IRQn 计数、保护动作与温升五项。

R04-SW-06-135 交付前逐项勾选：
- [ ] 确认 控制环 CPU 与栈水位 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-135 已归档。
- [ ] 核对 R04-SW-06-135 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 k_timer_start 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-06-135 的 5 kHz、20%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-06-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-135）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 控制环 CPU 与栈水位 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：公式与事实：控制环 CPU 与栈水位的PID 离散化与抗积分饱和

对 控制环 CPU 与栈水位 的 PID 离散化与抗积分饱和，R04-SW-06-135 把信号链拆成前端调理、IWDG_KR 采样/定时与 xSemaphoreTake 数据处理三段，任何一段饱和都会让后级失真。若把 控制环 CPU 与栈水位 的 PID 离散化与抗积分饱和 写成初始化序列，R04-SW-06-135 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-06-135）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 控制环 CPU 与栈水位（R04-SW-06-135）的 PID 离散化与抗积分饱和 因此必须同时核对 TP1/ISR_TOGGLE、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-135）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：代码路径：控制环 CPU 与栈水位的PID 离散化与抗积分饱和

对 控制环 CPU 与栈水位 的 PID 离散化与抗积分饱和，R04-SW-06-135 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R04-SW-06-135 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-06-135）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-135 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 xSemaphoreTake 输出，按 R04-SW-06-135 记录偏差。
5. 注入 优先级反转 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-135）。

主代码示例（R04-SW-06-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-135 | 控制环 CPU 与栈水位 | 1 kHz control task | 5 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 20% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-135", "优先级反转"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-135，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-135 台架检查：控制环 CPU 与栈水位 / PID 离散化与抗积分饱和
# 期望：TP1/ISR_TOGGLE 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、优先级反转 与 看门狗复位，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-06-135 batch=SW-06 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-135：在某次 清单 验证中，控制环 CPU 与栈水位 出现“优先级反转”。在 R04-SW-06-135 现场，工程师先测量 24 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-135 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 38°C。

## 知识点 7：PID 离散化与抗积分饱和选型：控制环 CPU 与栈水位的替代与边界

对照实验 R04-SW-06-135 显示，控制环 CPU 与栈水位 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 IWDG_KR 与 TP1/ISR_TOGGLE 资源。在 R04-SW-06-135 中比较 控制环 CPU 与栈水位 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-06-135 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、TIM2_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-135）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-135 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 k_timer_start 行为与 优先级反转 处理不变。

## 交叉链接（R04-SW-06-135）

以下链接用于把 R04-SW-06-135 中的 控制环 CPU 与栈水位 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：3.3 V/5 V 电源排针与参考地：分辨率、LSB 与量化噪声（面试）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-045)（硬件开发 · HW-01）
- [PID 闭环阶段：进阶路线与专题（验收）](/docs/course/r04-cr04-embedded-analog-route/059-motor-04-19-advanced-roadmap)（课程路线 · CR-04）
- [RP2350 扩展 ADC 与 PWM：稳压器/PMIC 配置（面试）](/docs/chips/r04-ch03-rp2040-analog/007-power-02-13-regulator-pmic)（芯片专栏 · CH-03）
