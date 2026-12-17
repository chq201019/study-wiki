---
category: software
description: 定时器触发 ADC 与 PID的RTOS 任务与中断分层：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-181）。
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
title: 定时器触发 ADC 与 PID：RTOS 任务与中断分层（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 定时器触发 ADC 与 PID：RTOS 任务与中断分层（成本）

> 先看结论：定时器触发 ADC 与 PID 在 成本 场景下做 RTOS 任务与中断分层，关键不是单次读数，而是 PWM_CCR、PWM_OUT 与 k_timer expiry 三者同时可复现（R04-SW-06-181）。

## 知识点 1：先定边界：定时器触发 ADC 与 PID的RTOS 任务与中断分层（R04-SW-06-181）

对 定时器触发 ADC 与 PID 做 RTOS 任务与中断分层 时，R04-SW-06-181 要求记录对象型号、PWM_CCR 复位值、PWM_OUT 外部网络与负载条件，否则结论不可复核。面向 定时器触发 ADC 与 PID 的 RTOS 任务与中断分层，R04-SW-06-181 不采用“应该能通”的判断，而要求给出 PWM_OUT 波形、PWM_CCR 读回与误差记录三类证据。

记录号 R04-SW-06-181 中，本页对象「定时器触发 ADC 与 PID」在 SW-06 的关键约束为：TIM3 TRGO 触发 ADC，DMA 搬 256 点，半满中断触发 1 kHz 控制任务；避免在 ADC 中断内做浮点 PID 或串口打印。R04-SW-06-181 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：定时器触发 ADC 与 PID（SW-06 / 电机与执行器）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 88.8% 效率/误差目标同时成立（R04-SW-06-181）。

下表把 R04-SW-06-181 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 定时器触发 ADC 与 PID（SW-06）：TIM3 TRGO 触发 ADC，DMA 搬 256 点，半满中断触发 1 kHz 控制任务；避免在 ADC 中断内做浮点 PID 或串口打印 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 1 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CCR 与 IWDG_KR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 k_timer expiry |
| F5 异常与边界 | 优先级反转；错过控制截止时间 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-181 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：定时器触发 ADC 与 PID验收清单与归档

面向后续维护，R04-SW-06-181 在文档中写明 PWM_CCR 的敏感位、PWM_OUT 的复用冲突与 优先级反转 的恢复步骤，避免误改。量产前复核 定时器触发 ADC 与 PID，R04-SW-06-181 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-06-181 交付前逐项勾选：
- [ ] 确认 定时器触发 ADC 与 PID 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-181 已归档。
- [ ] 核对 R04-SW-06-181 的 PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 IWDG_KR，确认 k_timer_start 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-06-181 的 5 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-06-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-181）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 定时器触发 ADC 与 PID 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：示波器/万用表下的定时器触发 ADC 与 PID

对 定时器触发 ADC 与 PID 的 RTOS 任务与中断分层 做拉偏测试，R04-SW-06-181 把输入电压调到 5 V 的 ±10%，观察 PWM_OUT 与 3.3 V 输出是否仍在容差内。在 R04-SW-06-181 的复核表中，定时器触发 ADC 与 PID 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-06-181 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-181）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-181 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-181 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从PWM_CCR到k_timer_start：定时器触发 ADC 与 PID配置

执行 定时器触发 ADC 与 PID 的 RTOS 任务与中断分层 时，R04-SW-06-181 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 定时器触发 ADC 与 PID 的 RTOS 任务与中断分层，R04-SW-06-181 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 IWDG_KR 状态变化。

可复现步骤（R04-SW-06-181）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-181 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、IWDG_KR，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-06-181 记录偏差。
5. 注入 优先级反转 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-181）。

主代码示例（R04-SW-06-181，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-181 | 定时器触发 ADC 与 PID | 1 kHz control task | 5 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 30% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-181", "优先级反转"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / IWDG_KR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-181，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-181 台架检查：定时器触发 ADC 与 PID / RTOS 任务与中断分层
# 期望：PWM_OUT 满足 5.0 V 参考、5 kHz / 1 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、优先级反转 与 错过控制截止时间，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-06-181 batch=SW-06 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-181：在某次 成本 验证中，定时器触发 ADC 与 PID 出现“优先级反转”。在 R04-SW-06-181 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-181 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 25°C。

## 知识点 5：定时器触发 ADC 与 PID跨平台对照与选型

在 R04-SW-06-181 中比较 定时器触发 ADC 与 PID 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-SW-06-181 的对照表中，定时器触发 ADC 与 PID 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-06-181 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、k_timer expiry 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-181）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-181 要求用同一组 5.0 V / 5 kHz / 1 kSPS 用例重跑，确认 k_timer_start 行为与 优先级反转 处理不变。

## 知识点 6：定时器触发 ADC 与 PID原理：RTOS 任务与中断分层与IWDG_KR

从原理看，Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；这解释了 R04-SW-06-181 中 定时器触发 ADC 与 PID 的 RTOS 任务与中断分层 为什么必须同时核对 PWM_CCR 与 IWDG_KR。从数据手册视角，定时器触发 ADC 与 PID 的 RTOS 任务与中断分层 对应 PWM_CCR、IWDG_KR 与 k_timer expiry 三组资源，R04-SW-06-181 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-181）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 定时器触发 ADC 与 PID（R04-SW-06-181）的 RTOS 任务与中断分层 因此必须同时核对 PWM_OUT、PWM_CCR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-06-181）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：定时器触发 ADC 与 PID常见失败模式与错过控制截止时间

在 R04-SW-06-181 中，定时器触发 ADC 与 PID 的 优先级反转 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 定时器触发 ADC 与 PID 的 错过控制截止时间，R04-SW-06-181 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-06-181 的故障与错误索引：

| 症状/错误线索（R04-SW-06-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 IWDG_KR，量供电 5 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-181）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、优先级反转 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 交叉链接（R04-SW-06-181）

以下链接用于把 R04-SW-06-181 中的 定时器触发 ADC 与 PID 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMC1200 隔离放大器：台架测量、温升与验收（热设计）](/docs/hardware/r04-hw06-sensor-analog/013-power-08-20-bench-thermal)（硬件开发 · HW-06）
- [PID 闭环阶段：公式推导与单位（安全）](/docs/course/r04-cr04-embedded-analog-route/099-motor-04-03-formula-units)（课程路线 · CR-04）
- [深化：RK3568 SARADC/IIO/PWM：DMA 通道与双缓冲（进阶）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-007)（芯片专栏 · CH-07）
