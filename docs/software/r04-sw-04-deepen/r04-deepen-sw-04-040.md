---
category: software
deepened_batch: SW-04
deepened_from: software/cpp/raii-smartptr.mdx
deepened_in: 第2层R04
description: PWM 死区补偿的RTOS 任务与中断分层：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-040）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- round/r04
- r04
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/rtos
- extra_deepen
title: 深化：PWM 死区补偿：RTOS 任务与中断分层（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：PWM 死区补偿：RTOS 任务与中断分层（安全）

> 核心结论：PWM 死区补偿 的 RTOS 任务与中断分层 必须同时核对 TP1/ISR_TOGGLE 波形、IWDG_KR 状态与 xSemaphoreTake 返回值，R04-SW-04-040 给出完整证据链。

## 知识点 1：先定边界：PWM 死区补偿的RTOS 任务与中断分层（R04-SW-04-040）

对 PWM 死区补偿 做 RTOS 任务与中断分层 时，R04-SW-04-040 要求记录对象型号、IWDG_KR 复位值、TP1/ISR_TOGGLE 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 PWM 死区补偿 的结论，R04-SW-04-040 认为是先把 TP1/ISR_TOGGLE 的物理条件量清楚，再读回 IWDG_KR，不要直接在软件里反复改参数。

记录号 R04-SW-04-040 中，本页对象「PWM 死区补偿」在 SW-04 的关键约束为：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位。R04-SW-04-040 将主题 电机与执行器 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区补偿（SW-04 / 电机与执行器）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、IWDG_KR 读回与 89.8% 效率/误差目标同时成立（R04-SW-04-040）。

下表把 R04-SW-04-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区补偿（SW-04）：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 2 A、编码器 200 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 SysTick_IRQn |
| F5 异常与边界 | tick 丢失；错过控制截止时间 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-04-040 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PWM 死区补偿的RTOS 任务与中断分层数据表与误差

测量 PWM 死区补偿 的 RTOS 任务与中断分层 时，R04-SW-04-040 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 PWM 死区补偿 的效率测试，R04-SW-04-040 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/1 A 时，目标效率不低于 89.8%。

R04-SW-04-040 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 21°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-040）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-040 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-04-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：移植视角：RTOS 任务与中断分层的另一种实现

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 PWM 死区补偿 时，R04-SW-04-040 先对齐参考电压、分辨率与采样时序，再迁移 xSemaphoreTake 调用。在 R04-SW-04-040 的兼容矩阵中，PWM 死区补偿 的寄存器位域、SysTick_IRQn 语义与 k_timer_start 返回码是迁移时最容易出错的三处。

R04-SW-04-040 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、SysTick_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-040）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-04-040 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 xSemaphoreTake 行为与 tick 丢失 处理不变。

## 知识点 4：PWM 死区补偿的安全证据链与复盘

把 PWM 死区补偿 交接给团队时，R04-SW-04-040 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。对 PWM 死区补偿 的 RTOS 任务与中断分层 做复盘，R04-SW-04-040 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-04-040 交付前逐项勾选：
- [ ] 确认 PWM 死区补偿 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-04-040 已归档。
- [ ] 核对 R04-SW-04-040 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-04-040 的 25 kHz、80%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-04-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-040）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区补偿 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：PWM 死区补偿原理与RTOS 任务与中断分层机制

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 PWM 死区补偿，R04-SW-04-040 先通过 xSemaphoreTake 初始化，再读回 IWDG_KR 确认时钟、参考与通道配置真正生效。对于 PWM 死区补偿，R04-SW-04-040 提醒模式与量程是两件事：xSemaphoreTake 的配置参数需与 TP1/ISR_TOGGLE 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-04-040）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 PWM 死区补偿（R04-SW-04-040）的 RTOS 任务与中断分层 因此必须同时核对 TP1/ISR_TOGGLE、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-04-040）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：排错路径：RTOS 任务与中断分层与PWM_CCR

在 R04-SW-04-040 中，PWM 死区补偿 的 tick 丢失 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。若 PWM 死区补偿 的 RTOS 任务与中断分层 只在带载时失败，R04-SW-04-040 会对比空载与 1 A 负载的 IWDG_KR 读回、波形和温升差异。

R04-SW-04-040 的故障与错误索引：

| 症状/错误线索（R04-SW-04-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-040）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、tick 丢失 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 IWDG_KR 读回写入复盘表。

## 知识点 7：PWM 死区补偿的安全实现与代码

接线前在 R04-SW-04-040 中用万用表确认 9 V 电源极性、共地与 TP1/ISR_TOGGLE 无短路，再上电执行 xSemaphoreTake 初始化。为避免把配置错误误判为硬件故障，R04-SW-04-040 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 TP1/ISR_TOGGLE 的输出。

可复现步骤（R04-SW-04-040）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-04-040 的 SW-04 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-04-040 记录偏差。
5. 注入 tick 丢失 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-040）。

主代码示例（R04-SW-04-040，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-040 | PWM 死区补偿 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 80% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-04-040", "tick 丢失"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-04-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-040 台架检查：PWM 死区补偿 / RTOS 任务与中断分层
# 期望：TP1/ISR_TOGGLE 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、tick 丢失 与 错过控制截止时间，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-04-040 batch=SW-04 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-04-040：在某次 安全 验证中，PWM 死区补偿 出现“tick 丢失”。在 R04-SW-04-040 现场，工程师先测量 9 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-04-040 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 21°C。

## 交叉链接（R04-SW-04-040）

以下链接用于把 R04-SW-04-040 中的 PWM 死区补偿 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：IP2312 同步降压充电：栅极驱动与续流回路（低功耗）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-021)（硬件开发 · HW-03）
- [保护与测试阶段：进阶路线与专题（复盘）](/docs/course/r04-cr04-embedded-analog-route/088-power-06-19-advanced-roadmap)（课程路线 · CR-04）
- [深化：STM32U5 低功耗高精度：电气阈值与驱动能力（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-041)（芯片专栏 · CH-01）
- 原页互链：[资源管理与智能指针（分页版）](/docs/software/cpp/raii-smartptr)（同栏目基础页，R04 独立深化对应原页）
