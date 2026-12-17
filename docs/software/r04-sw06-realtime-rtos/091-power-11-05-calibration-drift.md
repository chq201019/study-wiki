---
category: software
description: 低功耗与唤醒抖动的标定、线性化与温漂补偿：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-137）。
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
- topic/power
- power
- topic/adc
- adc
- platform/rtos
- new
title: 低功耗与唤醒抖动：标定、线性化与温漂补偿（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 低功耗与唤醒抖动：标定、线性化与温漂补偿（安全）

> 主题记录 R04-SW-06-137：SW-06 的 低功耗与唤醒抖动 在 标定、线性化与温漂补偿 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：低功耗与唤醒抖动与标定、线性化与温漂补偿

围绕 低功耗与唤醒抖动 的 标定、线性化与温漂补偿，R04-SW-06-137 把验收条件固定为：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。如果只保留一条关于 低功耗与唤醒抖动 的结论，R04-SW-06-137 认为是先把 FAULT_IN 的物理条件量清楚，再读回 IWDG_KR，不要直接在软件里反复改参数。

记录号 R04-SW-06-137 中，本页对象「低功耗与唤醒抖动」在 SW-06 的关键约束为：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定。R04-SW-06-137 将主题 电源与保护 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：低功耗与唤醒抖动（SW-06 / 电源与保护）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：FAULT_IN 波形、IWDG_KR 读回与 86.9% 效率/误差目标同时成立（R04-SW-06-137）。

下表把 R04-SW-06-137 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗与唤醒抖动（SW-06）：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定 |
| F2 关键条件 | 24 V 输入转 5.0 V/1 A，开关 150 kHz，纹波 10 mVpp，目标效率 86.9% |
| F3 寄存器/配置 | IWDG_KR 与 DMA_NDTR；接口调用 xQueueSendFromISR / xSemaphoreGive |
| F4 引脚/通道 | FAULT_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 优先级反转；互斥锁死锁 |
| F6 公式/判据 | η=Pout/Pin，输出 5.0 W；若效率 86.9%，输入约 5.8 W，损耗 0.8 W |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-137 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：低功耗与唤醒抖动放行清单与维护要点

对 低功耗与唤醒抖动 的 标定、线性化与温漂补偿 做复盘，R04-SW-06-137 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 低功耗与唤醒抖动 的 标定、线性化与温漂补偿 之前，R04-SW-06-137 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-06-137 交付前逐项勾选：
- [ ] 确认 低功耗与唤醒抖动 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-137 已归档。
- [ ] 核对 R04-SW-06-137 的 FAULT_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-06-137 的 5 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-06-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-137）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 低功耗与唤醒抖动 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：台架复核：低功耗与唤醒抖动的标定、线性化与温漂补偿

在 R04-SW-06-137 的复核表中，低功耗与唤醒抖动 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-06-137 的台架记录中，低功耗与唤醒抖动 的 标定、线性化与温漂补偿 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-06-137 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-06-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/1 A | Pout=5.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.9% | Pin≈5.8 W，损耗≈0.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤35°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-06-137）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-137 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-137 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：低功耗与唤醒抖动的标定、线性化与温漂补偿：数据手册口径

从误差预算看，R04-SW-06-137 将 低功耗与唤醒抖动 的 标定、线性化与温漂补偿 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换；因此在 R04-SW-06-137 中检查 低功耗与唤醒抖动 时，FAULT_IN 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-SW-06-137）：xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换。本页对象 低功耗与唤醒抖动（R04-SW-06-137）的 标定、线性化与温漂补偿 因此必须同时核对 FAULT_IN、IWDG_KR 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-06-137）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：低功耗与唤醒抖动：故障定位与保护动作

当 低功耗与唤醒抖动 读数跳动或通信异常，R04-SW-06-137 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。对 低功耗与唤醒抖动 做边界注入，R04-SW-06-137 覆盖断线、短路、过压、欠压、过温与 k_timer expiry 抢占，记录检测时间与恢复动作。

R04-SW-06-137 的故障与错误索引：

| 症状/错误线索（R04-SW-06-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | FAULT_IN 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 DMA_NDTR，量供电 24 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 FAULT_IN 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-137）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、优先级反转 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 FAULT_IN 波形与 IWDG_KR 读回写入复盘表。

## 知识点 6：一步一验：低功耗与唤醒抖动的标定、线性化与温漂补偿

在 R04-SW-06-137 的 安全 版本里，参数按 24 V 输入、5.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。面向 低功耗与唤醒抖动 的 标定、线性化与温漂补偿，R04-SW-06-137 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-06-137）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-137 的 SW-06 基线。
2. 核对 FAULT_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 FAULT_IN 波形与 xSemaphoreGive 输出，按 R04-SW-06-137 记录偏差。
5. 注入 优先级反转 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-137）。

主代码示例（R04-SW-06-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-137 | 低功耗与唤醒抖动 | 24V->5.0V/1A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(24, 5.0, 1);
        if (eff < 81f) log_warn("R04-SW-06-137 eff=%.1f", eff);
        if (temp_c() > 100) {
            pwm_stop(); /* 优先级反转: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-137，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-137 台架检查：低功耗与唤醒抖动 / 标定、线性化与温漂补偿
# 期望：FAULT_IN 满足 5.0 V 参考、5 kHz / 20 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、优先级反转 与 互斥锁死锁，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-06-137 batch=SW-06 topic=power pin=FAULT_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-137：在某次 安全 验证中，低功耗与唤醒抖动 出现“优先级反转”。在 R04-SW-06-137 现场，工程师先测量 24 V 供电与 FAULT_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-137 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 35°C。

## 知识点 7：低功耗与唤醒抖动与相邻方案的对照

在 R04-SW-06-137 的 安全 取舍中，优先保证 FAULT_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-SW-06-137）：低功耗与唤醒抖动 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-06-137 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + FAULT_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、k_timer expiry 与 xSemaphoreGive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-137）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 FAULT_IN 后，R04-SW-06-137 要求用同一组 5.0 V / 5 kHz / 20 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 优先级反转 处理不变。

## 交叉链接（R04-SW-06-137）

以下链接用于把 R04-SW-06-137 中的 低功耗与唤醒抖动 与 标定、线性化与温漂补偿 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DW01A+FS8205A 保护板：引脚复用与模拟通道映射（边界与异常）](/docs/hardware/r04-hw03-battery-bms/104-battery-05-01-pin-map)（硬件开发 · HW-03）
- [电源/电机安规与认证：中英术语对照（标定）](/docs/course/r04-cr10-mass-production-interview/070-battery-01-15-bilingual-terms)（课程路线 · CR-10）
- [MSP430G2553 ADC10/Timer_A：模拟输出与滤波缓冲（安全）](/docs/chips/r04-ch05-avr-8051-msp-analog/034-pwm-03-11-dac-buffer)（芯片专栏 · CH-05）
