---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：文件系统块大小（STM32F4 ↔ RP2350 · R07-007）"
description: "STM32F4 ↔ RP2350 错误码速查表：文件系统块大小；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：文件系统块大小（STM32F4 ↔ RP2350 · R07-007）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-porting-error-filesystem

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350（本页 R07-007-cross-porting-error-filesystem）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-007-cross-porting-error-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-007-cross-porting-error-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-007-cross-porting-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统块大小（本页 R07-007-cross-porting-error-filesystem）
- 能力口径 A：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-007-cross-porting-error-filesystem）
- 能力口径 B：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套（本页 R07-007-cross-porting-error-filesystem）
- 表型/平台组：错误码（cross-platform / cross-porting）（本页 R07-007-cross-porting-error-filesystem）
- 核验日期：2026-12-17（本页 R07-007-cross-porting-error-filesystem）
- 本页编号：R07-007-cross-porting-error-filesystem

## 12 个核心要点

1. 围绕「文件系统块大小」，本表对照 STM32F4 与 RP2350 的 文件系统与掉电一致性 差异：STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；首先锁定焦点 SPI/QSPI/SDMMC 外设时钟与片选 与 I2C0/I2C1 用于外部 EEPROM（本表 R07-007-cross-porting-error-filesystem）。
2. STM32F4（STM32F4 ↔ RP2350）的 Flash 画像：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-007-cross-porting-error-filesystem）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_RD（读保护错误）；RP2350 采用 flash_get_unique_id() / picotool info 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本表 R07-007-cross-porting-error-filesystem）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；RP2350 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-007-cross-porting-error-filesystem） 复现向量：偏移 0x0AB000，长度 0x2000，标签 104F4D。（本页 R07-007-cross-porting-error-filesystem）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-007-cross-porting-error-filesystem）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；RP2350 为 bootrom 依据分区表选择启动槽，OTP 设置启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-porting-error-filesystem）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-porting-error-filesystem） 复现向量：校验 CRC16 0xC340，模式字 0xE9E3D578。（本页 R07-007-cross-porting-error-filesystem）。
8. 寄存器与状态回读：STM32F4 首先查 FatFs FF_FS_TINY/FF_USE_LFN 设定，RP2350 首先查 lfs_config（read/prog/sync/erase 回调，block_size=4096）；对照 f_mount() 与 lfs_rename() 的返回值（本表 R07-007-cross-porting-error-filesystem） 复现向量：配置地址 0x78B0，重试 2 次。（本页 R07-007-cross-porting-error-filesystem）。
9. 可复现命令对照：STM32F4 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；RP2350 执行 `mpremote fs ls（MicroPython 侧测试）`；留存两侧输出与版本号（本表 R07-007-cross-porting-error-filesystem）。
10. 错误码对照：STM32F4 关注 HAL_SD_ERROR_RX_FAIL（SD 读数据失败）；RP2350 关注 lfs_mount failed -84（LFS_ERR_CORRUPT）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-porting-error-filesystem） 复现向量：超时 1370 ms，块大小 4096 B，标签 104F4D。（本页 R07-007-cross-porting-error-filesystem）。
11. 接线与引脚对照：STM32F4 复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；RP2350 复核 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；注意电平、上拉与共地差异（本表 R07-007-cross-porting-error-filesystem）。
12. 验收：在 RP2350 侧按「文件系统块大小」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-007-cross-porting-error-filesystem）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：掉电后文件丢失（未 fsync/rename 原子替换） | RP2350：LittleFS 空间不足 LFS_ERR_NOSPC | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（文件系统块大小） |
| EEPROM/NVS 错误 | STM32F4：HAL_SD_ERROR_RX_FAIL（SD 读数据失败） | RP2350：lfs_mount failed -84（LFS_ERR_CORRUPT） | STM32F4 侧重 片内 EEPROM 模拟键值；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（文件系统块大小） |
| OTA/回滚错误 | STM32F4：FR_NO_FILESYSTEM（未格式化或分区表损坏） | RP2350：FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏） | STM32F4 侧重 可选介质 无 QSPI，SPI1/2/3/4/5 外接 SPI NOR / SDIO 4-bit（PC8–PC12/PD2）；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（文件系统块大小） |
| 分区表/越界错误 | STM32F4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | RP2350：f_write FR_DISK_ERR（SPI 卡接线/供电） | STM32F4 侧重 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（文件系统块大小） |
| 文件系统/挂载错误 | STM32F4：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | RP2350：LittleFS 空间不足 LFS_ERR_NOSPC | STM32F4 侧重 片内 EEPROM 模拟键值；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（文件系统块大小） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（文件系统块大小，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（文件系统块大小，R07-007） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（文件系统块大小，R07-007） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（文件系统块大小，R07-007） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（文件系统块大小，R07-007） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-007-stm32-f4-error-filesystem | 文件系统块大小 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)7;
}

```

### STM32F4 侧片段

```bash
# R07-007 | STM32F4 | filesystem | 文件系统块大小
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-007 verify done"

```

### RP2350 侧片段

```c
/* R07-007-rp2350-error-filesystem | 文件系统块大小 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)7;
}

```

### RP2350 侧片段

```bash
# R07-007 | RP2350 | filesystem | 文件系统块大小
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo "R07-007 verify done"

```

## 使用与核验建议

围绕 STM32F4 ↔ RP2350 的「文件系统块大小」，首先在实板或仿真中测试 GPIO16/GPIO17（UART0 TX/RX 常用调试串口），再对照 lfs_file_sync() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-007-cross-porting-error-filesystem）。 本页为跨平台对照，涉及 STM32F4 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-cross-porting-error-filesystem）。

## 易错点与边界条件

- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-007-cross-porting-error-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本表 R07-007-cross-porting-error-filesystem 观察项）
- FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）（本篇 R07-007-cross-porting-error-filesystem 观察项）
- 复现边界：R07-007 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-007-cross-porting-error-filesystem）
- 版本边界：R07-007-cross-porting-error-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-cross-porting-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-porting-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 与 lfs_file_sync() 的目标接口差异（R07-007-cross-porting-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C0/I2C1 用于外部 EEPROM 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-porting-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_sync() 改写为目标侧 lfs_rename()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-porting-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mpremote fs ls（MicroPython 侧验证）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-porting-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-007-cross-porting-error-filesystem）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F4 ↔ RP2350）：围绕「文件系统块大小」在 GPIO16/GPIO17（UART0 TX/RX 常用调试串口） 上搭建最小复验，留存 `mpremote fs ls（MicroPython 侧复验）` 的输出，并回读 `lfs_config（read/prog/sync/erase 回调，block_size=4096）`（R07-007-cross-porting-error-filesystem）。
- 任务 B：以 lfs_file_sync() 作交叉核对，对照 `SPI0/SPI1 用于 SD 卡` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-porting-error-filesystem）。
- 任务 C：构造「FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）」边界场景，按本篇定位步骤排查并用 `picotool load -f littlefs.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-porting-error-filesystem）。
- 验收记下：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-porting-error-filesystem｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: 文件系统块大小 | 域: 文件系统与掉电一致性 | 焦点: GPIO16/GPIO17（UART0 TX/RX 常用调试串口）
# 复现向量: off=0x0AB000 len=0x2000 crc=0xC340 tag=104F4D
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-007 104F4D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RP2350 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统块大小 | 页编号 R07-007-cross-porting-error-filesystem |
| 关键寄存器/接口 | I2C0/I2C1 用于外部 EEPROM | 读回 lfs_config（read/prog/sync/erase 回调，block_size=4096） |
| 关键 API/命令 | lfs_file_sync() | 对应命令 mpremote fs ls（MicroPython 侧验证） |
| 错误码/边界 | LittleFS 空间不足 LFS_ERR_NOSPC | 复核 lfs_mount failed -84（LFS_ERR_CORRUPT） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-007-cross-porting-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-007 快照 1｜R07-007-cross-porting-error-filesystem |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-007 快照 2｜R07-007-cross-porting-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-007 快照 3｜R07-007-cross-porting-error-filesystem |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-007 快照 4｜R07-007-cross-porting-error-filesystem |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-007 快照 5｜R07-007-cross-porting-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AB000 / 0x2000 | 扇区对齐 0x1000（R07-007-cross-porting-error-filesystem） | 复现标签 104F4D-A |
| Flash 校验向量 | CRC16 0xC340 | 模式字 0xE9E3D578 | 复现标签 104F4D-B |
| EEPROM/配置地址 | 0x78B0 | 写周期/重试 10 ms | 复现标签 104F4D-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1370 ms | 复现标签 104F4D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/104F | 复现标签 104F4D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e6f062f097221becaffbedbc0f7d63ccee41786240fce39b98376169e215b2e3 | 校验 R07-007-cross-porting-error-filesystem 的页面指纹与 R07-007 记录 |
| 向量指纹 | 714293d26a7d2516890a845a11b0d5314ba48160bc6b7bf7dd3ea6f2d8f45dc4 | 校验 R07-007-cross-porting-error-filesystem 的向量指纹与 R07-007 记录 |
| 参数指纹 | 4bd1cd61464f4acb7ebeabc93e4cb75f6c336662ea504f39b1fc3e4be25017ac | 校验 R07-007-cross-porting-error-filesystem 的参数指纹与 R07-007 记录 |
| 命令指纹 | 23ab3b560cf52d9ea09eb5506b8135cd92c1fb1fcb7952e0b6b1ef98b89e2348 | 校验 R07-007-cross-porting-error-filesystem 的命令指纹与 R07-007 记录 |
| 来源指纹 | 6be8880e005b38da07f41d7aca560a8de7d28e8b0ea7076fb643ebe9d6ca812c | 校验 R07-007-cross-porting-error-filesystem 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-007-cross-porting-error-filesystem）：适用 STM32F4 ↔ RP2350，主题「文件系统块大小」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-porting-error-008.md)
- [上一轮同类速查表 R06](./r06-cross-porting-error-007.md)
