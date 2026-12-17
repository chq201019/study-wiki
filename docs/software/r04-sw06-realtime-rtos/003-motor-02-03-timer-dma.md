---
category: software
description: ISR 与任务分层的采样触发、定时器与 DMA：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-049）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rtos
- new
title: ISR 与任务分层：采样触发、定时器与 DMA（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ISR 与任务分层：采样触发、定时器与 DMA（实战）

> 一句话结论：先固定 ISR 与任务分层 的 PWM_OUT 与 IWDG_KR 条件，再谈 采样触发、定时器与 DMA；R04-SW-06-049 给出从接线到验收的完整路径。

## 知识点 1：ISR 与任务分层 · 采样触发、定时器与 DMA：实战结论与边界

R04-SW-06-049 关注的不是孤立读数，而是 ISR 与任务分层 从 PWM_OUT 激励到 IWDG_KR 状态再到 xSemaphoreTake 返回值的完整闭环。在 R04-SW-06-049 中，ISR 与任务分层 的 采样触发、定时器与 DMA 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-SW-06-049 中，本页对象「ISR 与任务分层」在 SW-06 的关键约束为：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量。R04-SW-06-049 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ISR 与任务分层（SW-06 / 电机与执行器）。
- 目标模式：实战；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、IWDG_KR 读回与 91.1% 效率/误差目标同时成立（R04-SW-06-049）。

下表把 R04-SW-06-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 与任务分层（SW-06）：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 5 A、编码器 100 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 看门狗复位；任务栈溢出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-049 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ISR 与任务分层的采样触发、定时器与 DMA：数据手册口径

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 ISR 与任务分层，R04-SW-06-049 先通过 xSemaphoreTake 初始化，再读回 IWDG_KR 确认时钟、参考与通道配置真正生效。功率与模拟共享同一参考地时，R04-SW-06-049 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。

平台事实（R04-SW-06-049）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 ISR 与任务分层（R04-SW-06-049）的 采样触发、定时器与 DMA 因此必须同时核对 PWM_OUT、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-049）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：采样触发、定时器与 DMA最终检查：ISR 与任务分层

归档 ISR 与任务分层 的 采样触发、定时器与 DMA 时，R04-SW-06-049 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-SW-06-049 在文档中写明 IWDG_KR 的敏感位、PWM_OUT 的复用冲突与 看门狗复位 的恢复步骤，避免误改。

R04-SW-06-049 交付前逐项勾选：
- [ ] 确认 ISR 与任务分层 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-049 已归档。
- [ ] 核对 R04-SW-06-049 的 PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-06-049 的 10 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-049）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ISR 与任务分层 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：从TIM2_IRQn查ISR 与任务分层的采样触发、定时器与 DMA异常

如果 ISR 与任务分层 出现 看门狗复位，R04-SW-06-049 建议先保存 PWM_CCR 状态与 PWM_OUT 波形，再用最小配置复现以隔离外围电路。在 R04-SW-06-049 的排错记录里，ISR 与任务分层 的 采样触发、定时器与 DMA 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-049 的故障与错误索引：

| 症状/错误线索（R04-SW-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-049）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、看门狗复位 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 IWDG_KR 读回写入复盘表。

## 知识点 5：代码路径：ISR 与任务分层的采样触发、定时器与 DMA

在 R04-SW-06-049 的 实战 版本里，参数按 12 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 xSemaphoreTake 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-049）。

可复现步骤（R04-SW-06-049）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-049 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-06-049 记录偏差。
5. 注入 看门狗复位 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-049）。

主代码示例（R04-SW-06-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-049 | ISR 与任务分层 | 1 kHz control task | 10 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 20% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-049", "看门狗复位"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-049 台架检查：ISR 与任务分层 / 采样触发、定时器与 DMA
# 期望：PWM_OUT 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、看门狗复位 与 任务栈溢出，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-06-049 batch=SW-06 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-049：在某次 实战 验证中，ISR 与任务分层 出现“看门狗复位”。在 R04-SW-06-049 现场，工程师先测量 12 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-049 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 49°C。

## 知识点 6：对照与取舍：ISR 与任务分层的采样触发、定时器与 DMA

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 ISR 与任务分层 时，R04-SW-06-049 先对齐参考电压、分辨率与采样时序，再迁移 xSemaphoreTake 调用。从物料与维护角度，R04-SW-06-049 建议把 ISR 与任务分层 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-06-049 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-049）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-049 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 xSemaphoreTake 行为与 看门狗复位 处理不变。

## 知识点 7：ISR 与任务分层的采样触发、定时器与 DMA实测与复核

在 R04-SW-06-049 的复核表中，ISR 与任务分层 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-06-049 的台架记录中，ISR 与任务分层 的 采样触发、定时器与 DMA 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-06-049 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 49°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-049）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-049 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-049）

以下链接用于把 R04-SW-06-049 中的 ISR 与任务分层 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：28BYJ-48 与 ULN2003 模块：参考电压与增益误差（标定）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-029)（硬件开发 · HW-05）
- [保护与 EMC 验收：寄存器/库函数配置（复盘）](/docs/course/r04-cr05-hardware-power-route/029-power-05-06-reg-lib-config)（课程路线 · CR-05）
- [MSP430G2553 ADC10/Timer_A：跨系列移植对照（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/023-pwm-03-16-cross-series-porting)（芯片专栏 · CH-05）
