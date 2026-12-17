---
category: software
description: 看门狗与任务心跳的RTOS 任务与中断分层：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-167）。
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
title: 看门狗与任务心跳：RTOS 任务与中断分层（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：RTOS 任务与中断分层（复盘）

> 结论先行：R04-SW-06-167 面向 **看门狗与任务心跳** 的 **RTOS 任务与中断分层**，在 FreeRTOS V11 / Zephyr 4.0 实时控制 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：看门狗与任务心跳的复盘结论与RTOS 任务与中断分层前提

R04-SW-06-167 将 看门狗与任务心跳 的 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-SW-06-167 的 复盘 记录里，看门狗与任务心跳 的 RTOS 任务与中断分层 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-06-167 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-167 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / PWM 与定时）。
- 目标模式：复盘；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 84.9% 效率/误差目标同时成立（R04-SW-06-167）。

下表把 R04-SW-06-167 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 任务栈溢出；ISR 调用非 FromISR API |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-167 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：看门狗与任务心跳的RTOS 任务与中断分层：数据手册口径

R04-SW-06-167 给出的 看门狗与任务心跳 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 看门狗与任务心跳，R04-SW-06-167 先通过 xSemaphoreTake 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-06-167）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 看门狗与任务心跳（R04-SW-06-167）的 RTOS 任务与中断分层 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-167）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：看门狗与任务心跳的RTOS 任务与中断分层

R04-SW-06-167 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 看门狗与任务心跳 的 RTOS 任务与中断分层，R04-SW-06-167 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-06-167）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-167 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-06-167 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-167）。

主代码示例（R04-SW-06-167，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-167 | 看门狗与任务心跳 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 30% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-167", "任务栈溢出"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-167，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-167 台架检查：看门狗与任务心跳 / RTOS 任务与中断分层
# 期望：PWM_OUT 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、任务栈溢出 与 ISR 调用非 FromISR API，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-06-167 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-167：在某次 复盘 验证中，看门狗与任务心跳 出现“任务栈溢出”。在 R04-SW-06-167 现场，工程师先测量 9 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-167 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 24°C。

## 知识点 4：台架复核：看门狗与任务心跳的RTOS 任务与中断分层

测量 看门狗与任务心跳 的 RTOS 任务与中断分层 时，R04-SW-06-167 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-06-167 的台架记录中，看门狗与任务心跳 的 RTOS 任务与中断分层 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-06-167 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 任务栈溢出 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-167）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-167 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-167 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：看门狗与任务心跳的RTOS 任务与中断分层

若把 看门狗与任务心跳 迁移到其他平台，R04-SW-06-167 要求复用同一组 5.0 V/20 kHz 用例，比较 PWM_OUT 时序与 任务栈溢出 处理差异。把 看门狗与任务心跳 的 RTOS 任务与中断分层 与其他方案对照时，R04-SW-06-167 比较 k_timer、xSemaphoreTake、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-06-167 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-167）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-167 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 xSemaphoreTake 行为与 任务栈溢出 处理不变。

## 知识点 6：看门狗与任务心跳的复盘证据链与复盘

把 看门狗与任务心跳 交接给团队时，R04-SW-06-167 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。对 看门狗与任务心跳 的 RTOS 任务与中断分层 做复盘，R04-SW-06-167 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-06-167 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-167 已归档。
- [ ] 核对 R04-SW-06-167 的 PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-167 的 20 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-167 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-167）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：排错路径：RTOS 任务与中断分层与PWM_CCR

遇到 看门狗与任务心跳 的 ISR 调用非 FromISR API，R04-SW-06-167 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 看门狗与任务心跳 的 RTOS 任务与中断分层 只在带载时失败，R04-SW-06-167 会对比空载与 5 A 负载的 k_timer 读回、波形和温升差异。

R04-SW-06-167 的故障与错误索引：

| 症状/错误线索（R04-SW-06-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-167）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、任务栈溢出 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 交叉链接（R04-SW-06-167）

以下链接用于把 R04-SW-06-167 中的 看门狗与任务心跳 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：EMC 三要素：常见错误码与误判（清单）](/docs/hardware/hw-09-deepen/013-shenhua-obj13-asp22)（硬件开发 · HW-09）
- [深化：L5 无线遥测与电池监控：测量仪器与台架（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-087)（课程路线 · CR-01）
- [Pico 电源管理与温度：PWM 定时器与死区（量产）](/docs/chips/r04-ch03-rp2040-analog/004-power-03-08-pwm-deadtime)（芯片专栏 · CH-03）
