---
category: software
description: 过流/过温保护上报的跨平台移植与抽象层：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-096）。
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
- platform/rtos
- new
title: 过流/过温保护上报：跨平台移植与抽象层（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 过流/过温保护上报：跨平台移植与抽象层（量产）

> 本页速览：围绕 **过流/过温保护上报** 的 **跨平台移植与抽象层**，以记录号 R04-SW-08-096 固定 SW-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：过流/过温保护上报的量产结论与跨平台移植与抽象层前提

在 R04-SW-08-096 的 量产 记录里，过流/过温保护上报 的 跨平台移植与抽象层 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-SW-08-096 关注的不是孤立读数，而是 过流/过温保护上报 从 PWM_OUT 激励到 PWM_CCR 状态再到 xSemaphoreTake 返回值的完整闭环。

记录号 R04-SW-08-096 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-096 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：量产；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 84.8% 效率/误差目标同时成立（R04-SW-08-096）。

下表把 R04-SW-08-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 队列满丢帧；ISR 调用非 FromISR API |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.2% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-096 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：过流/过温保护上报的量产实现与代码

在 量产 实现中，R04-SW-08-096 把 过流/过温保护上报 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 xSemaphoreTake 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-08-096）。

可复现步骤（R04-SW-08-096）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-096 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-096 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-096）。

主代码示例（R04-SW-08-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-096 | 过流/过温保护上报 | 1 kHz control task | 10 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1500.0f, rpm);
        pwm_set_duty(duty); /* 70% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-096", "队列满丢帧"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-096，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-096 台架检查：过流/过温保护上报 / 跨平台移植与抽象层
# 期望：PWM_OUT 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、队列满丢帧 与 ISR 调用非 FromISR API，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-08-096 batch=SW-08 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-096：在某次 量产 验证中，过流/过温保护上报 出现“队列满丢帧”。在 R04-SW-08-096 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-08-096 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 20°C。

## 知识点 3：过流/过温保护上报验收清单与归档

在 R04-SW-08-096 的 sign-off 清单里，任何未解释的 ISR 调用非 FromISR API 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-SW-08-096 在文档中写明 PWM_CCR 的敏感位、PWM_OUT 的复用冲突与 队列满丢帧 的恢复步骤，避免误改。

R04-SW-08-096 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-096 已归档。
- [ ] 核对 R04-SW-08-096 的 PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-08-096 的 10 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-08-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-096）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：跨平台移植与抽象层背后的电路、公式与PWM_CCR

从误差预算看，R04-SW-08-096 将 过流/过温保护上报 的 跨平台移植与抽象层 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-08-096 用公式把 过流/过温保护上报 的 跨平台移植与抽象层 落到数值：输入 5 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/5，实际需补偿压降与死区。

平台事实（R04-SW-08-096）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 过流/过温保护上报（R04-SW-08-096）的 跨平台移植与抽象层 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-096）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：过流/过温保护上报故障树与跨平台移植与抽象层错误码

在 R04-SW-08-096 的故障树中，过流/过温保护上报 的 跨平台移植与抽象层 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 过流/过温保护上报 做边界注入，R04-SW-08-096 覆盖断线、短路、过压、欠压、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-08-096 的故障与错误索引：

| 症状/错误线索（R04-SW-08-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-096）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、队列满丢帧 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 6：对照与取舍：过流/过温保护上报的跨平台移植与抽象层

从物料与维护角度，R04-SW-08-096 建议把 过流/过温保护上报 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 过流/过温保护上报 的 跨平台移植与抽象层 与其他方案对照时，R04-SW-08-096 比较 PWM_CCR、xSemaphoreTake、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-08-096 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-096）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-096 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 xSemaphoreTake 行为与 队列满丢帧 处理不变。

## 知识点 7：过流/过温保护上报的跨平台移植与抽象层：期望值、容差与实测位

在 R04-SW-08-096 中，过流/过温保护上报 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 过流/过温保护上报 的 跨平台移植与抽象层 时，R04-SW-08-096 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-08-096 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 队列满丢帧 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-096）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-096 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-096 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-08-096）

以下链接用于把 R04-SW-08-096 中的 过流/过温保护上报 与 跨平台移植与抽象层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：超级电容备份：测试设计与验收（实战）](/docs/hardware/hw-03-deepen/037-shenhua-obj18-asp21)（硬件开发 · HW-03）
- [故障报告与复盘：数据采集与标定（实战）](/docs/course/r04-cr09-project-troubleshoot-route/011-adc-05-07-acquire-calibrate)（课程路线 · CR-09）
- [深化：8051 定时器与串口：工具链与SDK生态（复盘）](/docs/chips/ch-05-deepen/001-shenhua-obj15-asp18)（芯片专栏 · CH-05）
