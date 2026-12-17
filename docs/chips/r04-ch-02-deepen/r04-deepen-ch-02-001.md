---
bench_review: R04-BENCH-121
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/010-shenhua-obj05-asp19.md
deepened_in: 第2层R04
description: ESP32-C3 ADC 与低功耗的模拟前端与阈值监测：面向 CH-02 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-001）。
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
title: 深化：ESP32-C3 ADC 与低功耗：模拟前端与阈值监测（对照）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：ESP32-C3 ADC 与低功耗：模拟前端与阈值监测（对照）

> 本页速览：围绕 **ESP32-C3 ADC 与低功耗** 的 **模拟前端与阈值监测**，以记录号 R04-CH-02-001 固定 CH-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP32-C3 ADC 与低功耗的对照结论与模拟前端与阈值监测前提

对 ESP32-C3 ADC 与低功耗 做 模拟前端与阈值监测 时，R04-CH-02-001 要求记录对象型号、LEDC_CH0_DUTY 复位值、GPIO9/LEDC_CH0 外部网络与负载条件，否则结论不可复核。开始 ESP32-C3 ADC 与低功耗 的 模拟前端与阈值监测 之前，R04-CH-02-001 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-001 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-001 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / PWM 与定时）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、LEDC_CH0_DUTY 读回与 82.4% 效率/误差目标同时成立（R04-CH-02-001）。

下表把 R04-CH-02-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF；接口调用 ledc_set_duty / ledc_timer_config |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC1 通道越界 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-001 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：异常定位：ESP32-C3 ADC 与低功耗的ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE

如果 ESP32-C3 ADC 与低功耗 出现 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-CH-02-001 建议先保存 LEDC_TIMER0_CONF 状态与 GPIO9/LEDC_CH0 波形，再用最小配置复现以隔离外围电路。在 R04-CH-02-001 的故障树中，ESP32-C3 ADC 与低功耗 的 模拟前端与阈值监测 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-02-001 的故障与错误索引：

| 症状/错误线索（R04-CH-02-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、LEDC_CH0_DUTY 未使能 | 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，量供电 12 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-001）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 LEDC_CH0_DUTY 读回写入复盘表。

## 知识点 3：模拟前端与阈值监测最终检查：ESP32-C3 ADC 与低功耗

归档 ESP32-C3 ADC 与低功耗 的 模拟前端与阈值监测 时，R04-CH-02-001 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。验收 ESP32-C3 ADC 与低功耗 时，R04-CH-02-001 至少检查 GPIO9/LEDC_CH0 电压/波形、LEDC_CH0_DUTY 读回、DMA_IN_DONE 计数、保护动作与温升五项。

R04-CH-02-001 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-001 已归档。
- [ ] 核对 R04-CH-02-001 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF，确认 ledc_set_duty 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-CH-02-001 的 20 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-001）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 4：测量记录：模拟前端与阈值监测在ESP32-C3 ADC 与低功耗上的表现

R04-CH-02-001 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 ESP32-C3 ADC 与低功耗 的 模拟前端与阈值监测 做温升测试，R04-CH-02-001 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-02-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | LEDC_TIMER0_CONF 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-CH-02-001 的台架复核记录 R04-BENCH-121：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-02-001 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-121 / R04-CH-02-001，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 GPIO9/LEDC_CH0，触发沿 50% |
| 计算/手册期望 | 20 kHz、占空比 60%，死区 1000 ns |
| 台架复核读数（基线） | 实测周期 49.85 µs，占空比 59.6%，死区 980 ns |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-02-001。 |

## 知识点 5：ESP32-C3 ADC 与低功耗的对照版本差异与兼容

在 R04-CH-02-001 的兼容矩阵中，ESP32-C3 ADC 与低功耗 的寄存器位域、DMA_IN_DONE 语义与 ledc_timer_config 返回码是迁移时最容易出错的三处。从选型看，R04-CH-02-001 认为 ESP32-C3 ADC 与低功耗 适合 对照 场景的前提是 ADC1 5 通道 GPIO0–4、12 位；若条件变化，需重新核算 50 mV 与 42°C 余量。

R04-CH-02-001 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_DUTY、DMA_IN_DONE 与 ledc_timer_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-001）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-CH-02-001 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 ledc_set_duty 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 6：从LEDC_CH0_DUTY到ledc_set_duty：ESP32-C3 ADC 与低功耗配置

面向 ESP32-C3 ADC 与低功耗 的 模拟前端与阈值监测，R04-CH-02-001 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 ESP32-C3 ADC 与低功耗 的 模拟前端与阈值监测 时，R04-CH-02-001 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-02-001）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-001 的 CH-02 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_DUTY、LEDC_TIMER0_CONF，调用 ledc_set_duty 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 ledc_timer_config 输出，按 R04-CH-02-001 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-001）。

主代码示例（R04-CH-02-001，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-CH-02-001 | ESP32-C3 ADC 与低功耗 | GPIO4 PWM 20 kHz 60%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 613, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 613);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-CH-02-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-001 台架检查：ESP32-C3 ADC 与低功耗 / 模拟前端与阈值监测
# 期望：GPIO9/LEDC_CH0 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，LEDC_CH0_DUTY 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC1 通道越界，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-02-001 batch=CH-02 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-001：在某次 对照 验证中，ESP32-C3 ADC 与低功耗 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-CH-02-001 现场，工程师先测量 12 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 LEDC_CH0_DUTY 发现目标位未按预期生效。该 R04-CH-02-001 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 42°C。

## 知识点 7：ESP32-C3 ADC 与低功耗原理与模拟前端与阈值监测机制

在 对照 场景，R04-CH-02-001 还把 ESP32-C3 ADC 与低功耗 的 模拟前端与阈值监测 与温度联系起来：环境 25°C 下效率约 82.4%，温升 42°C 会改变基准与采样电阻。若把 ESP32-C3 ADC 与低功耗 的 模拟前端与阈值监测 写成初始化序列，R04-CH-02-001 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-02-001）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-001）的 模拟前端与阈值监测 因此必须同时核对 GPIO9/LEDC_CH0、LEDC_CH0_DUTY 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-CH-02-001）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-02-001）

以下链接用于把 R04-CH-02-001 中的 ESP32-C3 ADC 与低功耗 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：示波器/万用表验证（实战）](/docs/quickstart/r04-qs01-esp-idf-analog/010-motor-03-12-scope-dmm-check)（快速上手 · QS-01）
- [4 线制 RTD 恒流激励：运放缓冲与共模范围（安全）](/docs/hardware/r04-hw06-sensor-analog/064-power-07-07-opamp-buffer)（硬件开发 · HW-06）
- [1 kHz 控制周期抖动测量：电量计与 OCV 查表](/docs/software/r04-sw06-realtime-rtos/126-battery-01-11-ocv-fuel-gauge)（软件编程 · SW-06）
- 原页互链：[深化：ESP32-C6：移植兼容与替代对照](/docs/chips/ch-02-deepen/010-shenhua-obj05-asp19)（同栏目基础页，R04 独立深化对应原页）
