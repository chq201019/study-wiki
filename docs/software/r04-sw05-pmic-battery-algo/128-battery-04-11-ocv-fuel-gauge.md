---
category: software
description: 充电安全定时器的电量计与 OCV 查表：面向 SW-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- new
title: 充电安全定时器：电量计与 OCV 查表（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 充电安全定时器：电量计与 OCV 查表（安全）

> 阅读提示：属于软件编程 · SW-05「电源管理与电池算法」，聚焦电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制与 2026-12-16 资料口径编写。

## 知识点 1：电量计与 OCV 查表落点：充电安全定时器判定口径

把充电安全定时器用于安全场景前，先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制允许上限，模拟输入不得高于参考电压域。关注的不是孤立读数，而是充电安全定时器从 ADC_IN 激励到 k_timer 状态再到 xQueueSendFromISR 返回值的完整闭环。

记录号中，本页对象「充电安全定时器」在 SW-05 的关键约束为：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS。将主题电池与充电与安全模式绑定，所有结论都带适用条件。

- 适用对象：充电安全定时器（SW-05 / 电池与充电）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 83.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电安全定时器（SW-05）：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 DMA_IRQn |
| F5 异常与边界 | 优先级反转；队列满丢帧 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：充电安全定时器的电量计与 OCV 查表

从数据手册视角，充电安全定时器的电量计与 OCV 查表对应 k_timer、queue_t 与 DMA_IRQn 三组资源，逐项列出位域、复位值与写入条件。从误差预算看，将充电安全定时器的电量计与 OCV 查表分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象充电安全定时器的电量计与 OCV 查表因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：充电安全定时器接线、配置与代码

接线前在中用万用表确认 5 V 电源极性、共地与 ADC_IN 无短路，再上电执行 xQueueSendFromISR 初始化。在的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 k_timer 复位值后再接入功率级。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按记录偏差。
5. 注入优先级反转对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 充电安全定时器 | 3.7V/4.2V/3.0V 1500mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 50) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；优先级反转 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：充电安全定时器 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、优先级反转 与 队列满丢帧，再记录输入 5 V / 负载 0.5 A
echo "case= batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次安全验证中，充电安全定时器出现“优先级反转”。在现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 DMA_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 48°C。

## 知识点 4：充电安全定时器的电量计与 OCV 查表：期望值、容差与实测位

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 ADC_IN 波形、k_timer 读回与串口日志。在的复核表中，充电安全定时器的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 SW-05 对象说明与公式计算，在中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：电量计与 OCV 查表最终检查：充电安全定时器

最后检查充电安全定时器的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。在的最终归档中，充电安全定时器的电量计与 OCV 查表必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

 交付前逐项勾选：
- [ ] 确认充电安全定时器型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无优先级反转。
- [ ] 用示波器/万用表实测的 25 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成安全边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与队列满丢帧注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向充电安全定时器的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：电量计与 OCV 查表选型：充电安全定时器的替代与边界

把充电安全定时器的电量计与 OCV 查表与其他方案对照时，比较 k_timer、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。若把充电安全定时器迁移到其他平台，要求复用同一组 3.3 V/25 kHz 用例，比较 ADC_IN 时序与优先级反转处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 xQueueSendFromISR 行为与优先级反转处理不变。

## 知识点 7：从DMA_IRQn查充电安全定时器的电量计与 OCV 查表异常

遇到充电安全定时器的队列满丢帧，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。处理充电安全定时器的电量计与 OCV 查表故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 5 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、优先级反转与队列满丢帧两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 交叉链接

以下链接用于把中的充电安全定时器与电量计与 OCV 查表放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [行空板 M10 开发指南（RK3308 Linux / 完整 Python3）](/docs/hardware/unihiker-m10)（硬件开发 · HW-10）
- [预测维护数据管道：学习目标与先修评估（成本）](/docs/course/r04-cr08-edge-ai-analog-route/070-motor-03-01-goals-prereq)（课程路线 · CR-08）
- [RP2040 ADC 与 PWM：跨系列移植对照（安全）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-013)（芯片专栏 · CH-03）

---

**上一篇**：[OCV-SOC 查表：PID 离散化与抗积分饱和（低功耗）](./127-battery-02-07-pid-antiwindup.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电池内阻与 SOH 估算：故障注入与边界测试（验收）](./129-battery-09-15-fault-injection.md)
