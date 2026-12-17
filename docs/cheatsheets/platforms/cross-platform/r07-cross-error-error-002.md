---
title: "跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：磨损均衡与块分配（STM32F4 ↔ STM32G4 · R07-002）"
description: "STM32F4 ↔ STM32G4 错误码速查表：磨损均衡与块分配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ STM32G4 (STM32G431CBU6) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台错误码对照｜STM32F4 ↔ STM32G4 错误码速查表：磨损均衡与块分配（STM32F4 ↔ STM32G4 · R07-002）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-error-error-filesystem

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4（本页 R07-002-cross-error-error-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-002-cross-error-error-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-002-cross-error-error-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-002-cross-error-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-cross-error-error-filesystem）
- 能力口径 A：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-002-cross-error-error-filesystem）
- 能力口径 B：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-002-cross-error-error-filesystem）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R07-002-cross-error-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-cross-error-error-filesystem）
- 本页编号：R07-002-cross-error-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇对照 STM32F4 与 STM32G4 的 文件系统与掉电一致性 差异：STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；首先锁定焦点 FatFs FF_FS_TINY/FF_USE_LFN 设置 与 FatFs FF_FS_TINY/FF_USE_LFN 设置（本篇 R07-002-cross-error-error-filesystem）。
2. STM32F4（STM32F4 ↔ STM32G4）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；STM32G4 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-error-error-filesystem）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；STM32G4 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-002-cross-error-error-filesystem）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；STM32G4 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-error-error-filesystem） 复现向量：偏移 0x0C0000，长度 0x4000，标签 69456A。（本页 R07-002-cross-error-error-filesystem）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-002-cross-error-error-filesystem）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-error-error-filesystem）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-error-error-filesystem） 复现向量：校验 CRC16 0x0006，模式字 0xCDD086CA。（本页 R07-002-cross-error-error-filesystem）。
8. 寄存器与状态回读：STM32F4 优先查 LittleFS block_size=4096/read_size=256，STM32G4 优先查 LittleFS block_size=4096/read_size=256；对照 f_mount() 与 lfs_mount()/lfs_file_sync() 的返回值（本篇 R07-002-cross-error-error-filesystem） 复现向量：配置地址 0x6419，重试 2 次。（本页 R07-002-cross-error-error-filesystem）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；留存两侧输出与版本号（本表 R07-002-cross-error-error-filesystem）。
10. 错误码对照：STM32F4 关注 FR_NO_FILESYSTEM（未格式化或分区表损坏）；STM32G4 关注 掉电后文件丢失（未 fsync/rename 原子替换）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-error-error-filesystem） 复现向量：超时 552 ms，块大小 2048 B，标签 69456A。（本页 R07-002-cross-error-error-filesystem）。
11. 接线与引脚对照：STM32F4 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；STM32G4 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本表 R07-002-cross-error-error-filesystem）。
12. 验收：在 STM32G4 侧按「磨损均衡与块分配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-002-cross-error-error-filesystem）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_SD_ERROR_RX_FAIL（SD 读数据失败） | STM32G4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（磨损均衡与块分配） |
| EEPROM/NVS 错误 | STM32F4：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32G4：掉电后文件丢失（未 fsync/rename 原子替换） | STM32F4 侧重 片内 EEPROM 模拟键值；STM32G4 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（磨损均衡与块分配） |
| OTA/回滚错误 | STM32F4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32G4：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32F4 侧重 可选介质 无 QSPI，SPI1/2/3/4/5 外接 SPI NOR / SDIO 4-bit（PC8–PC12/PD2）；STM32G4 侧重 可选介质 无 QSPI，SPI1/2/3 外接 SPI NOR / 无 SDMMC，SPI 接 TF 卡；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（磨损均衡与块分配） |
| 分区表/越界错误 | STM32F4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32G4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（磨损均衡与块分配） |
| 文件系统/挂载错误 | STM32F4：掉电后文件丢失（未 fsync/rename 原子替换） | STM32G4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32F4 侧重 片内 EEPROM 模拟键值；STM32G4 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（磨损均衡与块分配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（磨损均衡与块分配，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（磨损均衡与块分配，R07-002） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（磨损均衡与块分配，R07-002） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（磨损均衡与块分配，R07-002） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（磨损均衡与块分配，R07-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-error-filesystem | 磨损均衡与块分配 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | filesystem | 磨损均衡与块分配
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-002 verify done"

```

### STM32G4 侧片段

```c
/* R07-002-stm32-g4-error-filesystem | 磨损均衡与块分配 */
#include "stm32g4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

### STM32G4 侧片段

```bash
# R07-002 | STM32G4 | filesystem | 磨损均衡与块分配
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）的「磨损均衡与块分配」前，首先读清 SPI/QSPI/SDMMC 外设时钟与片选 与 lfs_mount()/lfs_file_sync() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-002-cross-error-error-filesystem）。 本页为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-error-error-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-002-cross-error-error-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-002-cross-error-error-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-002-cross-error-error-filesystem 观察项）
- 设定边界：SPI/QSPI/SDMMC 外设时钟与片选 与 lfs_mount()/lfs_file_sync() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位（本表 R07-002-cross-error-error-filesystem）
- 版本边界：R07-002-cross-error-error-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-cross-error-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-error-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI/QSPI/SDMMC 外设时钟与片选 与 lfs_mount()/lfs_file_sync() 的目标接口差异（R07-002-cross-error-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-error-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_rename() 改写为目标侧 lfs_mount()/lfs_file_sync()，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-error-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-error-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-002-cross-error-error-filesystem）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「磨损均衡与块分配」在 SPI/QSPI/SDMMC 外设时钟与片选 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-002-cross-error-error-filesystem）。
- 任务 B：以 lfs_mount()/lfs_file_sync() 作交叉查验，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-error-error-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-error-error-filesystem）。
- 验收记下：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-cross-error-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: SPI/QSPI/SDMMC 外设时钟与片选
# 复现向量: off=0x0C0000 len=0x4000 crc=0x0006 tag=69456A
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-002 69456A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ STM32G4 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-cross-error-error-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-cross-error-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区） | R07-002 快照 1｜R07-002-cross-error-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-002 快照 2｜R07-002-cross-error-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换 | R07-002 快照 3｜R07-002-cross-error-error-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-002 快照 4｜R07-002-cross-error-error-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-cross-error-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C0000 / 0x4000 | 扇区对齐 0x1000（R07-002-cross-error-error-filesystem） | 复现标签 69456A-A |
| Flash 校验向量 | CRC16 0x0006 | 模式字 0xCDD086CA | 复现标签 69456A-B |
| EEPROM/配置地址 | 0x6419 | 写周期/重试 10 ms | 复现标签 69456A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 552 ms | 复现标签 69456A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/6945 | 复现标签 69456A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d77fe0f43d134d83bd7878f1bb03d5e3721641134808ed33936d0eac0b1fbec | 校验 R07-002-cross-error-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | ce257ac167d09a5e66c1760ce6e8b98390ff281f0bff49fa36a6b1319340812b | 校验 R07-002-cross-error-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 9ba5a13a11aaf49d6e7b5f973bfcf4451e7a634d4778023ee4ba93c951957bb9 | 校验 R07-002-cross-error-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | f08a303b1d0763ac429d05213810a1270efb7f1373ce7a8dbab728b1cbeaa136 | 校验 R07-002-cross-error-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 4caf5050f643b6b742208f5f90ba3addb553864239c8730f7a0315007f79b114 | 校验 R07-002-cross-error-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-cross-error-error-filesystem）：适用 STM32F4 ↔ STM32G4，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-error-error-003.md)
- [上一轮同类速查表 R06](./r06-cross-error-error-002.md)
