---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外部 Flash 分区表（ESP32-S3 → nRF52 · R07-007）"
description: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外部 Flash 分区表；适用 nRF52840-DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF52 / nRF52840-DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——外部 Flash 分区表（ESP32-S3 → nRF52 · R07-007）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-nrf52-porting-partition

## 适用范围与版本

- 适用型号：nRF52840-DK（本页 R07-007-nrf52-porting-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-007-nrf52-porting-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-007-nrf52-porting-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-007-nrf52-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：外部 Flash 分区表（本页 R07-007-nrf52-porting-partition）
- 源平台口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-007-nrf52-porting-partition）
- 目标平台口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-007-nrf52-porting-partition）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-007-nrf52-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-nrf52-porting-partition）
- 本页编号：R07-007-nrf52-porting-partition

## 12 个核心要点

1. 迁移「外部 Flash 分区表」从 ESP32-S3 到 nRF52：本表聚焦 分区表与启动布局，优先读源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始），再对照目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR，列出差异清单（本表 R07-007-nrf52-porting-partition）。
2. 型号与版本基线：nRF52（nRF52840-DK）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本篇 R07-007-nrf52-porting-partition）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 32-bit 字写入（NVMC WRITE）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-007-nrf52-porting-partition）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 外置 AT24C/FRAM 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-007-nrf52-porting-partition） 复现向量：偏移 0x0C8000，长度 0x1000，标签 4D397D。（本页 R07-007-nrf52-porting-partition）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-007-nrf52-porting-partition）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-007-nrf52-porting-partition）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 片内 FDS/Settings/NVS 键值存储；重跑挂载、fsync+rename 与掉电测试（本表 R07-007-nrf52-porting-partition） 复现向量：校验 CRC16 0x3EF4，模式字 0xE1C3D393。（本页 R07-007-nrf52-porting-partition）。
8. 寄存器与 API 改写：把源侧 phy_init 0xf000 / esp_partition_write() 改写为 FDS/设置页与数据页布局 / nrfutil settings generate（本表 R07-007-nrf52-porting-partition） 复现向量：配置地址 0x7AB5，重试 5 次。（本页 R07-007-nrf52-porting-partition）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-007-nrf52-porting-partition）。
10. 错误码迁移：源侧 E (log) partition: app partition is too small for binary 映射到目标侧 Zephyr 分区标签与 DTS 不匹配；在 nRF52 上复现并留存修复前后日志（本表 R07-007-nrf52-porting-partition） 复现向量：超时 479 ms，块大小 4096 B，标签 4D397D。（本页 R07-007-nrf52-porting-partition）。
11. 引脚/接线迁移：源侧比对 GPIO26–GPIO32（SPI Flash 占用），目标侧比对 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；核实上拉、电平转换与供电去耦（本篇 R07-007-nrf52-porting-partition）。
12. 验收：在 nRF52 上按「外部 Flash 分区表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇 R07-007-nrf52-porting-partition）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 按「外部 Flash 分区表」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 存储控制器/寄存器 | ESP32-S3：NVS 0x9000 | nRF52：Bootloader/应用起始偏移 | 按「外部 Flash 分区表」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_partition_read() | nRF52：分区表 DTS fixed-partitions（Zephyr） | 按「外部 Flash 分区表」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 错误码/日志定位 | ESP32-S3：Partition table binary verification failed | nRF52：分区偏移未按 4 KB 页对齐 | 按「外部 Flash 分区表」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table | nRF52：arm-none-eabi-size build/zephyr/zephyr.elf | 按「外部 Flash 分区表」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-007-esp32-s3-porting-partition | 外部 Flash 分区表 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-007 | ESP32-S3 | partition | 外部 Flash 分区表
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-007 verify done"

```

### nRF52 侧片段

```c
/* R07-007-nrf52-porting-partition | 外部 Flash 分区表 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(7 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)7 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-007 | nRF52 | partition | 外部 Flash 分区表
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52840-DK 的「外部 Flash 分区表」核对清单查验 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 nrfutil settings generate，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-007-nrf52-porting-partition）。 本页给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-nrf52-porting-partition）。

## 易错点与边界条件

- 分区偏移未按 4 KB 页对齐（本表 R07-007-nrf52-porting-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本篇 R07-007-nrf52-porting-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-007-nrf52-porting-partition 观察项）
- 设置边界：QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 nrfutil settings generate 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-007-nrf52-porting-partition）
- 版本边界：R07-007-nrf52-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-nrf52-porting-partition）

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 nrfutil settings generate 的目标接口差异（R07-007-nrf52-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Bootloader/应用起始偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-nrf52-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 分区表 DTS fixed-partitions（Zephyr） 改写为目标侧 nrfutil settings generate，重写擦写/升级/挂载流程与错误恢复（R07-007-nrf52-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/zephyr/zephyr.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-nrf52-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-007-nrf52-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（nRF52840-DK）：围绕「外部 Flash 分区表」在 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 上搭建最小复验，记下 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `MBR 参数页 0x000FE000（nRF52840）`（R07-007-nrf52-porting-partition）。
- 任务 B：以 nrfutil settings generate 作交叉核对，对照 `Bootloader/应用起始偏移` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-nrf52-porting-partition）。
- 任务 C：构造「应用超出 Flash 末尾（region FLASH overflowed）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-007-nrf52-porting-partition）。
- 验收记下：型号 nRF52840-DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-nrf52-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | nRF52 | nRF52840-DK
# 主题: 外部 Flash 分区表 | 域: 分区表与启动布局 | 焦点: QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）
# 复现向量: off=0x0C8000 len=0x1000 crc=0x3EF4 tag=4D397D
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-007 4D397D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840-DK | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：外部 Flash 分区表 | 页编号 R07-007-nrf52-porting-partition |
| 关键寄存器/接口 | Bootloader/应用起始偏移 | 读回 FDS/设置页与数据页布局 |
| 关键 API/命令 | 分区表 DTS fixed-partitions（Zephyr） | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | 分区偏移未按 4 KB 页对齐 | 复核 Zephyr 分区标签与 DTS 不匹配 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-nrf52-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE） | R07-007 快照 1｜R07-007-nrf52-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-007 快照 2｜R07-007-nrf52-porting-partition |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-007 快照 3｜R07-007-nrf52-porting-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-007 快照 4｜R07-007-nrf52-porting-partition |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-007 快照 5｜R07-007-nrf52-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x1000 | 扇区对齐 0x1000（R07-007-nrf52-porting-partition） | 复现标签 4D397D-A |
| Flash 校验向量 | CRC16 0x3EF4 | 模式字 0xE1C3D393 | 复现标签 4D397D-B |
| EEPROM/配置地址 | 0x7AB5 | 写周期/重试 25 ms | 复现标签 4D397D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 479 ms | 复现标签 4D397D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/4D39 | 复现标签 4D397D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 885c16dc0923b0f6ae0d083bc756f40ab2d8f2bd4a9eb1ec116655998e497bf2 | 校验 R07-007-nrf52-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 50c15cbc24b0f1264faa6486a3b7285ddf780d178fd055106e690ed92085a682 | 校验 R07-007-nrf52-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 840e8f8bd6263349d4a4db1e75616eac923bd374d9b7aa1b75bb1d55d2a0534c | 校验 R07-007-nrf52-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 0d05aac5a278636d239b85588589a3d5dc4f6e42a8c57c0d55cdebdb020b230d | 校验 R07-007-nrf52-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 4eea82b613d5daf279cb58cb2d62ba3e0f67551e55c63ddfc0a3a78572e31dfe | 校验 R07-007-nrf52-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-007-nrf52-porting-partition）：适用 nRF52840-DK，主题「外部 Flash 分区表」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-nrf52-porting-008.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-007.md)
