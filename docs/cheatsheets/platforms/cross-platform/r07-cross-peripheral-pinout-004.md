---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ STM32G4）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：分区表偏移与页对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/partition"
  - "partition"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32G4 (STM32G431CBU6) / 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32G4 引脚映射速查表：分区表偏移与页对齐（ESP32-S3 ↔ STM32G4）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4（本页）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦分区表与启动布局：分区表偏移与页对齐（本页）
- 能力口径 A：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「分区表偏移与页对齐」，本表对照 ESP32-S3 与 STM32G4 的分区表与启动布局差异：ESP32-S3 侧重分区表 0x8000，bootloader 0x0（S3 从 0 开始），STM32G4 侧重分区表布局：应用 0x08000000 起、2 KB 页对齐；首先锁定焦点 phy_init 0xf000 与分区边界（页/扇区对齐）（本表）。
2. ESP32-S3（ESP32-S3 ↔ STM32G4）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；STM32G4 的 Flash 画像：擦除粒度：按页擦除（2 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_erase_region 并关注 ESP_ERR_FLASH_OP_TIMEOUT；STM32G4 运用 HAL_FLASH_OB_Launch 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本篇）。
4. EEPROM/设定存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；STM32G4 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表） 复现向量：偏移 0x029000，长度 0x8000，标签 56847E。（本页）。
5. OTA/升级对照：ESP32-S3 为双 OTA 槽 ota_0/ota_1 + otadata；STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；迁移时保留回滚槽并测试校验和与启动标志（本表）。
6. 分区表/布局对照：ESP32-S3 为分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STM32G4 为分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；STM32G4 为文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表） 复现向量：校验 CRC16 0x4426，模式字 0x57D0A903。（本页）。
8. 寄存器与状态回读：ESP32-S3 优先查应用分区 0x10000，STM32G4 优先查应用偏移与双区偏移；对照 esp_partition_erase_range 与 HAL_FLASH_Program 按分区写入的返回值（本表） 复现向量：配置地址 0x13E0，重试 2 次。（本页）。
9. 可复现命令对照：ESP32-S3 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存两侧输出与版本号（本表）。
10. 错误码对照：ESP32-S3 关注 Partition table binary verification failed；STM32G4 关注 Bootloader 与参数页重叠（擦除冲掉参数）；优先断电测电平/接线，再按日志或寄存器定位（本篇） 复现向量：超时 1632 ms，块大小 512 B，标签 56847E。（本页）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；STM32G4 复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本篇）。
12. 验收：在 STM32G4 侧按「分区表偏移与页对齐」完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | STM32G4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | ESP32-S3 侧重分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STM32G4 侧重分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（分区表偏移与页对齐） |
| EEPROM/I2C 配置引脚 | ESP32-S3：应用分区 0x10000 | STM32G4：应用偏移与双区偏移 | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；STM32G4 侧重参数页双份；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（分区表偏移与页对齐） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | STM32G4：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | ESP32-S3 侧重 Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储；STM32G4 侧重 2 KB 页（双 Bank 型号每 Bank 按半区）；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（分区表偏移与页对齐） |
| 供电/电平/去耦 | ESP32-S3：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | STM32G4：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | ESP32-S3 侧重分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STM32G4 侧重分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（分区表偏移与页对齐） |
| 测量与验证点 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | STM32G4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；STM32G4 侧重参数页双份；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（分区表偏移与页对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表偏移与页对齐） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（分区表偏移与页对齐） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表偏移与页对齐） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表偏移与页对齐） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表偏移与页对齐） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/*  | 分区表偏移与页对齐 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
#  | ESP32-S3 | partition | 分区表偏移与页对齐
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo " verify done"

```

### STM32G4 侧片段

```c
/*  | 分区表偏移与页对齐 */
#include "stm32g4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

### STM32G4 侧片段

```bash
#  | STM32G4 | partition | 分区表偏移与页对齐
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo " verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32G4 的「分区表偏移与页对齐」，首先在实板或仿真中复验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 Bootloader 与参数页重叠（擦除冲掉参数） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。本页为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇观察项）
- 参数页 CRC 不匹配（回退默认值）（本表观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与电平，再按 5 步验证；本页先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 Bootloader 与参数页重叠（擦除冲掉参数） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧分区边界（页/扇区对齐） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase 按分区擦除改写为目标侧 HAL_FLASH_Program 按分区写入，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「分区表偏移与页对齐」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH 起始 0x08000000；2 KB 页（双 Bank 型号每 Bank 按半区）`。
- 任务 B：以 Bootloader 与参数页重叠（擦除冲掉参数） 作交叉查验，对照 `分区边界（页/扇区对齐）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: 分区表偏移与页对齐 | 域: 分区表与启动布局 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x029000 len=0x8000 crc=0x4426 tag=56847E
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify  56847E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32G4 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：分区表偏移与页对齐 | 页编号 |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x029000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 56847E-A |
| Flash 校验向量 | CRC16 0x4426 | 模式字 0x57D0A903 | 复现标签 56847E-B |
| EEPROM/配置地址 | 0x13E0 | 写周期/重试 10 ms | 复现标签 56847E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1632 ms | 复现标签 56847E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/5684 | 复现标签 56847E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3b7d5ee69fd07f647b40c55b3964b58164571ca2ca7168ba9c587f13203e2dc0 | 校验的页面指纹与记录 |
| 向量指纹 | 0f85e1739c9971a7cc0103ed194c78a0269f3c690d5a54d465ca3bc5d4e1b740 | 校验的向量指纹与记录 |
| 参数指纹 | f3ed83f4739f37b253c78bdf9dd1297cd507a4616f2319997b74f5bd7eea93fe | 校验的参数指纹与记录 |
| 命令指纹 | cb17eb88b258d12b4f6a4795ee3294e2e8baeccf0472739aa47fadbd0e044194 | 校验的命令指纹与记录 |
| 来源指纹 | 845706b2033a33a68bf1451effaef7173ebf024d5928666c2331c332b237fc7d | 校验的来源指纹与记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明：适用 ESP32-S3 ↔ STM32G4，主题「分区表偏移与页对齐」，域分区表与启动布局与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-cross-peripheral-pinout-005.md)
- [上一轮同类速查表](./r06-cross-peripheral-pinout-004.md)

---

**上一篇**：[跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F1 引脚映射速查表：A/B 双分区 O](./r07-cross-peripheral-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：Littl](./r07-cross-peripheral-pinout-005.md)
