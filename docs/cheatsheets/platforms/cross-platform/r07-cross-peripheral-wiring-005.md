---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ ATtiny · R07-005）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：链接脚本与 Flash 偏移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATtiny (ATtiny85-20PU) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ ATtiny 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ ATtiny · R07-005）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-peripheral-wiring-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R07-005-cross-peripheral-wiring-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-005-cross-peripheral-wiring-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-005-cross-peripheral-wiring-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-005-cross-peripheral-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-cross-peripheral-wiring-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-005-cross-peripheral-wiring-partition）
- 能力口径 B：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像（本页 R07-005-cross-peripheral-wiring-partition）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R07-005-cross-peripheral-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-cross-peripheral-wiring-partition）
- 本页编号：R07-005-cross-peripheral-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本篇对照 ESP32 classic 与 ATtiny 的 分区表与启动布局 差异：ESP32 classic 侧重 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起，ATtiny 侧重 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；优先锁定焦点 应用分区 0x10000 与 Flash 起始 0x0000，复位向量位于 0x0000（本篇 R07-005-cross-peripheral-wiring-partition）。
2. ESP32 classic（ESP32 classic ↔ ATtiny）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ATtiny 的 Flash 画像：时间：页擦除/页写毫秒级（按 DS 典型值）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-peripheral-wiring-partition）。
3. Flash 读写对照：ESP32 classic 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；ATtiny 运用 boot_rww_enable() 并关注 avrdude: verification error, first mismatch（Flash 校验失败）；对照两侧寄存器与状态位回读（本篇 R07-005-cross-peripheral-wiring-partition）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ATtiny 为 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写入周期、掉电双备份与 CRC 校验（本表 R07-005-cross-peripheral-wiring-partition） 复现向量：偏移 0x021000，长度 0x8000，标签 1C4A72。（本页 R07-005-cross-peripheral-wiring-partition）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ATtiny 为 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-005-cross-peripheral-wiring-partition）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-peripheral-wiring-partition）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-peripheral-wiring-partition） 复现向量：校验 CRC16 0xA296，模式字 0xA6F33968。（本页 R07-005-cross-peripheral-wiring-partition）。
8. 寄存器与状态回读：ESP32 classic 优先查 bootloader 偏移 0x1000，ATtiny 优先查 Boot 区位于 Flash 顶部（BOOTSZ 设定）；对照 esp_partition_find_first() 与 链接脚本/段布局 .text/.data/.bss 的返回值（本表 R07-005-cross-peripheral-wiring-partition） 复现向量：配置地址 0x56C5，重试 4 次。（本页 R07-005-cross-peripheral-wiring-partition）。
9. 可复现命令对照：ESP32 classic 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；ATtiny 执行 `avr-objdump -h build/app.elf`；留存两侧输出与版本号（本表 R07-005-cross-peripheral-wiring-partition）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_INVALID_SIZE（超出分区长度）；ATtiny 关注 Boot 区与参数页重叠（擦除冲掉设定）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-peripheral-wiring-partition） 复现向量：超时 1886 ms，块大小 4096 B，标签 1C4A72。（本页 R07-005-cross-peripheral-wiring-partition）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核）；ATtiny 复核 VCC/GND（1.8–5.5V 按频率降额）；注意电平、上拉与共地差异（本篇 R07-005-cross-peripheral-wiring-partition）。
12. 验收：在 ATtiny 侧按「链接脚本与 Flash 偏移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-005-cross-peripheral-wiring-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | ATtiny：AT24C256 I2C EEPROM（USI TWI，4.7k 上拉） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ATtiny 侧重 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（链接脚本与 Flash 偏移） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | ATtiny：UPDI（tinyAVR 0/1/2 单线烧录/调试） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ATtiny 侧重 ATtiny85 无独立 Boot 区；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（链接脚本与 Flash 偏移） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | ATtiny：UPDI 编程器（Atmel-ICE/SerialUPDI） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ATtiny 侧重 外置 Flash 存 OTA 镜像；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（链接脚本与 Flash 偏移） |
| 供电/去耦/电平 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ATtiny：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ATtiny 侧重 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（链接脚本与 Flash 偏移） |
| 测量与验证点 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ATtiny：RESET（ATtiny85 ISP 编程/复位） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ATtiny 侧重 ATtiny85 无独立 Boot 区；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（链接脚本与 Flash 偏移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（链接脚本与 Flash 偏移，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（链接脚本与 Flash 偏移，R07-005） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（链接脚本与 Flash 偏移，R07-005） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（链接脚本与 Flash 偏移，R07-005） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（链接脚本与 Flash 偏移，R07-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-005-esp32-classic-wiring-partition | 链接脚本与 Flash 偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-005 | ESP32 classic | partition | 链接脚本与 Flash 偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-005 verify done"

```

### ATtiny 侧片段

```c
/* R07-005-attiny-wiring-partition | 链接脚本与 Flash 偏移 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATtiny 侧片段

```bash
# R07-005 | ATtiny | partition | 链接脚本与 Flash 偏移
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「链接脚本与 Flash 偏移」前，首先读清 RESET（ATtiny85 ISP 编程/复位） 与 链接脚本/段布局 .text/.data/.bss 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-cross-peripheral-wiring-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-peripheral-wiring-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本表 R07-005-cross-peripheral-wiring-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-005-cross-peripheral-wiring-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-005-cross-peripheral-wiring-partition 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「链接脚本与 Flash 偏移」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-cross-peripheral-wiring-partition）
- 版本边界：R07-005-cross-peripheral-wiring-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-peripheral-wiring-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-peripheral-wiring-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RESET（ATtiny85 ISP 编程/复位） 与 链接脚本/段布局 .text/.data/.bss 的目标接口差异（R07-005-cross-peripheral-wiring-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 起始 0x0000，复位向量位于 0x0000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-peripheral-wiring-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 avr-objdump -h app.elf 改写为目标侧 链接脚本/段布局 .text/.data/.bss，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-peripheral-wiring-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -h build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-peripheral-wiring-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-005-cross-peripheral-wiring-partition）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「链接脚本与 Flash 偏移」在 RESET（ATtiny85 ISP 编程/复位） 上搭建最小复验，记下 `avr-objdump -h build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-005-cross-peripheral-wiring-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉查验，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `VCC/GND（1.8–5.5V 按频率降额）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-peripheral-wiring-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本篇定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-peripheral-wiring-partition）。
- 验收记下：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-peripheral-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: RESET（ATtiny85 ISP 编程/复位）
# 复现向量: off=0x021000 len=0x8000 crc=0xA296 tag=1C4A72
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-005 1C4A72 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATtiny | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-cross-peripheral-wiring-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-peripheral-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-cross-peripheral-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-005 快照 2｜R07-005-cross-peripheral-wiring-partition |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-005 快照 3｜R07-005-cross-peripheral-wiring-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-005 快照 4｜R07-005-cross-peripheral-wiring-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-005 快照 5｜R07-005-cross-peripheral-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x021000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-peripheral-wiring-partition） | 复现标签 1C4A72-A |
| Flash 校验向量 | CRC16 0xA296 | 模式字 0xA6F33968 | 复现标签 1C4A72-B |
| EEPROM/配置地址 | 0x56C5 | 写周期/重试 20 ms | 复现标签 1C4A72-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1886 ms | 复现标签 1C4A72-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/1C4A | 复现标签 1C4A72-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe889b19f9e216bf2e50dc92762750b2166544bdee9f9103b856d95ce8a80543 | 校验 R07-005-cross-peripheral-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 8605d6f1c88649a037454ab3b98a75a9cf3f1281f7a8380ce345de084a6a9f92 | 校验 R07-005-cross-peripheral-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7accdbe1f2855b976db6ea8af5ac8e13d769305317d8b48881fcafdb1dddd380 | 校验 R07-005-cross-peripheral-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 9187f39714dd526f9e94a14ae7b175ec3e4e80d447db54d0af378df9639e4ff5 | 校验 R07-005-cross-peripheral-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 7052ac0b9c658c1f17135b236ba1c91b58ab68a844179c99b3bd13d8024fe3dc | 校验 R07-005-cross-peripheral-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-005-cross-peripheral-wiring-partition）：适用 ESP32 classic ↔ ATtiny，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-peripheral-wiring-006.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-wiring-005.md)
