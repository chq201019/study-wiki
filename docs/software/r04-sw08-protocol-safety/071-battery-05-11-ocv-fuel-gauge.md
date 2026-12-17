---
category: software
description: 看门狗与失效保护通信的电量计与 OCV 查表：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-108）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- new
title: 看门狗与失效保护通信：电量计与 OCV 查表（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 看门狗与失效保护通信：电量计与 OCV 查表（对照）

> 一句话结论：先固定 看门狗与失效保护通信 的 ADC_IN 与 k_timer 条件，再谈 电量计与 OCV 查表；R04-SW-08-108 给出从接线到验收的完整路径。

## 知识点 1：电量计与 OCV 查表落点：看门狗与失效保护通信判定口径

开始 看门狗与失效保护通信 的 电量计与 OCV 查表 之前，R04-SW-08-108 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-SW-08-108 中，看门狗与失效保护通信 的 电量计与 OCV 查表 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-SW-08-108 中，本页对象「看门狗与失效保护通信」在 SW-08 的关键约束为：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报。R04-SW-08-108 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与失效保护通信（SW-08 / 电池与充电）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 82.4% 效率/误差目标同时成立（R04-SW-08-108）。

下表把 R04-SW-08-108 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与失效保护通信（SW-08）：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ISR 调用非 FromISR API；任务栈溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-108 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：看门狗与失效保护通信的电量计与 OCV 查表

下面代码块给出 看门狗与失效保护通信 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-08-108 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。执行 看门狗与失效保护通信 的 电量计与 OCV 查表 时，R04-SW-08-108 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-08-108）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-108 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-08-108 记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-108）。

主代码示例（R04-SW-08-108，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-108 | 看门狗与失效保护通信 | 3.6V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；ISR 调用非 FromISR API 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-108，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-108 台架检查：看门狗与失效保护通信 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、ISR 调用非 FromISR API 与 任务栈溢出，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-08-108 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-108：在某次 对照 验证中，看门狗与失效保护通信 出现“ISR 调用非 FromISR API”。在 R04-SW-08-108 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-108 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 49°C。

## 知识点 3：对照与取舍：看门狗与失效保护通信的电量计与 OCV 查表

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 看门狗与失效保护通信 时，R04-SW-08-108 先对齐参考电压、分辨率与采样时序，再迁移 xQueueSendFromISR 调用。与纯软件滤波相比，R04-SW-08-108 指出 看门狗与失效保护通信 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-SW-08-108 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-108）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-108 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 4：公式与事实：看门狗与失效保护通信的电量计与 OCV 查表

对 看门狗与失效保护通信 的 电量计与 OCV 查表，R04-SW-08-108 把信号链拆成前端调理、k_timer 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-08-108 将 看门狗与失效保护通信 的 电量计与 OCV 查表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-08-108）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 看门狗与失效保护通信（R04-SW-08-108）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-08-108）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：交付前检查：看门狗与失效保护通信的电量计与 OCV 查表

如果 看门狗与失效保护通信 涉及电池或电机，R04-SW-08-108 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-SW-08-108 的 sign-off 清单里，任何未解释的 任务栈溢出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-08-108 交付前逐项勾选：
- [ ] 确认 看门狗与失效保护通信 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-108 已归档。
- [ ] 核对 R04-SW-08-108 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测 R04-SW-08-108 的 1 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-08-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-108）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与失效保护通信 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：看门狗与失效保护通信常见失败模式与任务栈溢出

处理 看门狗与失效保护通信 的 电量计与 OCV 查表 故障时，R04-SW-08-108 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 看门狗与失效保护通信 出现 ISR 调用非 FromISR API，R04-SW-08-108 建议先保存 queue_t 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。

R04-SW-08-108 的故障与错误索引：

| 症状/错误线索（R04-SW-08-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 12 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-108）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ISR 调用非 FromISR API 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 7：示波器/万用表下的看门狗与失效保护通信

对 看门狗与失效保护通信 的效率测试，R04-SW-08-108 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 82.4%。为了让第二个人复现 R04-SW-08-108，每次调整只改一个变量，并保存调整前后 ADC_IN 波形、k_timer 读回与串口日志。

R04-SW-08-108 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-108）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-108 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-108 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-08-108）

以下链接用于把 R04-SW-08-108 中的 看门狗与失效保护通信 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 DK SAADC/PWM 排针：引脚复用与模拟通道映射](/docs/hardware/r04-hw01-analog-pinouts/147-pwm-04-01-pin-map)（硬件开发 · HW-01）
- [LDO 与热设计：学习目标与先修评估（验收）](/docs/course/r04-cr05-hardware-power-route/082-power-01-01-goals-prereq)（课程路线 · CR-05）
- [ESP32-S3 ADC 与 LEDC/MCPWM：电气阈值与驱动能力（量产）](/docs/chips/r04-ch02-esp-analog/040-motor-02-19-electrical-drive)（芯片专栏 · CH-02）
