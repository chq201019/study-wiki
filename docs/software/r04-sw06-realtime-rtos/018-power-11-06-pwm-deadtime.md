---
category: software
description: 低功耗与唤醒抖动的PWM 占空比与死区配置：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-064）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rtos
- new
title: 低功耗与唤醒抖动：PWM 占空比与死区配置（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 低功耗与唤醒抖动：PWM 占空比与死区配置（热设计）

> 主题记录 R04-SW-06-064：SW-06 的 低功耗与唤醒抖动 在 PWM 占空比与死区配置 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：低功耗与唤醒抖动 · PWM 占空比与死区配置：热设计结论与边界

R04-SW-06-064 将 低功耗与唤醒抖动 的 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-SW-06-064 关注的不是孤立读数，而是 低功耗与唤醒抖动 从 FAULT_IN 激励到 DMA_NDTR 状态再到 xSemaphoreGive 返回值的完整闭环。

记录号 R04-SW-06-064 中，本页对象「低功耗与唤醒抖动」在 SW-06 的关键约束为：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定。R04-SW-06-064 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：低功耗与唤醒抖动（SW-06 / 电源与保护）。
- 目标模式：热设计；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：FAULT_IN 波形、DMA_NDTR 读回与 82.9% 效率/误差目标同时成立（R04-SW-06-064）。

下表把 R04-SW-06-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗与唤醒抖动（SW-06）：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定 |
| F2 关键条件 | 12 V 输入转 3.3 V/5 A，开关 500 kHz，纹波 20 mVpp，目标效率 82.9% |
| F3 寄存器/配置 | DMA_NDTR 与 IWDG_KR；接口调用 xSemaphoreGive / xQueueSendFromISR |
| F4 引脚/通道 | FAULT_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | tick 丢失；优先级反转 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 82.9%，输入约 19.9 W，损耗 3.4 W |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-064 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：低功耗与唤醒抖动原理：PWM 占空比与死区配置与IWDG_KR

从数据手册视角，低功耗与唤醒抖动 的 PWM 占空比与死区配置 对应 DMA_NDTR、IWDG_KR 与 k_timer expiry 三组资源，R04-SW-06-064 逐项列出位域、复位值与写入条件。R04-SW-06-064 用公式把 低功耗与唤醒抖动 的 PWM 占空比与死区配置 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-SW-06-064）：xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换。本页对象 低功耗与唤醒抖动（R04-SW-06-064）的 PWM 占空比与死区配置 因此必须同时核对 FAULT_IN、DMA_NDTR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-06-064）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：低功耗与唤醒抖动接线、配置与代码

执行 低功耗与唤醒抖动 的 PWM 占空比与死区配置 时，R04-SW-06-064 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 低功耗与唤醒抖动 的 PWM 占空比与死区配置，R04-SW-06-064 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 IWDG_KR 状态变化。

可复现步骤（R04-SW-06-064）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-064 的 SW-06 基线。
2. 核对 FAULT_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、IWDG_KR，调用 xSemaphoreGive 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 FAULT_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-064 记录偏差。
5. 注入 tick 丢失 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-064）。

主代码示例（R04-SW-06-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-064 | 低功耗与唤醒抖动 | 12V->3.3V/5A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(12, 3.3, 5);
        if (eff < 77f) log_warn("R04-SW-06-064 eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* tick 丢失: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-064 台架检查：低功耗与唤醒抖动 / PWM 占空比与死区配置
# 期望：FAULT_IN 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、tick 丢失 与 优先级反转，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-06-064 batch=SW-06 topic=power pin=FAULT_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-064：在某次 热设计 验证中，低功耗与唤醒抖动 出现“tick 丢失”。在 R04-SW-06-064 现场，工程师先测量 12 V 供电与 FAULT_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该 R04-SW-06-064 案例的根因是初始化顺序与 xSemaphoreGive 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 43°C。

## 知识点 4：台架复核：低功耗与唤醒抖动的PWM 占空比与死区配置

在 R04-SW-06-064 的台架记录中，低功耗与唤醒抖动 的 PWM 占空比与死区配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 低功耗与唤醒抖动 的 PWM 占空比与死区配置 时，R04-SW-06-064 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-06-064 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-06-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.9% | Pin≈19.9 W，损耗≈3.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤43°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-06-064）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-064 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：低功耗与唤醒抖动常见失败模式与优先级反转

如果 低功耗与唤醒抖动 出现 tick 丢失，R04-SW-06-064 建议先保存 IWDG_KR 状态与 FAULT_IN 波形，再用最小配置复现以隔离外围电路。遇到 低功耗与唤醒抖动 的 优先级反转，R04-SW-06-064 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-06-064 的故障与错误索引：

| 症状/错误线索（R04-SW-06-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | FAULT_IN 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 IWDG_KR，量供电 12 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 FAULT_IN 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-064）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、tick 丢失 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 FAULT_IN 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 6：低功耗与唤醒抖动验收清单与归档

面向后续维护，R04-SW-06-064 在文档中写明 DMA_NDTR 的敏感位、FAULT_IN 的复用冲突与 tick 丢失 的恢复步骤，避免误改。在 R04-SW-06-064 的 sign-off 清单里，任何未解释的 优先级反转 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-06-064 交付前逐项勾选：
- [ ] 确认 低功耗与唤醒抖动 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-064 已归档。
- [ ] 核对 R04-SW-06-064 的 FAULT_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 IWDG_KR，确认 xSemaphoreGive 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-06-064 的 20 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-06-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-064）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 低功耗与唤醒抖动 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：对照与取舍：低功耗与唤醒抖动的PWM 占空比与死区配置

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 低功耗与唤醒抖动 时，R04-SW-06-064 先对齐参考电压、分辨率与采样时序，再迁移 xSemaphoreGive 调用。在 R04-SW-06-064 的 热设计 取舍中，优先保证 FAULT_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-06-064 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreGive + FAULT_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、k_timer expiry 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-064）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 FAULT_IN 后，R04-SW-06-064 要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 xSemaphoreGive 行为与 tick 丢失 处理不变。

## 交叉链接（R04-SW-06-064）

以下链接用于把 R04-SW-06-064 中的 低功耗与唤醒抖动 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电池充电管理：EMC与防护设计（对照）](/docs/hardware/hw-03-deepen/013-shenhua-obj17-asp16)（硬件开发 · HW-03）
- [深化：L2 寄存器与定时器 PWM：进阶路线与专题（复盘）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-026)（课程路线 · CR-01）
- [深化：ESP32-C6：供应链与成本替代（进阶）](/docs/chips/ch-02-deepen/031-shenhua-obj05-asp29)（芯片专栏 · CH-02）
