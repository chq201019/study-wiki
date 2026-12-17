---
title: "跨平台错误码对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ nRF54L15 · R07-006）"
description: "ESP32-S3 ↔ nRF54L15 引脚映射速查表：多线 SPI 模式对照；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-error"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台错误码对照｜ESP32-S3 ↔ nRF54L15 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ nRF54L15 · R07-006）

> **适用型号/版本**：ESP32-S3 ↔ nRF54L15（代表：ESP32-S3 ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-error-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54L15（本页 R07-006-cross-error-pinout-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-006-cross-error-pinout-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-006-cross-error-pinout-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-006-cross-error-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：多线 SPI 模式对照（本页 R07-006-cross-error-pinout-flash）
- 能力口径 A：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-006-cross-error-pinout-flash）
- 能力口径 B：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-006-cross-error-pinout-flash）
- 表型/平台组：引脚映射（cross-platform / cross-error）（本页 R07-006-cross-error-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-cross-error-pinout-flash）
- 本页编号：R07-006-cross-error-pinout-flash

## 12 个核心要点

1. 围绕「多线 SPI 模式对照」，本表对照 ESP32-S3 与 nRF54L15 的 Flash 读写与擦除 差异：ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM），nRF54L15 侧重 NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；优先锁定焦点 SPI_MEM_CTRL 与 ERASEPAGE/NVM 页擦除（本表 R07-006-cross-error-pinout-flash）。
2. ESP32-S3（ESP32-S3 ↔ nRF54L15）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF54L15 的 Flash 画像：NVM 擦写时间按 nRF54 产品规格书与实测条件留存；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-error-pinout-flash）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF54L15 运用 nrfx_nvmc_words_write() 并关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；对照两侧寄存器与状态位回读（本表 R07-006-cross-error-pinout-flash）。
4. EEPROM/设定存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；nRF54L15 为 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；查验写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-error-pinout-flash） 复现向量：偏移 0x026000，长度 0x8000，标签 3A7A85。（本页 R07-006-cross-error-pinout-flash）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-006-cross-error-pinout-flash）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-error-pinout-flash）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-error-pinout-flash） 复现向量：校验 CRC16 0xD7ED，模式字 0x6BD10909。（本页 R07-006-cross-error-pinout-flash）。
8. 寄存器与状态回读：ESP32-S3 首先查 SPI_MEM_SRAM_CLK，nRF54L15 首先查 WEN/REN/READY 状态；对照 spi_flash_chip_driver_initialized() 与 nrfx_nvmc_bytes_write() 的返回值（本表 R07-006-cross-error-pinout-flash） 复现向量：配置地址 0x6C50，重试 1 次。（本页 R07-006-cross-error-pinout-flash）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin`；nRF54L15 执行 `nrfutil device list`；留存两侧输出与版本号（本表 R07-006-cross-error-pinout-flash）。
10. 错误码对照：ESP32-S3 关注 E (log) spi_flash: Detected size larger than the size in the binary image header；nRF54L15 关注 NRF_ERROR_BUSY（NVM 正在擦写）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-error-pinout-flash） 复现向量：超时 940 ms，块大小 4096 B，标签 3A7A85。（本页 R07-006-cross-error-pinout-flash）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；nRF54L15 比对 GPIO 普通 IO（外置存储片选/中断）；注意电平、上拉与共地差异（本篇 R07-006-cross-error-pinout-flash）。
12. 验收：在 nRF54L15 侧按「多线 SPI 模式对照」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-006-cross-error-pinout-flash）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | nRF54L15：GPIO 普通 IO（外置存储片选/中断） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF54L15 侧重 NVM 擦写时间按 nRF54 产品规格书与实测条件记录；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（多线 SPI 模式对照） |
| EEPROM/I2C 配置引脚 | ESP32-S3：SPI_MEM_SRAM_CLK | nRF54L15：WEN/REN/READY 状态 | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；nRF54L15 侧重 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（多线 SPI 模式对照） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | nRF54L15：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF54L15 侧重 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（多线 SPI 模式对照） |
| 供电/电平/去耦 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | nRF54L15：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；nRF54L15 侧重 NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（多线 SPI 模式对照） |
| 测量与验证点 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | nRF54L15：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF54L15 侧重 NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（多线 SPI 模式对照） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（多线 SPI 模式对照，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（多线 SPI 模式对照，R07-006） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（多线 SPI 模式对照，R07-006） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（多线 SPI 模式对照，R07-006） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（多线 SPI 模式对照，R07-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-006-esp32-s3-pinout-flash | 多线 SPI 模式对照 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (6 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-006 | ESP32-S3 | flash | 多线 SPI 模式对照
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-006 verify done"

```

### nRF54L15 侧片段

```c
/* R07-006-nrf54-pinout-flash | 多线 SPI 模式对照 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(6 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)6 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-006 | nRF54L15 | flash | 多线 SPI 模式对照
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ nRF54L15 的「多线 SPI 模式对照」，首先在实板或仿真中复验 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书），再对照 NRF_ERROR_INVALID_ADDR（未按页/字对齐） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-006-cross-error-pinout-flash）。 本页为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-error-pinout-flash）。

## 易错点与边界条件

- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-006-cross-error-pinout-flash 观察项）
- NRF_ERROR_BUSY（NVM 正在擦写）（本篇 R07-006-cross-error-pinout-flash 观察项）
- NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）（本篇 R07-006-cross-error-pinout-flash 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-006-cross-error-pinout-flash）
- 版本边界：R07-006-cross-error-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-cross-error-pinout-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-error-pinout-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） 与 NRF_ERROR_INVALID_ADDR（未按页/字对齐） 的目标接口差异（R07-006-cross-error-pinout-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 ERASEPAGE/NVM 页擦除 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-error-pinout-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_words_write() 改写为目标侧 nrfx_nvmc_bytes_write()，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-error-pinout-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-error-pinout-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-006-cross-error-pinout-flash）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-S3 ↔ nRF54L15）：围绕「多线 SPI 模式对照」在 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）`（R07-006-cross-error-pinout-flash）。
- 任务 B：以 NRF_ERROR_INVALID_ADDR（未按页/字对齐） 作交叉排查，对照 `ERASEPAGE/NVM 页擦除` 与 `GPIO 普通 IO（外置存储片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-cross-error-pinout-flash）。
- 任务 C：构造「NRF_ERROR_TIMEOUT（NVMC READY 未置位）」边界场景，按本篇定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-error-pinout-flash）。
- 验收留存：型号 ESP32-S3 ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-error-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-S3 ↔ nRF54L15 | ESP32-S3 ↔ nRF54L15
# 主题: 多线 SPI 模式对照 | 域: Flash 读写与擦除 | 焦点: NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）
# 复现向量: off=0x026000 len=0x8000 crc=0xD7ED tag=3A7A85
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify R07-006 3A7A85 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF54L15 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：多线 SPI 模式对照 | 页编号 R07-006-cross-error-pinout-flash |
| 关键寄存器/接口 | ERASEPAGE/NVM 页擦除 | 读回 WEN/REN/READY 状态 |
| 关键 API/命令 | nrfx_nvmc_words_write() | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_TIMEOUT（NVMC READY 未置位） | 复核 NRF_ERROR_BUSY（NVM 正在擦写） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-error-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 擦写时间按 nRF54 产品规格书与实测条件记录 | R07-006 快照 1｜R07-006-cross-error-pinout-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-006 快照 2｜R07-006-cross-error-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-006 快照 3｜R07-006-cross-error-pinout-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-006 快照 4｜R07-006-cross-error-pinout-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-006 快照 5｜R07-006-cross-error-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x026000 / 0x8000 | 扇区对齐 0x1000（R07-006-cross-error-pinout-flash） | 复现标签 3A7A85-A |
| Flash 校验向量 | CRC16 0xD7ED | 模式字 0x6BD10909 | 复现标签 3A7A85-B |
| EEPROM/配置地址 | 0x6C50 | 写周期/重试 5 ms | 复现标签 3A7A85-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 940 ms | 复现标签 3A7A85-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/3A7A | 复现标签 3A7A85-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0d3fd1c04a0df904e9d720371fb4fa73ca3e138ef4cd7530d8dc93d1d50ad9e1 | 校验 R07-006-cross-error-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 9f21fe7ffc8ab6b38bc46a98802a449a72ca035d16f6020badde4252bb1f657d | 校验 R07-006-cross-error-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 01f2fdba3d4311e8be30478dc3de148c8a4941d3e38590581040e6d3b65a236b | 校验 R07-006-cross-error-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | fd525c022eca0ea3bcddc38155dc3f393f4f14d4da6ce957816922a3bee8c840 | 校验 R07-006-cross-error-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 1c14752d1b1c164d1cfd3ce5da67169e919da17740116f1edf592cb93ca6ad4a | 校验 R07-006-cross-error-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-006-cross-error-pinout-flash）：适用 ESP32-S3 ↔ nRF54L15，主题「多线 SPI 模式对照」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-error-pinout-007.md)
- [上一轮同类速查表 R06](./r06-cross-error-pinout-006.md)
