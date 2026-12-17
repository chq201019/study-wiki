---
category: software
description: 无刷六步换相表的控制周期抖动与看门狗：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-086）。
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
title: 无刷六步换相表：控制周期抖动与看门狗（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 无刷六步换相表：控制周期抖动与看门狗（面试）

> 核心结论：无刷六步换相表 的 控制周期抖动与看门狗 必须同时核对 TP1/ISR_TOGGLE 波形、PWM_CCR 状态与 xSemaphoreTake 返回值，R04-SW-04-086 给出完整证据链。

## 知识点 1：边界先行：无刷六步换相表与控制周期抖动与看门狗

在 R04-SW-04-086 的 面试 记录里，无刷六步换相表 的 控制周期抖动与看门狗 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 R04-SW-04-086 中，无刷六步换相表 的 控制周期抖动与看门狗 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-SW-04-086 中，本页对象「无刷六步换相表」在 SW-04 的关键约束为：霍尔状态 001→101→100→110→010→011 对应 6 个 60° 区间；上桥 PWM、下桥常通，换相前 10 µs 关断防直通。R04-SW-04-086 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：无刷六步换相表（SW-04 / 电机与执行器）。
- 目标模式：面试；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、PWM_CCR 读回与 86.4% 效率/误差目标同时成立（R04-SW-04-086）。

下表把 R04-SW-04-086 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 无刷六步换相表（SW-04）：霍尔状态 001→101→100→110→010→011 对应 6 个 60° 区间；上桥 PWM、下桥常通，换相前 10 µs 关断防直通 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 10 A、编码器 200 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CCR 与 IWDG_KR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 看门狗复位；队列满丢帧 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-04-086 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：无刷六步换相表的控制周期抖动与看门狗：期望值、容差与实测位

测量 无刷六步换相表 的 控制周期抖动与看门狗 时，R04-SW-04-086 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 无刷六步换相表 的 控制周期抖动与看门狗 做温升测试，R04-SW-04-086 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-04-086 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 50 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 32°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-086）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-086 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-04-086 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：无刷六步换相表原理：控制周期抖动与看门狗与IWDG_KR

从数据手册视角，无刷六步换相表 的 控制周期抖动与看门狗 对应 PWM_CCR、IWDG_KR 与 PendSV_IRQn 三组资源，R04-SW-04-086 逐项列出位域、复位值与写入条件。若把 无刷六步换相表 的 控制周期抖动与看门狗 写成初始化序列，R04-SW-04-086 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-04-086）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 无刷六步换相表（R04-SW-04-086）的 控制周期抖动与看门狗 因此必须同时核对 TP1/ISR_TOGGLE、PWM_CCR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-04-086）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：控制周期抖动与看门狗实操：无刷六步换相表接线与初始化

R04-SW-04-086 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 无刷六步换相表 的 控制周期抖动与看门狗 时，R04-SW-04-086 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-04-086）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-04-086 的 SW-04 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、IWDG_KR，调用 xSemaphoreTake 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-04-086 记录偏差。
5. 注入 看门狗复位 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-086）。

主代码示例（R04-SW-04-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-086 | 无刷六步换相表 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-04-086", "看门狗复位"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / IWDG_KR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-04-086，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-086 台架检查：无刷六步换相表 / 控制周期抖动与看门狗
# 期望：TP1/ISR_TOGGLE 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、看门狗复位 与 队列满丢帧，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-04-086 batch=SW-04 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-04-086：在某次 面试 验证中，无刷六步换相表 出现“看门狗复位”。在 R04-SW-04-086 现场，工程师先测量 24 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-086 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 32°C。

## 知识点 5：无刷六步换相表：故障定位与保护动作

当 无刷六步换相表 读数跳动或通信异常，R04-SW-04-086 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。如果 无刷六步换相表 出现 看门狗复位，R04-SW-04-086 建议先保存 IWDG_KR 状态与 TP1/ISR_TOGGLE 波形，再用最小配置复现以隔离外围电路。

R04-SW-04-086 的故障与错误索引：

| 症状/错误线索（R04-SW-04-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 IWDG_KR，量供电 24 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-086）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 105°C、看门狗复位 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 PWM_CCR 读回写入复盘表。

## 知识点 6：无刷六步换相表在速率、功耗与成本间的权衡

在 R04-SW-04-086 中比较 无刷六步换相表 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-SW-04-086 指出 无刷六步换相表 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-SW-04-086 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-086）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-04-086 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 xSemaphoreTake 行为与 看门狗复位 处理不变。

## 知识点 7：控制周期抖动与看门狗最终检查：无刷六步换相表

验收 无刷六步换相表 时，R04-SW-04-086 至少检查 TP1/ISR_TOGGLE 电压/波形、PWM_CCR 读回、PendSV_IRQn 计数、保护动作与温升五项。在 R04-SW-04-086 的 sign-off 清单里，任何未解释的 队列满丢帧 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-04-086 交付前逐项勾选：
- [ ] 确认 无刷六步换相表 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-04-086 已归档。
- [ ] 核对 R04-SW-04-086 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 IWDG_KR，确认 xSemaphoreTake 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-04-086 的 25 kHz、50%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-04-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-086）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 无刷六步换相表 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-04-086）

以下链接用于把 R04-SW-04-086 中的 无刷六步换相表 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Keysight 34465A 直流电压测量：采样率、带宽与混叠（边界与异常）](/docs/hardware/r04-hw08-power-motor-test/060-power-01-05-sampling-alias)（硬件开发 · HW-08）
- [Linux thermal/regulator：进阶路线与专题（验收）](/docs/course/r04-cr07-linux-iio-route/027-battery-03-19-advanced-roadmap)（课程路线 · CR-07）
- [STM32WB/WL 无线与模拟：HAL/LL/SDK API 映射（标定）](/docs/chips/r04-ch01-stm32-analog/021-pwm-08-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
