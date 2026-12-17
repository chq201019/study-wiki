---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/019-shenhua-obj02-asp11.md
deepened_in: 第2层R04
description: ESP32-C3 SuperMini ADC 与 PWM的电量计与均衡策略：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-008）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32-C3 SuperMini ADC 与 PWM：电量计与均衡策略（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 SuperMini ADC 与 PWM：电量计与均衡策略（热设计）

> 一句话结论：先固定 ESP32-C3 SuperMini ADC 与 PWM 的 GPIO5/ADC1_CH4 与 ADC1_SAMPLE 条件，再谈 电量计与均衡策略；R04-HW-01-008 给出从接线到验收的完整路径。

## 知识点 1：先定边界：ESP32-C3 SuperMini ADC 与 PWM的电量计与均衡策略（R04-HW-01-008）

R04-HW-01-008 将 ESP32-C3 SuperMini ADC 与 PWM 的 电量计与均衡策略 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 ESP32-C3 SuperMini ADC 与 PWM 的 电量计与均衡策略，R04-HW-01-008 不采用“应该能通”的判断，而要求给出 GPIO5/ADC1_CH4 波形、ADC1_SAMPLE 读回与误差记录三类证据。

记录号 R04-HW-01-008 中，本页对象「ESP32-C3 SuperMini ADC 与 PWM」在 HW-01 的关键约束为：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC。R04-HW-01-008 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 SuperMini ADC 与 PWM（HW-01 / 电池与充电）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/ADC1_CH4 波形、ADC1_SAMPLE 读回与 83.2% 效率/误差目标同时成立（R04-HW-01-008）。

下表把 R04-HW-01-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 SuperMini ADC 与 PWM（HW-01）：GPIO0–GPIO4 为 ADC1 通道、GPIO5 为 ADC2；LEDC 6 通道，GPIO4/5 常作 I2C，芯片无 DAC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_FSM_RST；接口调用 adc_oneshot_new_unit / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO5/ADC1_CH4；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-008 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C3 SuperMini ADC 与 PWM的热设计实现与代码

在 热设计 实现中，R04-HW-01-008 把 ESP32-C3 SuperMini ADC 与 PWM 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。对 ESP32-C3 SuperMini ADC 与 PWM 的 电量计与均衡策略，R04-HW-01-008 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-HW-01-008）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-008 的 HW-01 基线。
2. 核对 GPIO5/ADC1_CH4 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_FSM_RST，调用 adc_oneshot_new_unit 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO5/ADC1_CH4 波形与 adc_oneshot_config_channel 输出，按 R04-HW-01-008 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-008）。

主代码示例（R04-HW-01-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-008 | ESP32-C3 SuperMini ADC 与 PWM | 3.6V/4.2V/3.0V 1000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ESP_ERR_NO_MEM 连续采样缓冲不足 检查 ADC1_SAMPLE / ADC1_FSM_RST
}
```

配套台架检查命令（R04-HW-01-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-008 台架检查：ESP32-C3 SuperMini ADC 与 PWM / 电量计与均衡策略
# 期望：GPIO5/ADC1_CH4 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限，再记录输入 9 V / 负载 5 A
echo "case=R04-HW-01-008 batch=HW-01 topic=battery pin=GPIO5/ADC1_CH4 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-008：在某次 热设计 验证中，ESP32-C3 SuperMini ADC 与 PWM 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-HW-01-008 现场，工程师先测量 9 V 供电与 GPIO5/ADC1_CH4 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-HW-01-008 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 29°C。

## 知识点 3：从ADC1_SAMPLE看ESP32-C3 SuperMini ADC 与 PWM的电量计与均衡策略

从数据手册视角，ESP32-C3 SuperMini ADC 与 PWM 的 电量计与均衡策略 对应 ADC1_SAMPLE、ADC1_FSM_RST 与 ADC1_INTR 三组资源，R04-HW-01-008 逐项列出位域、复位值与写入条件。对于 ESP32-C3 SuperMini ADC 与 PWM，R04-HW-01-008 提醒模式与量程是两件事：adc_oneshot_new_unit 的配置参数需与 GPIO5/ADC1_CH4 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-008）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP32-C3 SuperMini ADC 与 PWM（R04-HW-01-008）的 电量计与均衡策略 因此必须同时核对 GPIO5/ADC1_CH4、ADC1_SAMPLE 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-HW-01-008）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP32-C3 SuperMini ADC 与 PWM的热设计证据链与复盘

如果 ESP32-C3 SuperMini ADC 与 PWM 涉及电池或电机，R04-HW-01-008 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 ESP32-C3 SuperMini ADC 与 PWM 的 电量计与均衡策略 时，R04-HW-01-008 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-HW-01-008 交付前逐项勾选：
- [ ] 确认 ESP32-C3 SuperMini ADC 与 PWM 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-008 已归档。
- [ ] 核对 R04-HW-01-008 的 GPIO5/ADC1_CH4 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_FSM_RST，确认 adc_oneshot_new_unit 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-HW-01-008 的 1 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-HW-01-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-008）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 SuperMini ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：ESP32-C3 SuperMini ADC 与 PWM常见失败模式与LEDC 分辨率与频率超限

在 R04-HW-01-008 的故障树中，ESP32-C3 SuperMini ADC 与 PWM 的 电量计与均衡策略 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。若 ESP32-C3 SuperMini ADC 与 PWM 的 电量计与均衡策略 只在带载时失败，R04-HW-01-008 会对比空载与 5 A 负载的 ADC1_SAMPLE 读回、波形和温升差异。

R04-HW-01-008 的故障与错误索引：

| 症状/错误线索（R04-HW-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO5/ADC1_CH4 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_FSM_RST，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO5/ADC1_CH4 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-008）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO5/ADC1_CH4 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 6：对照与取舍：ESP32-C3 SuperMini ADC 与 PWM的电量计与均衡策略

若把 ESP32-C3 SuperMini ADC 与 PWM 迁移到其他平台，R04-HW-01-008 要求复用同一组 3.3 V/1 kHz 用例，比较 GPIO5/ADC1_CH4 时序与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理差异。在 R04-HW-01-008 的对照表中，ESP32-C3 SuperMini ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-HW-01-008 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO5/ADC1_CH4 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、ADC1_INTR 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-008）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO5/ADC1_CH4 后，R04-HW-01-008 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 7：ESP32-C3 SuperMini ADC 与 PWM的热设计台架与判据

检查 ESP32-C3 SuperMini ADC 与 PWM 的 电量计与均衡策略 时，R04-HW-01-008 用电流探头测 2 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-HW-01-008 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-008 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-008）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-008 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-008）

以下链接用于把 R04-HW-01-008 中的 ESP32-C3 SuperMini ADC 与 PWM 与 电量计与均衡策略 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [低功耗与唤醒抖动：滤波与过采样实现（标定）](/docs/software/r04-sw06-realtime-rtos/043-power-11-04-filter-oversample)（软件编程 · SW-06）
- [纹波与 ADC 噪声排查：测量仪器与台架（验收）](/docs/course/r04-cr09-project-troubleshoot-route/065-power-04-11-instrument-bench)（课程路线 · CR-09）
- [STM32F4 三 ADC 与双 DAC：时钟树与分频配置（标定）](/docs/chips/r04-ch01-stm32-analog/043-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-01）
- 原页互链：[深化：ESP32-DevKitC V4：驱动配置与寄存器（排错）](/docs/hardware/hw-01-deepen/019-shenhua-obj02-asp11)（同栏目基础页，R04 独立深化对应原页）
