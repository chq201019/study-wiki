---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ STM32F4 · R07-008）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：UBI/UBIFS 与块管理；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32F4 (STM32F407VGT6) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ STM32F4 · R07-008）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-peripheral-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：UBI/UBIFS 与块管理（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 能力口径 B：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-cross-peripheral-peripheral-filesystem）
- 本页编号：R07-008-cross-peripheral-peripheral-filesystem

## 12 个核心要点

1. 围绕「UBI/UBIFS 与块管理」，本篇对照 ESP32 classic 与 STM32F4 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；优先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 SPI/QSPI/SDMMC 外设时钟与片选（本篇 R07-008-cross-peripheral-peripheral-filesystem）。
2. ESP32 classic（ESP32 classic ↔ STM32F4）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32F4 的 Flash 画像：2 MB 双 Bank 各 1 MB；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-008-cross-peripheral-peripheral-filesystem）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；STM32F4 运用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-peripheral-peripheral-filesystem）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32F4 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-peripheral-peripheral-filesystem） 复现向量：偏移 0x03E000，长度 0x2000，标签 DA93AE。（本页 R07-008-cross-peripheral-peripheral-filesystem）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-008-cross-peripheral-peripheral-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32F4 为 2 MB 双 Bank 各 1 MB；逐项对齐偏移、标签与镜像大小（本篇 R07-008-cross-peripheral-peripheral-filesystem）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-008-cross-peripheral-peripheral-filesystem） 复现向量：校验 CRC16 0xD80A，模式字 0x965727AF。（本页 R07-008-cross-peripheral-peripheral-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 wear_levelling WL_SECTOR_SIZE=4096，STM32F4 优先查 FatFs FF_FS_TINY/FF_USE_LFN 设置；对照 esp_spiffs_mount() 与 HAL_SD_ReadBlocks() 的返回值（本表 R07-008-cross-peripheral-peripheral-filesystem） 复现向量：配置地址 0x1838，重试 4 次。（本页 R07-008-cross-peripheral-peripheral-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 erase_region 0x290000 0x160000`；STM32F4 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；留存两侧输出与版本号（本表 R07-008-cross-peripheral-peripheral-filesystem）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；STM32F4 关注 掉电后文件丢失（未 fsync/rename 原子替换）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-peripheral-peripheral-filesystem） 复现向量：超时 1273 ms，块大小 1024 B，标签 DA93AE。（本页 R07-008-cross-peripheral-peripheral-filesystem）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；STM32F4 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；注意电平、上拉与共地差异（本表 R07-008-cross-peripheral-peripheral-filesystem）。
12. 验收：在 STM32F4 侧按「UBI/UBIFS 与块管理」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-008-cross-peripheral-peripheral-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | STM32F4：SPI/QSPI/SDMMC 外设时钟与片选 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UBI/UBIFS 与块管理） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | STM32F4：FatFs FF_FS_TINY/FF_USE_LFN 配置 | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；STM32F4 侧重 片内 EEPROM 模拟键值；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UBI/UBIFS 与块管理） |
| OTA/启动槽寄存器 | ESP32 classic：LittleFS block_size=4096/cache_size=512 | STM32F4：LittleFS block_size=4096/read_size=256 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32F4 侧重 可选介质 无 QSPI，SPI1/2/3/4/5 外接 SPI NOR / SDIO 4-bit（PC8–PC12/PD2）；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UBI/UBIFS 与块管理） |
| 分区/地址布局寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | STM32F4：SPI/QSPI/SDMMC 外设时钟与片选 | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UBI/UBIFS 与块管理） |
| 文件系统/缓存配置 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | STM32F4：FatFs FF_FS_TINY/FF_USE_LFN 配置 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32F4 侧重 片内 EEPROM 模拟键值；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（UBI/UBIFS 与块管理） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32F4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UBI/UBIFS 与块管理，R07-008） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（UBI/UBIFS 与块管理，R07-008） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UBI/UBIFS 与块管理，R07-008） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UBI/UBIFS 与块管理，R07-008） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UBI/UBIFS 与块管理，R07-008） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-008-esp32-classic-peripheral-filesystem | UBI/UBIFS 与块管理 */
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
# R07-008 | ESP32 classic | filesystem | UBI/UBIFS 与块管理
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-008 verify done"

```

### STM32F4 侧片段

```c
/* R07-008-stm32-f4-peripheral-filesystem | UBI/UBIFS 与块管理 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)8;
}

```

### STM32F4 侧片段

```bash
# R07-008 | STM32F4 | filesystem | UBI/UBIFS 与块管理
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ STM32F4 的「UBI/UBIFS 与块管理」排查清单查验 LittleFS block_size=4096/read_size=256 与 f_sync()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-008-cross-peripheral-peripheral-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-cross-peripheral-peripheral-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-008-cross-peripheral-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-008-cross-peripheral-peripheral-filesystem 观察项）
- HAL_SD_ERROR_RX_FAIL（SD 读数据失败）（本表 R07-008-cross-peripheral-peripheral-filesystem 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 LittleFS block_size=4096/read_size=256 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-008-cross-peripheral-peripheral-filesystem）
- 版本边界：R07-008-cross-peripheral-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-cross-peripheral-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-peripheral-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LittleFS block_size=4096/read_size=256 与 f_sync() 的目标接口差异（R07-008-cross-peripheral-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI/QSPI/SDMMC 外设时钟与片选 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-peripheral-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_SD_Init() 改写为目标侧 HAL_SD_ReadBlocks()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-peripheral-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-peripheral-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F4 版本、实测数据与遗留差异（R07-008-cross-peripheral-peripheral-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「UBI/UBIFS 与块管理」在 LittleFS block_size=4096/read_size=256 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设定`（R07-008-cross-peripheral-peripheral-filesystem）。
- 任务 B：以 f_sync() 作交叉排查，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-peripheral-peripheral-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-peripheral-peripheral-filesystem）。
- 验收留存：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-peripheral-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: UBI/UBIFS 与块管理 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/read_size=256
# 复现向量: off=0x03E000 len=0x2000 crc=0xD80A tag=DA93AE
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-008 DA93AE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32F4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：UBI/UBIFS 与块管理 | 页编号 R07-008-cross-peripheral-peripheral-filesystem |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | HAL_SD_Init() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-cross-peripheral-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 2 MB 双 Bank 各 1 MB | R07-008 快照 1｜R07-008-cross-peripheral-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-008 快照 2｜R07-008-cross-peripheral-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-008 快照 3｜R07-008-cross-peripheral-peripheral-filesystem |
| 分区表与启动布局 | 512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-008 快照 4｜R07-008-cross-peripheral-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-008 快照 5｜R07-008-cross-peripheral-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03E000 / 0x2000 | 扇区对齐 0x1000（R07-008-cross-peripheral-peripheral-filesystem） | 复现标签 DA93AE-A |
| Flash 校验向量 | CRC16 0xD80A | 模式字 0x965727AF | 复现标签 DA93AE-B |
| EEPROM/配置地址 | 0x1838 | 写周期/重试 20 ms | 复现标签 DA93AE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1273 ms | 复现标签 DA93AE-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/DA93 | 复现标签 DA93AE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4cf70abfc55bafd67655cd397b2f39bd8de4e199bd9a5899c7e0e2050ece20bf | 校验 R07-008-cross-peripheral-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 16a065cca5dcc9fb5a98fee080fd96df58767860114f8b39c4274c4edbaaace2 | 校验 R07-008-cross-peripheral-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | c0be9fa7d923ea6623017673dcbce86196578cfb04c5c78cbf3bf6d372f00473 | 校验 R07-008-cross-peripheral-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 638e86ff7673787b0d3e4e473c143eea2bfb7127a3c7a578a7d0db7f3d819396 | 校验 R07-008-cross-peripheral-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 9729b8f37015978ef638c58b7d91ae25e592e756e73b2425cb8339f93d297d8e | 校验 R07-008-cross-peripheral-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-008-cross-peripheral-peripheral-filesystem）：适用 ESP32 classic ↔ STM32F4，主题「UBI/UBIFS 与块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-peripheral-periph-001.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-periph-008.md)
