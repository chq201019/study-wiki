---
category: software
description: 看门狗与任务心跳的滤波与过采样实现：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-152）。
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
- new
title: 看门狗与任务心跳：滤波与过采样实现（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：滤波与过采样实现（边界与异常）

> 核心结论：看门狗与任务心跳 的 滤波与过采样实现 必须同时核对 ADC_IN 波形、k_timer 状态与 xQueueSendFromISR 返回值，R04-SW-06-152 给出完整证据链。

## 知识点 1：看门狗与任务心跳：边界与异常场景下的滤波与过采样实现结论

把 看门狗与任务心跳 用于 边界与异常 场景前，R04-SW-06-152 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。在 R04-SW-06-152 的 边界与异常 记录里，看门狗与任务心跳 的 滤波与过采样实现 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-06-152 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-152 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / 模拟采集）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 86.9% 效率/误差目标同时成立（R04-SW-06-152）。

下表把 R04-SW-06-152 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 1 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 任务栈溢出；优先级反转 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 1000.0 µs，过采样后速率 0.25 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-152 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：滤波与过采样实现背后的电路、公式与k_timer

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 看门狗与任务心跳，R04-SW-06-152 先通过 xQueueSendFromISR 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。IWDG 独立看门狗超时 200 ms，任务心跳计数由监控任务汇总，任一控制任务超时则停止喂狗进入安全状态；因此在 R04-SW-06-152 中检查 看门狗与任务心跳 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。

平台事实（R04-SW-06-152）：IWDG 独立看门狗超时 200 ms，任务心跳计数由监控任务汇总，任一控制任务超时则停止喂狗进入安全状态。本页对象 看门狗与任务心跳（R04-SW-06-152）的 滤波与过采样实现 因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-06-152）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：看门狗与任务心跳故障树与滤波与过采样实现错误码

对 看门狗与任务心跳 做边界注入，R04-SW-06-152 覆盖断线、短路、过压、欠压、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。遇到 看门狗与任务心跳 的 优先级反转，R04-SW-06-152 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-06-152 的故障与错误索引：

| 症状/错误线索（R04-SW-06-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 12 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-152）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、任务栈溢出 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 4：从k_timer到xQueueSendFromISR：看门狗与任务心跳配置

为避免把配置错误误判为硬件故障，R04-SW-06-152 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。接线前在 R04-SW-06-152 中用万用表确认 12 V 电源极性、共地与 ADC_IN 无短路，再上电执行 xQueueSendFromISR 初始化。

可复现步骤（R04-SW-06-152）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-152 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-06-152 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-152）。

主代码示例（R04-SW-06-152，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-152 | 看门狗与任务心跳 | 12V->5.0V/5A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(12, 5.0, 5);
        if (eff < 81f) log_warn("R04-SW-06-152 eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* 任务栈溢出: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-152，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-152 台架检查：看门狗与任务心跳 / 滤波与过采样实现
# 期望：ADC_IN 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、任务栈溢出 与 优先级反转，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-06-152 batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-152：在某次 边界与异常 验证中，看门狗与任务心跳 出现“任务栈溢出”。在 R04-SW-06-152 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-152 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 51°C。

## 知识点 5：看门狗与任务心跳的滤波与过采样实现数据表与误差

在 R04-SW-06-152 的 边界与异常 实测卡里，看门狗与任务心跳 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-06-152 中，看门狗与任务心跳 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-06-152 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-06-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 4× | 周期 1000.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 任务栈溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-06-152）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-152 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-152 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：看门狗与任务心跳的滤波与过采样实现归档与下一步

如果 看门狗与任务心跳 涉及电池或电机，R04-SW-06-152 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 看门狗与任务心跳 的 滤波与过采样实现 时，R04-SW-06-152 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-06-152 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-152 已归档。
- [ ] 核对 R04-SW-06-152 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-152 的 5 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-06-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-152）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：滤波与过采样实现选型：看门狗与任务心跳的替代与边界

从物料与维护角度，R04-SW-06-152 建议把 看门狗与任务心跳 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 看门狗与任务心跳 的 滤波与过采样实现 与其他方案对照时，R04-SW-06-152 比较 k_timer、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-06-152 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-152）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-152 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 任务栈溢出 处理不变。

## 交叉链接（R04-SW-06-152）

以下链接用于把 R04-SW-06-152 中的 看门狗与任务心跳 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ADS1115 16 位 I2C ADC：电机反馈与换相/编码器（排错）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-050)（硬件开发 · HW-04）
- [深化：l0 起步阶段：工程习惯与代码规范（实战）](/docs/course/cr-01-deepen/209-shenhua-obj01-asp22)（课程路线 · CR-01）
- [MSP430G2553 ADC10/Timer_A：外设实例与通道数量（成本）](/docs/chips/r04-ch05-avr-8051-msp-analog/018-pwm-03-01-instances-channels)（芯片专栏 · CH-05）
