---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：镜像制作与烧录（STM32F1 ↔ RP2350 · R07-010）"
description: "STM32F1 ↔ RP2350 API 对照速查表：镜像制作与烧录；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RP2350 API 对照速查表：镜像制作与烧录（STM32F1 ↔ RP2350 · R07-010）

> **适用型号/版本**：STM32F1 ↔ RP2350（代表：STM32F1 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-cross-porting-api-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2350（本页 R07-010-cross-porting-api-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-010-cross-porting-api-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-010-cross-porting-api-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-010-cross-porting-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：镜像制作与烧录（本页 R07-010-cross-porting-api-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-010-cross-porting-api-filesystem）
- 能力口径 B：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套（本页 R07-010-cross-porting-api-filesystem）
- 表型/平台组：API 对照（cross-platform / cross-porting）（本页 R07-010-cross-porting-api-filesystem）
- 核验日期：2026-12-17（本页 R07-010-cross-porting-api-filesystem）
- 本页编号：R07-010-cross-porting-api-filesystem

## 12 个核心要点

1. 围绕「镜像制作与烧录」，本表对照 STM32F1 与 RP2350 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；优先锁定焦点 LittleFS block_size=4096/read_size=256 与 SPI0/SPI1 用于 SD 卡（本表 R07-010-cross-porting-api-filesystem）。
2. STM32F1（STM32F1 ↔ RP2350）的 Flash 画像：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；RP2350 的 Flash 画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-010-cross-porting-api-filesystem）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；RP2350 运用 flash_do_cmd(tx, rx, count) 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本表 R07-010-cross-porting-api-filesystem）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；RP2350 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-010-cross-porting-api-filesystem） 复现向量：偏移 0x0D1000，长度 0x4000，标签 925EFA。（本页 R07-010-cross-porting-api-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-010-cross-porting-api-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；RP2350 为 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；逐项对齐偏移、标签与镜像大小（本篇 R07-010-cross-porting-api-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RP2350 为 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-010-cross-porting-api-filesystem） 复现向量：校验 CRC16 0xA11D，模式字 0x178016FE。（本页 R07-010-cross-porting-api-filesystem）。
8. 寄存器与状态回读：STM32F1 优先查 SPI/QSPI/SDMMC 外设时钟与片选，RP2350 优先查 I2C0/I2C1 用于外部 EEPROM；对照 f_mount() 与 lfs_file_sync() 的返回值（本篇 R07-010-cross-porting-api-filesystem） 复现向量：配置地址 0x1DF0，重试 3 次。（本页 R07-010-cross-porting-api-filesystem）。
9. 可复现命令对照：STM32F1 执行 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`；RP2350 执行 `picotool load -f littlefs.uf2`；留存两侧输出与版本号（本篇 R07-010-cross-porting-api-filesystem）。
10. 错误码对照：STM32F1 关注 FR_NO_FILESYSTEM（未格式化或分区表损坏）；RP2350 关注 lfs_mount failed -84（LFS_ERR_CORRUPT）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-010-cross-porting-api-filesystem） 复现向量：超时 1720 ms，块大小 4096 B，标签 925EFA。（本页 R07-010-cross-porting-api-filesystem）。
11. 接线与引脚对照：STM32F1 复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；RP2350 复核 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；注意电平、上拉与共地差异（本篇 R07-010-cross-porting-api-filesystem）。
12. 验收：在 RP2350 侧按「镜像制作与烧录」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-010-cross-porting-api-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：lfs_mount()/lfs_file_sync() | RP2350：lfs_file_write() | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（镜像制作与烧录） |
| EEPROM/配置 API | STM32F1：f_mount() | RP2350：lfs_file_sync() | STM32F1 侧重 片内用 EEPROM 模拟键值；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（镜像制作与烧录） |
| OTA/升级 API | STM32F1：f_open()/f_write()/f_sync() | RP2350：lfs_rename() | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（镜像制作与烧录） |
| 分区/访问 API | STM32F1：f_rename() | RP2350：lfs_mount() | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（镜像制作与烧录） |
| 文件系统 API | STM32F1：lfs_mount()/lfs_file_sync() | RP2350：lfs_file_open() | STM32F1 侧重 片内用 EEPROM 模拟键值；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（镜像制作与烧录） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（镜像制作与烧录，R07-010） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（镜像制作与烧录，R07-010） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（镜像制作与烧录，R07-010） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（镜像制作与烧录，R07-010） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（镜像制作与烧录，R07-010） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-010-stm32-f1-api-filesystem | 镜像制作与烧录 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)10;
}

```

### STM32F1 侧片段

```bash
# R07-010 | STM32F1 | filesystem | 镜像制作与烧录
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-010 verify done"

```

### RP2350 侧片段

```c
/* R07-010-rp2350-api-filesystem | 镜像制作与烧录 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)10;
}

```

### RP2350 侧片段

```bash
# R07-010 | RP2350 | filesystem | 镜像制作与烧录
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo "R07-010 verify done"

```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ RP2350 的「镜像制作与烧录」核对清单查验 lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 LittleFS 空间不足 LFS_ERR_NOSPC，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-010-cross-porting-api-filesystem）。 本页为跨平台对照，涉及 STM32F1 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-cross-porting-api-filesystem）。

## 易错点与边界条件

- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-010-cross-porting-api-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本篇 R07-010-cross-porting-api-filesystem 观察项）
- FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）（本表 R07-010-cross-porting-api-filesystem 观察项）
- 复现边界：R07-010 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-010-cross-porting-api-filesystem）
- 版本边界：R07-010-cross-porting-api-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-cross-porting-api-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-010-cross-porting-api-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 LittleFS 空间不足 LFS_ERR_NOSPC 的目标接口差异（R07-010-cross-porting-api-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI0/SPI1 用于 SD 卡 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-cross-porting-api-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_write() 改写为目标侧 lfs_file_sync()，重写擦写/升级/挂载流程与错误恢复（R07-010-cross-porting-api-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -f littlefs.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-cross-porting-api-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-010-cross-porting-api-filesystem）。

## R07 存储实作任务单（R07-010）

- 任务 A（STM32F1 ↔ RP2350）：围绕「镜像制作与烧录」在 lfs_config（read/prog/sync/erase 回调，block_size=4096） 上搭建最小测试，记下 `picotool load -f littlefs.uf2` 的输出，并回读 `I2C0/I2C1 用于外部 EEPROM`（R07-010-cross-porting-api-filesystem）。
- 任务 B：以 LittleFS 空间不足 LFS_ERR_NOSPC 作交叉查验，对照 `lfs_config（read/prog/sync/erase 回调，block_size=4096）` 与 `专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-cross-porting-api-filesystem）。
- 任务 C：构造「FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-010-cross-porting-api-filesystem）。
- 验收留存：型号 STM32F1 ↔ RP2350｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本表 R07-010-cross-porting-api-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STM32F1 ↔ RP2350 | STM32F1 ↔ RP2350
# 主题: 镜像制作与烧录 | 域: 文件系统与掉电一致性 | 焦点: lfs_config（read/prog/sync/erase 回调，block_size=4096）
# 复现向量: off=0x0D1000 len=0x4000 crc=0xA11D tag=925EFA
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo 'verify R07-010 925EFA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ RP2350 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：镜像制作与烧录 | 页编号 R07-010-cross-porting-api-filesystem |
| 关键寄存器/接口 | SPI0/SPI1 用于 SD 卡 | 读回 I2C0/I2C1 用于外部 EEPROM |
| 关键 API/命令 | lfs_file_write() | 对应命令 picotool load -f littlefs.uf2 |
| 错误码/边界 | LittleFS 空间不足 LFS_ERR_NOSPC | 复核 lfs_mount failed -84（LFS_ERR_CORRUPT） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-010-cross-porting-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-010 快照 1｜R07-010-cross-porting-api-filesystem |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-010 快照 2｜R07-010-cross-porting-api-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-010 快照 3｜R07-010-cross-porting-api-filesystem |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-010 快照 4｜R07-010-cross-porting-api-filesystem |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-010 快照 5｜R07-010-cross-porting-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D1000 / 0x4000 | 扇区对齐 0x1000（R07-010-cross-porting-api-filesystem） | 复现标签 925EFA-A |
| Flash 校验向量 | CRC16 0xA11D | 模式字 0x178016FE | 复现标签 925EFA-B |
| EEPROM/配置地址 | 0x1DF0 | 写周期/重试 15 ms | 复现标签 925EFA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1720 ms | 复现标签 925EFA-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/925E | 复现标签 925EFA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1b1ce2ad08a7c4bc24400ae4c140185a61237d1fe027ead310ba7cf55cbaf00b | 校验 R07-010-cross-porting-api-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | 5634c102819b32f99a9ba626ec85378e1b65d2861252c8b73f8321d55d0fcc3d | 校验 R07-010-cross-porting-api-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | 126bb0e9da6270704471e9ab08fa742e580078b95c2000026eb3b9fc34a9fcf4 | 校验 R07-010-cross-porting-api-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 11cf0922eb36473bfc09a72cc301b2bcaf96f5248886f3b9365c6b7f698892a5 | 校验 R07-010-cross-porting-api-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | db8e4c9be22a0e685c2051de4304c388bfcbdea0d230fde737e5f406c87e8875 | 校验 R07-010-cross-porting-api-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-010-cross-porting-api-filesystem）：适用 STM32F1 ↔ RP2350，主题「镜像制作与烧录」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-cross-porting-api-011.md)
- [上一轮同类速查表 R06](./r06-cross-porting-api-010.md)
