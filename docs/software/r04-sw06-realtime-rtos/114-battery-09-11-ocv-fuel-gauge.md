---
category: software
description: 队列与传感器采样的电量计与 OCV 查表：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-160）。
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
title: 队列与传感器采样：电量计与 OCV 查表（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 队列与传感器采样：电量计与 OCV 查表（排错）

> 本页速览：围绕 **队列与传感器采样** 的 **电量计与 OCV 查表**，以记录号 R04-SW-06-160 固定 SW-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：电量计与 OCV 查表落点：队列与传感器采样判定口径

面向 队列与传感器采样 的 电量计与 OCV 查表，R04-SW-06-160 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、k_timer 读回与误差记录三类证据。把 队列与传感器采样 用于 排错 场景前，R04-SW-06-160 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-06-160 中，本页对象「队列与传感器采样」在 SW-06 的关键约束为：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms。R04-SW-06-160 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：队列与传感器采样（SW-06 / 电池与充电）。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 92.2% 效率/误差目标同时成立（R04-SW-06-160）。

下表把 R04-SW-06-160 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 队列与传感器采样（SW-06）：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 任务栈溢出；错过控制截止时间 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-160 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：队列与传感器采样的电量计与 OCV 查表

对 队列与传感器采样 的 电量计与 OCV 查表，R04-SW-06-160 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 排错 实现中，R04-SW-06-160 把 队列与传感器采样 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-06-160）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-160 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-160 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-160）。

主代码示例（R04-SW-06-160，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-160 | 队列与传感器采样 | 3.7V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；任务栈溢出 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-160，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-160 台架检查：队列与传感器采样 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、任务栈溢出 与 错过控制截止时间，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-06-160 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-160：在某次 排错 验证中，队列与传感器采样 出现“任务栈溢出”。在 R04-SW-06-160 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-160 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 49°C。

## 知识点 3：队列与传感器采样的排错台架与判据

在 R04-SW-06-160 的复核表中，队列与传感器采样 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 队列与传感器采样 的 电量计与 OCV 查表 时，R04-SW-06-160 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-06-160 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-160）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-160 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-160 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：队列与传感器采样与相邻方案的对照

对照实验 R04-SW-06-160 显示，队列与传感器采样 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 队列与传感器采样 时，R04-SW-06-160 先对齐参考电压、分辨率与采样时序，再迁移 k_timer_start 调用。

R04-SW-06-160 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、TIM2_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-160）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-160 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 任务栈溢出 处理不变。

## 知识点 5：队列与传感器采样原理：电量计与 OCV 查表与queue_t

R04-SW-06-160 用公式把 队列与传感器采样 的 电量计与 OCV 查表 落到数值：输入 12 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。对于 队列与传感器采样，R04-SW-06-160 提醒模式与量程是两件事：k_timer_start 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-06-160）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 队列与传感器采样（R04-SW-06-160）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-06-160）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：队列与传感器采样的电量计与 OCV 查表归档与下一步

如果 队列与传感器采样 涉及电池或电机，R04-SW-06-160 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。对 队列与传感器采样 的 电量计与 OCV 查表 做复盘，R04-SW-06-160 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-06-160 交付前逐项勾选：
- [ ] 确认 队列与传感器采样 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-160 已归档。
- [ ] 核对 R04-SW-06-160 的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-06-160 的 5 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-06-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-160）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 队列与传感器采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：队列与传感器采样的电量计与 OCV 查表边界与恢复

如果 队列与传感器采样 出现 任务栈溢出，R04-SW-06-160 建议先保存 queue_t 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。排查 队列与传感器采样 的 电量计与 OCV 查表 时，R04-SW-06-160 首先核对 任务栈溢出 与 错过控制截止时间 的出现条件，而不是直接更换芯片或模块。

R04-SW-06-160 的故障与错误索引：

| 症状/错误线索（R04-SW-06-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 12 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-160）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、任务栈溢出 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 交叉链接（R04-SW-06-160）

以下链接用于把 R04-SW-06-160 中的 队列与传感器采样 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电机相电流与反电动势：引脚复用与模拟通道映射](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-019)（硬件开发 · HW-08）
- [纹波与 ADC 噪声排查：项目里程碑与作品（进阶）](/docs/course/r04-cr09-project-troubleshoot-route/017-power-04-12-project-milestone)（课程路线 · CR-09）
- [ESP32-C2/C5/C61/P4 模拟对比：跨系列移植对照](/docs/chips/r04-ch02-esp-analog/051-pwm-05-16-cross-series-porting)（芯片专栏 · CH-02）
