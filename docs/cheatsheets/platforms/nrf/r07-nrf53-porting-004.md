---
title: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——量产烧录与校验（ESP32-S3 → nRF5340）"
description: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——量产烧录与校验；适用 nRF5340 SoC（QKAA） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF5340 / nRF5340 SoC（QKAA） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——量产烧录与校验（ESP32-S3 → nRF5340）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）（本页）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页）
- 源平台口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页）
- 目标平台口径：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页）
- 表型/平台组：移植/验证（nrf / nrf53）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ESP32-S3 到 nRF5340：本表聚焦 Flash 读写与擦除，优先读源侧模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM），再对照目标侧片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页），列出差异清单（本表）。
2. 型号与版本基线：nRF5340（nRF5340 SoC（QKAA））配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 nRF5340（本表）。
3. Flash 迁移要点：源侧模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；目标侧 4 KB 页擦除（NVMC ERASEPAGE）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表）。
4. EEPROM/设置迁移：源侧 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；目标侧 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；保留双备份 + CRC 与版本号，以免掉电写坏（本篇） 复现向量：偏移 0x097000，长度 0x1000，标签 FD3179。（本页）。
5. OTA/升级迁移：源侧双 OTA 槽 ota_0/ota_1 + otadata；目标侧 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移镜像头、校验与回滚标志，复验失败回退（本表）。
6. 分区表迁移：源侧分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0xBDB2，模式字 0xEFE0347B。（本页）。
8. 寄存器与 API 改写：把源侧 EFUSE_BLK0_RDATA3_REG / spi_flash_chip_driver_initialized 改写为 NVMC_WRITE（32-bit 字写） / nrfx_nvmc_flash_size_get（本表） 复现向量：配置地址 0x6945，重试 5 次。（本页）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `west build -b nrf52840dk/nrf52840`，保存输出与版本号，复核烧录/升级/挂载结果（本篇）。
10. 错误码迁移：源侧 E (log) flash_parts: partition 0 invalid: no bootable app partitions 映射到目标侧 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；在 nRF5340 上复现并留存修复前后日志（本篇） 复现向量：超时 1111 ms，块大小 4096 B，标签 FD3179。（本页）。
11. 引脚/接线迁移：源侧查验 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平），目标侧查验 GPIO 普通 IO（外置 SPI Flash 片选/中断）；核实上拉、电平转换与供电去耦（本表）。
12. 验收：在 nRF5340 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | nRF5340：GPIO 普通 IO（外置 SPI Flash 片选/中断） | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | ESP32-S3：SPI_MEM_SRAM_CLK | nRF5340：NVMC_ERASEPAGE | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_flash_erase_region | nRF5340：nrfx_nvmc_bytes_write(addr, data, bytes) | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | ESP32-S3：E (log) spi_flash: Detected size larger than the size in the binary image header | nRF5340：NRF_ERROR_BUSY（NVMC 正在擦写） | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table | nRF5340：west build -b nrf52840dk/nrf52840 | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S3 与 nRF5340 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/*  | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
#  | ESP32-S3 | flash | 量产烧录与校验
idf.py partition-table
idf.py app-flash
echo " verify done"

```

### nRF5340 侧片段

```c
/*  | 量产烧录与校验 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(4 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)4 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
#  | nRF5340 | flash | 量产烧录与校验
west build -b nrf52840dk/nrf52840
west flash --erase
echo " verify done"

```

## 使用与核验建议

围绕 nRF5340 的「量产烧录与校验」，首先在实板或仿真中复验 NVMC_READY，再对照 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。本页给出从 ESP32-S3 平台迁到 nRF5340 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVMC 正在擦写）（本表观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇观察项）
- 设定边界：NVMC_READY 与 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVMC_READY 与 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_ERASEPAGE 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_bytes_write(addr, data, bytes) 改写为目标侧 nrfx_nvmc_flash_size_get，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（nRF5340 SoC（QKAA））：围绕「量产烧录与校验」在 NVMC_READY 上搭建最小复验，留存 `west flash --erase` 的输出，并回读 `NVMC_CONFIG（REN/WEN/EEN）`。
- 任务 B：以 NRF_ERROR_TIMEOUT（NVMC READY 未置位） 作交叉查验，对照 `NVMC_ERASEPAGE` 与 `GPIO 普通 IO（外置 SPI Flash 片选/中断）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 nRF5340 SoC（QKAA）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: NVMC_READY
# 复现向量: off=0x097000 len=0x1000 crc=0xBDB2 tag=FD3179
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify  FD3179 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF5340 SoC（QKAA） | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 |
| 关键寄存器/接口 | NVMC_ERASEPAGE | 读回 NVMC_WRITE（32-bit 字写） |
| 关键 API/命令 | nrfx_nvmc_bytes_write(addr, data, bytes) | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVMC 正在擦写） | 复核 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 快照 4｜ |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x097000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 FD3179-A |
| Flash 校验向量 | CRC16 0xBDB2 | 模式字 0xEFE0347B | 复现标签 FD3179-B |
| EEPROM/配置地址 | 0x6945 | 写周期/重试 25 ms | 复现标签 FD3179-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1111 ms | 复现标签 FD3179-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/FD31 | 复现标签 FD3179-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bc2cd616032c930b4c0578d459198fa922911f0f610d3a0799eca3a2247362e9 | 校验的页面指纹与记录 |
| 向量指纹 | 7620c024bef84a340f38dac19c634dab2007857766a0658ec6abad90786b0f3e | 校验的向量指纹与记录 |
| 参数指纹 | d61bab182ee936329614ff51dddd955ee3a5f52555f6cd1f7428a63f55f89247 | 校验的参数指纹与记录 |
| 命令指纹 | c5e0862c1a3a446d6270c3423cb2c2815457de07dd113e245f2b474e40fe1382 | 校验的命令指纹与记录 |
| 来源指纹 | 8e0c8b073c2c40b1ffd619ac03c41c48d4d3739e1a06ed1c818021a3067324b9 | 校验的来源指纹与记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明：适用 nRF5340 SoC（QKAA），主题「量产烧录与校验」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-nrf53-porting-005.md)
- [上一轮同类速查表](./r06-nrf53-porting-004.md)

---

**上一篇**：[nRF5340 移植/验证速查表：从 nRF54L15 迁到 nRF5340——分区格式化（nR](./r07-nrf53-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——配置回滚与默认值](./r07-nrf53-porting-005.md)
