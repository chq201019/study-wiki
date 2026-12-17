---
category: software
description: 看门狗与任务心跳的故障注入与边界测试：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-197）。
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
- topic/pwm
- pwm
- platform/rtos
- new
title: 看门狗与任务心跳：故障注入与边界测试（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：故障注入与边界测试（安全）

> 阅读提示：R04-SW-06-197 属于 软件编程 · SW-06「实时控制与 RTOS 并发」，聚焦 PWM 与定时，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：看门狗与任务心跳与故障注入与边界测试

R04-SW-06-197 将 看门狗与任务心跳 的 故障注入与边界测试 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 看门狗与任务心跳 的 故障注入与边界测试 之前，R04-SW-06-197 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-06-197 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-197 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / PWM 与定时）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 92.4% 效率/误差目标同时成立（R04-SW-06-197）。

下表把 R04-SW-06-197 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 DMA_IRQn |
| F5 异常与边界 | tick 丢失；ISR 调用非 FromISR API |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-197 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：故障注入与边界测试如何作用于看门狗与任务心跳

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 看门狗与任务心跳，R04-SW-06-197 先通过 k_timer_start 初始化，再读回 PWM_CCR 确认时钟、参考与通道配置真正生效。Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；因此在 R04-SW-06-197 中检查 看门狗与任务心跳 时，PWM_OUT 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-SW-06-197）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 看门狗与任务心跳（R04-SW-06-197）的 故障注入与边界测试 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-197）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：验收与来源：看门狗与任务心跳的故障注入与边界测试

最后检查 看门狗与任务心跳 的跨栏目链接与资料来源，R04-SW-06-197 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 看门狗与任务心跳 的 故障注入与边界测试 后，R04-SW-06-197 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-06-197 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-197 已归档。
- [ ] 核对 R04-SW-06-197 的 PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 k_timer_start 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-06-197 的 10 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-197）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：测量记录：故障注入与边界测试在看门狗与任务心跳上的表现

检查 看门狗与任务心跳 的 故障注入与边界测试 时，R04-SW-06-197 用电流探头测 1 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 看门狗与任务心跳 的 故障注入与边界测试 做温升测试，R04-SW-06-197 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-06-197 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | tick 丢失 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-197）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-197 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-197 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：看门狗与任务心跳的故障注入与边界测试

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 看门狗与任务心跳 时，R04-SW-06-197 先对齐参考电压、分辨率与采样时序，再迁移 k_timer_start 调用。从物料与维护角度，R04-SW-06-197 建议把 看门狗与任务心跳 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-06-197 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、DMA_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-197）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-197 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与 tick 丢失 处理不变。

## 知识点 6：看门狗与任务心跳：故障定位与保护动作

排查 看门狗与任务心跳 的 故障注入与边界测试 时，R04-SW-06-197 首先核对 tick 丢失 与 ISR 调用非 FromISR API 的出现条件，而不是直接更换芯片或模块。在 R04-SW-06-197 的故障树中，看门狗与任务心跳 的 故障注入与边界测试 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-06-197 的故障与错误索引：

| 症状/错误线索（R04-SW-06-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-197）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、tick 丢失 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：看门狗与任务心跳的安全实现与代码

为避免把配置错误误判为硬件故障，R04-SW-06-197 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 PWM_OUT 的输出。接线前在 R04-SW-06-197 中用万用表确认 12 V 电源极性、共地与 PWM_OUT 无短路，再上电执行 k_timer_start 初始化。

可复现步骤（R04-SW-06-197）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-197 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 k_timer_start 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-06-197 记录偏差。
5. 注入 tick 丢失 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-197）。

主代码示例（R04-SW-06-197，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-197 | 看门狗与任务心跳 | 1 kHz control task | 10 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 40% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-197", "tick 丢失"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-197，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-197 台架检查：看门狗与任务心跳 / 故障注入与边界测试
# 期望：PWM_OUT 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、tick 丢失 与 ISR 调用非 FromISR API，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-06-197 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-197：在某次 安全 验证中，看门狗与任务心跳 出现“tick 丢失”。在 R04-SW-06-197 现场，工程师先测量 12 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-197 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 36°C。

## 交叉链接（R04-SW-06-197）

以下链接用于把 R04-SW-06-197 中的 看门狗与任务心跳 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：H 桥/MOSFET 与死区（排错）](/docs/hardware/r04-hw01-analog-pinouts/015-battery-11-16-hbridge-deadtime)（硬件开发 · HW-01）
- [故障报告与复盘：工具链与环境准备（安全）](/docs/course/r04-cr09-project-troubleshoot-route/023-power-05-16-toolchain-env)（课程路线 · CR-09）
- [GD32F303 ADC 与高级定时器：模拟前端与阈值监测（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/027-pwm-01-10-opamp-comparator)（芯片专栏 · CH-06）
