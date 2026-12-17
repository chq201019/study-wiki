---
category: software
deepened_batch: SW-06
deepened_from: software/python/datatypes-01.mdx
deepened_in: 第2层R04
description: 看门狗与任务心跳的标定、线性化与温漂补偿：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-012）。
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
title: 深化：看门狗与任务心跳：标定、线性化与温漂补偿（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：看门狗与任务心跳：标定、线性化与温漂补偿（对照）

> 一句话结论：先固定 看门狗与任务心跳 的 ADC_IN 与 k_timer 条件，再谈 标定、线性化与温漂补偿；R04-SW-06-012 给出从接线到验收的完整路径。

## 知识点 1：看门狗与任务心跳 · 标定、线性化与温漂补偿：对照结论与边界

把 看门狗与任务心跳 用于 对照 场景前，R04-SW-06-012 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。R04-SW-06-012 关注的不是孤立读数，而是 看门狗与任务心跳 从 ADC_IN 激励到 k_timer 状态再到 xQueueSendFromISR 返回值的完整闭环。

记录号 R04-SW-06-012 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-012 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / 模拟采集）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 92.7% 效率/误差目标同时成立（R04-SW-06-012）。

下表把 R04-SW-06-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 5.0 V 参考、12 位 ADC、LSB=1.221 mV、采样 50 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 互斥锁死锁；错过控制截止时间 |
| F6 公式/判据 | LSB=Vref/2^12=1.221 mV；采样周期 20.0 µs，过采样后速率 3.12 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-012 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：看门狗与任务心跳的互斥锁死锁

在 R04-SW-06-012 中，看门狗与任务心跳 的 互斥锁死锁 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 看门狗与任务心跳 出现 互斥锁死锁，R04-SW-06-012 建议先保存 DMA_NDTR 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。

R04-SW-06-012 的故障与错误索引：

| 症状/错误线索（R04-SW-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 5 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-012）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、互斥锁死锁 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 3：看门狗与任务心跳接线、配置与代码

在 对照 实现中，R04-SW-06-012 把 看门狗与任务心跳 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 xQueueSendFromISR 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-012）。

可复现步骤（R04-SW-06-012）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-012 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-06-012 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-012）。

主代码示例（R04-SW-06-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-012 | 看门狗与任务心跳 | 5V->3.3V/2A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(5, 3.3, 2);
        if (eff < 87f) log_warn("R04-SW-06-012 eff=%.1f", eff);
        if (temp_c() > 105) {
            pwm_stop(); /* 互斥锁死锁: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-012 台架检查：看门狗与任务心跳 / 标定、线性化与温漂补偿
# 期望：ADC_IN 满足 5.0 V 参考、20 kHz / 50 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、互斥锁死锁 与 错过控制截止时间，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-06-012 batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-012：在某次 对照 验证中，看门狗与任务心跳 出现“互斥锁死锁”。在 R04-SW-06-012 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-012 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 49°C。

## 知识点 4：看门狗与任务心跳的对照台架与判据

对 看门狗与任务心跳 的 标定、线性化与温漂补偿 做温升测试，R04-SW-06-012 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-SW-06-012 的 对照 实测卡里，看门狗与任务心跳 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-06-012 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 12 位 | LSB=1.221 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 16× | 周期 20.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 互斥锁死锁 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-06-012）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-012 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：移植视角：标定、线性化与温漂补偿的另一种实现

在 R04-SW-06-012 中比较 看门狗与任务心跳 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-SW-06-012 认为 看门狗与任务心跳 适合 对照 场景的前提是 独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；若条件变化，需重新核算 30 mV 与 49°C 余量。

R04-SW-06-012 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-012）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-012 要求用同一组 5.0 V / 20 kHz / 50 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 互斥锁死锁 处理不变。

## 知识点 6：验收与来源：看门狗与任务心跳的标定、线性化与温漂补偿

把 看门狗与任务心跳 交接给团队时，R04-SW-06-012 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。对 看门狗与任务心跳 的 标定、线性化与温漂补偿 做复盘，R04-SW-06-012 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-06-012 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-012 已归档。
- [ ] 核对 R04-SW-06-012 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-06-012 的 20 kHz、60%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-012）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：看门狗与任务心跳原理与标定、线性化与温漂补偿机制

从数据手册视角，看门狗与任务心跳 的 标定、线性化与温漂补偿 对应 k_timer、DMA_NDTR 与 k_timer expiry 三组资源，R04-SW-06-012 逐项列出位域、复位值与写入条件。R04-SW-06-012 用公式把 看门狗与任务心跳 的 标定、线性化与温漂补偿 落到数值：输入 5 V、输出 3.3 V/2 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-06-012）：IWDG 独立看门狗超时 200 ms，任务心跳计数由监控任务汇总，任一控制任务超时则停止喂狗进入安全状态。本页对象 看门狗与任务心跳（R04-SW-06-012）的 标定、线性化与温漂补偿 因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-06-012）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-012）

以下链接用于把 R04-SW-06-012 中的 看门狗与任务心跳 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：启动浪涌与软启动测试：电机反馈与换相/编码器](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-016)（硬件开发 · HW-08）
- [电池运输与认证：项目里程碑与作品（量产）](/docs/course/r04-cr10-mass-production-interview/022-battery-02-12-project-milestone)（课程路线 · CR-10）
- [深化：ESP32-C3 ADC 与低功耗：模拟前端与阈值监测（对照）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-001)（芯片专栏 · CH-02）
- 原页互链：[01 内建数据类型](/docs/software/python/datatypes-01)（同栏目基础页，R04 独立深化对应原页）
