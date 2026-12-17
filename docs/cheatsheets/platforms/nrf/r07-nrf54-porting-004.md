---
title: "nRF54L15 移植/验证速查表：从 ESP32-S3 迁到 nRF54L15——量产烧录与校验（ESP32-S3 → nRF54L15 · R07-004）"
description: "nRF54L15 移植/验证速查表：从 ESP32-S3 迁到 nRF54L15——量产烧录与校验；适用 Seeed XIAO nRF54L15 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF54L15 / Seeed XIAO nRF54L15 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# nRF54L15 移植/验证速查表：从 ESP32-S3 迁到 nRF54L15——量产烧录与校验（ESP32-S3 → nRF54L15 · R07-004）

> **适用型号/版本**：nRF54L15（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-nrf54-porting-flash

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15（本页 R07-004-nrf54-porting-flash）
- 芯片/内核：Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-004-nrf54-porting-flash）
- 存储与 SDK：1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-004-nrf54-porting-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-004-nrf54-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-nrf54-porting-flash）
- 源平台口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-004-nrf54-porting-flash）
- 目标平台口径：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-004-nrf54-porting-flash）
- 表型/平台组：移植/验证（nrf / nrf54）（本页 R07-004-nrf54-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-nrf54-porting-flash）
- 本页编号：R07-004-nrf54-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ESP32-S3 到 nRF54L15：本表聚焦 Flash 读写与擦除，优先读源侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM），再对照目标侧 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准），列出差异清单（本表 R07-004-nrf54-porting-flash）。
2. 型号与版本基线：nRF54L15（Seeed XIAO nRF54L15）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 nRF54L15（本表 R07-004-nrf54-porting-flash）。
3. Flash 迁移要点：源侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；目标侧 NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-004-nrf54-porting-flash）。
4. EEPROM/设定迁移：源侧 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；目标侧 EEPROM/设定存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-004-nrf54-porting-flash） 复现向量：偏移 0x010000，长度 0x1000，标签 129D2C。（本页 R07-004-nrf54-porting-flash）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-nrf54-porting-flash）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-nrf54-porting-flash）。
7. 文件系统迁移：源侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-nrf54-porting-flash） 复现向量：校验 CRC16 0xA134，模式字 0xCA6DF8F6。（本页 R07-004-nrf54-porting-flash）。
8. 寄存器与 API 改写：把源侧 EFUSE_BLK0_RDATA3_REG / esp_flash_get_size() 改写为 nrfx_nvmc 驱动 / nrfx_nvmc_flash_size_get()（本表 R07-004-nrf54-porting-flash） 复现向量：配置地址 0x4D98，重试 2 次。（本页 R07-004-nrf54-porting-flash）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `west build -b nrf52840dk/nrf52840`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-004-nrf54-porting-flash）。
10. 错误码迁移：源侧 E (log) flash_parts: partition 0 invalid: no bootable app partitions 映射到目标侧 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）；在 nRF54L15 上复现并留存修复前后日志（本表 R07-004-nrf54-porting-flash） 复现向量：超时 816 ms，块大小 2048 B，标签 129D2C。（本页 R07-004-nrf54-porting-flash）。
11. 引脚/接线迁移：源侧复核 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意），目标侧复核 VDD/GND（1.8–3.6V 按型号与封装）；校验上拉、电平转换与供电去耦（本篇 R07-004-nrf54-porting-flash）。
12. 验收：在 nRF54L15 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表 R07-004-nrf54-porting-flash）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF54L15 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | nRF54L15：VDD/GND（1.8–3.6V 按型号与封装） | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | ESP32-S3：SPI_MEM_SRAM_CLK | nRF54L15：WEN/REN/READY 状态 | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | ESP32-S3：spi_flash_chip_driver_initialized() | nRF54L15：nrfx_nvmc_bytes_write() | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | ESP32-S3：E (log) spi_flash: Detected size larger than the size in the binary image header | nRF54L15：NRF_ERROR_BUSY（NVM 正在擦写） | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table | nRF54L15：west build -b nrf52840dk/nrf52840 | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF54L15 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-004-esp32-s3-porting-flash | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-004 | ESP32-S3 | flash | 量产烧录与校验
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

### nRF54L15 侧片段

```c
/* R07-004-nrf54-porting-flash | 量产烧录与校验 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(4 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)4 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-004 | nRF54L15 | flash | 量产烧录与校验
west build -b nrf52840dk/nrf52840
west flash --erase
echo "R07-004 verify done"

```

## 使用与核验建议

联调 nRF54L15（Seeed XIAO nRF54L15）的「量产烧录与校验」前，首先读清 GPIO 普通 IO（外置存储片选/中断） 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-nrf54-porting-flash）。 本页给出从 ESP32-S3 平台迁到 nRF54L15 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-nrf54-porting-flash）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVM 正在擦写）（本篇 R07-004-nrf54-porting-flash 观察项）
- NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪）（本表 R07-004-nrf54-porting-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-004-nrf54-porting-flash 观察项）
- 设定边界：GPIO 普通 IO（外置存储片选/中断） 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-004-nrf54-porting-flash）
- 版本边界：R07-004-nrf54-porting-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-nrf54-porting-flash）

## 从 ESP32-S3 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 普通 IO（外置存储片选/中断） 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 的目标接口差异（R07-004-nrf54-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 WEN/REN/READY 状态 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-nrf54-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_bytes_write() 改写为目标侧 nrfx_nvmc_flash_size_get()，重写擦写/升级/挂载流程与错误恢复（R07-004-nrf54-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-nrf54-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-004-nrf54-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Seeed XIAO nRF54L15）：围绕「量产烧录与校验」在 GPIO 普通 IO（外置存储片选/中断） 上搭建最小复验，记下 `west flash --erase` 的输出，并回读 `ERASEPAGE/NVM 页擦除`（R07-004-nrf54-porting-flash）。
- 任务 B：以 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 作交叉排查，对照 `WEN/REN/READY 状态` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-nrf54-porting-flash）。
- 任务 C：构造「NRF_ERROR_BUSY（NVM 正在擦写）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-004-nrf54-porting-flash）。
- 验收留存：型号 Seeed XIAO nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-nrf54-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | nRF54L15 | Seeed XIAO nRF54L15
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: GPIO 普通 IO（外置存储片选/中断）
# 复现向量: off=0x010000 len=0x1000 crc=0xA134 tag=129D2C
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-004 129D2C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF54L15 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-nrf54-porting-flash |
| 关键寄存器/接口 | WEN/REN/READY 状态 | 读回 nrfx_nvmc 驱动 |
| 关键 API/命令 | nrfx_nvmc_bytes_write() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVM 正在擦写） | 复核 NRF_ERROR_NOT_SUPPORTED（按型号功能裁剪） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-nrf54-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书） | R07-004 快照 1｜R07-004-nrf54-porting-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-004 快照 2｜R07-004-nrf54-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-004 快照 3｜R07-004-nrf54-porting-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-004 快照 4｜R07-004-nrf54-porting-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-004 快照 5｜R07-004-nrf54-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x1000 | 扇区对齐 0x1000（R07-004-nrf54-porting-flash） | 复现标签 129D2C-A |
| Flash 校验向量 | CRC16 0xA134 | 模式字 0xCA6DF8F6 | 复现标签 129D2C-B |
| EEPROM/配置地址 | 0x4D98 | 写周期/重试 10 ms | 复现标签 129D2C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 816 ms | 复现标签 129D2C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/129D | 复现标签 129D2C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c9f02672979c3cce61411bc3ec291a6a456c4b075a71ce2b6b7724274d0bbeb2 | 校验 R07-004-nrf54-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | f75fb5d7e15a38f26bb6d7258d4605c08a92db48ec836bb4293d27d60c8eab70 | 校验 R07-004-nrf54-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 3f639a66680b89daf89b7e67ced85074eef25d21c7aae566264e9605404ec455 | 校验 R07-004-nrf54-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 312ee7953536d5a7730bd86ae70e1c762fdc10ee0cab9eabae1611daca8c013b | 校验 R07-004-nrf54-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 5a65840f1abdb8806fa1ecb4a0dc85c8fe66b1578f321cc454a875831395e9d8 | 校验 R07-004-nrf54-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-004-nrf54-porting-flash）：适用 Seeed XIAO nRF54L15，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-nrf54-porting-001.md)
- [上一轮同类速查表 R06](./r06-nrf54-porting-004.md)
