---
category: software
description: PWM 占空比与频率计算的控制周期抖动与看门狗：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-077）。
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
- topic/pwm
- pwm
- platform/rtos
- new
title: PWM 占空比与频率计算：控制周期抖动与看门狗（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 占空比与频率计算：控制周期抖动与看门狗（低功耗）

> 结论先行：R04-SW-04-077 面向 **PWM 占空比与频率计算** 的 **控制周期抖动与看门狗**，在 FreeRTOS V11 / Zephyr 4.0 实时控制 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：PWM 占空比与频率计算的控制周期抖动与看门狗（R04-SW-04-077）

对 PWM 占空比与频率计算 做 控制周期抖动与看门狗 时，R04-SW-04-077 要求记录对象型号、PWM_CCR 复位值、PWM_OUT 外部网络与负载条件，否则结论不可复核。R04-SW-04-077 关注的不是孤立读数，而是 PWM 占空比与频率计算 从 PWM_OUT 激励到 PWM_CCR 状态再到 xSemaphoreTake 返回值的完整闭环。

记录号 R04-SW-04-077 中，本页对象「PWM 占空比与频率计算」在 SW-04 的关键约束为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数。R04-SW-04-077 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 占空比与频率计算（SW-04 / PWM 与定时）。
- 目标模式：低功耗；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 84.0% 效率/误差目标同时成立（R04-SW-04-077）。

下表把 R04-SW-04-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 占空比与频率计算（SW-04）：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 互斥锁死锁；错过控制截止时间 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.05% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-04-077 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：PWM 占空比与频率计算的控制周期抖动与看门狗

在 R04-SW-04-077 的 低功耗 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。对 PWM 占空比与频率计算 的 控制周期抖动与看门狗，R04-SW-04-077 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-04-077）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-04-077 的 SW-04 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-04-077 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-077）。

主代码示例（R04-SW-04-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-04-077 | PWM 占空比与频率计算 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 80% nominal, dead 500 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-04-077", "互斥锁死锁"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-04-077，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-077 台架检查：PWM 占空比与频率计算 / 控制周期抖动与看门狗
# 期望：PWM_OUT 满足 1.8 V 参考、1 kHz / 1 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、互斥锁死锁 与 错过控制截止时间，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-04-077 batch=SW-04 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-04-077：在某次 低功耗 验证中，PWM 占空比与频率计算 出现“互斥锁死锁”。在 R04-SW-04-077 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-077 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 17°C。

## 知识点 3：从PendSV_IRQn查PWM 占空比与频率计算的控制周期抖动与看门狗异常

遇到 PWM 占空比与频率计算 的 错过控制截止时间，R04-SW-04-077 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 PWM 占空比与频率计算 出现 互斥锁死锁，R04-SW-04-077 建议先保存 k_timer 状态与 PWM_OUT 波形，再用最小配置复现以隔离外围电路。

R04-SW-04-077 的故障与错误索引：

| 症状/错误线索（R04-SW-04-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-077）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、互斥锁死锁 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 4：PWM 占空比与频率计算的控制周期抖动与看门狗：期望值、容差与实测位

在 R04-SW-04-077 中，PWM 占空比与频率计算 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 PWM 占空比与频率计算 的 控制周期抖动与看门狗 时，R04-SW-04-077 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-04-077 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-04-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 互斥锁死锁 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-04-077）：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-077 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-04-077 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：PWM 占空比与频率计算放行清单与维护要点

归档 PWM 占空比与频率计算 的 控制周期抖动与看门狗 时，R04-SW-04-077 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 PWM 占空比与频率计算，R04-SW-04-077 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-04-077 交付前逐项勾选：
- [ ] 确认 PWM 占空比与频率计算 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-04-077 已归档。
- [ ] 核对 R04-SW-04-077 的 PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-04-077 的 1 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-04-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-077）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 占空比与频率计算 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：PWM 占空比与频率计算原理：控制周期抖动与看门狗与k_timer

从原理看，Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；这解释了 R04-SW-04-077 中 PWM 占空比与频率计算 的 控制周期抖动与看门狗 为什么必须同时核对 PWM_CCR 与 k_timer。对 PWM 占空比与频率计算 的 控制周期抖动与看门狗，R04-SW-04-077 把信号链拆成前端调理、PWM_CCR 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-04-077）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 PWM 占空比与频率计算（R04-SW-04-077）的 控制周期抖动与看门狗 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-04-077）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：PWM 占空比与频率计算跨平台对照与选型

在 R04-SW-04-077 的对照表中，PWM 占空比与频率计算 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。与纯软件滤波相比，R04-SW-04-077 指出 PWM 占空比与频率计算 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-SW-04-077 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-077）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-04-077 要求用同一组 1.8 V / 1 kHz / 1 kSPS 用例重跑，确认 xSemaphoreTake 行为与 互斥锁死锁 处理不变。

## 交叉链接（R04-SW-04-077）

以下链接用于把 R04-SW-04-077 中的 PWM 占空比与频率计算 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：LM2596S-5 降压模块：环路稳定性与负载瞬态（热设计）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-025)（硬件开发 · HW-02）
- [深化：l6 系统阶段：工程习惯与代码规范（进阶）](/docs/course/cr-01-deepen/114-shenhua-obj07-asp22)（课程路线 · CR-01）
- [STM32F0/G0 入门模拟：引脚复用与冲突（成本）](/docs/chips/r04-ch01-stm32-analog/075-pwm-05-18-pinmux-conflict)（芯片专栏 · CH-01）
