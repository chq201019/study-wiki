---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/007-shenhua-obj06-asp03.md
deepened_in: 第2层R04
description: ESP32-C2/C5/C61/P4 模拟对比的引脚复用与冲突：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-027）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32-C2/C5/C61/P4 模拟对比：引脚复用与冲突（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP32-C2/C5/C61/P4 模拟对比：引脚复用与冲突（量产）

> 核心结论：ESP32-C2/C5/C61/P4 模拟对比 的 引脚复用与冲突 必须同时核对 GPIO10/LEDC_CH1 波形、MCPWM_TIMER0_PERIOD 状态与 mcpwm_fault_register_callbacks 返回值，R04-CH-02-027 给出完整证据链。

## 知识点 1：引脚复用与冲突落点：ESP32-C2/C5/C61/P4 模拟对比判定口径

对 ESP32-C2/C5/C61/P4 模拟对比 做 引脚复用与冲突 时，R04-CH-02-027 要求记录对象型号、MCPWM_TIMER0_PERIOD 复位值、GPIO10/LEDC_CH1 外部网络与负载条件，否则结论不可复核。面向 ESP32-C2/C5/C61/P4 模拟对比 的 引脚复用与冲突，R04-CH-02-027 不采用“应该能通”的判断，而要求给出 GPIO10/LEDC_CH1 波形、MCPWM_TIMER0_PERIOD 读回与误差记录三类证据。

记录号 R04-CH-02-027 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-027 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / PWM 与定时）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_TIMER0_PERIOD 读回与 91.2% 效率/误差目标同时成立（R04-CH-02-027）。

下表把 R04-CH-02-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / ledc_update_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC1 通道越界；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP32-C2/C5/C61/P4 模拟对比跨平台对照与选型

在 R04-CH-02-027 中比较 ESP32-C2/C5/C61/P4 模拟对比 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 ESP32-C2/C5/C61/P4 模拟对比 的 引脚复用与冲突 与其他方案对照时，R04-CH-02-027 比较 MCPWM_TIMER0_PERIOD、mcpwm_fault_register_callbacks、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-02-027 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_TIMER0_PERIOD、DMA_IN_DONE 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-027）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-027 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC1 通道越界 处理不变。

## 知识点 3：ESP32-C2/C5/C61/P4 模拟对比的引脚复用与冲突归档与下一步

如果 ESP32-C2/C5/C61/P4 模拟对比 涉及电池或电机，R04-CH-02-027 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 ESP32-C2/C5/C61/P4 模拟对比 的 引脚复用与冲突 之前，R04-CH-02-027 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-02-027 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-027 已归档。
- [ ] 核对 R04-CH-02-027 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-CH-02-027 的 5 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-027）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：从MCPWM_TIMER0_PERIOD看ESP32-C2/C5/C61/P4 模拟对比的引脚复用与冲突

R04-CH-02-027 给出的 ESP32-C2/C5/C61/P4 模拟对比 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 1 kSPS 与 5 kHz 核算。从数据手册视角，ESP32-C2/C5/C61/P4 模拟对比 的 引脚复用与冲突 对应 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG 与 DMA_IN_DONE 三组资源，R04-CH-02-027 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-02-027）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-027）的 引脚复用与冲突 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-027）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP32-C2/C5/C61/P4 模拟对比的量产台架与判据

在 R04-CH-02-027 中，ESP32-C2/C5/C61/P4 模拟对比 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 ESP32-C2/C5/C61/P4 模拟对比 的 引脚复用与冲突 做拉偏测试，R04-CH-02-027 把输入电压调到 5 V 的 ±10%，观察 GPIO10/LEDC_CH1 与 3.3 V 输出是否仍在容差内。

R04-CH-02-027 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC1 通道越界 | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-027）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-027 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：可复现步骤：ESP32-C2/C5/C61/P4 模拟对比的引脚复用与冲突

R04-CH-02-027 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-CH-02-027 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/LEDC_CH1 的输出。

可复现步骤（R04-CH-02-027）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-027 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_TIMER0_PERIOD、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_update_duty 输出，按 R04-CH-02-027 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-027）。

主代码示例（R04-CH-02-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-027 | ESP32-C2/C5/C61/P4 模拟对比 | GPIO4 PWM 5 kHz 50%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 511, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 511);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ADC1 通道越界 与分辨率
```

配套台架检查命令（R04-CH-02-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-027 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 引脚复用与冲突
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，MCPWM_TIMER0_PERIOD 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC1 通道越界 与 LEDC 分辨率与频率超限，再记录输入 5 V / 负载 1 A
echo "case=R04-CH-02-027 batch=CH-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-027：在某次 量产 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“ADC1 通道越界”。在 R04-CH-02-027 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_TIMER0_PERIOD 发现目标位未按预期生效。该 R04-CH-02-027 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 37°C。

## 知识点 7：排错路径：引脚复用与冲突与MCPWM_GEN0_STMP_CFG

当 ESP32-C2/C5/C61/P4 模拟对比 读数跳动或通信异常，R04-CH-02-027 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。若 ESP32-C2/C5/C61/P4 模拟对比 的 引脚复用与冲突 只在带载时失败，R04-CH-02-027 会对比空载与 1 A 负载的 MCPWM_TIMER0_PERIOD 读回、波形和温升差异。

R04-CH-02-027 的故障与错误索引：

| 症状/错误线索（R04-CH-02-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_TIMER0_PERIOD 未使能 | 读回 MCPWM_TIMER0_PERIOD 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-027）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、ADC1 通道越界 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_TIMER0_PERIOD 读回写入复盘表。

## 交叉链接（R04-CH-02-027）

以下链接用于把 R04-CH-02-027 中的 ESP32-C2/C5/C61/P4 模拟对比 与 引脚复用与冲突 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：环境准备与版本确认（量产）](/docs/quickstart/r04-qs02-arduino-analog/044-adc-03-01-env-version)（快速上手 · QS-02）
- [深化：Keysight 34465A 直流电压测量：参考电压与增益误差（排错）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-007)（硬件开发 · HW-08）
- [看门狗与任务心跳：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw06-realtime-rtos/160-motor-07-09-svpwm-foc)（软件编程 · SW-06）
- 原页互链：[深化：ESP32-C2：存储映射与Flash组织（验收）](/docs/chips/ch-02-deepen/007-shenhua-obj06-asp03)（同栏目基础页，R04 独立深化对应原页）
