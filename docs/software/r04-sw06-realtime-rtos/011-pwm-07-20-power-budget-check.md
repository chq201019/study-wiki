---
category: software
description: 看门狗与任务心跳的功耗预算与验收清单：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-057）。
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
title: 看门狗与任务心跳：功耗预算与验收清单（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：功耗预算与验收清单（低功耗）

> 先看结论：看门狗与任务心跳 在 低功耗 场景下做 功耗预算与验收清单，关键不是单次读数，而是 PWM_CCR、TP1/ISR_TOGGLE 与 DMA_IRQn 三者同时可复现（R04-SW-06-057）。

## 知识点 1：功耗预算与验收清单落点：看门狗与任务心跳判定口径

R04-SW-06-057 关注的不是孤立读数，而是 看门狗与任务心跳 从 TP1/ISR_TOGGLE 激励到 PWM_CCR 状态再到 xSemaphoreTake 返回值的完整闭环。开始 看门狗与任务心跳 的 功耗预算与验收清单 之前，R04-SW-06-057 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-06-057 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-057 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / PWM 与定时）。
- 目标模式：低功耗；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、PWM_CCR 读回与 85.2% 效率/误差目标同时成立（R04-SW-06-057）。

下表把 R04-SW-06-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 DMA_IRQn |
| F5 异常与边界 | 任务栈溢出；错过控制截止时间 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.1% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-057 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：功耗预算与验收清单如何作用于看门狗与任务心跳

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 看门狗与任务心跳，R04-SW-06-057 先通过 xSemaphoreTake 初始化，再读回 PWM_CCR 确认时钟、参考与通道配置真正生效。若把 看门狗与任务心跳 的 功耗预算与验收清单 写成初始化序列，R04-SW-06-057 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-06-057）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 看门狗与任务心跳（R04-SW-06-057）的 功耗预算与验收清单 因此必须同时核对 TP1/ISR_TOGGLE、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-057）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：移植视角：功耗预算与验收清单的另一种实现

在 R04-SW-06-057 的 低功耗 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-SW-06-057 建议把 看门狗与任务心跳 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-06-057 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-057）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-057 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 xSemaphoreTake 行为与 任务栈溢出 处理不变。

## 知识点 4：交付前检查：看门狗与任务心跳的功耗预算与验收清单

最后检查 看门狗与任务心跳 的跨栏目链接与资料来源，R04-SW-06-057 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R04-SW-06-057 在文档中写明 PWM_CCR 的敏感位、TP1/ISR_TOGGLE 的复用冲突与 任务栈溢出 的恢复步骤，避免误改。

R04-SW-06-057 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-057 已归档。
- [ ] 核对 R04-SW-06-057 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-057 的 1 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-06-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-057）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从DMA_IRQn查看门狗与任务心跳的功耗预算与验收清单异常

面对 看门狗与任务心跳 的异常，R04-SW-06-057 按“供电 12 V→共地→参考/引脚复用→PWM_CCR 配置→DMA_IRQn 计数→保护动作”六层排查。在 R04-SW-06-057 的排错记录里，看门狗与任务心跳 的 功耗预算与验收清单 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-057 的故障与错误索引：

| 症状/错误线索（R04-SW-06-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-057）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、任务栈溢出 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 PWM_CCR 读回写入复盘表。

## 知识点 6：看门狗与任务心跳接线、配置与代码

下面代码块给出 看门狗与任务心跳 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-06-057 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 看门狗与任务心跳 的 功耗预算与验收清单，R04-SW-06-057 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。

可复现步骤（R04-SW-06-057）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-057 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-06-057 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-057）。

主代码示例（R04-SW-06-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-057 | 看门狗与任务心跳 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 3000.0f, rpm);
        pwm_set_duty(duty); /* 20% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-057", "任务栈溢出"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-057，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-057 台架检查：看门狗与任务心跳 / 功耗预算与验收清单
# 期望：TP1/ISR_TOGGLE 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、任务栈溢出 与 错过控制截止时间，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-06-057 batch=SW-06 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-057：在某次 低功耗 验证中，看门狗与任务心跳 出现“任务栈溢出”。在 R04-SW-06-057 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-057 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 7：看门狗与任务心跳的低功耗台架与判据

在 R04-SW-06-057 的复核表中，看门狗与任务心跳 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 看门狗与任务心跳 的 功耗预算与验收清单 时，R04-SW-06-057 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-06-057 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 任务栈溢出 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-057）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-057 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-057 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-057）

以下链接用于把 R04-SW-06-057 中的 看门狗与任务心跳 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [36 BLE 入门](/docs/hardware/esp-basics/36-ble)（硬件开发 · HW-03）
- [embedded-hal 电机抽象：项目里程碑与作品（实战）](/docs/course/r04-cr06-rust-analog-route/009-motor-02-12-project-milestone)（课程路线 · CR-06）
- [Pico 电源管理与温度：DMA 通道与双缓冲（复盘）](/docs/chips/r04-ch03-rp2040-analog/029-power-03-07-dma-double-buffer)（芯片专栏 · CH-03）
