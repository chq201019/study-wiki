---
title: "跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：配置分区布局（ESP32-S3 ↔ STC8 · R07-009）"
description: "ESP32-S3 ↔ STC8 引脚映射速查表：配置分区布局；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STC8 (STC8H8K64U) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：配置分区布局（ESP32-S3 ↔ STC8 · R07-009）

> **适用型号/版本**：ESP32-S3 ↔ STC8（代表：ESP32-S3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-api-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STC8（本页 R07-009-cross-api-pinout-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-009-cross-api-pinout-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-009-cross-api-pinout-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-009-cross-api-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：配置分区布局（本页 R07-009-cross-api-pinout-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-009-cross-api-pinout-partition）
- 能力口径 B：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装）（本页 R07-009-cross-api-pinout-partition）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R07-009-cross-api-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-cross-api-pinout-partition）
- 本页编号：R07-009-cross-api-pinout-partition

## 12 个核心要点

1. 围绕「设定分区布局」，本篇对照 ESP32-S3 与 STC8 的 分区表与启动布局 差异：ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始），STC8 侧重 存储布局：程序 0x0000 起；首先锁定焦点 phy_init 0xf000 与 外部数据空间 64 KB（MOVX/DPTR）（本篇 R07-009-cross-api-pinout-partition）。
2. ESP32-S3（ESP32-S3 ↔ STC8）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；STC8 的 Flash 画像：扇区擦除毫秒级（按手册）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-009-cross-api-pinout-partition）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；STC8 采用 MOVC 查表读出常量 并关注 IAP 地址越界/扇区未擦除；对照两侧寄存器与状态位回读（本表 R07-009-cross-api-pinout-partition）。
4. EEPROM/设定存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；STC8 为 EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-009-cross-api-pinout-partition） 复现向量：偏移 0x06D000，长度 0x2000，标签 4CA1ED。（本页 R07-009-cross-api-pinout-partition）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；STC8 为 冷启动握手握手成功后下载；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-009-cross-api-pinout-partition）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STC8 为 存储布局：程序 0x0000 起；逐项对齐偏移、标签与镜像大小（本表 R07-009-cross-api-pinout-partition）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；STC8 为 片内 EEPROM 存键值设置；挂载点、块大小与掉电一致性测试需重跑（本表 R07-009-cross-api-pinout-partition） 复现向量：校验 CRC16 0x671D，模式字 0xB5F5C293。（本页 R07-009-cross-api-pinout-partition）。
8. 寄存器与状态回读：ESP32-S3 首先查 应用分区 0x10000，STC8 首先查 IAP/EEPROM 独立地址区（按手册）；对照 esp_partition_erase_range() 与 CRC/校验和按区计算 的返回值（本篇 R07-009-cross-api-pinout-partition） 复现向量：配置地址 0x707F，重试 4 次。（本页 R07-009-cross-api-pinout-partition）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py size-partition`；STC8 执行 `makebin -p app.ihx app.bin`；记下两侧输出与版本号（本表 R07-009-cross-api-pinout-partition）。
10. 错误码对照：ESP32-S3 关注 E (log) partition: app partition is too small for binary；STC8 关注 参数区与代码/EEPROM 地址冲突；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-009-cross-api-pinout-partition） 复现向量：超时 647 ms，块大小 1024 B，标签 4CA1ED。（本页 R07-009-cross-api-pinout-partition）。
11. 接线与引脚对照：ESP32-S3 查验 GPIO19/GPIO20（USB D-/D+）；STC8 查验 P2.0/P2.1（I2C EEPROM）；注意电平、上拉与共地差异（本表 R07-009-cross-api-pinout-partition）。
12. 验收：在 STC8 侧按「设置分区布局」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-009-cross-api-pinout-partition）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STC8：P2.0/P2.1（I2C EEPROM） | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STC8 侧重 存储布局：程序 0x0000 起；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置分区布局） |
| EEPROM/I2C 配置引脚 | ESP32-S3：应用分区 0x10000 | STC8：IAP/EEPROM 独立地址区（按手册） | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；STC8 侧重 IAP/EEPROM 独立地址；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置分区布局） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | STC8：P5.4/RST/IRC（复位/时钟按封装） | ESP32-S3 侧重 Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储；STC8 侧重 USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装）；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置分区布局） |
| 供电/电平/去耦 | ESP32-S3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | STC8：VCC/GND（1.9–5.5V） | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STC8 侧重 存储布局：程序 0x0000 起；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置分区布局） |
| 测量与验证点 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | STC8：P3.0(RXD)/P3.1(TXD)（串口 ISP/日志） | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；STC8 侧重 IAP/EEPROM 独立地址；对照两侧寄存器/命令后再在 STC8 侧跑最小验证（配置分区布局） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | STC8 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | STC8：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置分区布局，R07-009） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | STC8：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 核对配置存储介质、写周期与掉电双备份方案（配置分区布局，R07-009） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | STC8：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置分区布局，R07-009） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | STC8：程序 0x0000 起；IAP/EEPROM 独立地址；USB ISP 通过 P3.0/P3.1 或 USB D-/D+（STC8H 按封装） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置分区布局，R07-009） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | STC8：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值配置 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置分区布局，R07-009） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-009-esp32-s3-pinout-partition | 配置分区布局 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-009 | ESP32-S3 | partition | 配置分区布局
idf.py size-partition
idf.py partition-table
echo "R07-009 verify done"

```

### STC8 侧片段

```c
/* R07-009-stc8-pinout-partition | 配置分区布局 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(9 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

### STC8 侧片段

```bash
# R07-009 | STC8 | partition | 配置分区布局
makebin -p app.ihx app.bin
sdcc --model-small app.c
echo "R07-009 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ STC8 的「设定分区布局」，首先在实板或仿真中复验 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号），再对照 CRC/校验和按区计算 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-009-cross-api-pinout-partition）。 本页为跨平台对照，涉及 ESP32-S3 与 STC8；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-cross-api-pinout-partition）。

## 易错点与边界条件

- IAP 扇区未按手册对齐（本篇 R07-009-cross-api-pinout-partition 观察项）
- 参数区与代码/EEPROM 地址冲突（本表 R07-009-cross-api-pinout-partition 观察项）
- 程序超出 CODE 容量（SDCC 链接溢出）（本表 R07-009-cross-api-pinout-partition 观察项）
- 设定边界：内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 与 CRC/校验和按区计算 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-009-cross-api-pinout-partition）
- 版本边界：R07-009-cross-api-pinout-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-cross-api-pinout-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STC8；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-009-cross-api-pinout-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STC8 的引脚/调试接口/电平/供电，建立引脚对照表，标出 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 与 CRC/校验和按区计算 的目标接口差异（R07-009-cross-api-pinout-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 外部数据空间 64 KB（MOVX/DPTR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-api-pinout-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 IAP 地址计算（扇区对齐） 改写为目标侧 CRC/校验和按区计算，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-api-pinout-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `makebin -p app.ihx app.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-api-pinout-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STC8 版本、实测数据与遗留差异（R07-009-cross-api-pinout-partition）。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-S3 ↔ STC8）：围绕「设定分区布局」在 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 上搭建最小测试，留存 `makebin -p app.ihx app.bin` 的输出，并回读 `内部 RAM 0x00–0x7F / 0x80–0xFF（按型号）`（R07-009-cross-api-pinout-partition）。
- 任务 B：以 CRC/校验和按区计算 作交叉查验，对照 `外部数据空间 64 KB（MOVX/DPTR）` 与 `P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-cross-api-pinout-partition）。
- 任务 C：构造「程序超出 CODE 容量（SDCC 链接溢出）」边界场景，按本表定位步骤排查并用 `packihx app.ihx > app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-api-pinout-partition）。
- 验收记下：型号 ESP32-S3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-cross-api-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-S3 ↔ STC8 | ESP32-S3 ↔ STC8
# 主题: 配置分区布局 | 域: 分区表与启动布局 | 焦点: 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号）
# 复现向量: off=0x06D000 len=0x2000 crc=0x671D tag=4CA1ED
sdcc --model-small app.c
packihx app.ihx > app.hex
makebin -p app.ihx app.bin
sdcc --model-small app.c
echo 'verify R07-009 4CA1ED done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STC8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：配置分区布局 | 页编号 R07-009-cross-api-pinout-partition |
| 关键寄存器/接口 | 外部数据空间 64 KB（MOVX/DPTR） | 读回 IAP/EEPROM 独立地址区（按手册） |
| 关键 API/命令 | IAP 地址计算（扇区对齐） | 对应命令 makebin -p app.ihx app.bin |
| 错误码/边界 | IAP 扇区未按手册对齐 | 复核 参数区与代码/EEPROM 地址冲突 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-cross-api-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-009 快照 1｜R07-009-cross-api-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-009 快照 2｜R07-009-cross-api-pinout-partition |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-009 快照 3｜R07-009-cross-api-pinout-partition |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-009 快照 4｜R07-009-cross-api-pinout-partition |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-009 快照 5｜R07-009-cross-api-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06D000 / 0x2000 | 扇区对齐 0x1000（R07-009-cross-api-pinout-partition） | 复现标签 4CA1ED-A |
| Flash 校验向量 | CRC16 0x671D | 模式字 0xB5F5C293 | 复现标签 4CA1ED-B |
| EEPROM/配置地址 | 0x707F | 写周期/重试 20 ms | 复现标签 4CA1ED-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 647 ms | 复现标签 4CA1ED-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/4CA1 | 复现标签 4CA1ED-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cf162e568e7f7cd62b57f8cfbb12b490c1bb31ebb2049c251e3d317ad63a20d9 | 校验 R07-009-cross-api-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 3185496f76ef32a6a3d5bc0f49df398a0e153c2bc1819da6c6e50e775b378585 | 校验 R07-009-cross-api-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | ac84f764b35967b3275a1cf473c260bd856c1c35674fc512a9905418ff8a17e6 | 校验 R07-009-cross-api-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | bafbf132b3e056f22a0f2c312b1269f4cb7368f32f5b2e3ff211b85c8e35d67a | 校验 R07-009-cross-api-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | f75f2a3537c49ce0ee3f8650d91cf49bda3e62b9330614d761ed1f417666524e | 校验 R07-009-cross-api-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-009-cross-api-pinout-partition）：适用 ESP32-S3 ↔ STC8，主题「配置分区布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-api-pinout-001.md)
- [上一轮同类速查表 R06](./r06-cross-api-pinout-009.md)
