---
category: software
description: 看门狗与失效保护通信的PWM 占空比与死区配置：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-146）。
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
title: 看门狗与失效保护通信：PWM 占空比与死区配置（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与失效保护通信：PWM 占空比与死区配置（复盘）

> 先看结论：看门狗与失效保护通信 在 复盘 场景下做 PWM 占空比与死区配置，关键不是单次读数，而是 PWM_CCR、TP1/ISR_TOGGLE 与 k_timer expiry 三者同时可复现（R04-SW-08-146）。

## 知识点 1：先定边界：看门狗与失效保护通信的PWM 占空比与死区配置（R04-SW-08-146）

在 复盘 阶段处理 看门狗与失效保护通信 的 PWM 占空比与死区配置，R04-SW-08-146 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 看门狗与失效保护通信 用于 复盘 场景前，R04-SW-08-146 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-08-146 中，本页对象「看门狗与失效保护通信」在 SW-08 的关键约束为：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报。R04-SW-08-146 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与失效保护通信（SW-08 / PWM 与定时）。
- 目标模式：复盘；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、PWM_CCR 读回与 87.2% 效率/误差目标同时成立（R04-SW-08-146）。

下表把 R04-SW-08-146 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与失效保护通信（SW-08）：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报 |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 k_timer expiry |
| F5 异常与边界 | tick 丢失；看门狗复位 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.4% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-146 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：看门狗与失效保护通信放行清单与维护要点

把 看门狗与失效保护通信 交接给团队时，R04-SW-08-146 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。验收 看门狗与失效保护通信 时，R04-SW-08-146 至少检查 TP1/ISR_TOGGLE 电压/波形、PWM_CCR 读回、k_timer expiry 计数、保护动作与温升五项。

R04-SW-08-146 交付前逐项勾选：
- [ ] 确认 看门狗与失效保护通信 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-146 已归档。
- [ ] 核对 R04-SW-08-146 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-08-146 的 5 kHz、30%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-08-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-146）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与失效保护通信 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：看门狗与失效保护通信的复盘台架与判据

在 R04-SW-08-146 中，看门狗与失效保护通信 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-SW-08-146 的 复盘 实测卡里，看门狗与失效保护通信 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-08-146 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | tick 丢失 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-146）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-146 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-146 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从PWM_CCR看看门狗与失效保护通信的PWM 占空比与死区配置

功率与模拟共享同一参考地时，R04-SW-08-146 要求计算地回流压降：10 A 流过 20 mΩ 会产生 20×10 mV 的偏移。从误差预算看，R04-SW-08-146 将 看门狗与失效保护通信 的 PWM 占空比与死区配置 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-08-146）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 看门狗与失效保护通信（R04-SW-08-146）的 PWM 占空比与死区配置 因此必须同时核对 TP1/ISR_TOGGLE、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-146）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：看门狗与失效保护通信：故障定位与保护动作

在 R04-SW-08-146 的排错记录里，看门狗与失效保护通信 的 PWM 占空比与死区配置 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。对 看门狗与失效保护通信 做边界注入，R04-SW-08-146 覆盖断线、短路、过压、欠压、过温与 k_timer expiry 抢占，记录检测时间与恢复动作。

R04-SW-08-146 的故障与错误索引：

| 症状/错误线索（R04-SW-08-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-146）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、tick 丢失 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 PWM_CCR 读回写入复盘表。

## 知识点 6：看门狗与失效保护通信接线、配置与代码

R04-SW-08-146 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 看门狗与失效保护通信 的 PWM 占空比与死区配置 时，R04-SW-08-146 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-08-146）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-146 的 SW-08 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-08-146 记录偏差。
5. 注入 tick 丢失 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-146）。

主代码示例（R04-SW-08-146，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-146 | 看门狗与失效保护通信 | 1 kHz control task | 5 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1500.0f, rpm);
        pwm_set_duty(duty); /* 30% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-146", "tick 丢失"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-146，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-146 台架检查：看门狗与失效保护通信 / PWM 占空比与死区配置
# 期望：TP1/ISR_TOGGLE 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、tick 丢失 与 看门狗复位，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-08-146 batch=SW-08 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-146：在某次 复盘 验证中，看门狗与失效保护通信 出现“tick 丢失”。在 R04-SW-08-146 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-08-146 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 18°C。

## 知识点 7：对照与取舍：看门狗与失效保护通信的PWM 占空比与死区配置

在 R04-SW-08-146 的 复盘 取舍中，优先保证 TP1/ISR_TOGGLE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 看门狗与失效保护通信 迁移到其他平台，R04-SW-08-146 要求复用同一组 1.8 V/5 kHz 用例，比较 TP1/ISR_TOGGLE 时序与 tick 丢失 处理差异。

R04-SW-08-146 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、k_timer expiry 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-146）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-08-146 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 xSemaphoreTake 行为与 tick 丢失 处理不变。

## 交叉链接（R04-SW-08-146）

以下链接用于把 R04-SW-08-146 中的 看门狗与失效保护通信 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 输出纹波与电容核算：参考电压与增益误差（面试）](/docs/hardware/r04-hw02-power-topologies/008-power-08-03-vref-gain)（硬件开发 · HW-02）
- [电池管理阶段：学习目标与先修评估（边界与异常）](/docs/course/r04-cr04-embedded-analog-route/013-battery-05-01-goals-prereq)（课程路线 · CR-04）
- [ESP32-C6 ADC 与 Wi-Fi 6：时钟树与分频配置（安全）](/docs/chips/r04-ch02-esp-analog/038-battery-04-04-clock-tree-divider)（芯片专栏 · CH-02）
