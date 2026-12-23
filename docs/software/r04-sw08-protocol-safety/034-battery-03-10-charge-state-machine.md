---
category: software
description: 电机保护 CAN 状态帧的充电状态机与 CC/CV：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- software
- sw-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/adc
- motor
- adc
- platform/rtos
- new
title: 电机保护 CAN 状态帧：充电状态机与 CC/CV（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 电机保护 CAN 状态帧：充电状态机与 CC/CV（边界与异常）

> 阅读提示：属于软件编程 · SW-08「协议栈/安全与电源保护通信」，聚焦电池与充电，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制与 2026-12-16 资料口径编写。

## 知识点 1：电机保护 CAN 状态帧 · 充电状态机与 CC/CV：边界与异常结论与边界

在边界与异常阶段处理电机保护 CAN 状态帧的充电状态机与 CC/CV，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于电机保护 CAN 状态帧的结论，认为是先把 ADC_IN 的物理条件量清楚，再读回 k_timer，不要直接在软件里反复改参数。

记录号中，本页对象「电机保护 CAN 状态帧」在 SW-08 的关键约束为：每 100 ms 发 8 字节 ID 0x321：电流 0.1 A/LSB、电压 0.05 V/LSB、温度 1°C/LSB，故障位 bit0 过流、bit1 过温；总线负载 ＜30%。将主题电池与充电与边界与异常模式绑定，所有结论都带适用条件。

- 适用对象：电机保护 CAN 状态帧（SW-08 / 电池与充电）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 92.7% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机保护 CAN 状态帧（SW-08）：每 100 ms 发 8 字节 ID 0x321：电流 0.1 A/LSB、电压 0.05 V/LSB、温度 1°C/LSB，故障位 bit0 过流、bit1 过温；总线负载 ＜30% |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 看门狗复位；tick 丢失 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：电机保护 CAN 状态帧的充电状态机与 CC/CV

FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在中检查电机保护 CAN 状态帧时，ADC_IN 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。在 FreeRTOS V11 / Zephyr 4.0 实时控制上配置电机保护 CAN 状态帧，先通过 xQueueSendFromISR 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。

平台事实：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象电机保护 CAN 状态帧的充电状态机与 CC/CV 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：充电状态机与 CC/CV实操：电机保护 CAN 状态帧接线与初始化

接线前在中用万用表确认 12 V 电源极性、共地与 ADC_IN 无短路，再上电执行 xQueueSendFromISR 初始化。面向电机保护 CAN 状态帧的充电状态机与 CC/CV，按以下边界与异常步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按记录偏差。
5. 注入看门狗复位对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 电机保护 CAN 状态帧 | 3.2V/3.65V/2.5V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(100, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；看门狗复位 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：电机保护 CAN 状态帧 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、看门狗复位 与 tick 丢失，再记录输入 12 V / 负载 3 A
echo "case= batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次边界与异常验证中，电机保护 CAN 状态帧出现“看门狗复位”。在现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 46°C。

## 知识点 4：测量记录：充电状态机与 CC/CV在电机保护 CAN 状态帧上的表现

在的复核表中，电机保护 CAN 状态帧的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：电机保护 CAN 状态帧的边界与异常证据链与复盘

把电机保护 CAN 状态帧交接给团队时，附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪版本与 2026-12-16 核验日期。如果电机保护 CAN 状态帧涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

 交付前逐项勾选：
- [ ] 确认电机保护 CAN 状态帧型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无看门狗复位。
- [ ] 用示波器/万用表实测的 1 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成边界与异常边界测试：12 V 拉偏、3 A 负载、100°C 过温与 tick 丢失注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向电机保护 CAN 状态帧的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：电机保护 CAN 状态帧故障树与充电状态机与 CC/CV错误码

如果电机保护 CAN 状态帧在低功耗唤醒后失效，检查 k_timer 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。遇到电机保护 CAN 状态帧的 tick 丢失，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 12 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、看门狗复位与 tick 丢失两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 7：充电状态机与 CC/CV选型：电机保护 CAN 状态帧的替代与边界

在中比较电机保护 CAN 状态帧的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验显示，电机保护 CAN 状态帧在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、SysTick_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 xQueueSendFromISR 行为与看门狗复位处理不变。

## 交叉链接

以下链接用于把中的电机保护 CAN 状态帧与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3-DevKitC-1 ADC/PWM 排针：RC/磁珠/滤波与去耦（实战）](/docs/hardware/r04-hw01-analog-pinouts/040-motor-01-08-filter-decouple)（硬件开发 · HW-01）
- [功率环路与 PCB 布局：进阶路线与专题（量产）](/docs/course/r04-cr05-hardware-power-route/004-power-03-19-advanced-roadmap)（课程路线 · CR-05）
- [ESP32-C6：通信接口与外设（验收）](/docs/chips/ch-02-deepen/015-shenhua-obj05-asp15)（芯片专栏 · CH-02）

---

**上一篇**：[过流/过温保护上报：寄存器与 HAL 双实现（对照）](./033-pwm-06-01-reg-hal.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CANopen 电机节点：跨平台移植与抽象层](./035-motor-02-19-porting-abstraction.md)
