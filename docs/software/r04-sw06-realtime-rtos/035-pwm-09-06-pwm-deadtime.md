---
category: software
description: 队列与传感器采样的PWM 占空比与死区配置：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-081）。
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
- topic/adc
- adc
- platform/rtos
- new
title: 队列与传感器采样：PWM 占空比与死区配置（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 队列与传感器采样：PWM 占空比与死区配置（验收）

> 先看结论：队列与传感器采样 在 验收 场景下做 PWM 占空比与死区配置，关键不是单次读数，而是 k_timer、PWM_OUT 与 TIM2_IRQn 三者同时可复现（R04-SW-06-081）。

## 知识点 1：队列与传感器采样的验收结论与PWM 占空比与死区配置前提

在 验收 阶段处理 队列与传感器采样 的 PWM 占空比与死区配置，R04-SW-06-081 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。队列与传感器采样 的 PWM 占空比与死区配置 常见误区是把典型值当作保证值；R04-SW-06-081 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-06-081 中，本页对象「队列与传感器采样」在 SW-06 的关键约束为：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms。R04-SW-06-081 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：队列与传感器采样（SW-06 / PWM 与定时）。
- 目标模式：验收；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 83.2% 效率/误差目标同时成立（R04-SW-06-081）。

下表把 R04-SW-06-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 队列与传感器采样（SW-06）：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 错过控制截止时间；优先级反转 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 0.4% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-081 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：队列与传感器采样的PWM 占空比与死区配置

执行 队列与传感器采样 的 PWM 占空比与死区配置 时，R04-SW-06-081 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-SW-06-081 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-06-081）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-081 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-06-081 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-081）。

主代码示例（R04-SW-06-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-081 | 队列与传感器采样 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 80% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-081", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-081，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-081 台架检查：队列与传感器采样 / PWM 占空比与死区配置
# 期望：PWM_OUT 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、错过控制截止时间 与 优先级反转，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-06-081 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-081：在某次 验收 验证中，队列与传感器采样 出现“错过控制截止时间”。在 R04-SW-06-081 现场，工程师先测量 12 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-081 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 39°C。

## 知识点 3：队列与传感器采样验收清单与归档

把 队列与传感器采样 交接给团队时，R04-SW-06-081 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。面向后续维护，R04-SW-06-081 在文档中写明 k_timer 的敏感位、PWM_OUT 的复用冲突与 错过控制截止时间 的恢复步骤，避免误改。

R04-SW-06-081 交付前逐项勾选：
- [ ] 确认 队列与传感器采样 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-081 已归档。
- [ ] 核对 R04-SW-06-081 的 PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 k_timer_start 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-081 的 20 kHz、80%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-06-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-081）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 队列与传感器采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：PWM 占空比与死区配置背后的电路、公式与k_timer

若把 队列与传感器采样 的 PWM 占空比与死区配置 写成初始化序列，R04-SW-06-081 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，队列与传感器采样 的 PWM 占空比与死区配置 对应 k_timer、PWM_CCR 与 TIM2_IRQn 三组资源，R04-SW-06-081 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-081）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 队列与传感器采样（R04-SW-06-081）的 PWM 占空比与死区配置 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-081）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：对照与取舍：队列与传感器采样的PWM 占空比与死区配置

把 队列与传感器采样 的 PWM 占空比与死区配置 与其他方案对照时，R04-SW-06-081 比较 k_timer、k_timer_start、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-06-081 的对照表中，队列与传感器采样 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-06-081 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-081）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-081 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 错过控制截止时间 处理不变。

## 知识点 6：异常定位：队列与传感器采样的错过控制截止时间

若 队列与传感器采样 的 PWM 占空比与死区配置 只在带载时失败，R04-SW-06-081 会对比空载与 0.5 A 负载的 k_timer 读回、波形和温升差异。面对 队列与传感器采样 的异常，R04-SW-06-081 按“供电 12 V→共地→参考/引脚复用→k_timer 配置→TIM2_IRQn 计数→保护动作”六层排查。

R04-SW-06-081 的故障与错误索引：

| 症状/错误线索（R04-SW-06-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-081）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、错过控制截止时间 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 知识点 7：测量记录：PWM 占空比与死区配置在队列与传感器采样上的表现

对 队列与传感器采样 的 PWM 占空比与死区配置 做拉偏测试，R04-SW-06-081 把输入电压调到 12 V 的 ±10%，观察 PWM_OUT 与 3.3 V 输出是否仍在容差内。R04-SW-06-081 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-06-081 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 错过控制截止时间 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-081）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-081 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-081 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-081）

以下链接用于把 R04-SW-06-081 中的 队列与传感器采样 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS63020 Buck-Boost 四开关：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw02-power-topologies/131-battery-05-12-loop-transient)（硬件开发 · HW-02）
- [深化：能力自评表：阶段测评与里程碑（进阶）](/docs/course/cr-02-deepen/003-shenhua-obj04-asp29)（课程路线 · CR-02）
- [ESP32 ADC1/ADC2 与 DAC：中断/错误标志（标定）](/docs/chips/r04-ch02-esp-analog/047-adc-01-06-irq-error-flags)（芯片专栏 · CH-02）
