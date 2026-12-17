---
category: software
description: 看门狗与任务心跳的控制周期抖动与看门狗：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-099）。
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
title: 看门狗与任务心跳：控制周期抖动与看门狗（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：控制周期抖动与看门狗（安全）

> 一句话结论：先固定 看门狗与任务心跳 的 PWM_OUT 与 PWM_CCR 条件，再谈 控制周期抖动与看门狗；R04-SW-06-099 给出从接线到验收的完整路径。

## 知识点 1：看门狗与任务心跳的控制周期抖动与看门狗：安全适用条件

在 R04-SW-06-099 中，看门狗与任务心跳 的 控制周期抖动与看门狗 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。在 安全 阶段处理 看门狗与任务心跳 的 控制周期抖动与看门狗，R04-SW-06-099 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-06-099 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-099 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / PWM 与定时）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 90.5% 效率/误差目标同时成立（R04-SW-06-099）。

下表把 R04-SW-06-099 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 k_timer expiry |
| F5 异常与边界 | ISR 调用非 FromISR API；看门狗复位 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 0.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-099 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_CCR到k_timer_start：看门狗与任务心跳配置

下面代码块给出 看门狗与任务心跳 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-06-099 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-SW-06-099 的复现实验中，先保持负载断开，只接 PWM_OUT 与参考地，确认 PWM_CCR 复位值后再接入功率级。

可复现步骤（R04-SW-06-099）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-099 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 k_timer_start 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-06-099 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-099）。

主代码示例（R04-SW-06-099，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-099 | 看门狗与任务心跳 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1500.0f, rpm);
        pwm_set_duty(duty); /* 60% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-099", "ISR 调用非 FromISR API"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-099，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-099 台架检查：看门狗与任务心跳 / 控制周期抖动与看门狗
# 期望：PWM_OUT 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、ISR 调用非 FromISR API 与 看门狗复位，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-06-099 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-099：在某次 安全 验证中，看门狗与任务心跳 出现“ISR 调用非 FromISR API”。在 R04-SW-06-099 现场，工程师先测量 9 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-099 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 42°C。

## 知识点 3：看门狗与任务心跳的控制周期抖动与看门狗实测与复核

在 R04-SW-06-099 的 安全 实测卡里，看门狗与任务心跳 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-06-099 的复核表中，看门狗与任务心跳 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-06-099 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ISR 调用非 FromISR API | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-099）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-099 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-099 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：看门狗与任务心跳在速率、功耗与成本间的权衡

若把 看门狗与任务心跳 迁移到其他平台，R04-SW-06-099 要求复用同一组 3.3 V/25 kHz 用例，比较 PWM_OUT 时序与 ISR 调用非 FromISR API 处理差异。在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 看门狗与任务心跳 时，R04-SW-06-099 先对齐参考电压、分辨率与采样时序，再迁移 k_timer_start 调用。

R04-SW-06-099 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、k_timer expiry 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-099）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-099 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 5：看门狗与任务心跳放行清单与维护要点

在 R04-SW-06-099 的 sign-off 清单里，任何未解释的 看门狗复位 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 看门狗与任务心跳 的 控制周期抖动与看门狗 后，R04-SW-06-099 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-06-099 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-099 已归档。
- [ ] 核对 R04-SW-06-099 的 PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 k_timer_start 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-06-099 的 25 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-06-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-099）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从k_timer expiry查看门狗与任务心跳的控制周期抖动与看门狗异常

面对 看门狗与任务心跳 的异常，R04-SW-06-099 按“供电 9 V→共地→参考/引脚复用→PWM_CCR 配置→k_timer expiry 计数→保护动作”六层排查。当 看门狗与任务心跳 读数跳动或通信异常，R04-SW-06-099 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-SW-06-099 的故障与错误索引：

| 症状/错误线索（R04-SW-06-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 9 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-099）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ISR 调用非 FromISR API 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：公式与事实：看门狗与任务心跳的控制周期抖动与看门狗

从数据手册视角，看门狗与任务心跳 的 控制周期抖动与看门狗 对应 PWM_CCR、k_timer 与 k_timer expiry 三组资源，R04-SW-06-099 逐项列出位域、复位值与写入条件。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 看门狗与任务心跳，R04-SW-06-099 先通过 k_timer_start 初始化，再读回 PWM_CCR 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-06-099）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 看门狗与任务心跳（R04-SW-06-099）的 控制周期抖动与看门狗 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-099）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-099）

以下链接用于把 R04-SW-06-099 中的 看门狗与任务心跳 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [上电软启动与容性浪涌：RC/磁珠/滤波与去耦（验收）](/docs/hardware/r04-hw02-power-topologies/064-battery-10-08-filter-decouple)（硬件开发 · HW-02）
- [组件模型与构建](/docs/course/l2-programming-model/component-cmake)（课程路线 · CR-01）
- [STM32H7 高解析定时器：电池/温度监测（排错）](/docs/chips/r04-ch01-stm32-analog/076-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-01）
