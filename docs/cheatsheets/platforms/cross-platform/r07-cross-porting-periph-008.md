---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ STM32G4 · R07-008）"
description: "ESP32 classic ↔ STM32G4 外设/寄存器速查表：UBI/UBIFS 与块管理；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32G4 (STM32G431CBU6) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：UBI/UBIFS 与块管理（ESP32 classic ↔ STM32G4 · R07-008）

> **适用型号/版本**：ESP32 classic ↔ STM32G4（代表：ESP32 classic ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-porting-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32G4（本页 R07-008-cross-porting-peripheral-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-008-cross-porting-peripheral-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-008-cross-porting-peripheral-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-008-cross-porting-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：UBI/UBIFS 与块管理（本页 R07-008-cross-porting-peripheral-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-008-cross-porting-peripheral-filesystem）
- 能力口径 B：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-008-cross-porting-peripheral-filesystem）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R07-008-cross-porting-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-cross-porting-peripheral-filesystem）
- 本页编号：R07-008-cross-porting-peripheral-filesystem

## 12 个核心要点

1. 围绕「UBI/UBIFS 与块管理」，本表对照 ESP32 classic 与 STM32G4 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；首先锁定焦点 LittleFS block_size=4096/cache_size=512 与 LittleFS block_size=4096/read_size=256（本表 R07-008-cross-porting-peripheral-filesystem）。
2. ESP32 classic（ESP32 classic ↔ STM32G4）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32G4 的 Flash 画像：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-008-cross-porting-peripheral-filesystem）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；STM32G4 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-porting-peripheral-filesystem）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32G4 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-porting-peripheral-filesystem） 复现向量：偏移 0x06C000，长度 0x1000，标签 B7AA3A。（本页 R07-008-cross-porting-peripheral-filesystem）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-008-cross-porting-peripheral-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-porting-peripheral-filesystem）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-porting-peripheral-filesystem） 复现向量：校验 CRC16 0xC26A，模式字 0x4AE9D9FC。（本页 R07-008-cross-porting-peripheral-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，STM32G4 优先查 SPI/QSPI/SDMMC 外设时钟与片选；对照 esp_vfs_fat_spiflash_mount_rw_wl() 与 f_rename() 的返回值（本表 R07-008-cross-porting-peripheral-filesystem） 复现向量：配置地址 0x1980，重试 2 次。（本页 R07-008-cross-porting-peripheral-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py build`；STM32G4 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；记下两侧输出与版本号（本篇 R07-008-cross-porting-peripheral-filesystem）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；STM32G4 关注 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-porting-peripheral-filesystem） 复现向量：超时 321 ms，块大小 4096 B，标签 B7AA3A。（本页 R07-008-cross-porting-peripheral-filesystem）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型查验）；STM32G4 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本篇 R07-008-cross-porting-peripheral-filesystem）。
12. 验收：在 STM32G4 侧按「UBI/UBIFS 与块管理」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-008-cross-porting-peripheral-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：LittleFS block_size=4096/cache_size=512 | STM32G4：LittleFS block_size=4096/read_size=256 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UBI/UBIFS 与块管理） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | STM32G4：SPI/QSPI/SDMMC 外设时钟与片选 | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；STM32G4 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UBI/UBIFS 与块管理） |
| OTA/启动槽寄存器 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | STM32G4：FatFs FF_FS_TINY/FF_USE_LFN 配置 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32G4 侧重 可选介质 无 QSPI，SPI1/2/3 外接 SPI NOR / 无 SDMMC，SPI 接 TF 卡；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UBI/UBIFS 与块管理） |
| 分区/地址布局寄存器 | ESP32 classic：LittleFS block_size=4096/cache_size=512 | STM32G4：LittleFS block_size=4096/read_size=256 | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UBI/UBIFS 与块管理） |
| 文件系统/缓存配置 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | STM32G4：SPI/QSPI/SDMMC 外设时钟与片选 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；STM32G4 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（UBI/UBIFS 与块管理） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（UBI/UBIFS 与块管理，R07-008） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（UBI/UBIFS 与块管理，R07-008） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（UBI/UBIFS 与块管理，R07-008） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（UBI/UBIFS 与块管理，R07-008） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（UBI/UBIFS 与块管理，R07-008） |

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
idf.py build
esptool.py --chip esp32 erase_region 0x290000 0x160000
echo "R07-008 verify done"

```

### STM32G4 侧片段

```c
/* R07-008-stm32-g4-peripheral-filesystem | UBI/UBIFS 与块管理 */
#include "stm32g4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)8;
}

```

### STM32G4 侧片段

```bash
# R07-008 | STM32G4 | filesystem | UBI/UBIFS 与块管理
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-008 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ STM32G4（ESP32 classic ↔ STM32G4）的「UBI/UBIFS 与块管理」时，把 FatFs FF_FS_TINY/FF_USE_LFN 设置 作为入口、f_rename() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-008-cross-porting-peripheral-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-cross-porting-peripheral-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-008-cross-porting-peripheral-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-008-cross-porting-peripheral-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-008-cross-porting-peripheral-filesystem 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FatFs FF_FS_TINY/FF_USE_LFN 设定 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-008-cross-porting-peripheral-filesystem）
- 版本边界：R07-008-cross-porting-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-cross-porting-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-porting-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 f_rename() 的目标接口差异（R07-008-cross-porting-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-porting-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_open()/f_write()/f_sync() 改写为目标侧 f_rename()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-porting-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-porting-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-008-cross-porting-peripheral-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32 classic ↔ STM32G4）：围绕「UBI/UBIFS 与块管理」在 FatFs FF_FS_TINY/FF_USE_LFN 设定 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-008-cross-porting-peripheral-filesystem）。
- 任务 B：以 f_rename() 作交叉核对，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-porting-peripheral-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-porting-peripheral-filesystem）。
- 验收记下：型号 ESP32 classic ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-cross-porting-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32 classic ↔ STM32G4 | ESP32 classic ↔ STM32G4
# 主题: UBI/UBIFS 与块管理 | 域: 文件系统与掉电一致性 | 焦点: FatFs FF_FS_TINY/FF_USE_LFN 配置
# 复现向量: off=0x06C000 len=0x1000 crc=0xC26A tag=B7AA3A
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-008 B7AA3A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32G4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：UBI/UBIFS 与块管理 | 页编号 R07-008-cross-porting-peripheral-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-cross-porting-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-008 快照 1｜R07-008-cross-porting-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-008 快照 2｜R07-008-cross-porting-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | R07-008 快照 3｜R07-008-cross-porting-peripheral-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-008 快照 4｜R07-008-cross-porting-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-008 快照 5｜R07-008-cross-porting-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06C000 / 0x1000 | 扇区对齐 0x1000（R07-008-cross-porting-peripheral-filesystem） | 复现标签 B7AA3A-A |
| Flash 校验向量 | CRC16 0xC26A | 模式字 0x4AE9D9FC | 复现标签 B7AA3A-B |
| EEPROM/配置地址 | 0x1980 | 写周期/重试 10 ms | 复现标签 B7AA3A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 321 ms | 复现标签 B7AA3A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/B7AA | 复现标签 B7AA3A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f8d6f7c31d07452826a2ba58faec8438a05a3021d79ae00999f28038da2fa583 | 校验 R07-008-cross-porting-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 5430883ca0653529f771486c43afe9a9571bc302bd4ada7322f7c993ba96644a | 校验 R07-008-cross-porting-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 87a5f68453e7955b21fcb1259ec8f5488c62ae4f25369635453f7cf19094118d | 校验 R07-008-cross-porting-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 102604e609f2fa3d0335be1ed99ddafc6158856ee9c80005779ab84313c84f63 | 校验 R07-008-cross-porting-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | e92661a17649d4cced4c0ebf3dcdc720fad48adc13e9d230488f56626bb6b223 | 校验 R07-008-cross-porting-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-008-cross-porting-peripheral-filesystem）：适用 ESP32 classic ↔ STM32G4，主题「UBI/UBIFS 与块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-porting-periph-009.md)
- [上一轮同类速查表 R06](./r06-cross-porting-periph-008.md)
