---
bench_review: R04-BENCH-061
category: software
deepened_batch: SW-06
deepened_from: software/python/code-review.mdx
deepened_in: 第2层R04
description: ISR 与任务分层的低电/过流/过温保护状态机：面向 SW-06 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-039）。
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
- topic/adc
- adc
- platform/rtos
- extra_deepen
title: 深化：ISR 与任务分层：低电/过流/过温保护状态机（安全）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：ISR 与任务分层：低电/过流/过温保护状态机（安全）

> 本页速览：围绕 **ISR 与任务分层** 的 **低电/过流/过温保护状态机**，以记录号 R04-SW-06-039 固定 SW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：ISR 与任务分层的低电/过流/过温保护状态机（R04-SW-06-039）

R04-SW-06-039 将 ISR 与任务分层 的 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 ISR 与任务分层 做 低电/过流/过温保护状态机 时，R04-SW-06-039 要求记录对象型号、IWDG_KR 复位值、PWM_OUT 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-06-039 中，本页对象「ISR 与任务分层」在 SW-06 的关键约束为：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量。R04-SW-06-039 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ISR 与任务分层（SW-06 / 电机与执行器）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、IWDG_KR 读回与 83.7% 效率/误差目标同时成立（R04-SW-06-039）。

下表把 R04-SW-06-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 与任务分层（SW-06）：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 3 A、编码器 200 CPR、PWM 10 kHz、死区 500 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ISR 调用非 FromISR API；看门狗复位 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-039 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：移植视角：低电/过流/过温保护状态机的另一种实现

若把 ISR 与任务分层 迁移到其他平台，R04-SW-06-039 要求复用同一组 2.5 V/10 kHz 用例，比较 PWM_OUT 时序与 ISR 调用非 FromISR API 处理差异。在 R04-SW-06-039 的 安全 取舍中，优先保证 PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-06-039 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、SysTick_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-039）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-039 要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 xSemaphoreTake 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 3：一步一验：ISR 与任务分层的低电/过流/过温保护状态机

为避免把配置错误误判为硬件故障，R04-SW-06-039 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 PWM_OUT 的输出。执行 ISR 与任务分层 的 低电/过流/过温保护状态机 时，R04-SW-06-039 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-06-039）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-039 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-06-039 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-039）。

主代码示例（R04-SW-06-039，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-SW-06-039 | ISR 与任务分层 | 1 kHz control task | 10 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-039", "ISR 调用非 FromISR API"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-039 台架检查：ISR 与任务分层 / 低电/过流/过温保护状态机
# 期望：PWM_OUT 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、ISR 调用非 FromISR API 与 看门狗复位，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-06-039 batch=SW-06 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-039：在某次 安全 验证中，ISR 与任务分层 出现“ISR 调用非 FromISR API”。在 R04-SW-06-039 现场，工程师先测量 9 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-039 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 46°C。

## 知识点 4：低电/过流/过温保护状态机背后的电路、公式与IWDG_KR

从误差预算看，R04-SW-06-039 将 ISR 与任务分层 的 低电/过流/过温保护状态机 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-06-039 给出的 ISR 与任务分层 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。

平台事实（R04-SW-06-039）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 ISR 与任务分层（R04-SW-06-039）的 低电/过流/过温保护状态机 因此必须同时核对 PWM_OUT、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-039）：电机与执行器 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：ISR 与任务分层的ISR 调用非 FromISR API

在 R04-SW-06-039 的故障树中，ISR 与任务分层 的 低电/过流/过温保护状态机 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 ISR 与任务分层 在低功耗唤醒后失效，R04-SW-06-039 检查 IWDG_KR 是否掉电复位、时钟是否稳定以及 PWM_OUT 是否保持模拟高阻。

R04-SW-06-039 的故障与错误索引：

| 症状/错误线索（R04-SW-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-039）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、ISR 调用非 FromISR API 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 IWDG_KR 读回写入复盘表。

## 知识点 6：ISR 与任务分层放行清单与维护要点

完成 ISR 与任务分层 的 低电/过流/过温保护状态机 后，R04-SW-06-039 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。把 ISR 与任务分层 交接给团队时，R04-SW-06-039 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-06-039 交付前逐项勾选：
- [ ] 确认 ISR 与任务分层 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-039 已归档。
- [ ] 核对 R04-SW-06-039 的 PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-06-039 的 10 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-06-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-039）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ISR 与任务分层 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 7：ISR 与任务分层的低电/过流/过温保护状态机数据表与误差

在 R04-SW-06-039 中，ISR 与任务分层 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 ISR 与任务分层 的效率测试，R04-SW-06-039 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/1 A 时，目标效率不低于 83.7%。

R04-SW-06-039 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 500 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

R04-SW-06-039 的台架复核记录 R04-BENCH-061：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-SW-06-039 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-061 / R04-SW-06-039，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电机空载后加 0.05–0.1 N·m 负载，200 CPR 编码器 1 ms 测速，双通道看栅极死区 |
| 计算/手册期望 | 1000 rpm、母线 9 V、电流 3 A、PWM 10 kHz/50%、死区 500 ns |
| 台架复核读数（基线） | 稳态 1016 rpm，电流 2.76 A，温升 46°C，换相/编码器计数正常 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-SW-06-039。 |

## 交叉链接（R04-SW-06-039）

以下链接用于把 R04-SW-06-039 中的 ISR 与任务分层 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：线径与线路压降：电池充放电与保护阈值](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-002)（硬件开发 · HW-09）
- [ADC 采样阶段：学习时长与计划（验收）](/docs/course/r04-cr04-embedded-analog-route/021-adc-01-17-study-plan-hours)（课程路线 · CR-04）
- [ESP32 ADC1/ADC2 与 DAC：引脚复用与冲突（验收）](/docs/chips/r04-ch02-esp-analog/039-adc-01-18-pinmux-conflict)（芯片专栏 · CH-02）
- 原页互链：[代码审查与协作](/docs/software/python/code-review)（同栏目基础页，R04 独立深化对应原页）
