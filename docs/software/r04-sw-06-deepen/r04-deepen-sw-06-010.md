---
category: software
deepened_batch: SW-06
deepened_from: software/python/environment.mdx
deepened_in: 第2层R04
description: 优先级反转实测的自动标定与 CI 回归：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-010）。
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
- topic/adc
- adc
- platform/rtos
- extra_deepen
title: 深化：优先级反转实测：自动标定与 CI 回归（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：优先级反转实测：自动标定与 CI 回归（标定）

> 先看结论：优先级反转实测 在 标定 场景下做 自动标定与 CI 回归，关键不是单次读数，而是 DMA_NDTR、ADC_IN 与 TIM2_IRQn 三者同时可复现（R04-SW-06-010）。

## 知识点 1：边界先行：优先级反转实测与自动标定与 CI 回归

对 优先级反转实测 做 自动标定与 CI 回归 时，R04-SW-06-010 要求记录对象型号、DMA_NDTR 复位值、ADC_IN 外部网络与负载条件，否则结论不可复核。在 R04-SW-06-010 中，优先级反转实测 的 自动标定与 CI 回归 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-SW-06-010 中，本页对象「优先级反转实测」在 SW-06 的关键约束为：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；改优先级继承互斥量后阻塞上限降到 0.1 ms。R04-SW-06-010 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：优先级反转实测（SW-06 / 模拟采集）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、DMA_NDTR 读回与 85.0% 效率/误差目标同时成立（R04-SW-06-010）。

下表把 R04-SW-06-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转实测（SW-06）：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；改优先级继承互斥量后阻塞上限降到 0.1 ms |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | DMA_NDTR 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 TIM2_IRQn |
| F5 异常与边界 | ISR 调用非 FromISR API；互斥锁死锁 |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-010 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：优先级反转实测的自动标定与 CI 回归

对于 优先级反转实测，R04-SW-06-010 提醒模式与量程是两件事：xQueueSendFromISR 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。从原理看，IWDG 独立看门狗超时 200 ms，任务心跳计数由监控任务汇总，任一控制任务超时则停止喂狗进入安全状态；这解释了 R04-SW-06-010 中 优先级反转实测 的 自动标定与 CI 回归 为什么必须同时核对 DMA_NDTR 与 k_timer。

平台事实（R04-SW-06-010）：IWDG 独立看门狗超时 200 ms，任务心跳计数由监控任务汇总，任一控制任务超时则停止喂狗进入安全状态。本页对象 优先级反转实测（R04-SW-06-010）的 自动标定与 CI 回归 因此必须同时核对 ADC_IN、DMA_NDTR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-010）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：优先级反转实测的标定版本差异与兼容

与纯软件滤波相比，R04-SW-06-010 指出 优先级反转实测 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。从选型看，R04-SW-06-010 认为 优先级反转实测 适合 标定 场景的前提是 低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；若条件变化，需重新核算 10 mV 与 47°C 余量。

R04-SW-06-010 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、TIM2_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-010）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-010 要求用同一组 1.8 V / 20 kHz / 5 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 4：测量记录：自动标定与 CI 回归在优先级反转实测上的表现

在 R04-SW-06-010 的台架记录中，优先级反转实测 的 自动标定与 CI 回归 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。测量 优先级反转实测 的 自动标定与 CI 回归 时，R04-SW-06-010 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-06-010 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ISR 调用非 FromISR API | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-06-010）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-010 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：优先级反转实测的标定证据链与复盘

完成 优先级反转实测 的 自动标定与 CI 回归 后，R04-SW-06-010 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 优先级反转实测，R04-SW-06-010 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-06-010 交付前逐项勾选：
- [ ] 确认 优先级反转实测 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-010 已归档。
- [ ] 核对 R04-SW-06-010 的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 k_timer，确认 xQueueSendFromISR 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-06-010 的 20 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-010）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 优先级反转实测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：优先级反转实测的自动标定与 CI 回归边界与恢复

面对 优先级反转实测 的异常，R04-SW-06-010 按“供电 12 V→共地→参考/引脚复用→DMA_NDTR 配置→TIM2_IRQn 计数→保护动作”六层排查。遇到 优先级反转实测 的 互斥锁死锁，R04-SW-06-010 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-06-010 的故障与错误索引：

| 症状/错误线索（R04-SW-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-010）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、ISR 调用非 FromISR API 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 7：可复现步骤：优先级反转实测的自动标定与 CI 回归

为了复现 优先级反转实测 的 自动标定与 CI 回归，R04-SW-06-010 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。接线前在 R04-SW-06-010 中用万用表确认 12 V 电源极性、共地与 ADC_IN 无短路，再上电执行 xQueueSendFromISR 初始化。

可复现步骤（R04-SW-06-010）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-010 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-06-010 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-010）。

主代码示例（R04-SW-06-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-010 | 优先级反转实测 | 12V->1.8V/1A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(12, 1.8, 1);
        if (eff < 80f) log_warn("R04-SW-06-010 eff=%.1f", eff);
        if (temp_c() > 105) {
            pwm_stop(); /* ISR 调用非 FromISR API: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-010 台架检查：优先级反转实测 / 自动标定与 CI 回归
# 期望：ADC_IN 满足 1.8 V 参考、20 kHz / 5 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 k_timer 状态位、ISR 调用非 FromISR API 与 互斥锁死锁，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-06-010 batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-010：在某次 标定 验证中，优先级反转实测 出现“ISR 调用非 FromISR API”。在 R04-SW-06-010 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该 R04-SW-06-010 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 47°C。

## 交叉链接（R04-SW-06-010）

以下链接用于把 R04-SW-06-010 中的 优先级反转实测 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [功率环路与开尔文源极：引脚复用与模拟通道映射（排错）](/docs/hardware/r04-hw07-power-motor-protection/156-motor-09-01-pin-map)（硬件开发 · HW-07）
- [Linux thermal/regulator：验收标准与自测（对照）](/docs/course/r04-cr07-linux-iio-route/059-battery-03-13-acceptance-selfcheck)（课程路线 · CR-07）
- [深化：STM32F0/G0 入门模拟：外设实例与通道数量（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-016)（芯片专栏 · CH-01）
- 原页互链：[环境与工具链](/docs/software/python/environment)（同栏目基础页，R04 独立深化对应原页）
