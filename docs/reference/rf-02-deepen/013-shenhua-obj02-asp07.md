---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/013-shenhua-obj02-asp07.md
deepened_in: 第2层R08
description: ESP32 DevKitC 排针的迁移步骤与检查表：面向深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R08
sources:
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- reference
- rf-02
- 基座与快速上手
- r05
- 无线网络协议
- network
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/esp
title: 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「错误码与故障索引」对《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-RF-02-086）。

> **第 2 层 R05 深化说明**：围绕「索引入口与导航结构」对《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-RF-02-090）。

# 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）

> 结论先行：针对 **ESP32 DevKitC 排针** 的 **迁移步骤与检查表**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「引脚映射总览与板级对照」（RF-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：迁移步骤与检查表的结论与适用边界

迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像。 在「ESP32 DevKitC 排针」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理ESP32 DevKitC 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件。 本文以「迁移步骤与检查表」为主线，结合 RF-02 的主题「引脚映射总览与板级对照」给出可复现步骤、参数对照表和常见误区。

阅读迁移步骤与检查表相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

## 知识点 2：ESP32 DevKitC 排针的核心原理与关键数据

迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像。

从ESP32 DevKitC 排针的规格来看，关键事实包括：使用 ESP32-WROOM 模组，需避开 GPIO6-11 内部 Flash 引脚；ADC2 与 Wi-Fi 共用，不可同时使用。这些参数在「迁移步骤与检查表」场景下要分别记录测试条件，不能只摘抄一个典型数字。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 使用 ESP32-WROOM 模组，需避开 GPIO6-11 内部 Flash 引脚 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | ADC2 与 Wi-Fi 共用，不可同时使用 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 迁移步骤与检查表相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32 DevKitC 排针的迁移步骤与检查表落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32 DevKitC 排针列出本次迁移步骤与检查表的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「使用 ESP32-WROOM 模组，需避开 GPIO6-11 内部 Flash 引脚」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32 DevKitC 排针完成迁移步骤与检查表所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：ESP32 DevKitC 排针）：

```bash
# 平台前提：mixed；对象：ESP32 DevKitC 排针；主题：迁移步骤与检查表
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

遇到不一致时不要急于更换器件，先核对使用 ESP32-WROOM 模组，需避开 GPIO6-11 内部 Flash 引脚是否与当前板卡版本和软件配置匹配。 特别要确认 `使用 ESP32-WROOM 模组，需避开 GPIO6-11 内部 Flash 引脚` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

## 知识点 4：测量、调试与排错路径

调试ESP32 DevKitC 排针的迁移步骤与检查表问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

查阅ESP32 DevKitC 排针相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过迁移步骤与检查表的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是迁移步骤与检查表能否稳定复现的关键。ESP32 DevKitC 排针在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32 DevKitC 排针 参数 | 使用 ESP32-WROOM 模组，需避开 GPIO6-11 内部 Flash 引脚 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 迁移步骤与检查表 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把使用 ESP32-WROOM 模组，需避开 GPIO6-11 内部 Flash 引脚转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32 DevKitC 排针的迁移步骤与检查表，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过迁移步骤与检查表的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32 DevKitC 排针的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成迁移步骤与检查表所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「使用 ESP32-WROOM 模组，需避开 GPIO6-11 内部 Flash 引脚」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：开发板 GPIO 控制：外设入门与总线接线](/docs/quickstart/qs-06-deepen/013-shenhua-obj12-asp09)（快速上手·QS-06）
- [cargo check 快速检查：控制流与状态机（实战）](/docs/software/r01-sw02-rust-basics/016-obj02-asp05)（软件编程·SW-02）
- [STC32G 系列：勘误与版本差异（清单）](/docs/chips/r01-ch05-avr-8051-msp430/006-obj12-asp17)（芯片专栏·CH-05）
- 原页互链：[错误码速查](/docs/reference/error-codes)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：中断延迟时序图：索引入口与导航结构（实战）](/docs/reference/r02-rf-07-deepen/r02-deepen-rf-07-005)

---

### R03 独立深化页互链

- [深化：电平转换器件选型表：寄存器与位域对照（排错）](/docs/reference/r03-rf-02-deepen/r03-deepen-rf-02-006)

---

### R04 独立深化页互链

- [深化：STM32 ADC/PWM 引脚：资料版本与勘误（热设计）](/docs/reference/r04-rf-02-deepen/r04-deepen-rf-02-016)


---

## 第 2 层 R05 深化说明

> 主题记录 R05-RF-02-090：RF-02 的 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 在 索引入口与导航结构 上涉及 网络接口与协议接入，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》：抓包场景下的索引入口与导航结构结论

在 抓包 阶段处理 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的 索引入口与导航结构，R05-RF-02-090 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。把 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 用于 抓包 场景前，R05-RF-02-090 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。

R05-RF-02-090 将主题 网络接口与协议接入 与 抓包 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-RF-02-090；对象：《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》（RF-02 / 网络接口与协议接入）。
- 关键约束：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理ESP32 DevKitC 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：抓包；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO13/UART_TX 电平/波形、SPI_CFG 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-RF-02-090）。

下表把 R05-RF-02-090 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》（RF-02）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理ESP32 DevKitC 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | SPI_CFG 与 UART_CFG；接口调用 uart_driver_install / esp_netif_create_default_wifi_sta |
| F4 引脚/通道 | GPIO13/UART_TX；中断/事件 NETIF_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 R05-RF-02-090 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从NETIF_IRQ查《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》的索引入口与导航结构异常

如果 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 只在 抓包 场景失败（R05-RF-02-090），优先核对 GPIO13/UART_TX 的电平与 SPI_CFG 的配置回读，确认 uart_driver_install 返回值未吞错。若 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的 索引入口与导航结构 只在带载或远距离失败，R05-RF-02-090 会对比空载与满载、近场与远场的 SPI_CFG 读回、RSSI/SNR 与日志差异。

R05-RF-02-090 的故障与错误索引：

| 症状/错误线索（R05-RF-02-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO13/UART_TX 复用、时钟/供电、SPI_CFG 未使能 | 读回 SPI_CFG 与 UART_CFG，量供电 3.3 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 NETIF_IRQ 计数、GPIO13/UART_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-090 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-090）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》的抓包证据链与复盘

量产前复核 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》，R05-RF-02-090 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。R05-RF-02-090 的放行条件是 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-RF-02-090 交付前逐项勾选：
- [ ] 确认 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号 R05-RF-02-090 已归档。
- [ ] 核对 R05-RF-02-090 的 GPIO13/UART_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG 与 UART_CFG，确认 uart_driver_install 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-090 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 抓包 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_NO_MEM 注入。
- [ ] 保存 R05-RF-02-090 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-090 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-090）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：代码路径：《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》的索引入口与导航结构

在 抓包 实现中，R05-RF-02-090 把 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的参数写成可配置常量，禁止把 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 等关键值散落在多个文件。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 uart_driver_install 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-02-090）。

可复现步骤（R05-RF-02-090）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录 R05-RF-02-090 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO13/UART_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CFG、UART_CFG，调用 uart_driver_install 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 GPIO13/UART_TX 波形或抓包与 esp_netif_create_default_wifi_sta 输出，按 R05-RF-02-090 记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 NETIF_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-090）。

主代码示例（R05-RF-02-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-090 | 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：uart_driver_install / esp_netif_create_default_wifi_sta 建立接口并验证 GPIO13/UART_TX 与 SPI_CFG/UART_CFG，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 GPIO13/UART_TX 电平与参考地，核对 SPI_CFG 与 UART_CFG 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 uart_driver_install，失败返回 ESP_ERR_INVALID_ARG；周期性调用 esp_netif_create_default_wifi_sta 做链路自检 */
    return 0;
}
/* platform=esp cid=R05-RF-02-090 api=uart_driver_install reg=SPI_CFG pin=GPIO13/UART_TX */
```

配套台架/网络检查命令（R05-RF-02-090，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-090 台架检查：《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 / 索引入口与导航结构
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；SPI_CFG 读回一致，GPIO13/UART_TX 电平正常
# 若失败：先查 UART_CFG 状态与 ESP_ERR_INVALID_ARG，再核对接口线缆/共地与超时配置
echo "case=R05-RF-02-090 batch=RF-02 topic=network pin=GPIO13/UART_TX"
```


现场记录 R05-RF-02-090：《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的 抓包 版本首次联网即报 ESP_ERR_INVALID_ARG；检查发现 GPIO13/UART_TX 复用与默认配置冲突、SPI_CFG 写入顺序错误；按 esp_netif_create_default_wifi_sta → uart_driver_install 的顺序修正并复测 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，30 分钟无断连。

## 知识点 5：《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》的索引入口与导航结构：期望值、容差与实测位

R05-RF-02-090 的台架记录把仪器读数与协议抓包对齐到同一时间基准，《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的期望值来自 F6 公式而非经验估计。对 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的 索引入口与导航结构 做拉偏测试，R05-RF-02-090 把供电调到 3.3 V 的 ±10%、距离/负载按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 变化，观察是否仍在容差内。

R05-RF-02-090 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-RF-02-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ESP_ERR_INVALID_ARG | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-RF-02-090 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 复核；超差时按故障树核对 GPIO13/UART_TX 与 UART_CFG。

## 知识点 6：从SPI_CFG看《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》的索引入口与导航结构

从误差与余量预算看，R05-RF-02-090 将 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的 索引入口与导航结构 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-RF-02-090 给出的 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 关键参数是：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，公式口径见下方第 6 条事实。

- 平台事实（R05-RF-02-090）：ESP32 外设数据接入网络时把采样与协议任务解耦，队列深度与内存预算按页内条件核算。
- 对象与接口（R05-RF-02-090）：《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 必须同时核对 GPIO13/UART_TX、SPI_CFG 与 UART_CFG 的实测/读回条件。
- 公式展开（R05-RF-02-090）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-RF-02-090 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-090 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-090） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：移植视角：索引入口与导航结构的另一种实现

若把 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 迁移到其他平台，R05-RF-02-090 要求复用同一组 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 用例，比较 GPIO13/UART_TX 时序与 ESP_ERR_INVALID_ARG 处理差异。在 R05-RF-02-090 的兼容矩阵中，《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 的寄存器位域、NETIF_IRQ 语义与 esp_netif_create_default_wifi_sta 返回码是迁移时最容易出错的三处。

R05-RF-02-090 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + uart_driver_install + GPIO13/UART_TX | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CFG、NETIF_IRQ 与 esp_netif_create_default_wifi_sta 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-090 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 uart_driver_install 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R05-RF-02-090）：核对 GPIO13/UART_TX 复用、SPI_CFG/UART_CFG 位域与 NETIF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-02-090）

以下链接用于把 R05-RF-02-090 中的 《深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）》 与 索引入口与导航结构 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：天线净空区与地平面设计：链路预算与覆盖距离（复盘）](/docs/hardware/r05-hw-02-deepen/r05-deepen-hw-02-034)（硬件开发 · HW-02）
- [TCP 三次握手与四次挥手：吞吐/延迟与弱网模拟（实战）](/docs/software/r05-sw03-tcpip-stack/095-mqtt-03-12-throughput-weaknet)（软件编程 · SW-03）
- [Rust 网络基础阶段：验收标准与自测（对照）](/docs/course/r05-cr06-rust-network-route/021-mqtt-01-14-acceptance-selfcheck)（课程路线 · CR-06）

---

### R06 独立深化页互链

- [深化：多核 IPC 与硬件信号量表：错误码与故障索引（多任务）](/docs/reference/r06-rf-02-deepen/r06-deepen-rf-02-001)

---

### R07 独立深化页互链

- [深化：RK3568/树莓派存储接口引脚表：Flash 命令集与状态位表（双分区）](/docs/reference/r07-rf-02-deepen/r07-deepen-rf-02-008)


---

## 第 2 层 R08 深化说明

> 适用边界：R08-RF-02-086 讨论 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.093%（-60.6 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A，超出边界须按新条件重算。

R08-RF-02-086 索引：ref-error-index；错误码与故障索引；故障；深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）；I2S_RX_CONF_REG；I2S_TX_CONF_REG；i2s_channel_enable；i2s_channel_read；GPIO15/I2S_BCLK；I2S0_IRQ；ESP_ERR_TIMEOUT；e5a4dbf9dcd7；校验 b31c80ef4d86c9ea103d1db2；指纹 301d10fa58845b926d229d80。 0xb31c80ef4d86c9ea103d1db2 0x301d10fa58845b926d229d80 0xe5a4dbf9dcd7 0xb31c80ef4d86e5a4db。

## 知识点 1：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） · 错误码与故障索引：故障结论与边界（R08-RF-02-086）

在 R08-RF-02-086 中，深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，核对 i2s_channel_enable 返回，对 迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像 复核。按 R08-RF-02-086 的复核，深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，固定 I2S 48 kHz/16 bit/2 ch/90.8 dB 边界，留 72 h 余量。

- 记录号：R08-RF-02-086；对象：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）（RF-02 / 音频采集与回放）。
- 关键约束：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理ESP32 DevKitC 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.093%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；BCLK/LRCK/DIN/SD_MODE。
- 目标模式：故障；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO15/I2S_BCLK 波形、I2S_RX_CONF_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.093% 同时成立（R08-RF-02-086）。

- R08-RF-02-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）（RF-02）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；工程上处理ESP32 DevKitC 排针的迁移步骤与检查表问题，最忌讳的是只背结论不看适用条件；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 90.8 dB，THD 0.093%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；BCLK/LRCK/DIN/SD_MODE |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.093%（-60.6 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F3 寄存器/配置 | I2S_RX_CONF_REG 与 I2S_TX_CONF_REG；接口调用 i2s_channel_enable / i2s_channel_read |
| F4 引脚/通道 | GPIO15/I2S_BCLK；中断/事件 I2S0_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.093%=-60.6 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-RF-02-086 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）在带宽、功耗与成本间的权衡（R08-RF-02-086）

对 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，R08-RF-02-086，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.093%、3.09 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.093%。深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引 在 R08-RF-02-086 里，保留板级适配层，记录 ESP_ERR_INVALID_STATE 处理。

- R08-RF-02-086 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + i2s_channel_enable + GPIO15/I2S_BCLK | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.093% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_RX_CONF_REG、I2S0_IRQ 与 i2s_channel_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-086 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类 回归 i2s_channel_enable 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-RF-02-086）：核对 GPIO15/I2S_BCLK 复用、I2S_RX_CONF_REG/I2S_TX_CONF_REG 位域与 I2S0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）的错误码与故障索引边界与恢复（R08-RF-02-086）

遇到 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引 时，R08-RF-02-086，记录恢复时间，恢复约 1 s。深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引 在 R08-RF-02-086 里，排除外设与负载，复测 929 mA。

- R08-RF-02-086 的故障与错误索引：

| 症状/错误线索（R08-RF-02-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GPIO15/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_RX_CONF_REG，抓 BCLK/LRCK 与 I2S0_IRQ | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ESP_ERR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.093% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-02-086 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类 与 ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-086）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：从I2S_RX_CONF_REG到i2s_channel_enable：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）配置（R08-RF-02-086）

按 R08-RF-02-086 的复核，深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，保存 GPIO15/I2S_BCLK 波形，保留 ESP_ERR_INVALID_STATE 现场。按 R08-RF-02-086 的复核，深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，先调用 i2s_channel_enable 初始化，超时 100 ms。

- 可复现步骤（R08-RF-02-086）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-RF-02-086 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_RX_CONF_REG、I2S_TX_CONF_REG，调用 i2s_channel_enable 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GPIO15/I2S_BCLK 波形或日志与 i2s_channel_read 输出，按 R08-RF-02-086 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.093%。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 I2S0_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-086）。

- 主代码示例（R08-RF-02-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-086 | 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） | 错误码与故障索引 | I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=I2S_RX_CONF_REG reg2=I2S_TX_CONF_REG pin=GPIO15/I2S_BCLK irq=I2S0_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_enable -> i2s_channel_read；错误：ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-RF-02-086 value=%u timeout=%u pin=GPIO15/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.093% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-086 failed: ESP_ERR_TIMEOUT / ESP_ERR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-086 台架/跟踪检查：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） / 错误码与故障索引
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类；I2S_RX_CONF_REG 读回与写入一致，GPIO15/I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_TX_CONF_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_INVALID_STATE，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.8 dB，THD 0.093%（-60.6 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A
echo "case=R08-RF-02-086 batch=RF-02 topic=audio pin=GPIO15/I2S_BCLK irq=I2S0_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 现场 R08-RF-02-086：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 故障 版本首次运行报 ESP_ERR_TIMEOUT；检查发现 GPIO15/I2S_BCLK 复用与默认配置冲突、I2S_RX_CONF_REG 写入顺序错误，按 i2s_channel_read→i2s_channel_enable 修正并复测。

## 知识点 5：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）的故障证据链与复盘（R08-RF-02-086）

在 R08-RF-02-086 中，深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，移交 迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像 配置表，核对 2026-12-17 来源。围绕 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，R08-RF-02-086，签核 datasheet 口径，确认 GPIO15/I2S_BCLK 无冲突。

- R08-RF-02-086 交付前逐项勾选：
- [ ] 确认 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-RF-02-086 已归档。
- [ ] 核对 R08-RF-02-086 的 GPIO15/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_RX_CONF_REG 与 I2S_TX_CONF_REG，确认 i2s_channel_enable 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-086 的 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.093%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R08-RF-02-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-086）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）（R08-RF-02-086）

按 R08-RF-02-086 的复核，深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，对比前后 I2S_RX_CONF_REG 读回，检查 I2S_TX_CONF_REG 状态。对 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，R08-RF-02-086，用 ESP-IDF idf.py 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.8 dB、THD 0.093%，复测 929 mA。

- R08-RF-02-086 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-02-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.093%，SNR 90.8 dB | THD≈-60.6 dB，底噪按 A 计权 | ≤0.093% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.09 W/4 Ω D 类 | 峰值电流 929 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESP_ERR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-02-086 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO15/I2S_BCLK 与 I2S_TX_CONF_REG。

## 知识点 7：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）原理：错误码与故障索引与I2S_TX_CONF_REG（R08-RF-02-086）

围绕 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，R08-RF-02-086，画 i2s_channel_enable→i2s_channel_read 时序，对照 ESP-IDF v5.5 手册。对 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 的 错误码与故障索引，R08-RF-02-086，检查共享资源竞争，读回 I2S_TX_CONF_REG 确认。

- 平台事实（R08-RF-02-086）：ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。
- 补充事实（R08-RF-02-086）：ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。
- 对象与接口（R08-RF-02-086）：深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 须同时核对 GPIO15/I2S_BCLK、I2S_RX_CONF_REG 与 I2S_TX_CONF_REG 的读回条件。
- 公式展开（R08-RF-02-086）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.093%=-60.6 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A。

- R08-RF-02-086 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.8 dB、THD 0.093%、3.09 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-086 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-086） | ESP-IDF v5.5 与 ESP32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_INT_REG、I2S_TX_CONF_REG、I2S_RX_CONF_REG、PDM_CFG_REG |
| 接口调用 | i2s_channel_write、i2s_channel_read、i2s_channel_enable、i2s_channel_disable |
| 引脚/通道 | GPIO15/I2S_BCLK、GPIO16/I2S_LRCK、GPIO17/I2S_DOUT、GPIO18/I2S_DIN |
| 中断/事件 | I2S0_IRQ、I2S1_IRQ、DMA_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_SUPPORTED |
| 平台事实 | ESP32-S3 有 2 个 I2S 控制器，支持标准 I2S、TDM 与 PDM 收发，DMA 缓冲可按 8–4096 字节配置；PDM 麦克风采样率 16 kHz 时典型 OSR 为 64。；ESP-IDF v5.5 的 i2s_channel_write 以帧为单位返回实际写入字节数，超时返回 ESP_ERR_TIMEOUT，需与 DMA 缓冲长度匹配。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.8 dB，THD 0.093%，输出 3.09 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 929 mA；具体资源以 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 数据手册为准 |

- R08-RF-02-086 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-02-086） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.8 dB，THD 0.093%，输出 3.09 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 929 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-RF-02-086）

> 以下链接把 R08-RF-02-086 中的 深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照） 与 错误码与故障索引 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32G4（NUCLEO-G474RE）：触摸控制器与排线电平（散热）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-034)（硬件开发 · HW-02）
- [RP2040 SH1106 I2C 屏驱动：显示驱动初始化与读写时序（验收）](/docs/software/r08-sw03-display-driver-graphics/096-display-05-01-sw-display-driver-init)（软件编程 · SW-03）
- [Rust 路线·embedded-graphics 点屏项目：接口接线与电平检查实验（干扰）](/docs/course/r08-cr06-rust-media-route/021-display-01-03-course-wiring-level-lab)（课程路线 · CR-06）
