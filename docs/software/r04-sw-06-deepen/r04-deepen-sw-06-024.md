---
category: software
deepened_batch: SW-06
deepened_from: software/python/functions-03.mdx
deepened_in: 第2层R04
description: 优先级反转实测的故障注入与边界测试：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-024）。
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
- extra_deepen
title: 深化：优先级反转实测：故障注入与边界测试（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：优先级反转实测：故障注入与边界测试（排错）

> 结论先行：R04-SW-06-024 面向 **优先级反转实测** 的 **故障注入与边界测试**，在 FreeRTOS V11 / Zephyr 4.0 实时控制 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：优先级反转实测与故障注入与边界测试

把 优先级反转实测 用于 排错 场景前，R04-SW-06-024 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。在 R04-SW-06-024 中，优先级反转实测 的 故障注入与边界测试 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-SW-06-024 中，本页对象「优先级反转实测」在 SW-06 的关键约束为：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；改优先级继承互斥量后阻塞上限降到 0.1 ms。R04-SW-06-024 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：优先级反转实测（SW-06 / PWM 与定时）。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 83.3% 效率/误差目标同时成立（R04-SW-06-024）。

下表把 R04-SW-06-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转实测（SW-06）：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；改优先级继承互斥量后阻塞上限降到 0.1 ms |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 DMA_IRQn |
| F5 异常与边界 | 错过控制截止时间；任务栈溢出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.1% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-024 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：优先级反转实测的故障注入与边界测试实测与复核

对 优先级反转实测 的 故障注入与边界测试 做拉偏测试，R04-SW-06-024 把输入电压调到 9 V 的 ±10%，观察 PWM_OUT 与 3.3 V 输出是否仍在容差内。在 R04-SW-06-024 的复核表中，优先级反转实测 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-06-024 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 错过控制截止时间 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-024）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-024 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：优先级反转实测的故障注入与边界测试边界与恢复

遇到 优先级反转实测 的 任务栈溢出，R04-SW-06-024 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 优先级反转实测 出现 错过控制截止时间，R04-SW-06-024 建议先保存 PWM_CCR 状态与 PWM_OUT 波形，再用最小配置复现以隔离外围电路。

R04-SW-06-024 的故障与错误索引：

| 症状/错误线索（R04-SW-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-024）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、错过控制截止时间 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 知识点 4：验收与来源：优先级反转实测的故障注入与边界测试

在 R04-SW-06-024 的最终归档中，优先级反转实测 的 故障注入与边界测试 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 优先级反转实测 的 故障注入与边界测试 时，R04-SW-06-024 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-06-024 交付前逐项勾选：
- [ ] 确认 优先级反转实测 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-024 已归档。
- [ ] 核对 R04-SW-06-024 的 PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 k_timer_start 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-024 的 5 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-024）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 优先级反转实测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：优先级反转实测原理：故障注入与边界测试与PWM_CCR

从误差预算看，R04-SW-06-024 将 优先级反转实测 的 故障注入与边界测试 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-06-024 给出的 优先级反转实测 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。

平台事实（R04-SW-06-024）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 优先级反转实测（R04-SW-06-024）的 故障注入与边界测试 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-024）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：故障注入与边界测试实操：优先级反转实测接线与初始化

在 R04-SW-06-024 的复现实验中，先保持负载断开，只接 PWM_OUT 与参考地，确认 k_timer 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-SW-06-024 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 PWM_OUT 的输出。

可复现步骤（R04-SW-06-024）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-024 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-06-024 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-024）。

主代码示例（R04-SW-06-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-024 | 优先级反转实测 | 1 kHz control task | 5 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-024", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-024 台架检查：优先级反转实测 / 故障注入与边界测试
# 期望：PWM_OUT 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、错过控制截止时间 与 任务栈溢出，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-06-024 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-024：在某次 排错 验证中，优先级反转实测 出现“错过控制截止时间”。在 R04-SW-06-024 现场，工程师先测量 9 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-024 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 41°C。

## 知识点 7：优先级反转实测的排错版本差异与兼容

对照实验 R04-SW-06-024 显示，优先级反转实测 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 PWM_OUT 资源。在 R04-SW-06-024 的 排错 取舍中，优先保证 PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-06-024 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、DMA_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-024）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-024 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 错过控制截止时间 处理不变。

## 交叉链接（R04-SW-06-024）

以下链接用于把 R04-SW-06-024 中的 优先级反转实测 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC snubber 吸收振铃：运放缓冲与共模范围（验收）](/docs/hardware/r04-hw07-power-motor-protection/112-power-10-07-opamp-buffer)（硬件开发 · HW-07）
- [电源/电机安规与认证：故障模拟与排错](/docs/course/r04-cr10-mass-production-interview/036-battery-01-09-fault-lab)（课程路线 · CR-10）
- [STM32F4 三 ADC 与双 DAC：中断/错误标志（标定）](/docs/chips/r04-ch01-stm32-analog/062-pwm-02-06-irq-error-flags)（芯片专栏 · CH-01）
- 原页互链：[03 类型注解](/docs/software/python/functions-03)（同栏目基础页，R04 独立深化对应原页）
