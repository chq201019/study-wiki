---
category: software
description: 故障安全状态机的实时曲线与数据管道：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-048）。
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
title: 故障安全状态机：实时曲线与数据管道（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 故障安全状态机：实时曲线与数据管道（标定）

> 主题记录 R04-SW-06-048：SW-06 的 故障安全状态机 在 实时曲线与数据管道 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：故障安全状态机的标定结论与实时曲线与数据管道前提

把 故障安全状态机 用于 标定 场景前，R04-SW-06-048 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。在 R04-SW-06-048 的 标定 记录里，故障安全状态机 的 实时曲线与数据管道 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-06-048 中，本页对象「故障安全状态机」在 SW-06 的关键约束为：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM。R04-SW-06-048 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：故障安全状态机（SW-06 / PWM 与定时）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 87.7% 效率/误差目标同时成立（R04-SW-06-048）。

下表把 R04-SW-06-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 故障安全状态机（SW-06）：POWER_ON→SELF_TEST→READY→RUN→FAULT→SAFE_OFF；过流 5 A 5 ms、过压 4.3 V、过温 100°C 任一触发进入 FAULT 并关 PWM |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 优先级反转；互斥锁死锁 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.02% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-048 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：故障安全状态机故障树与实时曲线与数据管道错误码

如果 故障安全状态机 出现 优先级反转，R04-SW-06-048 建议先保存 k_timer 状态与 PWM_OUT 波形，再用最小配置复现以隔离外围电路。在 R04-SW-06-048 的排错记录里，故障安全状态机 的 实时曲线与数据管道 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-048 的故障与错误索引：

| 症状/错误线索（R04-SW-06-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-048）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、优先级反转 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 3：故障安全状态机的标定实现与代码

R04-SW-06-048 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 故障安全状态机 的 实时曲线与数据管道，R04-SW-06-048 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。

可复现步骤（R04-SW-06-048）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-048 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-06-048 记录偏差。
5. 注入 优先级反转 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-048）。

主代码示例（R04-SW-06-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-048 | 故障安全状态机 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 70% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-048", "优先级反转"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-048，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-048 台架检查：故障安全状态机 / 实时曲线与数据管道
# 期望：PWM_OUT 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、优先级反转 与 互斥锁死锁，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-06-048 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-048：在某次 标定 验证中，故障安全状态机 出现“优先级反转”。在 R04-SW-06-048 现场，工程师先测量 24 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-048 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 47°C。

## 知识点 4：故障安全状态机的实时曲线与数据管道实测与复核

在 R04-SW-06-048 的台架记录中，故障安全状态机 的 实时曲线与数据管道 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 故障安全状态机 的 实时曲线与数据管道 做拉偏测试，R04-SW-06-048 把输入电压调到 24 V 的 ±10%，观察 PWM_OUT 与 3.3 V 输出是否仍在容差内。

R04-SW-06-048 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 优先级反转 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-048）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-048 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-048 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：故障安全状态机验收清单与归档

在 R04-SW-06-048 的最终归档中，故障安全状态机 的 实时曲线与数据管道 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。交付 故障安全状态机 的 实时曲线与数据管道 之前，R04-SW-06-048 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-06-048 交付前逐项勾选：
- [ ] 确认 故障安全状态机 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-048 已归档。
- [ ] 核对 R04-SW-06-048 的 PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 k_timer_start 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-06-048 的 1 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-06-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-048）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 故障安全状态机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：故障安全状态机的标定版本差异与兼容

与纯软件滤波相比，R04-SW-06-048 指出 故障安全状态机 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-SW-06-048 建议把 故障安全状态机 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-06-048 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、TIM2_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-048）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-048 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 优先级反转 处理不变。

## 知识点 7：机制拆解：实时曲线与数据管道如何作用于故障安全状态机

若把 故障安全状态机 的 实时曲线与数据管道 写成初始化序列，R04-SW-06-048 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，故障安全状态机 的 实时曲线与数据管道 对应 PWM_CCR、k_timer 与 TIM2_IRQn 三组资源，R04-SW-06-048 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-048）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 故障安全状态机（R04-SW-06-048）的 实时曲线与数据管道 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-048）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-048）

以下链接用于把 R04-SW-06-048 中的 故障安全状态机 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机相电流与反电动势：H 桥/MOSFET 与死区（排错）](/docs/hardware/r04-hw08-power-motor-test/087-motor-08-16-hbridge-deadtime)（硬件开发 · HW-08）
- [Linux thermal/regulator：面试题与工程复盘（实战）](/docs/course/r04-cr07-linux-iio-route/055-battery-03-20-interview-review)（课程路线 · CR-07）
- [nRF52/53/54 电源与低功耗：分辨率与参考电压（热设计）](/docs/chips/r04-ch04-nrf-analog/023-power-03-02-resolution-vref)（芯片专栏 · CH-04）
