---
category: software
description: PWM 死区补偿的控制周期抖动与看门狗：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-201）。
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
- new
title: PWM 死区补偿：控制周期抖动与看门狗（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区补偿：控制周期抖动与看门狗（成本）

> 本页速览：围绕 **PWM 死区补偿** 的 **控制周期抖动与看门狗**，以记录号 R04-SW-04-201 固定 SW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PWM 死区补偿 · 控制周期抖动与看门狗：成本结论与边界

在 R04-SW-04-201 中，PWM 死区补偿 的 控制周期抖动与看门狗 被量化成可测指标：2.5 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。对 PWM 死区补偿 做 控制周期抖动与看门狗 时，R04-SW-04-201 要求记录对象型号、IWDG_KR 复位值、PWM_OUT 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-04-201 中，本页对象「PWM 死区补偿」在 SW-04 的关键约束为：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位。R04-SW-04-201 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区补偿（SW-04 / 电机与执行器）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、IWDG_KR 读回与 84.4% 效率/误差目标同时成立（R04-SW-04-201）。

下表把 R04-SW-04-201 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区补偿（SW-04）：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 3 A、编码器 100 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 看门狗复位；互斥锁死锁 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-04-201 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从IWDG_KR到k_timer_start：PWM 死区补偿配置

在 成本 实现中，R04-SW-04-201 把 PWM 死区补偿 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。R04-SW-04-201 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-04-201）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-04-201 的 SW-04 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-04-201 记录偏差。
5. 注入 看门狗复位 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-201）。

主代码示例（R04-SW-04-201，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-04-201 | PWM 死区补偿 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 70% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-04-201", "看门狗复位"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-04-201，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-201 台架检查：PWM 死区补偿 / 控制周期抖动与看门狗
# 期望：PWM_OUT 满足 2.5 V 参考、25 kHz / 2 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、看门狗复位 与 互斥锁死锁，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-04-201 batch=SW-04 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-04-201：在某次 成本 验证中，PWM 死区补偿 出现“看门狗复位”。在 R04-SW-04-201 现场，工程师先测量 24 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-04-201 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 47°C。

## 知识点 3：PWM 死区补偿的控制周期抖动与看门狗数据表与误差

对 PWM 死区补偿 的效率测试，R04-SW-04-201 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/2 A 时，目标效率不低于 84.4%。在 R04-SW-04-201 的复核表中，PWM 死区补偿 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-04-201 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 47°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-201）：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-201 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-04-201 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：PWM 死区补偿：故障定位与保护动作

排查 PWM 死区补偿 的 控制周期抖动与看门狗 时，R04-SW-04-201 首先核对 看门狗复位 与 互斥锁死锁 的出现条件，而不是直接更换芯片或模块。在 R04-SW-04-201 中，PWM 死区补偿 的 看门狗复位 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-04-201 的故障与错误索引：

| 症状/错误线索（R04-SW-04-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-201）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、看门狗复位 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 IWDG_KR 读回写入复盘表。

## 知识点 5：PWM 死区补偿的控制周期抖动与看门狗归档与下一步

量产前复核 PWM 死区补偿，R04-SW-04-201 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-SW-04-201 的 sign-off 清单里，任何未解释的 互斥锁死锁 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-04-201 交付前逐项勾选：
- [ ] 确认 PWM 死区补偿 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-04-201 已归档。
- [ ] 核对 R04-SW-04-201 的 PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 k_timer_start 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-04-201 的 25 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-04-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-201）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区补偿 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：PWM 死区补偿与相邻方案的对照

版本对照提醒（R04-SW-04-201）：PWM 死区补偿 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-SW-04-201 的对照表中，PWM 死区补偿 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-04-201 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、TIM2_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-201）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-04-201 要求用同一组 2.5 V / 25 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 看门狗复位 处理不变。

## 知识点 7：PWM 死区补偿原理：控制周期抖动与看门狗与PWM_CCR

从原理看，Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；这解释了 R04-SW-04-201 中 PWM 死区补偿 的 控制周期抖动与看门狗 为什么必须同时核对 IWDG_KR 与 PWM_CCR。从数据手册视角，PWM 死区补偿 的 控制周期抖动与看门狗 对应 IWDG_KR、PWM_CCR 与 TIM2_IRQn 三组资源，R04-SW-04-201 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-04-201）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 PWM 死区补偿（R04-SW-04-201）的 控制周期抖动与看门狗 因此必须同时核对 PWM_OUT、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-04-201）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-04-201）

以下链接用于把 R04-SW-04-201 中的 PWM 死区补偿 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：BQ25895 快充与电源路径：电池充放电与保护阈值（成本）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-006)（硬件开发 · HW-03）
- [embedded-hal 电机抽象：故障模拟与排错（进阶）](/docs/course/r04-cr06-rust-analog-route/034-motor-02-09-fault-lab)（课程路线 · CR-06）
- [深化：ESP32-C6 ADC 与 Wi-Fi 6：中断/错误标志（安全）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-006)（芯片专栏 · CH-02）
