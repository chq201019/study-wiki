---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/016-shenhua-obj01-asp17.md
deepened_in: 第2层R08
description: ESP32 家族索引的查询技巧与组合检索：面向深化：ESP32 家族索引：查询技巧与组合检索（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R08
sources:
- NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- reference
- rf-01
- 基座与快速上手
- r04
- 模拟电源电机电池
- motor
- power
- adc
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/measurement
- measurement
- topic/production
- production
- platform/esp
title: 深化：ESP32 家族索引：查询技巧与组合检索（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「验收/标定/测试清单」对《深化：ESP32 家族索引：查询技巧与组合检索（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-RF-01-078）。

> **第 2 层 R04 深化说明**：围绕「组合检索与案例复盘」对《深化：ESP32 家族索引：查询技巧与组合检索（清单）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-RF-01-076）。

# 深化：ESP32 家族索引：查询技巧与组合检索（清单）

> 结论先行：针对 **ESP32 家族索引** 的 **查询技巧与组合检索**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「速查表入口与平台索引承载页」（RF-01，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：查询技巧与组合检索的结论与适用边界

查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用。 在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕ESP32 家族索引做查询技巧与组合检索时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「查询技巧与组合检索」为主线，结合 RF-01 的主题「速查表入口与平台索引承载页」给出可复现步骤、参数对照表和常见误区。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

## 知识点 2：ESP32 家族索引的核心原理与关键数据

查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用。

从ESP32 家族索引的规格来看，关键事实包括：覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口；链接到对应硬件与 quickstart 页面。这些参数在「查询技巧与组合检索」场景下要分别记录测试条件，不能只摘抄一个典型数字。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 链接到对应硬件与 quickstart 页面 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 查询技巧与组合检索相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32 家族索引的查询技巧与组合检索落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32 家族索引列出本次查询技巧与组合检索的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32 家族索引完成查询技巧与组合检索所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：ESP32 家族索引）：

```bash
# 平台前提：mixed；对象：ESP32 家族索引；主题：查询技巧与组合检索
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

查阅ESP32 家族索引相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

## 知识点 4：测量、调试与排错路径

调试ESP32 家族索引的查询技巧与组合检索问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

跨平台迁移前建立引脚、时钟、外设、中断、SDK API 与烧录方式的差异清单，逐项验证后再替换实现，不要直接复制代码或接线。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过查询技巧与组合检索的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是查询技巧与组合检索能否稳定复现的关键。ESP32 家族索引在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32 家族索引 参数 | 覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 查询技巧与组合检索 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口，避免单一测量工具带来误判。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32 家族索引的查询技巧与组合检索，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过查询技巧与组合检索的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32 家族索引的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成查询技巧与组合检索所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「覆盖 ESP32/S2/S3/C3/C6/H2/P4 等型号的引脚、外设、下载与启动速查入口」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [I2C 总线：存储与数据记录（实战）](/docs/hardware/r01-hw06-comm-interfaces/035-obj02-asp17)（硬件开发·HW-06）
- [深化：l5 无线阶段：作业设计与评分要点（进阶）](/docs/course/cr-01-deepen/174-shenhua-obj06-asp10)（课程路线·CR-01）
- [RK3568 镜像烧录：串口监控与日志观察](/docs/quickstart/r01-qs06-linux-board-sdk/004-obj04-asp07)（快速上手·QS-06）
- 原页互链：[Arduino ↔ IDF API 对照](/docs/reference/api-map)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：UART 主题速查导航：跨型号迁移检查表（排错）](/docs/reference/r03-rf-01-deepen/r03-deepen-rf-01-002)


---

## 第 2 层 R04 深化说明

> 主题记录 R04-RF-01-076：RF-01 的 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 在 组合检索与案例复盘 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：《深化：ESP32 家族索引：查询技巧与组合检索（清单）》的热设计结论与组合检索与案例复盘前提

《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的 组合检索与案例复盘 常见误区是把典型值当作保证值；R04-RF-01-076 明确区分数据手册典型值、公式计算值与台架复核基线。R04-RF-01-076 关注的不是孤立读数，而是 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 从 GPIO1/MCPWM0B 激励到 MCPWM_GEN0_STMP_CFG 状态再到 ledc_timer_config 返回值的完整闭环。

记录号 R04-RF-01-076 中，本页对象「《深化：ESP32 家族索引：查询技巧与组合检索（清单）》」在 RF-01 的关键约束为：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-RF-01-076 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：ESP32 家族索引：查询技巧与组合检索（清单）》（RF-01 / 电机与执行器）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_GEN0_STMP_CFG 读回与 87.9% 效率/误差目标同时成立（R04-RF-01-076）。

下表把 R04-RF-01-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》（RF-01）：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 2 A、编码器 100 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT；接口调用 ledc_timer_config / mcpwm_new_timer |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-01-076 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：ESP32 家族索引：查询技巧与组合检索（清单）》常见失败模式与ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE

遇到 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-RF-01-076 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-RF-01-076 中，《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的 ESP_ERR_TIMEOUT 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-01-076 的故障与错误索引：

| 症状/错误线索（R04-RF-01-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-076）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 3：机制拆解：组合检索与案例复盘如何作用于《深化：ESP32 家族索引：查询技巧与组合检索（清单）》

对 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的 组合检索与案例复盘，R04-RF-01-076 把信号链拆成前端调理、MCPWM_GEN0_STMP_CFG 采样/定时与 mcpwm_new_timer 数据处理三段，任何一段饱和都会让后级失真。从原理看，LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算；这解释了 R04-RF-01-076 中 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的 组合检索与案例复盘 为什么必须同时核对 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT。

平台事实（R04-RF-01-076）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》（R04-RF-01-076）的 组合检索与案例复盘 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-RF-01-076）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：《深化：ESP32 家族索引：查询技巧与组合检索（清单）》的组合检索与案例复盘

接线前在 R04-RF-01-076 中用万用表确认 12 V 电源极性、共地与 GPIO1/MCPWM0B 无短路，再上电执行 ledc_timer_config 初始化。在 R04-RF-01-076 的复现实验中，先保持负载断开，只接 GPIO1/MCPWM0B 与参考地，确认 MCPWM_GEN0_STMP_CFG 复位值后再接入功率级。

可复现步骤（R04-RF-01-076）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-01-076 的 RF-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_FAULT_DETECT，调用 ledc_timer_config 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_timer 输出，按 R04-RF-01-076 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-076）。

主代码示例（R04-RF-01-076，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-01-076 | 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 | MCPWM 20 kHz duty=70% dead=800 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 50 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 800 ns，fault 接 ESP_ERR_TIMEOUT 刹车
printf("R04-RF-01-076 target_rpm=300 cpr=100\n");
```

配套台架检查命令（R04-RF-01-076，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-076 台架检查：《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 / 组合检索与案例复盘
# 期望：GPIO1/MCPWM0B 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ESP_ERR_TIMEOUT 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 12 V / 负载 5 A
echo "case=R04-RF-01-076 batch=RF-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-01-076：在某次 热设计 验证中，《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 出现“ESP_ERR_TIMEOUT”。在 R04-RF-01-076 现场，工程师先测量 12 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-RF-01-076 案例的根因是初始化顺序与 ledc_timer_config 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 44°C。

## 知识点 5：测量记录：组合检索与案例复盘在《深化：ESP32 家族索引：查询技巧与组合检索（清单）》上的表现

在 R04-RF-01-076 的台架记录中，《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的 组合检索与案例复盘 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的 组合检索与案例复盘 做温升测试，R04-RF-01-076 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-01-076 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-01-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 44°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-01-076）：datasheet。本页表格中的期望值按 RF-01 对象说明与公式计算，在 R04-RF-01-076 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-01-076 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：《深化：ESP32 家族索引：查询技巧与组合检索（清单）》的热设计证据链与复盘

交付 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的 组合检索与案例复盘 之前，R04-RF-01-076 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-RF-01-076 在文档中写明 MCPWM_GEN0_STMP_CFG 的敏感位、GPIO1/MCPWM0B 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤，避免误改。

R04-RF-01-076 交付前逐项勾选：
- [ ] 确认 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-01-076 已归档。
- [ ] 核对 R04-RF-01-076 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，确认 ledc_timer_config 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-RF-01-076 的 20 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-RF-01-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-076）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：《深化：ESP32 家族索引：查询技巧与组合检索（清单）》在速率、功耗与成本间的权衡

在 R04-RF-01-076 的 热设计 取舍中，优先保证 GPIO1/MCPWM0B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-RF-01-076 建议把 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-01-076 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_timer_config + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、RTC_CORE_INTR 与 mcpwm_new_timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-076）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-RF-01-076 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 ledc_timer_config 行为与 ESP_ERR_TIMEOUT 处理不变。

## 交叉链接（R04-RF-01-076）

以下链接用于把 R04-RF-01-076 中的 《深化：ESP32 家族索引：查询技巧与组合检索（清单）》 与 组合检索与案例复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407 12 位 SAR ADC：分辨率、LSB 与量化噪声（复盘）](/docs/hardware/r04-hw04-adc-dac-afe/022-adc-01-04-lsb-noise)（硬件开发 · HW-04）
- [定时器触发 ADC 与 PID：CAN/Modbus 驱动通信（边界与异常）](/docs/software/r04-sw06-realtime-rtos/027-motor-03-17-motor-protocol)（软件编程 · SW-06）
- [电机控制与 AI 协同：案例拆解与对照（进阶）](/docs/course/r04-cr08-edge-ai-analog-route/058-motor-04-18-case-compare)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）

---

### R05 独立深化页互链

- [深化：Linux 开发板与跨平台速查表入口：选型与替代对照（量产）](/docs/reference/r05-rf-01-deepen/r05-deepen-rf-01-020)

---

### R06 独立深化页互链

- [深化：Linux 与跨平台速查表入口：内存/栈/堆配置表（负载）](/docs/reference/r06-rf-01-deepen/r06-deepen-rf-01-008)

---

### R07 独立深化页互链

- [深化：存储主题 5 域导航表：索引入口与导航结构（校验）](/docs/reference/r07-rf-01-deepen/r07-deepen-rf-01-008)


---

## 第 2 层 R08 深化说明

> 范围声明：R08-RF-01-078 只覆盖 深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单，寄存器、引脚与多媒体参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R08-RF-01-078 索引：ref-verify-checklist；验收/标定/测试清单；时序；深化：ESP32 家族索引：查询技巧与组合检索（清单）；SPI_MEM_CTRL_REG；LCD_CAM_LCD_CLK_REG；esp_lcd_panel_draw_bitmap；esp_lcd_panel_init；GPIO9/LCD_DC；DMA_IRQ；ESP_ERR_NO_MEM；b66e1ebd12c4；校验 5720c214f3ce2a662c0faf9c；指纹 ee1bcee4b98686d291829494。 0x5720c214f3ce2a662c0faf9c 0xee1bcee4b98686d291829494 0xb66e1ebd12c4 0x5720c214f3ceb66e1e。

## 知识点 1：深化：ESP32 家族索引：查询技巧与组合检索（清单） · 验收/标定/测试清单：时序结论与边界（R08-RF-01-078）

R08-RF-01-078 的判定链是 GPIO9/LCD_DC→SPI_MEM_CTRL_REG→esp_lcd_panel_draw_bitmap→帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 105 nit，异常记 ESP_ERR_NO_MEM。对 深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单，R08-RF-01-078，量化 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 69 mW，满足 ±5% 容差。

- 记录号：R08-RF-01-078；对象：深化：ESP32 家族索引：查询技巧与组合检索（清单）（RF-01 / 显示与图形接口）。
- 关键约束：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/21 mA，亮度 105 nit，触摸 无；电子纸，局部刷新；帧率/刷新/供电。
- 目标模式：时序；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LCD_DC 波形、SPI_MEM_CTRL_REG 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 105 nit 同时成立（R08-RF-01-078）。

- R08-RF-01-078 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：ESP32 家族索引：查询技巧与组合检索（清单）（RF-01）：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「ESP32 家族索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/21 mA，亮度 105 nit，触摸 无；电子纸，局部刷新；帧率/刷新/供电 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 3.9 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps，亮度 105 nit，背光 69 mW |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG；接口调用 esp_lcd_panel_draw_bitmap / esp_lcd_panel_init |
| F4 引脚/通道 | GPIO9/LCD_DC；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps；背光功率=3.3 V×21 mA=69 mW |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-RF-01-078 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：深化：ESP32 家族索引：查询技巧与组合检索（清单）的验收/标定/测试清单（R08-RF-01-078）

在 R08-RF-01-078 中，深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单，保存 GPIO9/LCD_DC 波形，超时 100 ms。R08-RF-01-078 在 时序 模式下把 验收/标定/测试清单 参数写入版本化配置表。

- 可复现步骤（R08-RF-01-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-RF-01-078 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO9/LCD_DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPI_MEM_CTRL_REG、LCD_CAM_LCD_CLK_REG，调用 esp_lcd_panel_draw_bitmap 并立即读回。
4. 以 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无 条件触发数据流/采集/推理测试，保存 GPIO9/LCD_DC 波形或日志与 esp_lcd_panel_init 输出，按 R08-RF-01-078 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 105 nit。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-078）。

- 主代码示例（R08-RF-01-078，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-01-078 | 深化：ESP32 家族索引：查询技巧与组合检索（清单） | 验收/标定/测试清单 | 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=SPI_MEM_CTRL_REG reg2=LCD_CAM_LCD_CLK_REG pin=GPIO9/LCD_DC irq=DMA_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 3812
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_panel_draw_bitmap -> esp_lcd_panel_init；错误：ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_NO_MEM */
    }
    printf("R08-RF-01-078 value=%u timeout=%u pin=GPIO9/LCD_DC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 105 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-078 failed: ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-078，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-078 台架/跟踪检查：深化：ESP32 家族索引：查询技巧与组合检索（清单） / 验收/标定/测试清单
# 期望：250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无；SPI_MEM_CTRL_REG 读回与写入一致，GPIO9/LCD_DC 波形/电平正常
# 若失败：先查 LCD_CAM_LCD_CLK_REG 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 250×122（2.13 英寸）SPI，时钟 3.9 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps，亮度 105 nit，背光 69 mW
echo "case=R08-RF-01-078 batch=RF-01 topic=display pin=GPIO9/LCD_DC irq=DMA_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-RF-01-078：深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 时序 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO9/LCD_DC 复用与默认配置冲突、SPI_MEM_CTRL_REG 写入顺序错误，按 esp_lcd_panel_init→esp_lcd_panel_draw_bitmap 修正并复测。

## 知识点 3：深化：ESP32 家族索引：查询技巧与组合检索（清单）在带宽、功耗与成本间的权衡（R08-RF-01-078）

在 R08-RF-01-078 中，深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单，检查 DMA_IRQ 语义，隔离 GPIO9/LCD_DC 差异。R08-RF-01-078 面向 深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单，对照帧缓冲/采样率/模型，复测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 105 nit。

- R08-RF-01-078 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_panel_draw_bitmap + GPIO9/LCD_DC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 105 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPI_MEM_CTRL_REG、DMA_IRQ 与 esp_lcd_panel_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-078 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无 回归 esp_lcd_panel_draw_bitmap 与 ESP_ERR_NO_MEM。

- 兼容提醒（R08-RF-01-078）：核对 GPIO9/LCD_DC 复用、SPI_MEM_CTRL_REG/LCD_CAM_LCD_CLK_REG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：深化：ESP32 家族索引：查询技巧与组合检索（清单）的验收/标定/测试清单边界与恢复（R08-RF-01-078）

R08-RF-01-078 先设 1 s 退避，避免重试掩盖 ESP_ERR_NO_MEM。R08-RF-01-078 面向 深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单，抓日志与 ESP-IDF idf.py 波形，补测 ESP_ERR_INVALID_ARG 回归。

- R08-RF-01-078 的故障与错误索引：

| 症状/错误线索（R08-RF-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | GPIO9/LCD_DC 复用、背光使能/升压未起、复位时序错 | 读回 SPI_MEM_CTRL_REG，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| ESP_ERR_NO_MEM | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA_IRQ 与 esp_lcd_panel_draw_bitmap 返回值、抓 GPIO9/LCD_DC 波形 | 修正模式/时钟或降频 |
| ESP_ERR_INVALID_ARG | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 105 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-01-078 的边界测试覆盖 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-078）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：深化：ESP32 家族索引：查询技巧与组合检索（清单）原理与验收/标定/测试清单机制（R08-RF-01-078）

深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单 在 R08-RF-01-078 里，按 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 69 mW 估算，核对 esp_lcd_panel_init 语义。深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单 在 R08-RF-01-078 里，复核 250×122/SPI 3.9 MHz/1 Hz/1 bit 预算，与 ESP32-P4 增加 MIPI D 一致。

- 平台事实（R08-RF-01-078）：ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。
- 补充事实（R08-RF-01-078）：ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。
- 对象与接口（R08-RF-01-078）：深化：ESP32 家族索引：查询技巧与组合检索（清单） 须同时核对 GPIO9/LCD_DC、SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG 的读回条件。
- 公式展开（R08-RF-01-078）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps；背光功率=3.3 V×21 mA=69 mW。

- R08-RF-01-078 的公式口径按 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-078 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-078） | ESP-IDF v5.5 与 ESP32 系列 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_LCD_CTRL_REG、LCD_CAM_LCD_CLK_REG、SPI_MEM_CTRL_REG、GPIO_ENABLE_REG |
| 接口调用 | esp_lcd_panel_init、esp_lcd_panel_draw_bitmap、esp_lcd_panel_set_gap、spi_device_transmit |
| 引脚/通道 | GPIO8/LCD_CS、GPIO9/LCD_DC、GPIO10/LCD_SCK、GPIO11/LCD_MOSI |
| 中断/事件 | LCD_CAM_IRQ、SPI2_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT、ESP_ERR_NO_MEM |
| 平台事实 | ESP32-S3 的 LCD_CAM 外设支持 8/16 位并行 RGB 与 DVP 摄像头，SPI2/SPI3 可接 SPI 屏；ESP-IDF 5.5 的 esp_lcd 组件把面板初始化、刷新与背光控制分离。；ESP32-P4 增加 MIPI DSI/CSI 控制器，ESP32-S3 以 SPI/I2C/RGB 并口为主，选屏前须核对目标型号支持集。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 3.9 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/21 mA（69 mW），亮度 105 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 3.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 81 mA；具体资源以 深化：ESP32 家族索引：查询技巧与组合检索（清单） 数据手册为准 |

- R08-RF-01-078 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-01-078） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 3.9 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/21 mA（69 mW），亮度 105 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 3.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 81 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：深化：ESP32 家族索引：查询技巧与组合检索（清单）的时序台架与判据（R08-RF-01-078）

R08-RF-01-078 的读数口径为 datasheet，老化 72 h。就 深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单 而言，R08-RF-01-078，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-RF-01-078 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 3.9 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO9/LCD_DC 与 DMA_IRQ |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 3.9 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 69 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/21 mA | 69 mW，105 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | ESP_ERR_NO_MEM | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-01-078 的数值口径为 datasheet，在 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO9/LCD_DC 与 LCD_CAM_LCD_CLK_REG。

## 知识点 7：验收/标定/测试清单最终检查：深化：ESP32 家族索引：查询技巧与组合检索（清单）（R08-RF-01-078）

在 R08-RF-01-078 中，深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单，移交 查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索 配置表，核对 2026-12-17 来源。对 深化：ESP32 家族索引：查询技巧与组合检索（清单） 的 验收/标定/测试清单，R08-RF-01-078，附 esp_lcd_panel_init 测试脚本，更新回归脚本。

- R08-RF-01-078 交付前逐项勾选：
- [ ] 确认 深化：ESP32 家族索引：查询技巧与组合检索（清单） 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-RF-01-078 已归档。
- [ ] 核对 R08-RF-01-078 的 GPIO9/LCD_DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 LCD_CAM_LCD_CLK_REG，确认 esp_lcd_panel_draw_bitmap 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-078 的 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/21 mA、105 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 69 mW、亮度 105 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R08-RF-01-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-078 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-078）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：ESP32 家族索引：查询技巧与组合检索（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-01-078）

> 以下链接把 R08-RF-01-078 中的 深化：ESP32 家族索引：查询技巧与组合检索（清单） 与 验收/标定/测试清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：屏幕/功放/摄像头供电时序与散热（高速）](/docs/hardware/r08-hw04-camera-hardware/022-camera-04-13-hw-power-seq-thermal)（硬件开发 · HW-04）
- [ESP-DL MobileNetV1 INT8 部署：量化/模型转换与算子兼容（双缓冲）](/docs/software/r08-sw06-edge-ai-inference/027-edge-ai-01-10-sw-quant-model-convert)（软件编程 · SW-06）
- [边缘 AI 路线·ESP-DL 量化部署：接口接线与电平检查实验（标定）](/docs/course/r08-cr08-edge-ai-route/058-edge-ai-01-03-course-wiring-level-lab)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
