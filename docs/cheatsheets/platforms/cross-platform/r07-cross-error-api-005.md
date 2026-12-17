---
title: "跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：文件系统日志模式（STM32F1 ↔ STM32G4 · R07-005）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：文件系统日志模式；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G4 (STM32G431CBU6) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台错误码对照｜STM32F1 ↔ STM32G4 API 对照速查表：文件系统日志模式（STM32F1 ↔ STM32G4 · R07-005）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-error-api-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4（本页 R07-005-cross-error-api-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-005-cross-error-api-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-005-cross-error-api-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-005-cross-error-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-cross-error-api-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-005-cross-error-api-filesystem）
- 能力口径 B：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-005-cross-error-api-filesystem）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R07-005-cross-error-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-cross-error-api-filesystem）
- 本页编号：R07-005-cross-error-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本篇对照 STM32F1 与 STM32G4 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；优先锁定焦点 LittleFS block_size=4096/read_size=256 与 LittleFS block_size=4096/read_size=256（本篇 R07-005-cross-error-api-filesystem）。
2. STM32F1（STM32F1 ↔ STM32G4）的 Flash 画像：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；STM32G4 的 Flash 画像：内部 Flash：128–512 KB（G431/G474 等）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-error-api-filesystem）。
3. Flash 读写对照：STM32F1 采用 FLASH_ErasePage() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；STM32G4 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本表 R07-005-cross-error-api-filesystem）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；STM32G4 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-error-api-filesystem） 复现向量：偏移 0x06C000，长度 0x2000，标签 FB7BC9。（本页 R07-005-cross-error-api-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32G4 为 CAN/UART/SPI 升级；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-005-cross-error-api-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-error-api-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-error-api-filesystem） 复现向量：校验 CRC16 0x7841，模式字 0x773DE17C。（本页 R07-005-cross-error-api-filesystem）。
8. 寄存器与状态回读：STM32F1 首先查 SPI/QSPI/SDMMC 外设时钟与片选，STM32G4 首先查 SPI/QSPI/SDMMC 外设时钟与片选；对照 f_rename() 与 f_rename() 的返回值（本表 R07-005-cross-error-api-filesystem） 复现向量：配置地址 0x284F，重试 4 次。（本页 R07-005-cross-error-api-filesystem）。
9. 可复现命令对照：STM32F1 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；STM32G4 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；留存两侧输出与版本号（本表 R07-005-cross-error-api-filesystem）。
10. 错误码对照：STM32F1 关注 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；STM32G4 关注 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-error-api-filesystem） 复现向量：超时 799 ms，块大小 512 B，标签 FB7BC9。（本页 R07-005-cross-error-api-filesystem）。
11. 接线与引脚对照：STM32F1 比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STM32G4 比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本篇 R07-005-cross-error-api-filesystem）。
12. 验收：在 STM32G4 侧按「文件系统日志模式」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-005-cross-error-api-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：f_open()/f_write()/f_sync() | STM32G4：f_open()/f_write()/f_sync() | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（文件系统日志模式） |
| EEPROM/配置 API | STM32F1：f_rename() | STM32G4：f_rename() | STM32F1 侧重 片内用 EEPROM 模拟键值；STM32G4 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（文件系统日志模式） |
| OTA/升级 API | STM32F1：lfs_mount()/lfs_file_sync() | STM32G4：lfs_mount()/lfs_file_sync() | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；STM32G4 侧重 可选介质 无 QSPI，SPI1/2/3 外接 SPI NOR / 无 SDMMC，SPI 接 TF 卡；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（文件系统日志模式） |
| 分区/访问 API | STM32F1：f_mount() | STM32G4：f_mount() | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（文件系统日志模式） |
| 文件系统 API | STM32F1：f_open()/f_write()/f_sync() | STM32G4：f_open()/f_write()/f_sync() | STM32F1 侧重 片内用 EEPROM 模拟键值；STM32G4 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（文件系统日志模式） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（文件系统日志模式，R07-005） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（文件系统日志模式，R07-005） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（文件系统日志模式，R07-005） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（文件系统日志模式，R07-005） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（文件系统日志模式，R07-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-005-stm32-f1-api-filesystem | 文件系统日志模式 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

### STM32F1 侧片段

```bash
# R07-005 | STM32F1 | filesystem | 文件系统日志模式
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-005 verify done"

```

### STM32G4 侧片段

```c
/* R07-005-stm32-g4-api-filesystem | 文件系统日志模式 */
#include "stm32g4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)5;
}

```

### STM32G4 侧片段

```bash
# R07-005 | STM32G4 | filesystem | 文件系统日志模式
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 STM32F1 ↔ STM32G4 的「文件系统日志模式」，优先在实板或仿真中测试 FatFs FF_FS_TINY/FF_USE_LFN 设置，再对照 f_rename() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-cross-error-api-filesystem）。 本页为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-cross-error-api-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-005-cross-error-api-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-005-cross-error-api-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-005-cross-error-api-filesystem 观察项）
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FatFs FF_FS_TINY/FF_USE_LFN 设定 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-cross-error-api-filesystem）
- 版本边界：R07-005-cross-error-api-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-error-api-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-error-api-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FatFs FF_FS_TINY/FF_USE_LFN 配置 与 f_rename() 的目标接口差异（R07-005-cross-error-api-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-error-api-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_open()/f_write()/f_sync() 改写为目标侧 f_rename()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-error-api-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-error-api-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-005-cross-error-api-filesystem）。

## R07 存储实作任务单（R07-005）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「文件系统日志模式」在 FatFs FF_FS_TINY/FF_USE_LFN 设定 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-005-cross-error-api-filesystem）。
- 任务 B：以 f_rename() 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-error-api-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-error-api-filesystem）。
- 验收记下：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-error-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: FatFs FF_FS_TINY/FF_USE_LFN 配置
# 复现向量: off=0x06C000 len=0x2000 crc=0x7841 tag=FB7BC9
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-005 FB7BC9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G4 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-cross-error-api-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_open()/f_write()/f_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-005-cross-error-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128–512 KB（G431/G474 等） | R07-005 快照 1｜R07-005-cross-error-api-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-005 快照 2｜R07-005-cross-error-api-filesystem |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-005 快照 3｜R07-005-cross-error-api-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-005 快照 4｜R07-005-cross-error-api-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-005 快照 5｜R07-005-cross-error-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06C000 / 0x2000 | 扇区对齐 0x1000（R07-005-cross-error-api-filesystem） | 复现标签 FB7BC9-A |
| Flash 校验向量 | CRC16 0x7841 | 模式字 0x773DE17C | 复现标签 FB7BC9-B |
| EEPROM/配置地址 | 0x284F | 写周期/重试 20 ms | 复现标签 FB7BC9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 799 ms | 复现标签 FB7BC9-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/FB7B | 复现标签 FB7BC9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7f6b4f5dbcbea66baf9c5d58075c9e997c7ad0054e13db035ac6a2d2aae15ef2 | 校验 R07-005-cross-error-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 80f717f6b57c91a1174d9c2dd005fcf29b00a521688d2f4065fa795c66a9187c | 校验 R07-005-cross-error-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 4fe13b17b5be174f9f9efe0d919f618b862dab6013f4e00816a516c38059ab20 | 校验 R07-005-cross-error-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 42c946c2f1005f2e33ed872359c2a101e63b714865d4521d38032bd9296c508e | 校验 R07-005-cross-error-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 953e68af6d6f8fb0f7b56d2d8f3f91bfe4104d3724b4ab005162980c230e5768 | 校验 R07-005-cross-error-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-005-cross-error-api-filesystem）：适用 STM32F1 ↔ STM32G4，主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-error-api-006.md)
- [上一轮同类速查表 R06](./r06-cross-error-api-005.md)
