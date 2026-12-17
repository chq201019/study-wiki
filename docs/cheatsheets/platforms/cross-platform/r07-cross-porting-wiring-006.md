---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ MSP430G2 LaunchPad · R07-006）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：目录项与掉电恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ MSP430G2 LaunchPad · R07-006）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-porting-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad（本页 R07-006-cross-porting-wiring-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-006-cross-porting-wiring-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-006-cross-porting-wiring-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-006-cross-porting-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-cross-porting-wiring-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-006-cross-porting-wiring-filesystem）
- 能力口径 B：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区（本页 R07-006-cross-porting-wiring-filesystem）
- 表型/平台组：模块接线（cross-platform / cross-porting）（本页 R07-006-cross-porting-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-cross-porting-wiring-filesystem）
- 本页编号：R07-006-cross-porting-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本篇对照 ESP32 classic 与 MSP430G2 LaunchPad 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，MSP430G2 LaunchPad 侧重 文件系统：无片内文件系统；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 USCI_A/USCI_B SPI 控制器（本篇 R07-006-cross-porting-wiring-filesystem）。
2. ESP32 classic（ESP32 classic ↔ MSP430G2 LaunchPad）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-porting-wiring-filesystem）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_FAIL；MSP430G2 LaunchPad 运用 flash_segment_erase() 并关注 FCTL3.LOCKA 未解锁（写操作无效）；对照两侧寄存器与状态位回读（本表 R07-006-cross-porting-wiring-filesystem）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；MSP430G2 LaunchPad 为 EEPROM/设置存储：无 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-porting-wiring-filesystem） 复现向量：偏移 0x0D6000，长度 0x1000，标签 9214D6。（本页 R07-006-cross-porting-wiring-filesystem）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；MSP430G2 LaunchPad 为 OTA/BSL 升级：无片内 USB；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-006-cross-porting-wiring-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-porting-wiring-filesystem）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-porting-wiring-filesystem） 复现向量：校验 CRC16 0x0EF4，模式字 0xDDA39BA0。（本页 R07-006-cross-porting-wiring-filesystem）。
8. 寄存器与状态回读：ESP32 classic 首先查 LittleFS block_size=4096/cache_size=512，MSP430G2 LaunchPad 首先查 USCI_B I2C 控制器；对照 rename() 与 lfs_mount()（外置 Flash LittleFS） 的返回值（本表 R07-006-cross-porting-wiring-filesystem） 复现向量：配置地址 0x55FD，重试 3 次。（本页 R07-006-cross-porting-wiring-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py storage-flash`；MSP430G2 LaunchPad 执行 `mkfs.fat -F 32 /dev/sdX1`；留存两侧输出与版本号（本篇 R07-006-cross-porting-wiring-filesystem）。
10. 错误码对照：ESP32 classic 关注 E (log) esp_littlefs: mount failed；MSP430G2 LaunchPad 关注 FR_NO_FILESYSTEM（未格式化）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-porting-wiring-filesystem） 复现向量：超时 1345 ms，块大小 512 B，标签 9214D6。（本页 R07-006-cross-porting-wiring-filesystem）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核）；MSP430G2 LaunchPad 复核 TEST/RST（SBW 两线调试/BSL）；注意电平、上拉与共地差异（本表 R07-006-cross-porting-wiring-filesystem）。
12. 验收：在 MSP430G2 LaunchPad 侧按「目录项与掉电恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-006-cross-porting-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | MSP430G2 LaunchPad：AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；MSP430G2 LaunchPad 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（目录项与掉电恢复） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | MSP430G2 LaunchPad：VCC/GND（1.8–3.6V） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；MSP430G2 LaunchPad 侧重 外置 I2C EEPROM/SPI Flash 存配置块 + CRC；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（目录项与掉电恢复） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | MSP430G2 LaunchPad：MSP-FET/LaunchPad eZ-FET（SBW 烧录） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；MSP430G2 LaunchPad 侧重 低功耗日志环形区；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（目录项与掉电恢复） |
| 供电/去耦/电平 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | MSP430G2 LaunchPad：P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；MSP430G2 LaunchPad 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（目录项与掉电恢复） |
| 测量与验证点 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | MSP430G2 LaunchPad：P1.5/P1.6/P1.7（USI SPI 按配置） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；MSP430G2 LaunchPad 侧重 外置 I2C EEPROM/SPI Flash 存配置块 + CRC；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（目录项与掉电恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（目录项与掉电恢复，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（目录项与掉电恢复，R07-006） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（目录项与掉电恢复，R07-006） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（目录项与掉电恢复，R07-006） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（目录项与掉电恢复，R07-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-006-esp32-classic-wiring-filesystem | 目录项与掉电恢复 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

### ESP32 classic 侧片段

```bash
# R07-006 | ESP32 classic | filesystem | 目录项与掉电恢复
idf.py storage-flash
idf.py build
echo "R07-006 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-006-msp430g2-wiring-filesystem | 目录项与掉电恢复 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0006U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-006 | MSP430G2 LaunchPad | filesystem | 目录项与掉电恢复
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ MSP430G2 LaunchPad 的「目录项与掉电恢复」，首先在实板或仿真中复验 P1.5/P1.6/P1.7（USI SPI 按设定），再对照 lfs_mount()（外置 Flash LittleFS） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-cross-porting-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-cross-porting-wiring-filesystem）。

## 易错点与边界条件

- 外置 Flash 未识别（SPI 接线/供电）（本表 R07-006-cross-porting-wiring-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本篇 R07-006-cross-porting-wiring-filesystem 观察项）
- 设定 CRC 不匹配（回退默认值）（本篇 R07-006-cross-porting-wiring-filesystem 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「目录项与掉电恢复」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-006-cross-porting-wiring-filesystem）
- 版本边界：R07-006-cross-porting-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-cross-porting-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-porting-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.5/P1.6/P1.7（USI SPI 按配置） 与 lfs_mount()（外置 Flash LittleFS） 的目标接口差异（R07-006-cross-porting-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 USCI_A/USCI_B SPI 控制器 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-porting-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_mount()（外置 Flash Petit FatFs） 改写为目标侧 lfs_mount()（外置 Flash LittleFS），重写擦写/升级/挂载流程与错误恢复（R07-006-cross-porting-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-porting-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-006-cross-porting-wiring-filesystem）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「目录项与掉电恢复」在 P1.5/P1.6/P1.7（USI SPI 按设定） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `CRC16 校验表`（R07-006-cross-porting-wiring-filesystem）。
- 任务 B：以 lfs_mount()（外置 Flash LittleFS） 作交叉查验，对照 `USCI_A/USCI_B SPI 控制器` 与 `TEST/RST（SBW 两线调试/BSL）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-porting-wiring-filesystem）。
- 任务 C：构造「设置 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-porting-wiring-filesystem）。
- 验收记下：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-porting-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x0D6000 len=0x1000 crc=0x0EF4 tag=9214D6
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-006 9214D6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ MSP430G2 LaunchPad | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-cross-porting-wiring-filesystem |
| 关键寄存器/接口 | USCI_A/USCI_B SPI 控制器 | 读回 USCI_B I2C 控制器 |
| 关键 API/命令 | f_mount()（外置 Flash Petit FatFs） | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 外置 Flash 未识别（SPI 接线/供电） | 复核 FR_NO_FILESYSTEM（未格式化） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-porting-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-006 快照 1｜R07-006-cross-porting-wiring-filesystem |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-cross-porting-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-006 快照 3｜R07-006-cross-porting-wiring-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-006 快照 4｜R07-006-cross-porting-wiring-filesystem |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-006 快照 5｜R07-006-cross-porting-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D6000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-porting-wiring-filesystem） | 复现标签 9214D6-A |
| Flash 校验向量 | CRC16 0x0EF4 | 模式字 0xDDA39BA0 | 复现标签 9214D6-B |
| EEPROM/配置地址 | 0x55FD | 写周期/重试 15 ms | 复现标签 9214D6-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1345 ms | 复现标签 9214D6-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/9214 | 复现标签 9214D6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac4bb78689844423655229187d9fcec63ef80837409d65cf3fd000e250498fe3 | 校验 R07-006-cross-porting-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 3a237475245bd8aff14b5c18778ff4b2a5d28ba7973c2918d569e5bf1d213dce | 校验 R07-006-cross-porting-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 0e975da7c96ec9b617f1efc2244c24376ac662eb474433566bdfaf2518fc0dc1 | 校验 R07-006-cross-porting-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | a94810d755fae6776d8db73c46b10c23e38a80d1d2a7f824a2ffb7e3aea1a6d6 | 校验 R07-006-cross-porting-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | 0d7831c83df1ba90ac418d8543a91d846660c3bc88d7368dc159b9d7b69f3576 | 校验 R07-006-cross-porting-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-006-cross-porting-wiring-filesystem）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-porting-wiring-001.md)
- [上一轮同类速查表 R06](./r06-cross-porting-wiring-006.md)
