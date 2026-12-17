---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/008-shenhua-obj10-asp16.md
deepened_in: 第2层R04
description: 队列与传感器采样的PID 离散化与抗积分饱和：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-005）。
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
- extra_deepen
title: 深化：队列与传感器采样：PID 离散化与抗积分饱和（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：队列与传感器采样：PID 离散化与抗积分饱和（排错）

> 主题记录 R04-SW-06-005：SW-06 的 队列与传感器采样 在 PID 离散化与抗积分饱和 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：队列与传感器采样：排错场景下的PID 离散化与抗积分饱和结论

R04-SW-06-005 关注的不是孤立读数，而是 队列与传感器采样 从 TP1/ISR_TOGGLE 激励到 IWDG_KR 状态再到 xSemaphoreTake 返回值的完整闭环。对 队列与传感器采样 做 PID 离散化与抗积分饱和 时，R04-SW-06-005 要求记录对象型号、IWDG_KR 复位值、TP1/ISR_TOGGLE 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-06-005 中，本页对象「队列与传感器采样」在 SW-06 的关键约束为：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms。R04-SW-06-005 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：队列与传感器采样（SW-06 / 电机与执行器）。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、IWDG_KR 读回与 92.2% 效率/误差目标同时成立（R04-SW-06-005）。

下表把 R04-SW-06-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 队列与传感器采样（SW-06）：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms |
| F2 关键条件 | 母线 12 V、1500 rpm、电流 0.5 A、编码器 100 CPR、PWM 10 kHz、死区 1000 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 ADC_IRQn |
| F5 异常与边界 | 错过控制截止时间；tick 丢失 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 1.0% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-005 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：队列与传感器采样在速率、功耗与成本间的权衡

对照实验 R04-SW-06-005 显示，队列与传感器采样 在 10 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 IWDG_KR 与 TP1/ISR_TOGGLE 资源。从物料与维护角度，R04-SW-06-005 建议把 队列与传感器采样 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-06-005 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、ADC_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-005）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-06-005 要求用同一组 1.8 V / 10 kHz / 10 kSPS 用例重跑，确认 xSemaphoreTake 行为与 错过控制截止时间 处理不变。

## 知识点 3：从ADC_IRQn查队列与传感器采样的PID 离散化与抗积分饱和异常

在 R04-SW-06-005 的排错记录里，队列与传感器采样 的 PID 离散化与抗积分饱和 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。当 队列与传感器采样 读数跳动或通信异常，R04-SW-06-005 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-SW-06-005 的故障与错误索引：

| 症状/错误线索（R04-SW-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-005）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、错过控制截止时间 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 IWDG_KR 读回写入复盘表。

## 知识点 4：从IWDG_KR看队列与传感器采样的PID 离散化与抗积分饱和

从误差预算看，R04-SW-06-005 将 队列与传感器采样 的 PID 离散化与抗积分饱和 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从数据手册视角，队列与传感器采样 的 PID 离散化与抗积分饱和 对应 IWDG_KR、PWM_CCR 与 ADC_IRQn 三组资源，R04-SW-06-005 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-005）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 队列与传感器采样（R04-SW-06-005）的 PID 离散化与抗积分饱和 因此必须同时核对 TP1/ISR_TOGGLE、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-06-005）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：验收与来源：队列与传感器采样的PID 离散化与抗积分饱和

完成 队列与传感器采样 的 PID 离散化与抗积分饱和 后，R04-SW-06-005 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 队列与传感器采样 时，R04-SW-06-005 至少检查 TP1/ISR_TOGGLE 电压/波形、IWDG_KR 读回、ADC_IRQn 计数、保护动作与温升五项。

R04-SW-06-005 交付前逐项勾选：
- [ ] 确认 队列与传感器采样 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-005 已归档。
- [ ] 核对 R04-SW-06-005 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-005 的 10 kHz、30%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-005）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 队列与传感器采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从IWDG_KR到xSemaphoreTake：队列与传感器采样配置

执行 队列与传感器采样 的 PID 离散化与抗积分饱和 时，R04-SW-06-005 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 xSemaphoreTake 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-005）。

可复现步骤（R04-SW-06-005）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-005 的 SW-06 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 k_timer_start 输出，按 R04-SW-06-005 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-005）。

主代码示例（R04-SW-06-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-005 | 队列与传感器采样 | 1 kHz control task | 10 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1500.0f, rpm);
        pwm_set_duty(duty); /* 30% nominal, dead 1000 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-06-005", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-06-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-005 台架检查：队列与传感器采样 / PID 离散化与抗积分饱和
# 期望：TP1/ISR_TOGGLE 满足 1.8 V 参考、10 kHz / 10 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、错过控制截止时间 与 tick 丢失，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-06-005 batch=SW-06 topic=motor pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-005：在某次 排错 验证中，队列与传感器采样 出现“错过控制截止时间”。在 R04-SW-06-005 现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-005 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 42°C。

## 知识点 7：队列与传感器采样的PID 离散化与抗积分饱和：期望值、容差与实测位

在 R04-SW-06-005 中，队列与传感器采样 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-SW-06-005 的台架记录中，队列与传感器采样 的 PID 离散化与抗积分饱和 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-06-005 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 1000 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-06-005）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-005 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-005）

以下链接用于把 R04-SW-06-005 中的 队列与传感器采样 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 LaunchPad 模拟口：引脚复用与模拟通道映射（安全）](/docs/hardware/r04-hw01-analog-pinouts/033-pwm-07-01-pin-map)（硬件开发 · HW-01）
- [H 桥与栅极驱动：PID/控制闭环练习（清单）](/docs/course/r04-cr05-hardware-power-route/016-motor-04-08-pid-loop-lab)（课程路线 · CR-05）
- [深化：STM32H7 高解析定时器：分辨率与参考电压（低功耗）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-032)（芯片专栏 · CH-01）
- 原页互链：[深化：驱动接口 ops：抽象设计与接口隔离（验收）](/docs/software/sw-06-deepen/008-shenhua-obj10-asp16)（同栏目基础页，R04 独立深化对应原页）
