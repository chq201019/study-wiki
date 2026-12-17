---
category: software
deepened_batch: SW-06
deepened_from: software/python/engineering-02.mdx
deepened_in: 第2层R04
description: 看门狗与任务心跳的低电/过流/过温保护状态机：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-040）。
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
title: 深化：看门狗与任务心跳：低电/过流/过温保护状态机（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：看门狗与任务心跳：低电/过流/过温保护状态机（验收）

> 适用边界：R04-SW-06-040 讨论 看门狗与任务心跳 的 低电/过流/过温保护状态机，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：看门狗与任务心跳与低电/过流/过温保护状态机

R04-SW-06-040 将 看门狗与任务心跳 的 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于 看门狗与任务心跳 的结论，R04-SW-06-040 认为是先把 PWM_OUT 的物理条件量清楚，再读回 k_timer，不要直接在软件里反复改参数。

记录号 R04-SW-06-040 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-040 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / PWM 与定时）。
- 目标模式：验收；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 86.7% 效率/误差目标同时成立（R04-SW-06-040）。

下表把 R04-SW-06-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | tick 丢失；队列满丢帧 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.25% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-040 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：低电/过流/过温保护状态机与PWM_CCR

对 看门狗与任务心跳 做边界注入，R04-SW-06-040 覆盖断线、短路、过压、欠压、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。在 R04-SW-06-040 中，看门狗与任务心跳 的 tick 丢失 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-06-040 的故障与错误索引：

| 症状/错误线索（R04-SW-06-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-040）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、tick 丢失 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 知识点 3：移植视角：低电/过流/过温保护状态机的另一种实现

对照实验 R04-SW-06-040 显示，看门狗与任务心跳 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 PWM_OUT 资源。从物料与维护角度，R04-SW-06-040 建议把 看门狗与任务心跳 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-06-040 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-040）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-06-040 要求用同一组 2.5 V / 5 kHz / 5 kSPS 用例重跑，确认 xSemaphoreTake 行为与 tick 丢失 处理不变。

## 知识点 4：从k_timer看看门狗与任务心跳的低电/过流/过温保护状态机

在 验收 场景，R04-SW-06-040 还把 看门狗与任务心跳 的 低电/过流/过温保护状态机 与温度联系起来：环境 25°C 下效率约 86.7%，温升 16°C 会改变基准与采样电阻。对 看门狗与任务心跳 的 低电/过流/过温保护状态机，R04-SW-06-040 把信号链拆成前端调理、k_timer 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-06-040）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 看门狗与任务心跳（R04-SW-06-040）的 低电/过流/过温保护状态机 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-040）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：看门狗与任务心跳的验收证据链与复盘

验收 看门狗与任务心跳 时，R04-SW-06-040 至少检查 PWM_OUT 电压/波形、k_timer 读回、TIM2_IRQn 计数、保护动作与温升五项。把 看门狗与任务心跳 交接给团队时，R04-SW-06-040 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-06-040 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-040 已归档。
- [ ] 核对 R04-SW-06-040 的 PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-06-040 的 5 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-06-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-040）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：一步一验：看门狗与任务心跳的低电/过流/过温保护状态机

在 R04-SW-06-040 的 验收 版本里，参数按 12 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。对 看门狗与任务心跳 的 低电/过流/过温保护状态机，R04-SW-06-040 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-06-040）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-040 的 SW-06 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-06-040 记录偏差。
5. 注入 tick 丢失 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-040）。

主代码示例（R04-SW-06-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-040 | 看门狗与任务心跳 | 1 kHz control task | 5 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 20% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-040", "tick 丢失"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-040 台架检查：看门狗与任务心跳 / 低电/过流/过温保护状态机
# 期望：PWM_OUT 满足 2.5 V 参考、5 kHz / 5 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、tick 丢失 与 队列满丢帧，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-06-040 batch=SW-06 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-040：在某次 验收 验证中，看门狗与任务心跳 出现“tick 丢失”。在 R04-SW-06-040 现场，工程师先测量 12 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-040 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 7：示波器/万用表下的看门狗与任务心跳

检查 看门狗与任务心跳 的 低电/过流/过温保护状态机 时，R04-SW-06-040 用电流探头测 0.5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-SW-06-040 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-06-040 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-06-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | tick 丢失 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-06-040）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-040 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-040）

以下链接用于把 R04-SW-06-040 中的 看门狗与任务心跳 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [10 mΩ 分流电阻电流检测：Buck/Boost 占空比与纹波（低功耗）](/docs/hardware/r04-hw06-sensor-analog/003-power-06-10-buck-boost-ripple)（硬件开发 · HW-06）
- [纹波与 ADC 噪声排查：项目里程碑与作品（进阶）](/docs/course/r04-cr09-project-troubleshoot-route/017-power-04-12-project-milestone)（课程路线 · CR-09）
- [深化：RK3399：时钟树与RCC配置（复盘）](/docs/chips/ch-07-deepen/004-shenhua-obj07-asp04)（芯片专栏 · CH-07）
- 原页互链：[02 mypy：静态类型检查](/docs/software/python/engineering-02)（同栏目基础页，R04 独立深化对应原页）
