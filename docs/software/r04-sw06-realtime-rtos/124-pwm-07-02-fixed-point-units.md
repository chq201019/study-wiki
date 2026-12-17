---
category: software
description: 看门狗与任务心跳的定点/浮点与单位换算：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-170）。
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
title: 看门狗与任务心跳：定点/浮点与单位换算（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：定点/浮点与单位换算（对照）

> 阅读提示：R04-SW-06-170 属于 软件编程 · SW-06「实时控制与 RTOS 并发」，聚焦 PWM 与定时，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：看门狗与任务心跳 · 定点/浮点与单位换算：对照结论与边界

R04-SW-06-170 关注的不是孤立读数，而是 看门狗与任务心跳 从 TP1/ISR_TOGGLE 激励到 k_timer 状态再到 k_timer_start 返回值的完整闭环。如果只保留一条关于 看门狗与任务心跳 的结论，R04-SW-06-170 认为是先把 TP1/ISR_TOGGLE 的物理条件量清楚，再读回 k_timer，不要直接在软件里反复改参数。

记录号 R04-SW-06-170 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-170 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / PWM 与定时）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、k_timer 读回与 89.6% 效率/误差目标同时成立（R04-SW-06-170）。

下表把 R04-SW-06-170 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 k_timer expiry |
| F5 异常与边界 | 看门狗复位；互斥锁死锁 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 1.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-170 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：看门狗与任务心跳接线、配置与代码

对 看门狗与任务心跳 的 定点/浮点与单位换算，R04-SW-06-170 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。下面代码块给出 看门狗与任务心跳 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-06-170 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-06-170）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-170 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 xSemaphoreTake 输出，按 R04-SW-06-170 记录偏差。
5. 注入 看门狗复位 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-170）。

主代码示例（R04-SW-06-170，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-170 | 看门狗与任务心跳 | 1 kHz control task | 10 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 3000.0f, rpm);
        pwm_set_duty(duty); /* 70% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-170", "看门狗复位"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-170，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-170 台架检查：看门狗与任务心跳 / 定点/浮点与单位换算
# 期望：TP1/ISR_TOGGLE 满足 5.0 V 参考、10 kHz / 2 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、看门狗复位 与 互斥锁死锁，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-06-170 batch=SW-06 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-170：在某次 对照 验证中，看门狗与任务心跳 出现“看门狗复位”。在 R04-SW-06-170 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-170 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 35°C。

## 知识点 3：排错路径：定点/浮点与单位换算与PWM_CCR

当 看门狗与任务心跳 读数跳动或通信异常，R04-SW-06-170 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。处理 看门狗与任务心跳 的 定点/浮点与单位换算 故障时，R04-SW-06-170 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-06-170 的故障与错误索引：

| 症状/错误线索（R04-SW-06-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-170）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、看门狗复位 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 k_timer 读回写入复盘表。

## 知识点 4：公式与事实：看门狗与任务心跳的定点/浮点与单位换算

R04-SW-06-170 用公式把 看门狗与任务心跳 的 定点/浮点与单位换算 落到数值：输入 12 V、输出 5.0 V/5 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。对于 看门狗与任务心跳，R04-SW-06-170 提醒模式与量程是两件事：k_timer_start 的配置参数需与 TP1/ISR_TOGGLE 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-06-170）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 看门狗与任务心跳（R04-SW-06-170）的 定点/浮点与单位换算 因此必须同时核对 TP1/ISR_TOGGLE、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-170）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：示波器/万用表下的看门狗与任务心跳

在 R04-SW-06-170 中，看门狗与任务心跳 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 看门狗与任务心跳 的 定点/浮点与单位换算 时，R04-SW-06-170 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-06-170 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 看门狗复位 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-170）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-170 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-170 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：看门狗与任务心跳放行清单与维护要点

把 看门狗与任务心跳 交接给团队时，R04-SW-06-170 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。在 R04-SW-06-170 的最终归档中，看门狗与任务心跳 的 定点/浮点与单位换算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-06-170 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-170 已归档。
- [ ] 核对 R04-SW-06-170 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 k_timer_start 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-06-170 的 10 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-06-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-170）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：定点/浮点与单位换算选型：看门狗与任务心跳的替代与边界

版本对照提醒（R04-SW-06-170）：看门狗与任务心跳 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 看门狗与任务心跳 的 定点/浮点与单位换算 与其他方案对照时，R04-SW-06-170 比较 k_timer、k_timer_start、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-06-170 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-170）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-170 要求用同一组 5.0 V / 10 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 看门狗复位 处理不变。

## 交叉链接（R04-SW-06-170）

以下链接用于把 R04-SW-06-170 中的 看门狗与任务心跳 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池 0.5C 充放电循环：环路稳定性与负载瞬态（对照）](/docs/hardware/r04-hw08-power-motor-test/097-battery-09-12-loop-transient)（硬件开发 · HW-08）
- [功率环路与 PCB 布局：中英术语对照（对照）](/docs/course/r04-cr05-hardware-power-route/032-power-03-15-bilingual-terms)（课程路线 · CR-05）
- [ESP32-S3 ADC 与 LEDC/MCPWM：模拟输出与滤波缓冲（进阶）](/docs/chips/r04-ch02-esp-analog/010-motor-02-11-dac-buffer)（芯片专栏 · CH-02）
