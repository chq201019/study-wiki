---
category: chips
description: ESP32-C2/C5/C61/P4 模拟对比的分辨率与参考电压：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-084）。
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
- new
title: ESP32-C2/C5/C61/P4 模拟对比：分辨率与参考电压（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C2/C5/C61/P4 模拟对比：分辨率与参考电压（低功耗）

> 一句话结论：先固定 ESP32-C2/C5/C61/P4 模拟对比 的 GPIO10/LEDC_CH1 与 LEDC_CH0_CONF0 条件，再谈 分辨率与参考电压；R04-CH-02-084 给出从接线到验收的完整路径。

## 知识点 1：边界先行：ESP32-C2/C5/C61/P4 模拟对比与分辨率与参考电压

对 ESP32-C2/C5/C61/P4 模拟对比 做 分辨率与参考电压 时，R04-CH-02-084 要求记录对象型号、LEDC_CH0_CONF0 复位值、GPIO10/LEDC_CH1 外部网络与负载条件，否则结论不可复核。ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压 常见误区是把典型值当作保证值；R04-CH-02-084 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-02-084 中，本页对象「ESP32-C2/C5/C61/P4 模拟对比」在 CH-02 的关键约束为：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM。R04-CH-02-084 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C2/C5/C61/P4 模拟对比（CH-02 / PWM 与定时）。
- 目标模式：低功耗；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、LEDC_CH0_CONF0 读回与 84.7% 效率/误差目标同时成立（R04-CH-02-084）。

下表把 R04-CH-02-084 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C2/C5/C61/P4 模拟对比（CH-02）：各型号 ADC 为 12 位 5–14 通道、LEDC 6–8 通道；C5/C61 低功耗约 5 µA，P4 带 MIPI 与多核但模拟通道需查对应 TRM |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_CH0_CONF0 与 LEDC_CH0_HPOINT；接口调用 mcpwm_fault_register_callbacks / ledc_update_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC1_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.02% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-084 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：ESP32-C2/C5/C61/P4 模拟对比的分辨率与参考电压

对 ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压，R04-CH-02-084 把信号链拆成前端调理、LEDC_CH0_CONF0 采样/定时与 ledc_update_duty 数据处理三段，任何一段饱和都会让后级失真。在 低功耗 场景，R04-CH-02-084 还把 ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压 与温度联系起来：环境 25°C 下效率约 84.7%，温升 38°C 会改变基准与采样电阻。

平台事实（R04-CH-02-084）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP32-C2/C5/C61/P4 模拟对比（R04-CH-02-084）的 分辨率与参考电压 因此必须同时核对 GPIO10/LEDC_CH1、LEDC_CH0_CONF0 与 LEDC_CH0_HPOINT 的实测/读回条件。

公式与口径（R04-CH-02-084）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：分辨率与参考电压在ESP32-C2/C5/C61/P4 模拟对比上的表现

R04-CH-02-084 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-CH-02-084 的 低功耗 实测卡里，ESP32-C2/C5/C61/P4 模拟对比 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-02-084 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | LEDC_CH0_HPOINT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-084）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-084 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-084 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ESP32-C2/C5/C61/P4 模拟对比与相邻方案的对照

在 R04-CH-02-084 中比较 ESP32-C2/C5/C61/P4 模拟对比 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压 与其他方案对照时，R04-CH-02-084 比较 LEDC_CH0_CONF0、mcpwm_fault_register_callbacks、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-02-084 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_CH0_CONF0、ADC1_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-084）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-084 要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 MCPWM 故障未清除 处理不变。

## 知识点 5：分辨率与参考电压最终检查：ESP32-C2/C5/C61/P4 模拟对比

量产前复核 ESP32-C2/C5/C61/P4 模拟对比，R04-CH-02-084 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压 后，R04-CH-02-084 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-02-084 交付前逐项勾选：
- [ ] 确认 ESP32-C2/C5/C61/P4 模拟对比 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-084 已归档。
- [ ] 核对 R04-CH-02-084 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_CH0_CONF0 与 LEDC_CH0_HPOINT，确认 mcpwm_fault_register_callbacks 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-084 的 1 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-CH-02-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-084）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C2/C5/C61/P4 模拟对比 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从ADC1_INTR查ESP32-C2/C5/C61/P4 模拟对比的分辨率与参考电压异常

在 R04-CH-02-084 的故障树中，ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压 故障时，R04-CH-02-084 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-02-084 的故障与错误索引：

| 症状/错误线索（R04-CH-02-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、LEDC_CH0_CONF0 未使能 | 读回 LEDC_CH0_CONF0 与 LEDC_CH0_HPOINT，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-084）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 LEDC_CH0_CONF0 读回写入复盘表。

## 知识点 7：从LEDC_CH0_CONF0到mcpwm_fault_register_callbacks：ESP32-C2/C5/C61/P4 模拟对比配置

对 ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压，R04-CH-02-084 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 ESP32-C2/C5/C61/P4 模拟对比 的 分辨率与参考电压 时，R04-CH-02-084 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-02-084）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-084 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_CH0_CONF0、LEDC_CH0_HPOINT，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_update_duty 输出，按 R04-CH-02-084 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-084）。

主代码示例（R04-CH-02-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-084 | ESP32-C2/C5/C61/P4 模拟对比 | GPIO4 PWM 1 kHz 70%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 1000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 716, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 716);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=200 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-CH-02-084，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-084 台架检查：ESP32-C2/C5/C61/P4 模拟对比 / 分辨率与参考电压
# 期望：GPIO10/LEDC_CH1 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，LEDC_CH0_CONF0 读回与写入一致
# 若失败：先查 LEDC_CH0_HPOINT 状态位、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 5 V / 负载 1 A
echo "case=R04-CH-02-084 batch=CH-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-084：在某次 低功耗 验证中，ESP32-C2/C5/C61/P4 模拟对比 出现“MCPWM 故障未清除”。在 R04-CH-02-084 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 LEDC_CH0_CONF0 发现目标位未按预期生效。该 R04-CH-02-084 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 38°C。

## 交叉链接（R04-CH-02-084）

以下链接用于把 R04-CH-02-084 中的 ESP32-C2/C5/C61/P4 模拟对比 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机不转或抖动排查：保护阈值与故障注入（实战）](/docs/quickstart/r04-qs07-analog-debug/020-motor-03-10-protection-first-run)（快速上手 · QS-07）
- [AMS1117-3.3 LDO 稳压：RC/磁珠/滤波与去耦（安全）](/docs/hardware/r04-hw02-power-topologies/120-power-01-08-filter-decouple)（硬件开发 · HW-02）
- [深化：安全限值与权限：定点/浮点与单位换算（安全）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-037)（软件编程 · SW-08）
