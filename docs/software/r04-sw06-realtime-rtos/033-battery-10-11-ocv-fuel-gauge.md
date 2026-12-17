---
category: software
description: 优先级反转实测的电量计与 OCV 查表：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-079）。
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
- platform/rtos
- new
title: 优先级反转实测：电量计与 OCV 查表（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 优先级反转实测：电量计与 OCV 查表（量产）

> 主题记录 R04-SW-06-079：SW-06 的 优先级反转实测 在 电量计与 OCV 查表 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：优先级反转实测的量产结论与电量计与 OCV 查表前提

R04-SW-06-079 关注的不是孤立读数，而是 优先级反转实测 从 ADC_IN 激励到 queue_t 状态再到 k_timer_start 返回值的完整闭环。在 R04-SW-06-079 的 量产 记录里，优先级反转实测 的 电量计与 OCV 查表 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-06-079 中，本页对象「优先级反转实测」在 SW-06 的关键约束为：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；改优先级继承互斥量后阻塞上限降到 0.1 ms。R04-SW-06-079 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：优先级反转实测（SW-06 / 电池与充电）。
- 目标模式：量产；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 84.6% 效率/误差目标同时成立（R04-SW-06-079）。

下表把 R04-SW-06-079 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 优先级反转实测（SW-06）：低优先级日志任务持 I2C 锁 2 ms，高优先级控制任务等待导致 2 ms 抖动；改优先级继承互斥量后阻塞上限降到 0.1 ms |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 互斥锁死锁；队列满丢帧 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-079 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：优先级反转实测的电量计与 OCV 查表

在 R04-SW-06-079 的 量产 版本里，参数按 24 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。执行 优先级反转实测 的 电量计与 OCV 查表 时，R04-SW-06-079 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-06-079）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-079 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-079 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-079）。

主代码示例（R04-SW-06-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-079 | 优先级反转实测 | 3.2V/3.65V/2.5V 2000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；互斥锁死锁 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-079，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-079 台架检查：优先级反转实测 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、互斥锁死锁 与 队列满丢帧，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-06-079 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-079：在某次 量产 验证中，优先级反转实测 出现“互斥锁死锁”。在 R04-SW-06-079 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-079 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 51°C。

## 知识点 3：对照与取舍：优先级反转实测的电量计与 OCV 查表

在 R04-SW-06-079 的 量产 取舍中，优先保证 ADC_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-SW-06-079 的兼容矩阵中，优先级反转实测 的寄存器位域、ADC_IRQn 语义与 xQueueSendFromISR 返回码是迁移时最容易出错的三处。

R04-SW-06-079 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-079）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-079 要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 互斥锁死锁 处理不变。

## 知识点 4：优先级反转实测的量产台架与判据

在 R04-SW-06-079 的台架记录中，优先级反转实测 的 电量计与 OCV 查表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 优先级反转实测 的效率测试，R04-SW-06-079 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/5 A 时，目标效率不低于 84.6%。

R04-SW-06-079 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-079）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-079 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-079 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：电量计与 OCV 查表如何作用于优先级反转实测

从误差预算看，R04-SW-06-079 将 优先级反转实测 的 电量计与 OCV 查表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；这解释了 R04-SW-06-079 中 优先级反转实测 的 电量计与 OCV 查表 为什么必须同时核对 queue_t 与 k_timer。

平台事实（R04-SW-06-079）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 优先级反转实测（R04-SW-06-079）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-079）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：优先级反转实测的电量计与 OCV 查表边界与恢复

如果 优先级反转实测 在低功耗唤醒后失效，R04-SW-06-079 检查 queue_t 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。在 R04-SW-06-079 的排错记录里，优先级反转实测 的 电量计与 OCV 查表 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-079 的故障与错误索引：

| 症状/错误线索（R04-SW-06-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-079）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、互斥锁死锁 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 7：交付前检查：优先级反转实测的电量计与 OCV 查表

在 R04-SW-06-079 的最终归档中，优先级反转实测 的 电量计与 OCV 查表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 优先级反转实测 的 电量计与 OCV 查表 时，R04-SW-06-079 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-06-079 交付前逐项勾选：
- [ ] 确认 优先级反转实测 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-079 已归档。
- [ ] 核对 R04-SW-06-079 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-06-079 的 20 kHz、40%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-06-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-079）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 优先级反转实测 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-06-079）

以下链接用于把 R04-SW-06-079 中的 优先级反转实测 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32 DAC 与输出缓冲：LDO 压差与热耗散（排错）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-009)（硬件开发 · HW-04）
- [电池不充电与保护：面试题与工程复盘](/docs/course/r04-cr09-project-troubleshoot-route/077-battery-03-20-interview-review)（课程路线 · CR-09）
- [ESP32-S3 ADC 与 LEDC/MCPWM：稳压器/PMIC 配置（安全）](/docs/chips/r04-ch02-esp-analog/035-motor-02-13-regulator-pmic)（芯片专栏 · CH-02）
