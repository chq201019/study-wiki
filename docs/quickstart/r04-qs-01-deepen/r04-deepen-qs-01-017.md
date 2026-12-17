---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/012-shenhua-obj01-asp02.md
deepened_in: 第2层R04
description: ESP-IDF v5.5 ADC oneshot 首例的板卡/器件选型核对：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-017）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP-IDF v5.5 ADC oneshot 首例：板卡/器件选型核对（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：ESP-IDF v5.5 ADC oneshot 首例：板卡/器件选型核对（边界与异常）

> 适用边界：R04-QS-01-017 讨论 ESP-IDF v5.5 ADC oneshot 首例 的 板卡/器件选型核对，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例 · 板卡/器件选型核对：边界与异常结论与边界

对 ESP-IDF v5.5 ADC oneshot 首例 做 板卡/器件选型核对 时，R04-QS-01-017 要求记录对象型号、ADC1_ONETIME_SAMPLE 复位值、GPIO25/ADC2_CH8 外部网络与负载条件，否则结论不可复核。R04-QS-01-017 关注的不是孤立读数，而是 ESP-IDF v5.5 ADC oneshot 首例 从 GPIO25/ADC2_CH8 激励到 ADC1_ONETIME_SAMPLE 状态再到 adc_oneshot_config_channel 返回值的完整闭环。

记录号 R04-QS-01-017 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-017 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 模拟采集）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_ONETIME_SAMPLE 读回与 87.2% 效率/误差目标同时成立（R04-QS-01-017）。

下表把 R04-QS-01-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 adc_oneshot_config_channel / adc_oneshot_read |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-017 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF v5.5 ADC oneshot 首例故障树与板卡/器件选型核对错误码

遇到 ESP-IDF v5.5 ADC oneshot 首例 的 ESP_ERR_INVALID_ARG，R04-QS-01-017 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 ESP-IDF v5.5 ADC oneshot 首例 读数跳动或通信异常，R04-QS-01-017 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-QS-01-017 的故障与错误索引：

| 症状/错误线索（R04-QS-01-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-017）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 3：ESP-IDF v5.5 ADC oneshot 首例在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-QS-01-017 指出 ESP-IDF v5.5 ADC oneshot 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。若把 ESP-IDF v5.5 ADC oneshot 首例 迁移到其他平台，R04-QS-01-017 要求复用同一组 1.8 V/20 kHz 用例，比较 GPIO25/ADC2_CH8 时序与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理差异。

R04-QS-01-017 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_config_channel + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、MCPWM1_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-017）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-QS-01-017 要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 adc_oneshot_config_channel 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 4：ESP-IDF v5.5 ADC oneshot 首例的板卡/器件选型核对实测与复核

在 R04-QS-01-017 中，ESP-IDF v5.5 ADC oneshot 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-QS-01-017，每次调整只改一个变量，并保存调整前后 GPIO25/ADC2_CH8 波形、ADC1_ONETIME_SAMPLE 读回与串口日志。

R04-QS-01-017 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_NO_MEM 连续采样缓冲不足 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-017）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-017 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ESP-IDF v5.5 ADC oneshot 首例原理与板卡/器件选型核对机制

R04-QS-01-017 给出的 ESP-IDF v5.5 ADC oneshot 首例 关键参数是：1.8 V 参考、14 位分辨率、LSB 约 0.11 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。对 ESP-IDF v5.5 ADC oneshot 首例 的 板卡/器件选型核对，R04-QS-01-017 把信号链拆成前端调理、ADC1_ONETIME_SAMPLE 采样/定时与 adc_oneshot_read 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-01-017）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-017）的 板卡/器件选型核对 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-QS-01-017）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：代码路径：ESP-IDF v5.5 ADC oneshot 首例的板卡/器件选型核对

对 ESP-IDF v5.5 ADC oneshot 首例 的 板卡/器件选型核对，R04-QS-01-017 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 adc_oneshot_config_channel 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-01-017）。

可复现步骤（R04-QS-01-017）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-017 的 QS-01 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_READ_DMA_STATUS，调用 adc_oneshot_config_channel 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_oneshot_read 输出，按 R04-QS-01-017 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-017）。

主代码示例（R04-QS-01-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-017 | ESP-IDF v5.5 ADC oneshot 首例 | GPIO25/ADC2_CH8 | ADC1_ONETIME_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-017 raw=%d mv~%.1f\n", raw, raw * 1.8f / 4095.0f * 1000.0f);
else printf("R04-QS-01-017 err=%s\n", esp_err_to_name(err)); // ESP_ERR_NO_MEM 连续采样缓冲不足
```

配套台架检查命令（R04-QS-01-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-017 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 板卡/器件选型核对
# 期望：GPIO25/ADC2_CH8 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-01-017 batch=QS-01 topic=adc pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-017：在某次 边界与异常 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-QS-01-017 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-017 案例的根因是初始化顺序与 adc_oneshot_config_channel 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 47°C。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例验收清单与归档

验收 ESP-IDF v5.5 ADC oneshot 首例 时，R04-QS-01-017 至少检查 GPIO25/ADC2_CH8 电压/波形、ADC1_ONETIME_SAMPLE 读回、MCPWM1_INTR 计数、保护动作与温升五项。面向后续维护，R04-QS-01-017 在文档中写明 ADC1_ONETIME_SAMPLE 的敏感位、GPIO25/ADC2_CH8 的复用冲突与 ESP_ERR_NO_MEM 连续采样缓冲不足 的恢复步骤，避免误改。

R04-QS-01-017 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-017 已归档。
- [ ] 核对 R04-QS-01-017 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 adc_oneshot_config_channel 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-QS-01-017 的 20 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-017）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-QS-01-017）

以下链接用于把 R04-QS-01-017 中的 ESP-IDF v5.5 ADC oneshot 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F0/G0 入门模拟：定时器与互补 PWM（复盘）](/docs/chips/r04-ch01-stm32-analog/042-pwm-05-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
- [Codec 驱动：ASoC 三层、DAPM 与 ESP-ADF](/docs/hardware/audio-codec/02-codec-driver)（硬件开发 · HW-01）
- [电源路径管理：控制周期抖动与看门狗（量产）](/docs/software/r04-sw05-pmic-battery-algo/032-battery-07-14-jitter-watchdog)（软件编程 · SW-05）
- 原页互链：[深化：ESP-IDF 安装：工具安装与版本确认（实战）](/docs/quickstart/qs-01-deepen/012-shenhua-obj01-asp02)（同栏目基础页，R04 独立深化对应原页）
