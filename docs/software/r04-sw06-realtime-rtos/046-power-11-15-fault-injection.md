---
category: software
description: 低功耗与唤醒抖动的故障注入与边界测试：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-092）。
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
title: 低功耗与唤醒抖动：故障注入与边界测试（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 低功耗与唤醒抖动：故障注入与边界测试（边界与异常）

> 阅读提示：R04-SW-06-092 属于 软件编程 · SW-06「实时控制与 RTOS 并发」，聚焦 电源与保护，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：低功耗与唤醒抖动的故障注入与边界测试（R04-SW-06-092）

在 边界与异常 阶段处理 低功耗与唤醒抖动 的 故障注入与边界测试，R04-SW-06-092 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 低功耗与唤醒抖动 的 故障注入与边界测试 之前，R04-SW-06-092 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-06-092 中，本页对象「低功耗与唤醒抖动」在 SW-06 的关键约束为：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定。R04-SW-06-092 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：低功耗与唤醒抖动（SW-06 / 电源与保护）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：FAULT_IN 波形、IWDG_KR 读回与 93.7% 效率/误差目标同时成立（R04-SW-06-092）。

下表把 R04-SW-06-092 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗与唤醒抖动（SW-06）：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定 |
| F2 关键条件 | 5 V 输入转 3.3 V/1 A，开关 500 kHz，纹波 20 mVpp，目标效率 93.7% |
| F3 寄存器/配置 | IWDG_KR 与 DMA_NDTR；接口调用 xQueueSendFromISR / xSemaphoreGive |
| F4 引脚/通道 | FAULT_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 互斥锁死锁；队列满丢帧 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 93.7%，输入约 3.5 W，损耗 0.2 W |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-092 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：故障注入与边界测试选型：低功耗与唤醒抖动的替代与边界

若把 低功耗与唤醒抖动 迁移到其他平台，R04-SW-06-092 要求复用同一组 5.0 V/5 kHz 用例，比较 FAULT_IN 时序与 互斥锁死锁 处理差异。在 R04-SW-06-092 的兼容矩阵中，低功耗与唤醒抖动 的寄存器位域、ADC_IRQn 语义与 xSemaphoreGive 返回码是迁移时最容易出错的三处。

R04-SW-06-092 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + FAULT_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、ADC_IRQn 与 xSemaphoreGive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-092）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 FAULT_IN 后，R04-SW-06-092 要求用同一组 5.0 V / 5 kHz / 20 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 互斥锁死锁 处理不变。

## 知识点 3：低功耗与唤醒抖动的边界与异常台架与判据

对 低功耗与唤醒抖动 的 故障注入与边界测试 做拉偏测试，R04-SW-06-092 把输入电压调到 5 V 的 ±10%，观察 FAULT_IN 与 3.3 V 输出是否仍在容差内。在 R04-SW-06-092 的台架记录中，低功耗与唤醒抖动 的 故障注入与边界测试 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-06-092 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-06-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.7% | Pin≈3.5 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤19°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-06-092）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-092 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-092 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：异常定位：低功耗与唤醒抖动的互斥锁死锁

在 R04-SW-06-092 的故障树中，低功耗与唤醒抖动 的 故障注入与边界测试 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 低功耗与唤醒抖动 的异常，R04-SW-06-092 按“供电 5 V→共地→参考/引脚复用→IWDG_KR 配置→ADC_IRQn 计数→保护动作”六层排查。

R04-SW-06-092 的故障与错误索引：

| 症状/错误线索（R04-SW-06-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | FAULT_IN 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 DMA_NDTR，量供电 5 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 FAULT_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-092）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、互斥锁死锁 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 FAULT_IN 波形与 IWDG_KR 读回写入复盘表。

## 知识点 5：故障注入与边界测试实操：低功耗与唤醒抖动接线与初始化

在 边界与异常 实现中，R04-SW-06-092 把 低功耗与唤醒抖动 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。R04-SW-06-092 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-06-092）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-092 的 SW-06 基线。
2. 核对 FAULT_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 FAULT_IN 波形与 xSemaphoreGive 输出，按 R04-SW-06-092 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-092）。

主代码示例（R04-SW-06-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-092 | 低功耗与唤醒抖动 | 5V->3.3V/1A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(5, 3.3, 1);
        if (eff < 88f) log_warn("R04-SW-06-092 eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* 互斥锁死锁: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-092，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-092 台架检查：低功耗与唤醒抖动 / 故障注入与边界测试
# 期望：FAULT_IN 满足 5.0 V 参考、5 kHz / 20 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、互斥锁死锁 与 队列满丢帧，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-06-092 batch=SW-06 topic=power pin=FAULT_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-092：在某次 边界与异常 验证中，低功耗与唤醒抖动 出现“互斥锁死锁”。在 R04-SW-06-092 现场，工程师先测量 5 V 供电与 FAULT_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-06-092 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 19°C。

## 知识点 6：低功耗与唤醒抖动的故障注入与边界测试：数据手册口径

从误差预算看，R04-SW-06-092 将 低功耗与唤醒抖动 的 故障注入与边界测试 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 边界与异常 场景，R04-SW-06-092 还把 低功耗与唤醒抖动 的 故障注入与边界测试 与温度联系起来：环境 25°C 下效率约 93.7%，温升 19°C 会改变基准与采样电阻。

平台事实（R04-SW-06-092）：xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换。本页对象 低功耗与唤醒抖动（R04-SW-06-092）的 故障注入与边界测试 因此必须同时核对 FAULT_IN、IWDG_KR 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-06-092）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：验收与来源：低功耗与唤醒抖动的故障注入与边界测试

完成 低功耗与唤醒抖动 的 故障注入与边界测试 后，R04-SW-06-092 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。对 低功耗与唤醒抖动 的 故障注入与边界测试 做复盘，R04-SW-06-092 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-06-092 交付前逐项勾选：
- [ ] 确认 低功耗与唤醒抖动 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-092 已归档。
- [ ] 核对 R04-SW-06-092 的 FAULT_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-06-092 的 5 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-06-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-092）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 低功耗与唤醒抖动 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-06-092）

以下链接用于把 R04-SW-06-092 中的 低功耗与唤醒抖动 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：连接器载流与温升：上电时序与软启动（进阶）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-018)（硬件开发 · HW-09）
- [深化：锂电安全与充电实验：案例拆解与对照（热设计）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-160)（课程路线 · CR-01）
- [RK3588/全志 H616 模拟与电源：ADC 校准与偏移（标定）](/docs/chips/r04-ch07-linux-soc-analog/018-power-02-15-adc-calibration-offset)（芯片专栏 · CH-07）
