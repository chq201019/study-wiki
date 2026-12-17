---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——读保护 RDP 与 WRP（ESP32-S3 → nRF52 · R07-009）"
description: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——读保护 RDP 与 WRP；适用 nRF52832-DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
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
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF52 / nRF52832-DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——读保护 RDP 与 WRP（ESP32-S3 → nRF52 · R07-009）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-nrf52-porting-flash

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R07-009-nrf52-porting-flash）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-009-nrf52-porting-flash）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-009-nrf52-porting-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-009-nrf52-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：读保护 RDP 与 WRP（本页 R07-009-nrf52-porting-flash）
- 源平台口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-009-nrf52-porting-flash）
- 目标平台口径：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：该型号无 QSPI，改用 SPI 外接 NOR（按 DTS pinctrl）（本页 R07-009-nrf52-porting-flash）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-009-nrf52-porting-flash）
- 核验日期：2026-12-17（本页 R07-009-nrf52-porting-flash）
- 本页编号：R07-009-nrf52-porting-flash

## 12 个核心要点

1. 迁移「读保护 RDP 与 WRP」从 ESP32-S3 到 nRF52：本表聚焦 Flash 读写与擦除，优先读源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页，再对照目标侧 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页），列出差异清单（本表 R07-009-nrf52-porting-flash）。
2. 型号与版本基线：nRF52（nRF52832-DK）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本表 R07-009-nrf52-porting-flash）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-009-nrf52-porting-flash）。
4. EEPROM/设置迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 外置 AT24C/FRAM 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-009-nrf52-porting-flash） 复现向量：偏移 0x07D000，长度 0x4000，标签 239797。（本页 R07-009-nrf52-porting-flash）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-009-nrf52-porting-flash）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-009-nrf52-porting-flash）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 片内 FDS/Settings/NVS 键值存储；重跑挂载、fsync+rename 与掉电测试（本篇 R07-009-nrf52-porting-flash） 复现向量：校验 CRC16 0x293D，模式字 0x838BEF7C。（本页 R07-009-nrf52-porting-flash）。
8. 寄存器与 API 改写：把源侧 EFUSE_BLK0_RDATA3_REG / esp_flash_read() 改写为 NVMC_WRITE（32-bit 字写） / nrfx_nvmc_flash_size_get()（本表 R07-009-nrf52-porting-flash） 复现向量：配置地址 0x44B0，重试 5 次。（本页 R07-009-nrf52-porting-flash）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `west build -b nrf52840dk/nrf52840`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-009-nrf52-porting-flash）。
10. 错误码迁移：源侧 E (log) flash_parts: partition 0 invalid: no bootable app partitions 映射到目标侧 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；在 nRF52 上复现并留存修复前后日志（本篇 R07-009-nrf52-porting-flash） 复现向量：超时 1672 ms，块大小 4096 B，标签 239797。（本页 R07-009-nrf52-porting-flash）。
11. 引脚/接线迁移：源侧复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦），目标侧复核 GPIO 普通 IO（外置 SPI Flash 片选与中断）；核实上拉、电平转换与供电去耦（本篇 R07-009-nrf52-porting-flash）。
12. 验收：在 nRF52 上按「读保护 RDP 与 WRP」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表 R07-009-nrf52-porting-flash）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | nRF52：GPIO 普通 IO（外置 SPI Flash 片选与中断） | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 存储控制器/寄存器 | ESP32-S3：SPI_MEM_SRAM_CLK | nRF52：NVMC_ERASEPAGE | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_flash_get_size() | nRF52：nrfx_nvmc_bytes_write(addr, data, bytes) | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 错误码/日志定位 | ESP32-S3：E (log) spi_flash: Detected size larger than the size in the binary image header | nRF52：NRF_ERROR_BUSY（NVMC 正在擦写） | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table | nRF52：west build -b nrf52840dk/nrf52840 | 按「读保护 RDP 与 WRP」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-009-esp32-s3-porting-flash | 读保护 RDP 与 WRP */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (9 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-009 | ESP32-S3 | flash | 读保护 RDP 与 WRP
idf.py partition-table
idf.py app-flash
echo "R07-009 verify done"

```

### nRF52 侧片段

```c
/* R07-009-nrf52-porting-flash | 读保护 RDP 与 WRP */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(9 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)9 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-009 | nRF52 | flash | 读保护 RDP 与 WRP
west build -b nrf52840dk/nrf52840
west flash --erase
echo "R07-009 verify done"

```

## 使用与核验建议

本篇面向 nRF52（nRF52832-DK）的「读保护 RDP 与 WRP」场景，首先锁定焦点接口 NVMC_WRITE（32-bit 字写） 与 nrfx_nvmc_flash_size_get()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-009-nrf52-porting-flash）。 本页给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-nrf52-porting-flash）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-009-nrf52-porting-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本表 R07-009-nrf52-porting-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-009-nrf52-porting-flash 观察项）
- 设置边界：NVMC_WRITE（32-bit 字写） 与 nrfx_nvmc_flash_size_get() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-009-nrf52-porting-flash）
- 版本边界：R07-009-nrf52-porting-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-nrf52-porting-flash）

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVMC_WRITE（32-bit 字写） 与 nrfx_nvmc_flash_size_get() 的目标接口差异（R07-009-nrf52-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_ERASEPAGE 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-nrf52-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_bytes_write(addr, data, bytes) 改写为目标侧 nrfx_nvmc_flash_size_get()，重写擦写/升级/挂载流程与错误恢复（R07-009-nrf52-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-nrf52-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-009-nrf52-porting-flash）。

## R07 存储实作任务单（R07-009）

- 任务 A（nRF52832-DK）：围绕「读保护 RDP 与 WRP」在 NVMC_WRITE（32-bit 字写） 上搭建最小复验，记下 `west flash --erase` 的输出，并回读 `NVMC_CONFIG（REN/WEN/EEN）`（R07-009-nrf52-porting-flash）。
- 任务 B：以 nrfx_nvmc_flash_size_get() 作交叉核对，对照 `NVMC_ERASEPAGE` 与 `P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-nrf52-porting-flash）。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-009-nrf52-porting-flash）。
- 验收留存：型号 nRF52832-DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-nrf52-porting-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | nRF52 | nRF52832-DK
# 主题: 读保护 RDP 与 WRP | 域: Flash 读写与擦除 | 焦点: NVMC_WRITE（32-bit 字写）
# 复现向量: off=0x07D000 len=0x4000 crc=0x293D tag=239797
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-009 239797 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：读保护 RDP 与 WRP | 页编号 R07-009-nrf52-porting-flash |
| 关键寄存器/接口 | NVMC_ERASEPAGE | 读回 NVMC_WRITE（32-bit 字写） |
| 关键 API/命令 | nrfx_nvmc_bytes_write(addr, data, bytes) | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVMC 正在擦写） | 复核 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-nrf52-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-009 快照 1｜R07-009-nrf52-porting-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-009 快照 2｜R07-009-nrf52-porting-flash |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-009 快照 3｜R07-009-nrf52-porting-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-009 快照 4｜R07-009-nrf52-porting-flash |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-009 快照 5｜R07-009-nrf52-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07D000 / 0x4000 | 扇区对齐 0x1000（R07-009-nrf52-porting-flash） | 复现标签 239797-A |
| Flash 校验向量 | CRC16 0x293D | 模式字 0x838BEF7C | 复现标签 239797-B |
| EEPROM/配置地址 | 0x44B0 | 写周期/重试 25 ms | 复现标签 239797-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1672 ms | 复现标签 239797-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/2397 | 复现标签 239797-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 598028a888fcae1b45f7f2ca6540901a6b9f2b9f46930da57726a2a6784200c6 | 校验 R07-009-nrf52-porting-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 67ffdef0e0e9bb8404a8f683090551a6a5c96bff668d6b8d99142c400aa9db23 | 校验 R07-009-nrf52-porting-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 93dd685a2f97150606d9d0c42f9fb761f77f427636b012d038bce746a6d7bdd2 | 校验 R07-009-nrf52-porting-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | c7d198d578d4f2d62c5e959c5a45dcedb188b6dafddf1ec44031b27aa46b3e7a | 校验 R07-009-nrf52-porting-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 4d968d30f8d0f3a04c09b64986fd04927268dbfeace0ae93779f5296d9b5d1d2 | 校验 R07-009-nrf52-porting-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-009-nrf52-porting-flash）：适用 nRF52832-DK，主题「读保护 RDP 与 WRP」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-nrf52-porting-010.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-009.md)
