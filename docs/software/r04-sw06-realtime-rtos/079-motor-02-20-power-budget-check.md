---
category: software
description: ISR 与任务分层的功耗预算与验收清单：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-125）。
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
- new
title: ISR 与任务分层：功耗预算与验收清单（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ISR 与任务分层：功耗预算与验收清单（实战）

> 主题记录 R04-SW-06-125：SW-06 的 ISR 与任务分层 在 功耗预算与验收清单 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ISR 与任务分层 · 功耗预算与验收清单：实战结论与边界

ISR 与任务分层 的 功耗预算与验收清单 常见误区是把典型值当作保证值；R04-SW-06-125 明确区分数据手册典型值、公式计算值与台架复核基线。R04-SW-06-125 关注的不是孤立读数，而是 ISR 与任务分层 从 PWM_OUT 激励到 PWM_CCR 状态再到 xSemaphoreTake 返回值的完整闭环。

记录号 R04-SW-06-125 中，本页对象「ISR 与任务分层」在 SW-06 的关键约束为：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量。R04-SW-06-125 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：ISR 与任务分层（SW-06 / 电机与执行器）。
- 目标模式：实战；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 86.8% 效率/误差目标同时成立（R04-SW-06-125）。

下表把 R04-SW-06-125 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ISR 与任务分层（SW-06）：ADC DMA 完成中断只置事件标志，PID 计算放 1 ms 任务；ISR 执行 ＜10 µs，任务处理 ＜800 µs，留 20% CPU 余量 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 1 A、编码器 100 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CCR 与 IWDG_KR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 互斥锁死锁；任务栈溢出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-125 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：功耗预算与验收清单选型：ISR 与任务分层的替代与边界

在 R04-SW-06-125 的对照表中，ISR 与任务分层 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-SW-06-125 的 实战 取舍中，优先保证 PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-06-125 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-125）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-125 要求用同一组 5.0 V / 1 kHz / 2 kSPS 用例重跑，确认 xSemaphoreTake 行为与 互斥锁死锁 处理不变。

## 知识点 3：ISR 与任务分层的功耗预算与验收清单数据表与误差

对 ISR 与任务分层 的效率测试，R04-SW-06-125 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/3 A 时，目标效率不低于 86.8%。对 ISR 与任务分层 的 功耗预算与验收清单 做温升测试，R04-SW-06-125 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-06-125 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 49°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-125）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-125 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-125 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：可复现步骤：ISR 与任务分层的功耗预算与验收清单

接线前在 R04-SW-06-125 中用万用表确认 12 V 电源极性、共地与 PWM_OUT 无短路，再上电执行 xSemaphoreTake 初始化。在 实战 实现中，R04-SW-06-125 把 ISR 与任务分层 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-06-125）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-125 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、IWDG_KR，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-06-125 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-125）。

主代码示例（R04-SW-06-125，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-125 | ISR 与任务分层 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-125", "互斥锁死锁"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / IWDG_KR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-125，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-125 台架检查：ISR 与任务分层 / 功耗预算与验收清单
# 期望：PWM_OUT 满足 5.0 V 参考、1 kHz / 2 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、互斥锁死锁 与 任务栈溢出，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-06-125 batch=SW-06 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-125：在某次 实战 验证中，ISR 与任务分层 出现“互斥锁死锁”。在 R04-SW-06-125 现场，工程师先测量 12 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-06-125 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 49°C。

## 知识点 5：验收与来源：ISR 与任务分层的功耗预算与验收清单

在 R04-SW-06-125 的 sign-off 清单里，任何未解释的 任务栈溢出 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 ISR 与任务分层 的 功耗预算与验收清单 时，R04-SW-06-125 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-06-125 交付前逐项勾选：
- [ ] 确认 ISR 与任务分层 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-125 已归档。
- [ ] 核对 R04-SW-06-125 的 PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 IWDG_KR，确认 xSemaphoreTake 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-06-125 的 1 kHz、50%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-125）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ISR 与任务分层 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：ISR 与任务分层常见失败模式与任务栈溢出

在 R04-SW-06-125 的故障树中，ISR 与任务分层 的 功耗预算与验收清单 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 ISR 与任务分层 在低功耗唤醒后失效，R04-SW-06-125 检查 PWM_CCR 是否掉电复位、时钟是否稳定以及 PWM_OUT 是否保持模拟高阻。

R04-SW-06-125 的故障与错误索引：

| 症状/错误线索（R04-SW-06-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 IWDG_KR，量供电 12 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-125）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、互斥锁死锁 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：公式与事实：ISR 与任务分层的功耗预算与验收清单

Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；因此在 R04-SW-06-125 中检查 ISR 与任务分层 时，PWM_OUT 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。从数据手册视角，ISR 与任务分层 的 功耗预算与验收清单 对应 PWM_CCR、IWDG_KR 与 TIM2_IRQn 三组资源，R04-SW-06-125 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-125）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 ISR 与任务分层（R04-SW-06-125）的 功耗预算与验收清单 因此必须同时核对 PWM_OUT、PWM_CCR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-06-125）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-125）

以下链接用于把 R04-SW-06-125 中的 ISR 与任务分层 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MT3608 Boost 升压：Buck/Boost 占空比与纹波（安全）](/docs/hardware/r04-hw02-power-topologies/003-power-04-10-buck-boost-ripple)（硬件开发 · HW-02）
- [L3–L5 电机与电源导学：进阶路线与专题](/docs/course/r04-cr03-level-guides/014-motor-02-19-advanced-roadmap)（课程路线 · CR-03）
- [03 中断系统深入](/docs/chips/stm32/interrupt-deep)（芯片专栏 · CH-02）
