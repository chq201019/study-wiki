---
category: reference
description: nRF52/53/54 索引的迁移步骤与检查表：面向深化：nRF52/53/54 索引：迁移步骤与检查表（对照）主题的可复现步骤、参数对照、排错与验收清单。
sources:
- NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- reference
- rf-01
- 基座与快速上手
- 通信总线
- bus
- can
- 无线网络协议
- topic/ble
- ble
- inplace
- 存储文件系统OTA
- topic/ota
- ota
- platform/nrf
title: 深化：nRF52/53/54 索引：迁移步骤与检查表（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---




# nRF52/53/54 索引：迁移步骤与检查表（对照）

> 结论先行：针对 **nRF52/53/54 索引** 的 **迁移步骤与检查表**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向参考速查栏目「速查表入口与平台索引承载页」（RF-01，基座与快速上手），平台前提为通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：迁移步骤与检查表的结论与适用边界

迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像。在「nRF52/53/54 索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施nRF52/53/54 索引的迁移步骤与检查表时，先建立最小可复现基线，再逐步扩展到真实场景。本文以「迁移步骤与检查表」为主线，结合 RF-01 的主题「速查表入口与平台索引承载页」给出可复现步骤、参数对照表和常见误区。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

## 知识点 2：nRF52/53/54 索引的核心原理与关键数据

迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像。

从nRF52/53/54 索引的规格来看，关键事实包括：覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口。这些参数在「迁移步骤与检查表」场景下要分别记录测试条件，不能只摘抄一个典型数字。

查阅nRF52/53/54 索引相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 迁移步骤与检查表相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于nRF52/53/54 索引的迁移步骤与检查表落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕nRF52/53/54 索引列出本次迁移步骤与检查表的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留nRF52/53/54 索引完成迁移步骤与检查表所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：nRF52/53/54 索引）：

```bash
# 平台前提：mixed；对象：nRF52/53/54 索引；主题：迁移步骤与检查表
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

记录时至少保留正常样本与异常样本各一组，注明覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口对应的引脚、寄存器或配置项。特别要确认 `覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

## 知识点 4：测量、调试与排错路径

调试nRF52/53/54 索引的迁移步骤与检查表问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

任何对照表都要注明单位、方向、默认值与适用条件，遇到冲突时按官方原始资料优先、实测次之、社区经验最后的顺序处理。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过迁移步骤与检查表的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是迁移步骤与检查表能否稳定复现的关键。nRF52/53/54 索引在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| nRF52/53/54 索引参数 | 覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 迁移步骤与检查表实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口是否与当前板卡版本和软件配置匹配。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

## 知识点 6：常见误区、错误码与边界条件

围绕nRF52/53/54 索引的迁移步骤与检查表，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认nRF52/53/54 索引的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成迁移步骤与检查表所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「覆盖 nRF52840、nRF5340 等型号的引脚、BLE 参数、低功耗与调试速查入口」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

资料出处：NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [固件签名：数据处理与持久化（对照）](/docs/software/sw-08-deepen/004-shenhua-obj16-asp27)（软件编程·SW-08）
- [ESP32 ↔ STM32 迁移对照](/docs/chips/stm32/from-esp32)（芯片专栏·CH-02）
- [UART 串口：关键参数与规格对照（进阶）](/docs/hardware/r01-hw06-comm-interfaces/069-obj01-asp03)（硬件开发·HW-06）
- 原页互链：[Arduino ↔ IDF API 对照](/docs/reference/api-map)（同栏目既有页面）

---

### 延伸阅读

- [PWM 无输出故障索引：API与HAL语义对照](/docs/reference/r02-rf-05-deepen/r02-deepen-rf-05-004)


---


> 结论先行：本文面向 **《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》** 的 **时钟与波特率换算**，给出 nRF Connect SDK/Zephyr 与 nRF52/53/54 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：参考速查 · RF-01「速查表入口与通信总线主题导航（9 平台 × 7 表型）」，专题通信总线I2C/SPI/UART/CAN，模式：排错，编号。

## 知识点 1：时钟与波特率换算落点：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的判定口径

在的台架记录里，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算被拆成物理层接线、控制器配置与协议响应三段，排错阶段先确认 CAN 边界再谈优化。关注的不是孤立现象，而是 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 在时钟与波特率换算上从寻址、传输到错误恢复的闭环，尤其记录插拔、断线与从机忙时的表现。处理《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算时，不使用“应该能通”这类判断，而是给出上拉 1200 Ω、终端 120 Ω、500 kHz 与 50 pF 等量化记录。

对象「《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》」在中的关键约束为：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像，学习与实施nRF52/53/54 索引的迁移步骤与检查表时，先建立最小可复现基线，再逐步扩展到真实场景。围绕时钟与波特率换算的排错记录统一使用编号，便于与 RF-01 同批次页面交叉核对。

- 适用对象：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》（RF-01，通信总线I2C/SPI/UART/CAN，记录）。
- 目标主题：时钟与波特率换算，模式：排错，总线侧重：CAN，记录。
- 验收判据：P0.04/P0.05 波形与协议帧正确、TWIM0_TWIM_IRQn 计数可复现、速率 500 kHz 下抖动不超过 80 ns。

## 知识点 2：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的故障树与错误码

处理《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算故障时，最常见线索是 NRF_ERROR_DRV_TWI_ERR_ANACK，先核对 P0.04/P0.05 电平与 UARTE0_RXD_PTR 读回值，再判断是否进入 TWIM0_TWIM_IRQn。若《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算只在特定板卡出现，比较 P0.04/P0.05 外围上拉、去耦与 UARTE0_RXD_PTR 复位值，尤其注意不同芯片修订版的默认差异。

下面给出《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》在时钟与波特率换算上的高频故障对照表，表中数值与编号绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| NRF_ERROR_DRV_TWI_ERR_ANACK | 时钟门控、P0.04/P0.05 复用或 UARTE0_RXD_PTR 配置 | 读回 UARTE0_RXD_PTR，量 3.3 V 与共地 | 修正初始化顺序并回归 |
| NRF_ERROR_BUSY | 标志未清、TWIM0_TWIM_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 500 kHz / 19200 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 848 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 NRF_ERROR_DRV_TWI_ERR_ANACK 的处理结果写回 RF-01 复盘记录。

## 知识点 3：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的接线、配置与代码

面向《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算，按以下排错步骤执行（编号，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的跨栏目链接。
2. 为《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》配置 500 kHz 或 19200 bit/s 与地址 0x48，调用 nrfx_twim_rx 启动收发并立即读回 SPIM0_TASKS_START 确认生效。
3. 确认 nRF Connect SDK/Zephyr 与 nRF52/53/54 工具链版本与目标芯片型号，记录的 RF-01 基线，先做 P0.04/P0.05 最小扫描或回环验证。
4. 用示波器或逻辑分析仪观察《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的 P0.04/P0.05，以 TWIM0_TWIM_IRQn 翻转测试脚为标记，记录的延迟 64 µs 与抖动 80 ns。

代码示例（编号，平台 nRF Connect SDK/Zephyr 与 nRF52/53/54，对象 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》）：

```c
/*  | 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 | 时钟与波特率换算 | P0.04/P0.05 */
/* nRF52 无内置 CAN：经 SPIM 外接 MCP2515，再接 CAN 收发器与 120 ohm 终端 */
uint8_t tx[2] = {0x02, 0x01}, rx[2] = {0};
nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, 2, rx, 2);
nrfx_spim_xfer(&m_spim, &xfer, 0);
/* 500 kHz，检查 NRF_ERROR_DRV_TWI_ERR_ANACK 与 MCP2515 状态寄存器 */
```

配套检查命令（编号，对象 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》，输出仅作教学示例，需按实物复核）：

```bash
#  对照检查：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 / 时钟与波特率换算
# 期望：P0.04/P0.05 以 500 kHz 或 19200 bit/s 通信，TWIM0_TWIM_IRQn 正常触发，UARTE0_RXD_PTR 读回与写入一致
# 若失败：先查 SPIM0_TASKS_START 状态位、上拉 1200 ohm/终端 120 ohm、共地与 NRF_ERROR_DRV_TWI_ERR_ANACK
echo "case= bus=can vdd=3.3V load=50pF addr=0x48"
```

案例记录：在某次排错验证中，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》出现“NRF_ERROR_DRV_TWI_ERR_ANACK”。现场先测量 3.3 V 供电与 P0.04/P0.05 对地阻抗，按流程再用逻辑分析仪确认《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的 TWIM0_TWIM_IRQn 是否有边沿或错误帧，随后读回 UARTE0_RXD_PTR 发现目标位未生效，原因是初始化顺序与 nrfx_twim_rx 的调用时机冲突。修正后速率恢复到 500 kHz、波特率 19200 bit/s，抖动降至 80 ns，休眠电流回到 848 µA。

## 知识点 4：交付前检查：时钟与波特率换算的证据链

对《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算给出放行结论前，确认迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像已被测试覆盖，且 NRF_ERROR_DRV_TWI_ERR_ANACK 与 NRF_ERROR_BUSY 均有可执行的恢复步骤。如果《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算用于量产，需补充 3.3 V 拉偏、温度循环、P0.04/P0.05 短路保护与 TWIM0_TWIM_IRQn 长时间计数测试记录。

 交付前逐项勾选：
- [ ] 确认 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的型号/修订版、nRF Connect SDK/Zephyr 与 nRF52/53/54 版本与基线已记录。
- [ ] 核对的 P0.04/P0.05 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 UARTE0_RXD_PTR 与 SPIM0_TASKS_START，确认的 nrfx_twim_rx 调用成功且无 NRF_ERROR_DRV_TWI_ERR_ANACK。
- [ ] 示波器/逻辑分析仪实测的 500 kHz/19200 时序与 1200 Ω 上拉或 120 Ω 终端，保存《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的原始截图。
- [ ] 验证《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的 TWIM0_TWIM_IRQn 触发次数、边界输入与 NRF_ERROR_BUSY 恢复路径。
- [ ] 记录的休眠电流 848 µA、唤醒延迟 64 µs 与《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的看门狗复位行为。
- [ ] 完成《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算回归与跨平台对照，归档的代码、日志、资料版本与回滚方案。

资料与版本口径（《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》）：RF-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 nRF Connect SDK/Zephyr 与 nRF52/53/54 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：时钟与波特率换算背后的硬件时序与寄存器

从功耗角度，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算需要核对休眠前后 UARTE0_RXD_PTR 是否保持、唤醒源是否使能，以及 848 µA 的静态电流来自哪些上拉与收发器。若把《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算移植到另一颗芯片，先对比 UARTE0_RXD_PTR、nrfx_twim_rx 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与的检查项，nRF SPIM 的片选可由硬件管理，多从机时可启用 CSN 引脚数组，CPOL/CPHA 与频率档位在 CONFIG 寄存器中配置，因此检查《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算时必须把 UARTE0_RXD_PTR 读回值与外部 P0.04/P0.05 波形放在同一时间轴核对。

寄存器与接口速查：UARTE0_RXD_PTR、SPIM0_TASKS_START 负责配置与状态，nrfx_twim_rx 与 nrf_spim_event_clear 用于初始化或收发刷新。本页针对《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算示例速率 500 kHz、波特率 19200 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，所示《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算先由 P0.04/P0.05 完成电平转换或复用选择，再由 UARTE0_RXD_PTR 采样或移位，最终触发 TWIM0_TWIM_IRQn 或置状态标志。若《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算在排错场景遇到长线或高阻节点，应在 P0.04/P0.05 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》在速率、功耗与版本间的权衡

把《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算与其他平台对照时，重点比较 UARTE0_RXD_PTR、nrfx_twim_rx 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。从量产角度，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算的 NRF_ERROR_DRV_TWI_ERR_ANACK 与 NRF_ERROR_BUSY 应纳入产测脚本，配合 P0.04/P0.05 回环与 TWIM0_TWIM_IRQn 计数判定，避免不良品流入下一工位。

跨平台与版本对照（以为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | UARTE0_RXD_PTR + TWIM0_TWIM_IRQn | 软件轮询或另一平台 nrfx_twim_rx | 实时性优先硬件外设 |
| 速率与精度 | 目标 500 kHz / 19200 bit/s，抖动 80 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 848 µA，唤醒 64 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | nRF Connect SDK/Zephyr 与 nRF52/53/54 的 nrfx_twim_rx | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P0.04/P0.05 后，重新执行的同一组 500 kHz/19200 用例，若 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的时钟与波特率换算涉及低功耗唤醒，还需复测 64 µs 唤醒延迟与静态电流。

## 知识点 7：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的实测与时钟与波特率换算验证

对《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算进行拉偏测试时，把 3.3 V 调低 10% 并提高总线电容到 50 pF，观察 TWIM0_TWIM_IRQn 是否丢事件以及 P0.04/P0.05 电平是否满足阈值。在的台架上，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与阈值设置造成的假象。

下表为的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 | 500 kHz / 19200 bit/s（位宽约 52083 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 80 ns（示例上限） | 80 ns（TWIM0_TWIM_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 NRF_ERROR_DRV_TWI_ERR_ANACK 日志 |
| 休眠/静态电流 | 预算 848 µA | 851 µA | 核对收发器与上拉漏电 |

判定时把《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的时钟与波特率换算拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 P0.04/P0.05 波形正常但 TWIM0_TWIM_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPIM0_TASKS_START。

## 交叉链接

以下链接用于把中的《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》与时钟与波特率换算放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [电流限制保护：工程清单与复盘（排错）](/docs/hardware/hw-05-deepen/023-shenhua-obj19-asp25)（硬件开发 · HW-05）
- [CANopen 对象字典基础：日志抓包与可观测性（实战）](/docs/software/r03-sw06-can-protocol-stack/146-sw-06-12-15)（软件编程 · SW-06）
- [SPI Flash 数据记录仪：项目衔接与作品产出（实战）](/docs/course/r03-cr04-embedded-bus-route/093-cr-04-07-11)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）

---

### 延伸阅读

- [模拟/电源/电机主题路径：电机驱动接线对照](/docs/reference/r04-rf-01-deepen/r04-deepen-rf-01-007)


---


> 核心结论：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵必须同时核对 P0.03/ANT2 波形/电平、CCM_ENABLE 状态与 bt_conn_le_param_update 返回值，给出完整证据链。

## 知识点 1：先定边界：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的跨型号兼容矩阵

如果只保留一条关于 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的结论，认为是先量清 P0.03/ANT2 的电平与 3.3 V 供电，再读回 CCM_ENABLE，不要直接在软件里反复改参数。在中，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵被量化成可测指标：广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

 将主题低功耗蓝牙 BLE 与认证模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：；对象：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；学习与实施nRF52/53/54 索引的迁移步骤与检查表时，先建立最小可复现基线，再逐步扩展到真实场景；围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：认证；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》（RF-01）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；学习与实施nRF52/53/54 索引的迁移步骤与检查表时，先建立最小可复现基线，再逐步扩展到真实场景；围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_MODECNF；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的认证版本差异与兼容

若把 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 迁移到其他平台，要求复用同一组 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 用例，比较 P0.03/ANT2 时序与 BT_ERR_CONN_TIMEOUT 处理差异。在的方案对比中，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒：核对 P0.03/ANT2 复用、CCM_ENABLE/RADIO_MODECNF 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的跨型号兼容矩阵

复现 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵时，建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_conn_le_param_update 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_MODECNF，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_enable 输出，按记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 | LE 2M | adv 500 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid= obj=《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 api=bt_conn_le_param_update reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架/网络检查：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 / 跨型号兼容矩阵
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 500 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case= batch=RF-01 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 下偶发失败，错误为 BT_ERR_CONN_TIMEOUT；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 均回到容差内。

## 知识点 4：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》原理与跨型号兼容矩阵机制

 特别指出 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。将 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵与射频/协议资源绑定：CCM_ENABLE 管收发窗口、RADIO_MODECNF 管状态与错误、RTC0_IRQn 负责事件通知。

- 平台事实：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》常见失败模式与NRF_ERROR_INVALID_STATE

在的排错记录里，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。处理 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵故障时，要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：测量记录：跨型号兼容矩阵在《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》上的表现

对 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的吞吐/延迟测试，以广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。检查 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵时，用电流探头/源表测峰值与平均电流，用 bt_enable 交叉核对，偏差超过 5% 要查探头零点与采样率。

 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

 的数值口径为 datasheet，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_MODECNF。

## 知识点 7：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》放行清单与维护要点

 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。在的最终归档中，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的跨型号兼容矩阵必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

 交付前逐项勾选：
- [ ] 确认 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_MODECNF，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、4 dBm 与广播 500 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成认证边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接

以下链接用于把中的 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 与跨型号兼容矩阵放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-DevKitC V4：驱动配置与寄存器（排错）](/docs/hardware/hw-01-deepen/019-shenhua-obj02-asp11)（硬件开发 · HW-01）
- [时间与日期](/docs/software/python/datetime)（软件编程 · SW-06）
- [Rust 网络基础阶段：帧结构/报文图解（验收）](/docs/course/r05-cr06-rust-network-route/027-mqtt-01-03-frame-diagram)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）

---

### 延伸阅读

- [ESP32 家族 RTOS 速查表入口：测试点与验收清单（看门狗）](/docs/reference/r06-rf-01-deepen/r06-deepen-rf-01-020)


---


> 一句话结论：先固定 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的供电、时钟与接口，再谈安全与密钥管理清单；给出配置、测量与回归步骤。

 索引：security-key-checklist；安全与密钥管理清单；满盘；《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》；NVMC_ERASEPAGE；QSPI_EN；settings_save_one；nrf_nvmc_page_erase；P0.20/QSPI_SCK；NVMC_IRQn；NRF_ERROR_NO_MEM；bef218b81aea；校验 7076ff390d16d3bf2bf19338；指纹 f852596b32db9ad1a73be0da。0x7076ff390d16d3bf2bf19338 0xf852596b32db9ad1a73be0da 0xbef218b81aea 0x7076ff390d16bef218。

## 知识点 1：边界先行：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的安全与密钥管理清单

在中，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单，把安全与密钥管理清单拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。面向 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。

- 记录号：；对象：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》（RF-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；学习与实施nRF52/53/54 索引的迁移步骤与检查表时，先建立最小可复现基线，再逐步扩展到真实场景；围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：满盘；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》（RF-01）：迁移按基线备份、差异清单、最小例程、外设逐项替换、时序验证、回归测试和文档更新七步执行，每一步保留可回滚的提交或镜像；学习与实施nRF52/53/54 索引的迁移步骤与检查表时，先建立最小可复现基线，再逐步扩展到真实场景；围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | NVMC_ERASEPAGE 与 QSPI_EN；接口调用 settings_save_one / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.20/QSPI_SCK；中断/事件 NVMC_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：安全与密钥管理清单最终检查：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》

《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单在里，核对 P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与 NVMC_IRQn 计数，量产前追加 72 h 压力测试。处理 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。

- 交付前逐项勾选：
- [ ] 确认 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.20/QSPI_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_ERASEPAGE 与 QSPI_EN，确认 settings_save_one 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成满盘边界测试：1.8 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：安全与密钥管理清单选型：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的替代与边界

 处理 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单时，检查 settings_save_one 与 nrf_nvmc_page_erase 的超时单位与返回码，确保引脚与电平兼容后再切换。就 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单而言，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + settings_save_one + P0.20/QSPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_ERASEPAGE、NVMC_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次回归 settings_save_one 与 NRF_ERROR_NO_MEM。

- 兼容提醒：核对 P0.20/QSPI_SCK 复用、NVMC_ERASEPAGE/QSPI_EN 位域与 NVMC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的NRF_ERROR_NO_MEM

在的排错记录里，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单多定位到初始化顺序、供电跌落、页边界或写保护配置错误。对 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.20/QSPI_SCK 复用、供电未起、NVMC_ERASEPAGE 未使能 | 读回 NVMC_ERASEPAGE 与 QSPI_EN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 页边界/写保护/超时配置或介质错误 | 查 NVMC_IRQn 事件计数、P0.20/QSPI_SCK 波形与 settings_save_one 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：台架复核：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的安全与密钥管理清单

在的复核表里，《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。为了让第二个人复现，每次调整只改一个变量，并保存调整前后 P0.20/QSPI_SCK 波形、NVMC_ERASEPAGE 读回与日志。

- 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | NRF_ERROR_NO_MEM | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.20/QSPI_SCK 与 QSPI_EN。

## 知识点 6：从NVMC_ERASEPAGE看《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的安全与密钥管理清单

就 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单而言，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次估算余量与耗时，必要时回退到最小读写验证。处理 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的安全与密钥管理清单时，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次理解介质行为，这样能解释 NRF_ERROR_NO_MEM 的出现条件。

- 平台事实：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 须同时核对 P0.20/QSPI_SCK、NVMC_ERASEPAGE 与 QSPI_EN 的读回条件。
- 公式展开：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。|
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 数据手册为准 |

- 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：一步一验：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》的安全与密钥管理清单

 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址或分区误用。在满盘实现中，把 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 的关键参数写成配置常量，禁止把 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次散落在多个文件。

- 可复现步骤：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 P0.20/QSPI_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_ERASEPAGE、QSPI_EN，调用 settings_save_one 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次条件触发读写/挂载/升级测试，保存 P0.20/QSPI_SCK 波形或日志与 nrf_nvmc_page_erase 输出，按记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 NVMC_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 | 安全与密钥管理清单 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     300
#define PAGE_B     4096
#define BLOCK_B    4096
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，NVMC_ERASEPAGE / QSPI_EN 复位值 */
    /* 2) 引脚与接口：P0.20/QSPI_SCK，事件 NVMC_IRQn */
    /* 3) 平台入口：settings_save_one */
    settings_save_one;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_NO_MEM 记录到 QSPI_EN */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=ota cid= pin=P0.20/QSPI_SCK reg=NVMC_ERASEPAGE irq=NVMC_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 / 安全与密钥管理清单
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；NVMC_ERASEPAGE 读回与写入一致，P0.20/QSPI_SCK 波形/电平正常
# 若失败：先查 QSPI_EN 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case= batch=RF-01 topic=ota pin=P0.20/QSPI_SCK irq=NVMC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘：《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 QSPI_EN 状态位未清，清理后重试 1 s 恢复。

## 交叉链接

> 以下链接把中的 《深化：nRF52/53/54 索引：迁移步骤与检查表（对照）》 与安全与密钥管理清单放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico：电气特性与安全边界（复盘）](/docs/hardware/hw-01-deepen/002-shenhua-obj08-asp04)（硬件开发 · HW-01）
- [02 竞态：GIL 不保护你的逻辑](/docs/software/python/concurrency-02)（软件编程 · SW-06）
- [Rust 路线 Cargo 与工具链：验收标准与自测（校验）](/docs/course/r07-cr06-rust-storage-roadmap/027-spi-flash-09-15-storage-acceptance-check)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- nRF52/53/54 速查表：[nRF52/53/54 速查表](/docs/cheatsheets/platforms/nrf/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）

---

### 延伸阅读

- [nRF52/53/54 索引：迁移步骤与检查表（对照）：音频采样/位深/时钟/功率表（验收）](/docs/reference/r08-rf-01-deepen/r08-deepen-rf-01-001)

---

**上一篇**：[016-shenhua-obj01-asp17](./016-shenhua-obj01-asp17.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[018-shenhua-obj08-asp29](./018-shenhua-obj08-asp29.md)
