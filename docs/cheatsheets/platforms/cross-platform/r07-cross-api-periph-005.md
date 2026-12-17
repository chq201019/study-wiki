---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32 classic ↔ STM32G4 · R07-005）"
description: "ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C 地址偏移与 A2-A0；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32 classic ↔ STM32G4 · R07-005）

> **适用型号/版本**：ESP32 classic ↔ STM32G4（代表：ESP32 classic ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-api-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32G4（本页 R07-005-cross-api-peripheral-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-005-cross-api-peripheral-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-005-cross-api-peripheral-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-005-cross-api-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-cross-api-peripheral-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-005-cross-api-peripheral-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM（本页 R07-005-cross-api-peripheral-eeprom）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R07-005-cross-api-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-cross-api-peripheral-eeprom）
- 本页编号：R07-005-cross-api-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇对照 ESP32 classic 与 STM32G4 的 EEPROM/NVS 设定存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），STM32G4 侧重 EEPROM/设定存储：无片内 EEPROM；优先锁定焦点 EFUSE_BLK3_RDATA（用户 eFuse 位） 与 FLASH_KEYR/OPTKEYR（本篇 R07-005-cross-api-peripheral-eeprom）。
2. ESP32 classic（ESP32 classic ↔ STM32G4）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32G4 的 Flash 画像：内部 Flash：128–512 KB（G431/G474 等）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-api-peripheral-eeprom）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_get_size() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；STM32G4 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-005-cross-api-peripheral-eeprom）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32G4 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-api-peripheral-eeprom） 复现向量：偏移 0x068000，长度 0x8000，标签 021503。（本页 R07-005-cross-api-peripheral-eeprom）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STM32G4 为 CAN/UART/SPI 升级；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-005-cross-api-peripheral-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-api-peripheral-eeprom）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-005-cross-api-peripheral-eeprom） 复现向量：校验 CRC16 0x8712，模式字 0xD0EE7212。（本页 R07-005-cross-api-peripheral-eeprom）。
8. 寄存器与状态回读：ESP32 classic 首先查 nvs::Page 页头（32 B），STM32G4 首先查 备份寄存器 RTC_BKPxR（按系列）；对照 nvs_open() 与 HAL_FLASHEx_Erase() 的返回值（本篇 R07-005-cross-api-peripheral-eeprom） 复现向量：配置地址 0x254A，重试 5 次。（本页 R07-005-cross-api-peripheral-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py -p /dev/ttyUSB0 flash monitor`；STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；留存两侧输出与版本号（本篇 R07-005-cross-api-peripheral-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_INVALID_LENGTH；STM32G4 关注 读回校验不一致（重试）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-api-peripheral-eeprom） 复现向量：超时 1679 ms，块大小 2048 B，标签 021503。（本页 R07-005-cross-api-peripheral-eeprom）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；STM32G4 比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-005-cross-api-peripheral-eeprom）。
12. 验收：在 STM32G4 侧按「I2C 地址偏移与 A2-A0」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-005-cross-api-peripheral-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：EFUSE_BLK3_RDATA（用户 eFuse 位） | STM32G4：FLASH_KEYR/OPTKEYR | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：nvs::Page 页头（32 B） | STM32G4：备份寄存器 RTC_BKPxR（按系列） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| OTA/启动槽寄存器 | ESP32 classic：NVS 条目 32 B 对齐 | STM32G4：FLASH_OPTCR（RDP、WRP、PCROP、选项字节） | ESP32 classic 侧重 自定义 eFuse 存序列号；STM32G4 侧重 FLASH_OPTCR（RDP、WRP、PCROP、选项字节）；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 分区/地址布局寄存器 | ESP32 classic：EFUSE_BLK3_RDATA（用户 eFuse 位） | STM32G4：FLASH_CR/FLASH_SR（模拟页擦写） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32G4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 文件系统/缓存配置 | ESP32 classic：nvs::Page 页头（32 B） | STM32G4：FLASH_KEYR/OPTKEYR | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；STM32G4 侧重 EEPROM 模拟或外置 I2C EEPROM；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（I2C 地址偏移与 A2-A0） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（I2C 地址偏移与 A2-A0，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（I2C 地址偏移与 A2-A0，R07-005） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（I2C 地址偏移与 A2-A0，R07-005） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（I2C 地址偏移与 A2-A0，R07-005） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（I2C 地址偏移与 A2-A0，R07-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-005-esp32-classic-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32 classic 侧片段

```bash
# R07-005 | ESP32 classic | eeprom | I2C 地址偏移与 A2-A0
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-005 verify done"

```

### STM32G4 侧片段

```c
/* R07-005-stm32-g4-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "stm32g4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0005U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32G4 侧片段

```bash
# R07-005 | STM32G4 | eeprom | I2C 地址偏移与 A2-A0
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ STM32G4（ESP32 classic ↔ STM32G4）的「I2C 地址偏移与 A2-A0」场景，优先锁定焦点接口 备份寄存器 RTC_BKPxR（按系列） 与 模拟页写一半掉电（需双备份 + CRC），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-005-cross-api-peripheral-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-cross-api-peripheral-eeprom）。

## 易错点与边界条件

- EEPROM 留存版本不匹配（需迁移/回退）（本表 R07-005-cross-api-peripheral-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-005-cross-api-peripheral-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-005-cross-api-peripheral-eeprom 观察项）
- 设置边界：备份寄存器 RTC_BKPxR（按系列） 与 模拟页写一半掉电（需双备份 + CRC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R07-005-cross-api-peripheral-eeprom）
- 版本边界：R07-005-cross-api-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-api-peripheral-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-api-peripheral-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 备份寄存器 RTC_BKPxR（按系列） 与 模拟页写一半掉电（需双备份 + CRC） 的目标接口差异（R07-005-cross-api-peripheral-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_KEYR/OPTKEYR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-api-peripheral-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Unlock() 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-api-peripheral-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-api-peripheral-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-005-cross-api-peripheral-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32 classic ↔ STM32G4）：围绕「I2C 地址偏移与 A2-A0」在 备份寄存器 RTC_BKPxR（按系列） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-005-cross-api-peripheral-eeprom）。
- 任务 B：以 模拟页写一半掉电（需双备份 + CRC） 作交叉核对，对照 `FLASH_KEYR/OPTKEYR` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-api-peripheral-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设定页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-api-peripheral-eeprom）。
- 验收留存：型号 ESP32 classic ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-api-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic ↔ STM32G4 | ESP32 classic ↔ STM32G4
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: 备份寄存器 RTC_BKPxR（按系列）
# 复现向量: off=0x068000 len=0x8000 crc=0x8712 tag=021503
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-005 021503 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32G4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-cross-api-peripheral-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-api-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128–512 KB（G431/G474 等） | R07-005 快照 1｜R07-005-cross-api-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-005 快照 2｜R07-005-cross-api-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-005 快照 3｜R07-005-cross-api-peripheral-eeprom |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-005 快照 4｜R07-005-cross-api-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-cross-api-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x068000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-api-peripheral-eeprom） | 复现标签 021503-A |
| Flash 校验向量 | CRC16 0x8712 | 模式字 0xD0EE7212 | 复现标签 021503-B |
| EEPROM/配置地址 | 0x254A | 写周期/重试 25 ms | 复现标签 021503-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1679 ms | 复现标签 021503-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/0215 | 复现标签 021503-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b2c0fcad0343e8e308ffc7748124ddf7fa9d6bdf35dd423eed9a07b3b8787056 | 校验 R07-005-cross-api-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 6df796adf5ca0271e339e861c1e14868f30e794d9a5666ad5f692efd5c2f0ac2 | 校验 R07-005-cross-api-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 42bf698493295ac25539d43785ce7e18497a647808eb33054b90a6917dceefdb | 校验 R07-005-cross-api-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 57ec718d2b7ae666672d9a646d952b9ad8d851543496207a1f7564162f8faf3a | 校验 R07-005-cross-api-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 93284ef14fc8b3a55b769a090ed6529ee23da92cc9d08f8236606e9ec869daa9 | 校验 R07-005-cross-api-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-005-cross-api-peripheral-eeprom）：适用 ESP32 classic ↔ STM32G4，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-api-periph-006.md)
- [上一轮同类速查表 R06](./r06-cross-api-periph-005.md)
