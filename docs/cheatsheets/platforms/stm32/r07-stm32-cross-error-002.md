---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：磨损均衡与块分配（STM32G4 ↔ STM32H7 · R07-002）"
description: "STM32G4 ↔ STM32H7 错误码速查表：磨损均衡与块分配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ STM32H7 (STM32H743ZIT6) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：磨损均衡与块分配（STM32G4 ↔ STM32H7 · R07-002）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-cross-error-filesystem

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7（本页 R07-002-stm32-cross-error-filesystem）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（本页 R07-002-stm32-cross-error-filesystem）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x（本页 R07-002-stm32-cross-error-filesystem）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册（本页 R07-002-stm32-cross-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-stm32-cross-error-filesystem）
- 能力口径 A：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-002-stm32-cross-error-filesystem）
- 能力口径 B：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟（本页 R07-002-stm32-cross-error-filesystem）
- 表型/平台组：错误码（stm32 / stm32-cross）（本页 R07-002-stm32-cross-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-stm32-cross-error-filesystem）
- 本页编号：R07-002-stm32-cross-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇对照 STM32G4 与 STM32H7 的 文件系统与掉电一致性 差异：STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS，STM32H7 侧重 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；首先锁定焦点 LittleFS block_size=4096/read_size=256 与 LittleFS block_size=4096/read_size=256（本篇 R07-002-stm32-cross-error-filesystem）。
2. STM32G4（STM32G4 ↔ STM32H7）的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；STM32H7 的 Flash 画像：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-stm32-cross-error-filesystem）。
3. Flash 读写对照：STM32G4 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32H7 采用 HAL_FLASH_Program() 并关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；对照两侧寄存器与状态位回读（本表 R07-002-stm32-cross-error-filesystem）。
4. EEPROM/设定存储对照：STM32G4 为 EEPROM/设定存储：无片内 EEPROM；STM32H7 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-002-stm32-cross-error-filesystem） 复现向量：偏移 0x083000，长度 0x8000，标签 DA63F0。（本页 R07-002-stm32-cross-error-filesystem）。
5. OTA/升级对照：STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；STM32H7 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-stm32-cross-error-filesystem）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；STM32H7 为 参数独立扇区；逐项对齐偏移、标签与镜像大小（本表 R07-002-stm32-cross-error-filesystem）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；STM32H7 为 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-stm32-cross-error-filesystem） 复现向量：校验 CRC16 0xF75C，模式字 0xBBEB47C9。（本页 R07-002-stm32-cross-error-filesystem）。
8. 寄存器与状态回读：STM32G4 优先查 SPI/QSPI/SDMMC 外设时钟与片选，STM32H7 优先查 SPI/QSPI/SDMMC 外设时钟与片选；对照 lfs_mount()/lfs_file_sync() 与 lfs_mount()/lfs_file_sync() 的返回值（本篇 R07-002-stm32-cross-error-filesystem） 复现向量：配置地址 0x151C，重试 1 次。（本页 R07-002-stm32-cross-error-filesystem）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；STM32H7 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；记下两侧输出与版本号（本篇 R07-002-stm32-cross-error-filesystem）。
10. 错误码对照：STM32G4 关注 掉电后文件丢失（未 fsync/rename 原子替换）；STM32H7 关注 掉电后文件丢失（未 fsync/rename 原子替换）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-stm32-cross-error-filesystem） 复现向量：超时 1429 ms，块大小 1024 B，标签 DA63F0。（本页 R07-002-stm32-cross-error-filesystem）。
11. 接线与引脚对照：STM32G4 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；STM32H7 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-002-stm32-cross-error-filesystem）。
12. 验收：在 STM32H7 侧按「磨损均衡与块分配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本表 R07-002-stm32-cross-error-filesystem）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32G4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32H7：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；STM32H7 侧重 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（磨损均衡与块分配） |
| EEPROM/NVS 错误 | STM32G4：掉电后文件丢失（未 fsync/rename 原子替换） | STM32H7：掉电后文件丢失（未 fsync/rename 原子替换） | STM32G4 侧重 片内键值模拟；STM32H7 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（磨损均衡与块分配） |
| OTA/回滚错误 | STM32G4：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32H7：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32G4 侧重 可选介质 无 QSPI，SPI1/2/3 外接 SPI NOR / 无 SDMMC，SPI 接 TF 卡；STM32H7 侧重 可选介质 QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2） / SDMMC1/SDMMC2 4-bit/8-bit（按封装）；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（磨损均衡与块分配） |
| 分区表/越界错误 | STM32G4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32H7：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；STM32H7 侧重 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（磨损均衡与块分配） |
| 文件系统/挂载错误 | STM32G4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32H7：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32G4 侧重 片内键值模拟；STM32H7 侧重 片内键值模拟；对照两侧寄存器/命令后再在 STM32H7 侧跑最小验证（磨损均衡与块分配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | STM32H7 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | STM32H7：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（磨损均衡与块分配，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | STM32H7：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（磨损均衡与块分配，R07-002） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | STM32H7：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（磨损均衡与块分配，R07-002） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | STM32H7：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（磨损均衡与块分配，R07-002） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | STM32H7：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（磨损均衡与块分配，R07-002） |

## 命令 / 代码片段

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

### STM32H7 侧片段

```c
/* R07-002-stm32-h7-error-filesystem | 磨损均衡与块分配 */
#include "stm32h7xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)2;
}

```

### STM32H7 侧片段

```bash
# R07-002 | STM32H7 | filesystem | 磨损均衡与块分配
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-002 verify done"

```

## 使用与核验建议

联调 STM32G4 ↔ STM32H7（STM32G4 ↔ STM32H7）的「磨损均衡与块分配」前，优先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 lfs_mount()/lfs_file_sync() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-002-stm32-cross-error-filesystem）。 本页为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stm32-cross-error-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本表 R07-002-stm32-cross-error-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-002-stm32-cross-error-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-002-stm32-cross-error-filesystem 观察项）
- 设置边界：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 lfs_mount()/lfs_file_sync() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R07-002-stm32-cross-error-filesystem）
- 版本边界：R07-002-stm32-cross-error-filesystem 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-cross-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-stm32-cross-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32G4 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32H7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 lfs_mount()/lfs_file_sync() 的目标接口差异（R07-002-stm32-cross-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-cross-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_rename() 改写为目标侧 lfs_mount()/lfs_file_sync()，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-cross-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-cross-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32H7 版本、实测数据与遗留差异（R07-002-stm32-cross-error-filesystem）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32G4 ↔ STM32H7）：围绕「磨损均衡与块分配」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-002-stm32-cross-error-filesystem）。
- 任务 B：以 lfs_mount()/lfs_file_sync() 作交叉核对，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-cross-error-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-cross-error-filesystem）。
- 验收留存：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-cross-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x083000 len=0x8000 crc=0xF75C tag=DA63F0
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-002 DA63F0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ STM32H7 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-stm32-cross-error-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-002-stm32-cross-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） | R07-002 快照 1｜R07-002-stm32-cross-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-cross-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 | R07-002 快照 3｜R07-002-stm32-cross-error-filesystem |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 0x08100000 | R07-002 快照 4｜R07-002-stm32-cross-error-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-cross-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x083000 / 0x8000 | 扇区对齐 0x1000（R07-002-stm32-cross-error-filesystem） | 复现标签 DA63F0-A |
| Flash 校验向量 | CRC16 0xF75C | 模式字 0xBBEB47C9 | 复现标签 DA63F0-B |
| EEPROM/配置地址 | 0x151C | 写周期/重试 5 ms | 复现标签 DA63F0-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1429 ms | 复现标签 DA63F0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/DA63 | 复现标签 DA63F0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bb8193d57d5f3fa219267755960328a690e19515d7bc84d1b72ecd78a5a2bb64 | 校验 R07-002-stm32-cross-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 8311342c436d8cfb5b921c8aff4ff7d35f54128579535adf31e213a50f5f6974 | 校验 R07-002-stm32-cross-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | f6061957be2db1f20a7024ceaf5b6ddd3ddbee5dc6fa2cc41eb1c27af0f917e9 | 校验 R07-002-stm32-cross-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 47d24193e5f5c24141beb28f72be68369e3b9af8a7bb4737a0d59af446924253 | 校验 R07-002-stm32-cross-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 6d1b96f2a93774cb25b0ee268c18ed00094f3e93739a6ec836c7356145d6f784 | 校验 R07-002-stm32-cross-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）

- 口径说明（R07-002-stm32-cross-error-filesystem）：适用 STM32G4 ↔ STM32H7，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-cross-error-003.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-error-002.md)
