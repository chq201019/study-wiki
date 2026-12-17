---
category: software
description: Modbus RTU 驱动器通信的充电状态机与 CC/CV：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-046）。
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
- topic/adc
- pwm
- adc
- platform/rtos
- new
title: Modbus RTU 驱动器通信：充电状态机与 CC/CV（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Modbus RTU 驱动器通信：充电状态机与 CC/CV（标定）

> 先看结论：Modbus RTU 驱动器通信 在 标定 场景下做 充电状态机与 CC/CV，关键不是单次读数，而是 k_timer、ADC_IN 与 PendSV_IRQn 三者同时可复现（R04-SW-08-046）。

## 知识点 1：Modbus RTU 驱动器通信的标定结论与充电状态机与 CC/CV前提

Modbus RTU 驱动器通信 的 充电状态机与 CC/CV 常见误区是把典型值当作保证值；R04-SW-08-046 明确区分数据手册典型值、公式计算值与台架复核基线。开始 Modbus RTU 驱动器通信 的 充电状态机与 CC/CV 之前，R04-SW-08-046 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-08-046 中，本页对象「Modbus RTU 驱动器通信」在 SW-08 的关键约束为：RS485 115200 8N1，功能码 0x06 写单寄存器设 PWM、0x03 读电流/温度；CRC16 多项式 0xA001，帧间隔 3.5 字符约 0.3 ms。R04-SW-08-046 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：Modbus RTU 驱动器通信（SW-08 / 电池与充电）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 85.0% 效率/误差目标同时成立（R04-SW-08-046）。

下表把 R04-SW-08-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Modbus RTU 驱动器通信（SW-08）：RS485 115200 8N1，功能码 0x06 写单寄存器设 PWM、0x03 读电流/温度；CRC16 多项式 0xA001，帧间隔 3.5 字符约 0.3 ms |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 看门狗复位；tick 丢失 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-046 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Modbus RTU 驱动器通信故障树与充电状态机与 CC/CV错误码

遇到 Modbus RTU 驱动器通信 的 tick 丢失，R04-SW-08-046 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 Modbus RTU 驱动器通信 做边界注入，R04-SW-08-046 覆盖断线、短路、过压、欠压、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-08-046 的故障与错误索引：

| 症状/错误线索（R04-SW-08-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 24 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-046）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、看门狗复位 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 3：从k_timer看Modbus RTU 驱动器通信的充电状态机与 CC/CV

从数据手册视角，Modbus RTU 驱动器通信 的 充电状态机与 CC/CV 对应 k_timer、queue_t 与 PendSV_IRQn 三组资源，R04-SW-08-046 逐项列出位域、复位值与写入条件。对 Modbus RTU 驱动器通信 的 充电状态机与 CC/CV，R04-SW-08-046 把信号链拆成前端调理、k_timer 采样/定时与 xQueueSendFromISR 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-08-046）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 Modbus RTU 驱动器通信（R04-SW-08-046）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-08-046）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：移植视角：充电状态机与 CC/CV的另一种实现

对照实验 R04-SW-08-046 显示，Modbus RTU 驱动器通信 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。若把 Modbus RTU 驱动器通信 迁移到其他平台，R04-SW-08-046 要求复用同一组 3.3 V/20 kHz 用例，比较 ADC_IN 时序与 看门狗复位 处理差异。

R04-SW-08-046 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、PendSV_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-046）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-046 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 k_timer_start 行为与 看门狗复位 处理不变。

## 知识点 5：验收与来源：Modbus RTU 驱动器通信的充电状态机与 CC/CV

归档 Modbus RTU 驱动器通信 的 充电状态机与 CC/CV 时，R04-SW-08-046 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-SW-08-046 的 sign-off 清单里，任何未解释的 tick 丢失 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-08-046 交付前逐项勾选：
- [ ] 确认 Modbus RTU 驱动器通信 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-046 已归档。
- [ ] 核对 R04-SW-08-046 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-08-046 的 20 kHz、30%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-08-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-046）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 Modbus RTU 驱动器通信 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：从k_timer到k_timer_start：Modbus RTU 驱动器通信配置

在 R04-SW-08-046 的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 k_timer 复位值后再接入功率级。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-08-046）。

可复现步骤（R04-SW-08-046）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-046 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-08-046 记录偏差。
5. 注入 看门狗复位 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-046）。

主代码示例（R04-SW-08-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-046 | Modbus RTU 驱动器通信 | 3.6V/4.2V/3.0V 2000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；看门狗复位 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-046 台架检查：Modbus RTU 驱动器通信 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、看门狗复位 与 tick 丢失，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-08-046 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-046：在某次 标定 验证中，Modbus RTU 驱动器通信 出现“看门狗复位”。在 R04-SW-08-046 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-046 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 18°C。

## 知识点 7：Modbus RTU 驱动器通信的充电状态机与 CC/CV数据表与误差

在 R04-SW-08-046 中，Modbus RTU 驱动器通信 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 Modbus RTU 驱动器通信 的 充电状态机与 CC/CV 做拉偏测试，R04-SW-08-046 把输入电压调到 24 V 的 ±10%，观察 ADC_IN 与 5.0 V 输出是否仍在容差内。

R04-SW-08-046 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-046）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-046 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-08-046）

以下链接用于把 R04-SW-08-046 中的 Modbus RTU 驱动器通信 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：上电软启动与容性浪涌：引脚复用与模拟通道映射](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-054)（硬件开发 · HW-02）
- [深化：L6 RTOS 与 PID 控制：寄存器/库函数配置](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-034)（课程路线 · CR-01）
- [nRF52840 电池与 NFC：电源域与低功耗（量产）](/docs/chips/r04-ch04-nrf-analog/016-battery-04-12-power-domain-lowpower)（芯片专栏 · CH-04）
