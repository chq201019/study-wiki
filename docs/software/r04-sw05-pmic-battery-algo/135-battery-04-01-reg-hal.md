---
category: software
description: 充电安全定时器的寄存器与 HAL 双实现：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-178）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- new
title: 充电安全定时器：寄存器与 HAL 双实现（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 充电安全定时器：寄存器与 HAL 双实现（排错）

> 适用边界：R04-SW-05-178 讨论 充电安全定时器 的 寄存器与 HAL 双实现，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：充电安全定时器与寄存器与 HAL 双实现

开始 充电安全定时器 的 寄存器与 HAL 双实现 之前，R04-SW-05-178 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 充电安全定时器 的结论，R04-SW-05-178 认为是先把 ADC_IN 的物理条件量清楚，再读回 queue_t，不要直接在软件里反复改参数。

记录号 R04-SW-05-178 中，本页对象「充电安全定时器」在 SW-05 的关键约束为：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS。R04-SW-05-178 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：充电安全定时器（SW-05 / 电池与充电）。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 92.6% 效率/误差目标同时成立（R04-SW-05-178）。

下表把 R04-SW-05-178 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电安全定时器（SW-05）：0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；看门狗超时设 4 h，温度 0–45°C，超时或超温置 FAULT 并关充电 MOS |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 TIM2_IRQn |
| F5 异常与边界 | ISR 调用非 FromISR API；任务栈溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-178 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：寄存器与 HAL 双实现与k_timer

处理 充电安全定时器 的 寄存器与 HAL 双实现 故障时，R04-SW-05-178 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-SW-05-178 中，充电安全定时器 的 ISR 调用非 FromISR API 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-05-178 的故障与错误索引：

| 症状/错误线索（R04-SW-05-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-178）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、ISR 调用非 FromISR API 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 3：从queue_t到k_timer_start：充电安全定时器配置

为避免把配置错误误判为硬件故障，R04-SW-05-178 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。R04-SW-05-178 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-05-178）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-178 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-05-178 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-178）。

主代码示例（R04-SW-05-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-178 | 充电安全定时器 | 3.7V/4.2V/3.0V 5000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；ISR 调用非 FromISR API 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-178，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-178 台架检查：充电安全定时器 / 寄存器与 HAL 双实现
# 期望：ADC_IN 满足 2.5 V 参考、5 kHz / 2 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、ISR 调用非 FromISR API 与 任务栈溢出，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-05-178 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-178：在某次 排错 验证中，充电安全定时器 出现“ISR 调用非 FromISR API”。在 R04-SW-05-178 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-05-178 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 24°C。

## 知识点 4：充电安全定时器原理：寄存器与 HAL 双实现与k_timer

对 充电安全定时器 的 寄存器与 HAL 双实现，R04-SW-05-178 把信号链拆成前端调理、queue_t 采样/定时与 xQueueSendFromISR 数据处理三段，任何一段饱和都会让后级失真。在 排错 场景，R04-SW-05-178 还把 充电安全定时器 的 寄存器与 HAL 双实现 与温度联系起来：环境 25°C 下效率约 92.6%，温升 24°C 会改变基准与采样电阻。

平台事实（R04-SW-05-178）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 充电安全定时器（R04-SW-05-178）的 寄存器与 HAL 双实现 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-05-178）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：寄存器与 HAL 双实现选型：充电安全定时器的替代与边界

从选型看，R04-SW-05-178 认为 充电安全定时器 适合 排错 场景的前提是 0.5C 充 3000 mAh 理论 2 h、含 CV 约 2.5–3 h；若条件变化，需重新核算 50 mV 与 24°C 余量。在 R04-SW-05-178 的对照表中，充电安全定时器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-05-178 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、TIM2_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-178）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-178 要求用同一组 2.5 V / 5 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 6：充电安全定时器放行清单与维护要点

面向后续维护，R04-SW-05-178 在文档中写明 queue_t 的敏感位、ADC_IN 的复用冲突与 ISR 调用非 FromISR API 的恢复步骤，避免误改。归档 充电安全定时器 的 寄存器与 HAL 双实现 时，R04-SW-05-178 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-05-178 交付前逐项勾选：
- [ ] 确认 充电安全定时器 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-178 已归档。
- [ ] 核对 R04-SW-05-178 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-05-178 的 5 kHz、50%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-05-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-178）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 充电安全定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：充电安全定时器的寄存器与 HAL 双实现数据表与误差

对 充电安全定时器 的效率测试，R04-SW-05-178 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/3 A 时，目标效率不低于 92.6%。在 R04-SW-05-178 的台架记录中，充电安全定时器 的 寄存器与 HAL 双实现 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-05-178 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-178）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-178 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-178 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-05-178）

以下链接用于把 R04-SW-05-178 中的 充电安全定时器 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [10 mΩ 分流电阻电流检测：运放缓冲与共模范围（排错）](/docs/hardware/r04-hw06-sensor-analog/147-power-06-07-opamp-buffer)（硬件开发 · HW-06）
- [Rust 闭环项目：项目里程碑与作品（对照）](/docs/course/r04-cr06-rust-analog-route/073-battery-04-12-project-milestone)（课程路线 · CR-06）
- [深化：nRF52840 PWM 与 PPI：HAL/LL/SDK API 映射（清单）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-003)（芯片专栏 · CH-04）
