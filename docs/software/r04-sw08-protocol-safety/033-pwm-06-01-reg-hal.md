---
category: software
description: 过流/过温保护上报的寄存器与 HAL 双实现：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-070）。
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
title: 过流/过温保护上报：寄存器与 HAL 双实现（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 过流/过温保护上报：寄存器与 HAL 双实现（对照）

> 先看结论：过流/过温保护上报 在 对照 场景下做 寄存器与 HAL 双实现，关键不是单次读数，而是 PWM_CCR、PWM_OUT 与 DMA_IRQn 三者同时可复现（R04-SW-08-070）。

## 知识点 1：先定边界：过流/过温保护上报的寄存器与 HAL 双实现（R04-SW-08-070）

R04-SW-08-070 将 过流/过温保护上报 的 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-SW-08-070 的 对照 记录里，过流/过温保护上报 的 寄存器与 HAL 双实现 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-08-070 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-070 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 92.6% 效率/误差目标同时成立（R04-SW-08-070）。

下表把 R04-SW-08-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 DMA_IRQn |
| F5 异常与边界 | 优先级反转；互斥锁死锁 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 1.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-070 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：过流/过温保护上报在速率、功耗与成本间的权衡

从物料与维护角度，R04-SW-08-070 建议把 过流/过温保护上报 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 过流/过温保护上报 迁移到其他平台，R04-SW-08-070 要求复用同一组 2.5 V/20 kHz 用例，比较 PWM_OUT 时序与 优先级反转 处理差异。

R04-SW-08-070 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-070）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-070 要求用同一组 2.5 V / 20 kHz / 100 kSPS 用例重跑，确认 xSemaphoreTake 行为与 优先级反转 处理不变。

## 知识点 3：过流/过温保护上报原理与寄存器与 HAL 双实现机制

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 过流/过温保护上报，R04-SW-08-070 先通过 xSemaphoreTake 初始化，再读回 PWM_CCR 确认时钟、参考与通道配置真正生效。R04-SW-08-070 给出的 过流/过温保护上报 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。

平台事实（R04-SW-08-070）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 过流/过温保护上报（R04-SW-08-070）的 寄存器与 HAL 双实现 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-070）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：示波器/万用表下的过流/过温保护上报

对 过流/过温保护上报 的 寄存器与 HAL 双实现 做拉偏测试，R04-SW-08-070 把输入电压调到 9 V 的 ±10%，观察 PWM_OUT 与 1.8 V 输出是否仍在容差内。在 R04-SW-08-070 中，过流/过温保护上报 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-08-070 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 优先级反转 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-070）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-070 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：过流/过温保护上报放行清单与维护要点

如果 过流/过温保护上报 涉及电池或电机，R04-SW-08-070 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 过流/过温保护上报 时，R04-SW-08-070 至少检查 PWM_OUT 电压/波形、PWM_CCR 读回、DMA_IRQn 计数、保护动作与温升五项。

R04-SW-08-070 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-070 已归档。
- [ ] 核对 R04-SW-08-070 的 PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-08-070 的 20 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-08-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-070）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从PWM_CCR到xSemaphoreTake：过流/过温保护上报配置

在 R04-SW-08-070 的复现实验中，先保持负载断开，只接 PWM_OUT 与参考地，确认 PWM_CCR 复位值后再接入功率级。执行 过流/过温保护上报 的 寄存器与 HAL 双实现 时，R04-SW-08-070 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-08-070）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-070 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-070 记录偏差。
5. 注入 优先级反转 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-070）。

主代码示例（R04-SW-08-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-070 | 过流/过温保护上报 | 1 kHz control task | 20 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1500.0f, rpm);
        pwm_set_duty(duty); /* 70% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-070", "优先级反转"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-070 台架检查：过流/过温保护上报 / 寄存器与 HAL 双实现
# 期望：PWM_OUT 满足 2.5 V 参考、20 kHz / 100 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、优先级反转 与 互斥锁死锁，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-08-070 batch=SW-08 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-070：在某次 对照 验证中，过流/过温保护上报 出现“优先级反转”。在 R04-SW-08-070 现场，工程师先测量 9 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-08-070 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 15°C。

## 知识点 7：过流/过温保护上报故障树与寄存器与 HAL 双实现错误码

如果 过流/过温保护上报 在低功耗唤醒后失效，R04-SW-08-070 检查 PWM_CCR 是否掉电复位、时钟是否稳定以及 PWM_OUT 是否保持模拟高阻。当 过流/过温保护上报 读数跳动或通信异常，R04-SW-08-070 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-SW-08-070 的故障与错误索引：

| 症状/错误线索（R04-SW-08-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 9 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-070）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、优先级反转 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 交叉链接（R04-SW-08-070）

以下链接用于把 R04-SW-08-070 中的 过流/过温保护上报 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [功率环路与开尔文源极：上电时序与软启动（排错）](/docs/hardware/r04-hw07-power-motor-protection/077-motor-09-13-power-sequencing)（硬件开发 · HW-07）
- [深化：l2 编程模型阶段：阶段测评与里程碑（对照）](/docs/course/cr-01-deepen/137-shenhua-obj03-asp29)（课程路线 · CR-01）
- [MSP430FR2355 模拟：分辨率与参考电压（排错）](/docs/chips/r04-ch05-avr-8051-msp-analog/019-adc-04-02-resolution-vref)（芯片专栏 · CH-05）
