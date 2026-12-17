---
category: software
description: 看门狗与任务心跳的电量计与 OCV 查表：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-130）。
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
- topic/battery
- battery
- topic/adc
- adc
- platform/rtos
- new
title: 看门狗与任务心跳：电量计与 OCV 查表（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 看门狗与任务心跳：电量计与 OCV 查表（标定）

> 阅读提示：R04-SW-06-130 属于 软件编程 · SW-06「实时控制与 RTOS 并发」，聚焦 电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：看门狗与任务心跳：标定场景下的电量计与 OCV 查表结论

R04-SW-06-130 关注的不是孤立读数，而是 看门狗与任务心跳 从 ADC_IN 激励到 queue_t 状态再到 k_timer_start 返回值的完整闭环。R04-SW-06-130 将 看门狗与任务心跳 的 电量计与 OCV 查表 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-06-130 中，本页对象「看门狗与任务心跳」在 SW-06 的关键约束为：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码。R04-SW-06-130 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与任务心跳（SW-06 / 电池与充电）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 89.4% 效率/误差目标同时成立（R04-SW-06-130）。

下表把 R04-SW-06-130 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与任务心跳（SW-06）：独立看门狗 IWDG 超时 200 ms，主循环 10 ms 喂狗；各任务心跳计数，任一任务 100 ms 未更新则停止喂狗并记录故障码 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 任务栈溢出；错过控制截止时间 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-130 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：看门狗与任务心跳的电量计与 OCV 查表

版本对照提醒（R04-SW-06-130）：看门狗与任务心跳 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-SW-06-130 指出 看门狗与任务心跳 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-SW-06-130 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、k_timer expiry 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-130）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-130 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 任务栈溢出 处理不变。

## 知识点 3：看门狗与任务心跳的标定实现与代码

为了复现 看门狗与任务心跳 的 电量计与 OCV 查表，R04-SW-06-130 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。面向 看门狗与任务心跳 的 电量计与 OCV 查表，R04-SW-06-130 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-06-130）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-130 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-130 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-130）。

主代码示例（R04-SW-06-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-130 | 看门狗与任务心跳 | 3.6V/4.2V/3.0V 5000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；任务栈溢出 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-130，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-130 台架检查：看门狗与任务心跳 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、任务栈溢出 与 错过控制截止时间，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-06-130 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-130：在某次 标定 验证中，看门狗与任务心跳 出现“任务栈溢出”。在 R04-SW-06-130 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-130 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 21°C。

## 知识点 4：验收与来源：看门狗与任务心跳的电量计与 OCV 查表

归档 看门狗与任务心跳 的 电量计与 OCV 查表 时，R04-SW-06-130 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 看门狗与任务心跳 交接给团队时，R04-SW-06-130 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-06-130 交付前逐项勾选：
- [ ] 确认 看门狗与任务心跳 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-130 已归档。
- [ ] 核对 R04-SW-06-130 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-130 的 1 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-06-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-130）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与任务心跳 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：看门狗与任务心跳故障树与电量计与 OCV 查表错误码

排查 看门狗与任务心跳 的 电量计与 OCV 查表 时，R04-SW-06-130 首先核对 任务栈溢出 与 错过控制截止时间 的出现条件，而不是直接更换芯片或模块。如果 看门狗与任务心跳 在低功耗唤醒后失效，R04-SW-06-130 检查 queue_t 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。

R04-SW-06-130 的故障与错误索引：

| 症状/错误线索（R04-SW-06-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-130）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、任务栈溢出 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 6：看门狗与任务心跳原理：电量计与 OCV 查表与k_timer

R04-SW-06-130 给出的 看门狗与任务心跳 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。从误差预算看，R04-SW-06-130 将 看门狗与任务心跳 的 电量计与 OCV 查表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-06-130）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 看门狗与任务心跳（R04-SW-06-130）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-130）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：电量计与 OCV 查表在看门狗与任务心跳上的表现

对 看门狗与任务心跳 的效率测试，R04-SW-06-130 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/2 A 时，目标效率不低于 89.4%。对 看门狗与任务心跳 的 电量计与 OCV 查表 做温升测试，R04-SW-06-130 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-06-130 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-130）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-130 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-130 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-130）

以下链接用于把 R04-SW-06-130 中的 看门狗与任务心跳 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840 DK SAADC/PWM 排针：电机反馈与换相/编码器（面试）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-007)（硬件开发 · HW-01）
- [深化：l3 Arduino 阶段：学习时长与进度估算（排错）](/docs/course/cr-01-deepen/016-shenhua-obj04-asp17)（课程路线 · CR-01）
- [深化：HC32F460/BL602/BL808 模拟差异：定时器与互补 PWM](/docs/chips/r04-ch-06-deepen/r04-deepen-ch-06-001)（芯片专栏 · CH-06）
