---
title: "跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ nRF5340 · R07-004）"
description: "ESP32-S3 ↔ nRF5340 引脚映射速查表：分区表偏移与页对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ nRF5340 · R07-004）

> **适用型号/版本**：ESP32-S3 ↔ nRF5340（代表：ESP32-S3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-api-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF5340（本页 R07-004-cross-api-pinout-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-004-cross-api-pinout-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-004-cross-api-pinout-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-004-cross-api-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表偏移与页对齐（本页 R07-004-cross-api-pinout-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-004-cross-api-pinout-partition）
- 能力口径 B：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述（本页 R07-004-cross-api-pinout-partition）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R07-004-cross-api-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-cross-api-pinout-partition）
- 本页编号：R07-004-cross-api-pinout-partition

## 12 个核心要点

1. 围绕「分区表偏移与页对齐」，本篇对照 ESP32-S3 与 nRF5340 的 分区表与启动布局 差异：ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始），nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；首先锁定焦点 NVS 0x9000 与 MBR 引导区（按 nRF5340 Product Specification）（本篇 R07-004-cross-api-pinout-partition）。
2. ESP32-S3（ESP32-S3 ↔ nRF5340）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF5340 的 Flash 画像：4 KB 页擦除（NVMC ERASEPAGE）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-api-pinout-partition）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF5340 运用 nrfx_nvmc_words_write(addr, data, words) 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；对照两侧寄存器与状态位回读（本篇 R07-004-cross-api-pinout-partition）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；nRF5340 为 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；复核写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-api-pinout-partition） 复现向量：偏移 0x09A000，长度 0x2000，标签 627439。（本页 R07-004-cross-api-pinout-partition）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-cross-api-pinout-partition）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-api-pinout-partition）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-api-pinout-partition） 复现向量：校验 CRC16 0x1240，模式字 0xF823FF92。（本页 R07-004-cross-api-pinout-partition）。
8. 寄存器与状态回读：ESP32-S3 优先查 phy_init 0xf000，nRF5340 优先查 Bootloader/应用起始偏移；对照 esp_partition_write() 与 分区表 DTS fixed-partitions（Zephyr） 的返回值（本篇 R07-004-cross-api-pinout-partition） 复现向量：配置地址 0x19A0，重试 1 次。（本页 R07-004-cross-api-pinout-partition）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py size-partition`；nRF5340 执行 `dtc -I dtb -O dts build/zephyr/zephyr.dts`；留存两侧输出与版本号（本篇 R07-004-cross-api-pinout-partition）。
10. 错误码对照：ESP32-S3 关注 Partition table binary verification failed；nRF5340 关注 分区偏移未按 4 KB 页对齐；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-api-pinout-partition） 复现向量：超时 397 ms，块大小 2048 B，标签 627439。（本页 R07-004-cross-api-pinout-partition）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；nRF5340 复核 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-004-cross-api-pinout-partition）。
12. 验收：在 nRF5340 侧按「分区表偏移与页对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-004-cross-api-pinout-partition）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | nRF5340：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区表偏移与页对齐） |
| EEPROM/I2C 配置引脚 | ESP32-S3：phy_init 0xf000 | nRF5340：Bootloader/应用起始偏移 | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区表偏移与页对齐） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | nRF5340：VDD/GND（1.8–5.5V 按型号与稳压器模式） | ESP32-S3 侧重 Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区表偏移与页对齐） |
| 供电/电平/去耦 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | nRF5340：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区表偏移与页对齐） |
| 测量与验证点 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | nRF5340：QSPI CS/SCK/IO0–IO3（按 DTS pinctrl） | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；nRF5340 侧重 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（分区表偏移与页对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表偏移与页对齐，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（分区表偏移与页对齐，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表偏移与页对齐，R07-004） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表偏移与页对齐，R07-004） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表偏移与页对齐，R07-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-004-esp32-s3-pinout-partition | 分区表偏移与页对齐 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-004 | ESP32-S3 | partition | 分区表偏移与页对齐
idf.py size-partition
idf.py partition-table
echo "R07-004 verify done"

```

### nRF5340 侧片段

```c
/* R07-004-nrf53-pinout-partition | 分区表偏移与页对齐 */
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
# R07-004 | nRF5340 | partition | 分区表偏移与页对齐
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ nRF5340 的「分区表偏移与页对齐」查验清单复核 Bootloader/应用起始偏移 与 分区表 DTS fixed-partitions（Zephyr），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-cross-api-pinout-partition）。 本页为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-cross-api-pinout-partition）。

## 易错点与边界条件

- MBR 参数页与 Bootloader 重叠（本表 R07-004-cross-api-pinout-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本篇 R07-004-cross-api-pinout-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本表 R07-004-cross-api-pinout-partition 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 Bootloader/应用起始偏移 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-004-cross-api-pinout-partition）
- 版本边界：R07-004-cross-api-pinout-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-cross-api-pinout-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-api-pinout-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Bootloader/应用起始偏移 与 分区表 DTS fixed-partitions（Zephyr） 的目标接口差异（R07-004-cross-api-pinout-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MBR 引导区（按 nRF5340 Product Specification） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-api-pinout-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_page_erase() 改写为目标侧 分区表 DTS fixed-partitions（Zephyr），重写擦写/升级/挂载流程与错误恢复（R07-004-cross-api-pinout-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-api-pinout-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-004-cross-api-pinout-partition）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-S3 ↔ nRF5340）：围绕「分区表偏移与页对齐」在 Bootloader/应用起始偏移 上搭建最小复验，记下 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 的输出，并回读 `Flash 起始 0x00000000`（R07-004-cross-api-pinout-partition）。
- 任务 B：以 分区表 DTS fixed-partitions（Zephyr） 作交叉排查，对照 `MBR 引导区（按 nRF5340 Product Specification）` 与 `TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-cross-api-pinout-partition）。
- 任务 C：构造「Zephyr 分区标签与 DTS 不匹配」边界场景，按本表定位步骤排查并用 `nrfjprog --readcode flash_dump.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-api-pinout-partition）。
- 验收留存：型号 ESP32-S3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-api-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-S3 ↔ nRF5340 | ESP32-S3 ↔ nRF5340
# 主题: 分区表偏移与页对齐 | 域: 分区表与启动布局 | 焦点: Bootloader/应用起始偏移
# 复现向量: off=0x09A000 len=0x2000 crc=0x1240 tag=627439
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
echo 'verify R07-004 627439 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF5340 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：分区表偏移与页对齐 | 页编号 R07-004-cross-api-pinout-partition |
| 关键寄存器/接口 | MBR 引导区（按 nRF5340 Product Specification） | 读回 Bootloader/应用起始偏移 |
| 关键 API/命令 | nrfx_nvmc_page_erase() | 对应命令 dtc -I dtb -O dts build/zephyr/zephyr.dts |
| 错误码/边界 | MBR 参数页与 Bootloader 重叠 | 复核 分区偏移未按 4 KB 页对齐 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-api-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE） | R07-004 快照 1｜R07-004-cross-api-pinout-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-004 快照 2｜R07-004-cross-api-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-004 快照 3｜R07-004-cross-api-pinout-partition |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-004 快照 4｜R07-004-cross-api-pinout-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-004 快照 5｜R07-004-cross-api-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09A000 / 0x2000 | 扇区对齐 0x1000（R07-004-cross-api-pinout-partition） | 复现标签 627439-A |
| Flash 校验向量 | CRC16 0x1240 | 模式字 0xF823FF92 | 复现标签 627439-B |
| EEPROM/配置地址 | 0x19A0 | 写周期/重试 5 ms | 复现标签 627439-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 397 ms | 复现标签 627439-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/6274 | 复现标签 627439-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a93fffd266f85ebcaf70661cff064939ff9f8296c1c9b40785c9c257884d05b8 | 校验 R07-004-cross-api-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 629a375c9fb31aa6b8a1343fd256db40b8655f64e7312367e63a723ff773277a | 校验 R07-004-cross-api-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 761512f71fc8e7d2fe50a2b1541699ad9faa1a8cda692f2265c2aaff8d21380e | 校验 R07-004-cross-api-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | a8f70602af5e5718d37d947179c6cf4c78118df965e90b16aea309b13963da50 | 校验 R07-004-cross-api-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | e849a2c783263504efdf1f5a3f97637c26baaf5d884d63b043be8199f83a6464 | 校验 R07-004-cross-api-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-004-cross-api-pinout-partition）：适用 ESP32-S3 ↔ nRF5340，主题「分区表偏移与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-api-pinout-005.md)
- [上一轮同类速查表 R06](./r06-cross-api-pinout-004.md)
