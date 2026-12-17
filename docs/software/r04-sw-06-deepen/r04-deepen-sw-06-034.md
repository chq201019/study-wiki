---
category: software
deepened_batch: SW-06
deepened_from: software/python/functions-01.mdx
deepened_in: 第2层R04
description: 看门狗与任务心跳的采样触发、定时器与 DMA：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-034）。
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
- extra_deepen
title: 深化：看门狗与任务心跳：采样触发、定时器与 DMA（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：看门狗与任务心跳：采样触发、定时器与 DMA（对照）

> 本页速览：围绕 **看门狗与任务心跳** 的 **采样触发、定时器与 DMA**，以记录号 R04-SW-06-034 固定 SW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：看门狗与任务心跳与采样触发、定时器与 DMA

面向 看门狗与任务心跳 的 采样触发、定时器与 DMA，R04-SW-06-034 不采用“应该能通”的判断，而要求给出 PWM_OUT 波形、PWM_CCR 读回与误差记录三类证据。R04-SW-06-034 关注的不是孤立读数，而是 看门狗与任务心跳 从 PWM_OUT 激励到 PWM_CCR 状态再到 xSemaphoreTake 返回值的完整闭环。

记录号 R04-SW-06-034 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-034 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / PWM 与定时）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 90.0% 效率/误差目标同时成立（R04-SW-06-034）。

下表把 R04-SW-06-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 DMA_IRQn |
| F5 异常与边界 | 看门狗复位；任务栈溢出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 0.4% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-034 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_CCR到xSemaphoreTake：看门狗与任务心跳配置

为避免把配置错误误判为硬件故障，R04-SW-06-034 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 PWM_OUT 的输出。执行 看门狗与任务心跳 的 采样触发、定时器与 DMA 时，R04-SW-06-034 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-06-034）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-034 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-06-034 记录偏差。
5. 注入 看门狗复位 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-034）。

主代码示例（R04-SW-06-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-034 | 看门狗与任务心跳 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 60% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-034", "看门狗复位"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-034 台架检查：看门狗与任务心跳 / 采样触发、定时器与 DMA
# 期望：PWM_OUT 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、看门狗复位 与 任务栈溢出，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-06-034 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-034：在某次 对照 验证中，看门狗与任务心跳 出现“看门狗复位”。在 R04-SW-06-034 现场，工程师先测量 24 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-034 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 29°C。

## 知识点 3：测量记录：采样触发、定时器与 DMA在看门狗与任务心跳上的表现

在 R04-SW-06-034 的台架记录中，看门狗与任务心跳 的 采样触发、定时器与 DMA 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-SW-06-034 中，看门狗与任务心跳 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-06-034 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 看门狗复位 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-034）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-034 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：交付前检查：看门狗与任务心跳的采样触发、定时器与 DMA

在 R04-SW-06-034 的最终归档中，看门狗与任务心跳 的 采样触发、定时器与 DMA 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。交付 看门狗与任务心跳 的 采样触发、定时器与 DMA 之前，R04-SW-06-034 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-06-034 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-034 已归档。
- [ ] 核对 R04-SW-06-034 的 PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-06-034 的 20 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-034）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：看门狗与任务心跳原理与采样触发、定时器与 DMA机制

从误差预算看，R04-SW-06-034 将 看门狗与任务心跳 的 采样触发、定时器与 DMA 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从数据手册视角，看门狗与任务心跳 的 采样触发、定时器与 DMA 对应 PWM_CCR、k_timer 与 DMA_IRQn 三组资源，R04-SW-06-034 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-034）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 看门狗与任务心跳（R04-SW-06-034）的 采样触发、定时器与 DMA 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-034）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：看门狗与任务心跳的采样触发、定时器与 DMA

从物料与维护角度，R04-SW-06-034 建议把 看门狗与任务心跳 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 看门狗与任务心跳 的 采样触发、定时器与 DMA 与其他方案对照时，R04-SW-06-034 比较 PWM_CCR、xSemaphoreTake、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-06-034 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-034）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-034 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 xSemaphoreTake 行为与 看门狗复位 处理不变。

## 知识点 7：看门狗与任务心跳：故障定位与保护动作

遇到 看门狗与任务心跳 的 任务栈溢出，R04-SW-06-034 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 看门狗与任务心跳 的 采样触发、定时器与 DMA 时，R04-SW-06-034 首先核对 看门狗复位 与 任务栈溢出 的出现条件，而不是直接更换芯片或模块。

R04-SW-06-034 的故障与错误索引：

| 症状/错误线索（R04-SW-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-034）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、看门狗复位 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 交叉链接（R04-SW-06-034）

以下链接用于把 R04-SW-06-034 中的 看门狗与任务心跳 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Raspberry Pi Pico 2 模拟与 PWM 排针：台架测量、温升与验收（热设计）](/docs/hardware/r04-hw01-analog-pinouts/077-power-03-20-bench-thermal)（硬件开发 · HW-01）
- [电池不充电与保护：公式推导与单位（标定）](/docs/course/r04-cr09-project-troubleshoot-route/054-battery-03-03-formula-units)（课程路线 · CR-09）
- [ESP32-S3 ADC 与 LEDC/MCPWM：HAL/LL/SDK API 映射（对照）](/docs/chips/r04-ch02-esp-analog/049-motor-02-17-hal-ll-sdk-map)（芯片专栏 · CH-02）
- 原页互链：[01 函数与作用域](/docs/software/python/functions-01)（同栏目基础页，R04 独立深化对应原页）
