---
category: software
description: 故障安全状态机的故障注入与边界测试：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-080）。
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
title: 故障安全状态机：故障注入与边界测试（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 故障安全状态机：故障注入与边界测试（成本）

> 主题记录 R04-SW-06-080：SW-06 的 故障安全状态机 在 故障注入与边界测试 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：故障安全状态机与故障注入与边界测试

开始 故障安全状态机 的 故障注入与边界测试 之前，R04-SW-06-080 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 故障安全状态机 的 故障注入与边界测试，R04-SW-06-080 把验收条件固定为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-06-080 中，本页对象「故障安全状态机」在 SW-06 的关键约束为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM。R04-SW-06-080 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：故障安全状态机（SW-06 / PWM 与定时）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、PWM_CCR 读回与 86.2% 效率/误差目标同时成立（R04-SW-06-080）。

下表把 R04-SW-06-080 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障安全状态机（SW-06）：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 错过控制截止时间；队列满丢帧 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.08% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-080 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PWM_CCR到xSemaphoreTake：故障安全状态机配置

下面代码块给出 故障安全状态机 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-06-080 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 xSemaphoreTake 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-080）。

可复现步骤（R04-SW-06-080）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-080 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-06-080 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-080）。

主代码示例（R04-SW-06-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-080 | 故障安全状态机 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 60% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-080", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-080，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-080 台架检查：故障安全状态机 / 故障注入与边界测试
# 期望：TP1/ISR_TOGGLE 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、错过控制截止时间 与 队列满丢帧，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-06-080 batch=SW-06 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-080：在某次 成本 验证中，故障安全状态机 出现“错过控制截止时间”。在 R04-SW-06-080 现场，工程师先测量 5 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-080 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 48°C。

## 知识点 3：故障安全状态机的故障注入与边界测试归档与下一步

完成 故障安全状态机 的 故障注入与边界测试 后，R04-SW-06-080 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-SW-06-080 的 sign-off 清单里，任何未解释的 队列满丢帧 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-06-080 交付前逐项勾选：
- [ ] 确认 故障安全状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-080 已归档。
- [ ] 核对 R04-SW-06-080 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-080 的 1 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-06-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-080）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 故障安全状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：测量记录：故障注入与边界测试在故障安全状态机上的表现

在 R04-SW-06-080 的复核表中，故障安全状态机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-06-080 的台架记录中，故障安全状态机 的 故障注入与边界测试 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-06-080 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 错过控制截止时间 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-080）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-080 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-080 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：故障安全状态机故障树与故障注入与边界测试错误码

遇到 故障安全状态机 的 队列满丢帧，R04-SW-06-080 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 故障安全状态机 的 故障注入与边界测试 时，R04-SW-06-080 首先核对 错过控制截止时间 与 队列满丢帧 的出现条件，而不是直接更换芯片或模块。

R04-SW-06-080 的故障与错误索引：

| 症状/错误线索（R04-SW-06-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-080）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、错过控制截止时间 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 PWM_CCR 读回写入复盘表。

## 知识点 6：故障安全状态机的成本版本差异与兼容

在 R04-SW-06-080 的 成本 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 故障安全状态机 的 故障注入与边界测试 与其他方案对照时，R04-SW-06-080 比较 PWM_CCR、xSemaphoreTake、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-06-080 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-080）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-080 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 xSemaphoreTake 行为与 错过控制截止时间 处理不变。

## 知识点 7：故障安全状态机原理：故障注入与边界测试与k_timer

从数据手册视角，故障安全状态机 的 故障注入与边界测试 对应 PWM_CCR、k_timer 与 TIM2_IRQn 三组资源，R04-SW-06-080 逐项列出位域、复位值与写入条件。从原理看，1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算；这解释了 R04-SW-06-080 中 故障安全状态机 的 故障注入与边界测试 为什么必须同时核对 PWM_CCR 与 k_timer。

平台事实（R04-SW-06-080）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 故障安全状态机（R04-SW-06-080）的 故障注入与边界测试 因此必须同时核对 TP1/ISR_TOGGLE、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-080）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-080）

以下链接用于把 R04-SW-06-080 中的 故障安全状态机 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电导率电极与交流激励：分辨率、LSB 与量化噪声（进阶）](/docs/hardware/r04-hw06-sensor-analog/055-adc-10-04-lsb-noise)（硬件开发 · HW-06）
- [能力地图与作品集：寄存器/库函数配置（安全）](/docs/course/r04-cr10-mass-production-interview/001-battery-04-06-reg-lib-config)（课程路线 · CR-10）
- [ESP32-S2 模拟与低功耗：中断/错误标志（安全）](/docs/chips/r04-ch02-esp-analog/016-pwm-06-06-irq-error-flags)（芯片专栏 · CH-02）
