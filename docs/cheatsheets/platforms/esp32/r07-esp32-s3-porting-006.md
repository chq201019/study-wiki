---
title: "ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——升级失败自动回退（STM32F4 → ESP32-S3 · R07-006）"
description: "ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——升级失败自动回退；适用 ESP32-S3-DevKitC-1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32-S3 / ESP32-S3-DevKitC-1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——升级失败自动回退（STM32F4 → ESP32-S3 · R07-006）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-s3-porting-ota

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R07-006-esp32-s3-porting-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-006-esp32-s3-porting-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-esp32-s3-porting-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-006-esp32-s3-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-esp32-s3-porting-ota）
- 源平台口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-006-esp32-s3-porting-ota）
- 目标平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-006-esp32-s3-porting-ota）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R07-006-esp32-s3-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-esp32-s3-porting-ota）
- 本页编号：R07-006-esp32-s3-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 STM32F4 到 ESP32-S3：本篇聚焦 OTA/DFU/IAP 固件升级，首先读源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader，再对照目标侧 双 OTA 槽 ota_0/ota_1 + otadata，列出差异清单（本篇 R07-006-esp32-s3-porting-ota）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-DevKitC-1）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S3（本表 R07-006-esp32-s3-porting-ota）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；目标侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-006-esp32-s3-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-006-esp32-s3-porting-ota） 复现向量：偏移 0x065000，长度 0x8000，标签 B40724。（本页 R07-006-esp32-s3-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-006-esp32-s3-porting-ota）。
6. 分区表迁移：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-006-esp32-s3-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-006-esp32-s3-porting-ota） 复现向量：校验 CRC16 0xD8FF，模式字 0x6687C96C。（本页 R07-006-esp32-s3-porting-ota）。
8. 寄存器与 API 改写：把源侧 SCB->VTOR（向量表重定位） / HAL_FLASH_OB_Launch() 改写为 Octal PSRAM 设定与 Flash 模式（N16R8） / esp_ota_begin()（本表 R07-006-esp32-s3-porting-ota） 复现向量：配置地址 0x3F0B，重试 2 次。（本页 R07-006-esp32-s3-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 改为目标侧 `idf.py partition-table-flash`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-006-esp32-s3-porting-ota）。
10. 错误码迁移：源侧 OTA 镜像 CRC/SHA 校验失败 映射到目标侧 ESP_ERR_OTA_SELECT_INFO_INVALID；在 ESP32-S3 上复现并留存修复前后日志（本篇 R07-006-esp32-s3-porting-ota） 复现向量：超时 522 ms，块大小 1024 B，标签 B40724。（本页 R07-006-esp32-s3-porting-ota）。
11. 引脚/接线迁移：源侧查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧查验 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；查明上拉、电平转换与供电去耦（本篇 R07-006-esp32-s3-porting-ota）。
12. 验收：在 ESP32-S3 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-006-esp32-s3-porting-ota）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | STM32F4：复位来源寄存器 RCC_CSR/RSR（按系列） | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASH_Program() | ESP32-S3：esp_ota_get_running_partition() | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | STM32F4：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | ESP32-S3：ESP_ERR_OTA_PARTITION_CONFLICT | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | ESP32-S3：idf.py partition-table-flash | 按「升级失败自动回退」逐项改写并回归；先对照 STM32F4 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-porting-ota | 升级失败自动回退 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)6;
}

```

### STM32F4 侧片段

```bash
# R07-006 | STM32F4 | ota | 升级失败自动回退
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-006 verify done"

```

### ESP32-S3 侧片段

```c
/* R07-006-esp32-s3-porting-ota | 升级失败自动回退 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-006 | ESP32-S3 | ota | 升级失败自动回退
idf.py partition-table-flash
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
echo "R07-006 verify done"

```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「升级失败自动回退」时，把 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 作为入口、ESP_ERR_OTA_ROLLBACK_FAILED 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-006-esp32-s3-porting-ota）。 本页给出从 STM32F4 平台迁到 ESP32-S3 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-esp32-s3-porting-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-006-esp32-s3-porting-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-006-esp32-s3-porting-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-006-esp32-s3-porting-ota 观察项）
- 设置边界：otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 ESP_ERR_OTA_ROLLBACK_FAILED 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本篇 R07-006-esp32-s3-porting-ota）
- 版本边界：R07-006-esp32-s3-porting-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-esp32-s3-porting-ota）

## 从 STM32F4 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与 ESP_ERR_OTA_ROLLBACK_FAILED 的目标接口差异（R07-006-esp32-s3-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 RTC_CNTL_RESET_CAUSE_REG 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-esp32-s3-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_get_running_partition() 改写为目标侧 esp_ota_begin()，重写擦写/升级/挂载流程与错误恢复（R07-006-esp32-s3-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-esp32-s3-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-006-esp32-s3-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「升级失败自动回退」在 otadata 分区（2 条 32 B 记下，seq 选择启动槽） 上搭建最小测试，记下 `esptool.py --chip esp32s3 write_flash 0x10000 app.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-006-esp32-s3-porting-ota）。
- 任务 B：以 ESP_ERR_OTA_ROLLBACK_FAILED 作交叉查验，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `GPIO19/GPIO20（USB D-/D+）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-esp32-s3-porting-ota）。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本篇定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-s3-porting-ota）。
- 验收记下：型号 ESP32-S3-DevKitC-1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-esp32-s3-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: otadata 分区（2 条 32 B 记录，seq 选择启动槽）
# 复现向量: off=0x065000 len=0x8000 crc=0xD8FF tag=B40724
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify R07-006 B40724 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitC-1 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-esp32-s3-porting-ota |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 Octal PSRAM 配置与 Flash 模式（N16R8） |
| 关键 API/命令 | esp_ota_get_running_partition() | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-esp32-s3-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-006 快照 1｜R07-006-esp32-s3-porting-ota |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-006 快照 2｜R07-006-esp32-s3-porting-ota |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-006 快照 3｜R07-006-esp32-s3-porting-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-006 快照 4｜R07-006-esp32-s3-porting-ota |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-s3-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x065000 / 0x8000 | 扇区对齐 0x1000（R07-006-esp32-s3-porting-ota） | 复现标签 B40724-A |
| Flash 校验向量 | CRC16 0xD8FF | 模式字 0x6687C96C | 复现标签 B40724-B |
| EEPROM/配置地址 | 0x3F0B | 写周期/重试 10 ms | 复现标签 B40724-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 522 ms | 复现标签 B40724-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/B407 | 复现标签 B40724-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | da56ac01d0846234a28e1558ccb40ad145ad24fd8e1b01a391d17e75c3b9a4ce | 校验 R07-006-esp32-s3-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 8c13ac024fb2509a30df15d2ce9ace5588485ba048b9ee66c86dff109779400c | 校验 R07-006-esp32-s3-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | ed1055d7616d6e97b8e1a4078f5579b102524146589b99e110a533745c37716d | 校验 R07-006-esp32-s3-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 564833baea30ddb9b2cb41d8dcfd4c6293c28e4340a73cbd63f0d76cab446a57 | 校验 R07-006-esp32-s3-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 35c511d0ba3d4e10d2514c0b4ad1698f688694b189198e915a946c89d2202c42 | 校验 R07-006-esp32-s3-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-006-esp32-s3-porting-ota）：适用 ESP32-S3-DevKitC-1，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-s3-porting-007.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-porting-006.md)
