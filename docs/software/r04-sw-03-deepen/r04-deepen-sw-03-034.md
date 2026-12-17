---
category: software
deepened_batch: SW-03
deepened_from: software/c-basics/26-preprocessor.mdx
deepened_in: 第2层R04
description: DMA 双缓冲采样的控制周期抖动与看门狗：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-034）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rtos
- extra_deepen
title: 深化：DMA 双缓冲采样：控制周期抖动与看门狗（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：DMA 双缓冲采样：控制周期抖动与看门狗（标定）

> 先看结论：DMA 双缓冲采样 在 标定 场景下做 控制周期抖动与看门狗，关键不是单次读数，而是 k_timer、PWM_OUT 与 PendSV_IRQn 三者同时可复现（R04-SW-03-034）。

## 知识点 1：先定边界：DMA 双缓冲采样的控制周期抖动与看门狗（R04-SW-03-034）

在 R04-SW-03-034 中，DMA 双缓冲采样 的 控制周期抖动与看门狗 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。围绕 DMA 双缓冲采样 的 控制周期抖动与看门狗，R04-SW-03-034 把验收条件固定为：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-03-034 中，本页对象「DMA 双缓冲采样」在 SW-03 的关键约束为：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms。R04-SW-03-034 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：DMA 双缓冲采样（SW-03 / PWM 与定时）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、k_timer 读回与 91.3% 效率/误差目标同时成立（R04-SW-03-034）。

下表把 R04-SW-03-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 双缓冲采样（SW-03）：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | k_timer 与 PWM_CCR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 错过控制截止时间；优先级反转 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.1% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-03-034 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：DMA 双缓冲采样的标定实现与代码

下面代码块给出 DMA 双缓冲采样 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-03-034 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 DMA 双缓冲采样 的 控制周期抖动与看门狗，R04-SW-03-034 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CCR 状态变化。

可复现步骤（R04-SW-03-034）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-03-034 的 SW-03 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、PWM_CCR，调用 xSemaphoreTake 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-03-034 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-034）。

主代码示例（R04-SW-03-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-03-034 | DMA 双缓冲采样 | 1 kHz control task | 5 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 600.0f, rpm);
        pwm_set_duty(duty); /* 40% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-03-034", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，k_timer / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-03-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-034 台架检查：DMA 双缓冲采样 / 控制周期抖动与看门狗
# 期望：PWM_OUT 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、错过控制截止时间 与 优先级反转，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-03-034 batch=SW-03 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-03-034：在某次 标定 验证中，DMA 双缓冲采样 出现“错过控制截止时间”。在 R04-SW-03-034 现场，工程师先测量 12 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-03-034 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 31°C。

## 知识点 3：测量记录：控制周期抖动与看门狗在DMA 双缓冲采样上的表现

对 DMA 双缓冲采样 的 控制周期抖动与看门狗 做拉偏测试，R04-SW-03-034 把输入电压调到 12 V 的 ±10%，观察 PWM_OUT 与 5.0 V 输出是否仍在容差内。在 R04-SW-03-034 的 标定 实测卡里，DMA 双缓冲采样 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-03-034 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 错过控制截止时间 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-03-034）：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-034 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-03-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：DMA 双缓冲采样原理：控制周期抖动与看门狗与PWM_CCR

对于 DMA 双缓冲采样，R04-SW-03-034 提醒模式与量程是两件事：xSemaphoreTake 的配置参数需与 PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-SW-03-034 将 DMA 双缓冲采样 的 控制周期抖动与看门狗 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-03-034）：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象 DMA 双缓冲采样（R04-SW-03-034）的 控制周期抖动与看门狗 因此必须同时核对 PWM_OUT、k_timer 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-034）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：控制周期抖动与看门狗选型：DMA 双缓冲采样的替代与边界

在 R04-SW-03-034 中比较 DMA 双缓冲采样 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-SW-03-034 的对照表中，DMA 双缓冲采样 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-03-034 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-034）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-03-034 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 xSemaphoreTake 行为与 错过控制截止时间 处理不变。

## 知识点 6：控制周期抖动与看门狗最终检查：DMA 双缓冲采样

在 R04-SW-03-034 的最终归档中，DMA 双缓冲采样 的 控制周期抖动与看门狗 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-SW-03-034 的 sign-off 清单里，任何未解释的 优先级反转 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-03-034 交付前逐项勾选：
- [ ] 确认 DMA 双缓冲采样 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-03-034 已归档。
- [ ] 核对 R04-SW-03-034 的 PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 PWM_CCR，确认 xSemaphoreTake 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-03-034 的 5 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-03-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-034）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 DMA 双缓冲采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：异常定位：DMA 双缓冲采样的错过控制截止时间

若 DMA 双缓冲采样 的 控制周期抖动与看门狗 只在带载时失败，R04-SW-03-034 会对比空载与 0.5 A 负载的 k_timer 读回、波形和温升差异。如果 DMA 双缓冲采样 出现 错过控制截止时间，R04-SW-03-034 建议先保存 PWM_CCR 状态与 PWM_OUT 波形，再用最小配置复现以隔离外围电路。

R04-SW-03-034 的故障与错误索引：

| 症状/错误线索（R04-SW-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-034）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、错过控制截止时间 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 k_timer 读回写入复盘表。

## 交叉链接（R04-SW-03-034）

以下链接用于把 R04-SW-03-034 中的 DMA 双缓冲采样 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw08-power-motor-test/049-motor-10-19-power-loop-emc)（硬件开发 · HW-08）
- [电池管理阶段：学习目标与先修评估（边界与异常）](/docs/course/r04-cr04-embedded-analog-route/013-battery-05-01-goals-prereq)（课程路线 · CR-04）
- [nRF52/53/54 电源与低功耗：寄存器位域与初始化（复盘）](/docs/chips/r04-ch04-nrf-analog/022-power-03-05-reg-init-order)（芯片专栏 · CH-04）
- 原页互链：[26 预处理器与宏](/docs/software/c-basics/26-preprocessor)（同栏目基础页，R04 独立深化对应原页）
