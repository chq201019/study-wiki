---
category: software
description: 过流/过温保护上报的自动标定与 CI 回归：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-128）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rtos
- new
title: 过流/过温保护上报：自动标定与 CI 回归（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 过流/过温保护上报：自动标定与 CI 回归（边界与异常）

> 本页速览：围绕 **过流/过温保护上报** 的 **自动标定与 CI 回归**，以记录号 R04-SW-08-128 固定 SW-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：过流/过温保护上报：边界与异常场景下的自动标定与 CI 回归结论

如果只保留一条关于 过流/过温保护上报 的结论，R04-SW-08-128 认为是先把 PWM_OUT 的物理条件量清楚，再读回 k_timer，不要直接在软件里反复改参数。开始 过流/过温保护上报 的 自动标定与 CI 回归 之前，R04-SW-08-128 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-08-128 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-128 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 86.9% 效率/误差目标同时成立（R04-SW-08-128）。

下表把 R04-SW-08-128 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 互斥锁死锁；队列满丢帧 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 0.4% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-128 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：过流/过温保护上报的自动标定与 CI 回归

在 R04-SW-08-128 中比较 过流/过温保护上报 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-SW-08-128）：过流/过温保护上报 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-08-128 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-128） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-128）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-128 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 xSemaphoreTake 行为与 互斥锁死锁 处理不变。

## 知识点 3：过流/过温保护上报的边界与异常台架与判据

在 R04-SW-08-128 的复核表中，过流/过温保护上报 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-08-128 的台架记录中，过流/过温保护上报 的 自动标定与 CI 回归 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-08-128 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-128） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 互斥锁死锁 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-128）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-128 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-128 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：过流/过温保护上报故障树与自动标定与 CI 回归错误码

在 R04-SW-08-128 中，过流/过温保护上报 的 互斥锁死锁 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 过流/过温保护上报 的 自动标定与 CI 回归 时，R04-SW-08-128 首先核对 互斥锁死锁 与 队列满丢帧 的出现条件，而不是直接更换芯片或模块。

R04-SW-08-128 的故障与错误索引：

| 症状/错误线索（R04-SW-08-128） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-128）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、互斥锁死锁 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 知识点 5：过流/过温保护上报接线、配置与代码

R04-SW-08-128 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 过流/过温保护上报 的 自动标定与 CI 回归 时，R04-SW-08-128 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-08-128）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-128 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-128 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-128）。

主代码示例（R04-SW-08-128，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-128 | 过流/过温保护上报 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 80% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-128", "互斥锁死锁"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-128，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-128 台架检查：过流/过温保护上报 / 自动标定与 CI 回归
# 期望：PWM_OUT 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、互斥锁死锁 与 队列满丢帧，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-08-128 batch=SW-08 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-128：在某次 边界与异常 验证中，过流/过温保护上报 出现“互斥锁死锁”。在 R04-SW-08-128 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-128 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 52°C。

## 知识点 6：交付前检查：过流/过温保护上报的自动标定与 CI 回归

最后检查 过流/过温保护上报 的跨栏目链接与资料来源，R04-SW-08-128 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-SW-08-128 的最终归档中，过流/过温保护上报 的 自动标定与 CI 回归 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-08-128 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-128 已归档。
- [ ] 核对 R04-SW-08-128 的 PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-08-128 的 20 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-08-128 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-128）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从k_timer看过流/过温保护上报的自动标定与 CI 回归

从误差预算看，R04-SW-08-128 将 过流/过温保护上报 的 自动标定与 CI 回归 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 过流/过温保护上报 的 自动标定与 CI 回归，R04-SW-08-128 把信号链拆成前端调理、k_timer 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-08-128）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 过流/过温保护上报（R04-SW-08-128）的 自动标定与 CI 回归 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-08-128）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-08-128）

以下链接用于把 R04-SW-08-128 中的 过流/过温保护上报 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U 最小系统板模拟口：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw01-analog-pinouts/135-motor-06-17-gate-freewheel)（硬件开发 · HW-01）
- [深化：L0 点亮与串口调试：测量仪器与台架（成本）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-081)（课程路线 · CR-01）
- [深化：STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）
