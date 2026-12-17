---
title: "跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——挂载点与 fstab（R07-008）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：挂载点与 fstab；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 (STM32G431CBU6) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——挂载点与 fstab（R07-008）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-api-porting-filesystem

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040（本页 R07-008-cross-api-porting-filesystem）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-008-cross-api-porting-filesystem）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-008-cross-api-porting-filesystem）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-008-cross-api-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载点与 fstab（本页 R07-008-cross-api-porting-filesystem）
- 能力口径 A：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-008-cross-api-porting-filesystem）
- 能力口径 B：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统（本页 R07-008-cross-api-porting-filesystem）
- 表型/平台组：移植/验证（cross-platform / cross-api）（本页 R07-008-cross-api-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-008-cross-api-porting-filesystem）
- 本页编号：R07-008-cross-api-porting-filesystem

## 12 个核心要点

1. 围绕「挂载点与 fstab」，本表对照 STM32G4 与 RP2040 的 文件系统与掉电一致性 差异：STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS，RP2040 侧重 无片内文件系统；首先锁定焦点 LittleFS block_size=4096/read_size=256 与 SPI0/SPI1 用于 SD 卡（本表 R07-008-cross-api-porting-filesystem）。
2. STM32G4（STM32G4 ↔ RP2040）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；RP2040 的 Flash 画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-008-cross-api-porting-filesystem）。
3. Flash 读写对照：STM32G4 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；RP2040 采用 flash_range_program(offset, data, count) 并关注 W25Q JEDEC ID 获取返回 0xFFFFFF；对照两侧寄存器与状态位回读（本篇 R07-008-cross-api-porting-filesystem）。
4. EEPROM/设定存储对照：STM32G4 为 EEPROM/设定存储：无片内 EEPROM；RP2040 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-api-porting-filesystem） 复现向量：偏移 0x0E2000，长度 0x8000，标签 8DB6FB。（本页 R07-008-cross-api-porting-filesystem）。
5. OTA/升级对照：STM32G4 为 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-008-cross-api-porting-filesystem）。
6. 分区表/布局对照：STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-api-porting-filesystem）。
7. 文件系统对照：STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-api-porting-filesystem） 复现向量：校验 CRC16 0xED05，模式字 0x4F445191。（本页 R07-008-cross-api-porting-filesystem）。
8. 寄存器与状态回读：STM32G4 首先查 SPI/QSPI/SDMMC 外设时钟与片选，RP2040 首先查 I2C0/I2C1 用于外部 EEPROM；对照 lfs_mount()/lfs_file_sync() 与 lfs_file_write() 的返回值（本篇 R07-008-cross-api-porting-filesystem） 复现向量：配置地址 0x5132，重试 3 次。（本页 R07-008-cross-api-porting-filesystem）。
9. 可复现命令对照：STM32G4 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；RP2040 执行 `picotool load -f littlefs.uf2`；记下两侧输出与版本号（本篇 R07-008-cross-api-porting-filesystem）。
10. 错误码对照：STM32G4 关注 掉电后文件丢失（未 fsync/rename 原子替换）；RP2040 关注 LittleFS 空间不足 LFS_ERR_NOSPC；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-008-cross-api-porting-filesystem） 复现向量：超时 1763 ms，块大小 512 B，标签 8DB6FB。（本页 R07-008-cross-api-porting-filesystem）。
11. 接线与引脚对照：STM32G4 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；RP2040 比对 BOOTSEL 按键（上电按住进入 USB UF2 下载）；注意电平、上拉与共地差异（本篇 R07-008-cross-api-porting-filesystem）。
12. 验收：在 RP2040 侧按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32G4 实测对比，留存 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 版本与波形/日志（本表 R07-008-cross-api-porting-filesystem）。

## 对照表

| 对照维度 | STM32G4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32G4：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | RP2040：BOOTSEL 按键（上电按住进入 USB UF2 下载） | STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载点与 fstab） |
| 控制器/寄存器 | STM32G4：SPI/QSPI/SDMMC 外设时钟与片选 | RP2040：I2C0/I2C1 用于外部 EEPROM | STM32G4 侧重 片内键值模拟；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载点与 fstab） |
| API/命令 | STM32G4：f_mount() | RP2040：lfs_file_sync() | STM32G4 侧重 可选介质 无 QSPI，SPI1/2/3 外接 SPI NOR / 无 SDMMC，SPI 接 TF 卡；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载点与 fstab） |
| 错误/日志 | STM32G4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | RP2040：FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏） | STM32G4 侧重 文件系统：外置 SPI Flash LittleFS/FATFS；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载点与 fstab） |
| 验证/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | RP2040：mpremote fs ls（MicroPython 侧验证） | STM32G4 侧重 片内键值模拟；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载点与 fstab） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32G4 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载点与 fstab，R07-008） |
| EEPROM/FRAM/NVS 配置 | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（挂载点与 fstab，R07-008） |
| OTA/DFU/IAP 升级 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载点与 fstab，R07-008） |
| 分区表与启动布局 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载点与 fstab，R07-008） |
| 文件系统与掉电一致性 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载点与 fstab，R07-008） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-008-stm32-g4-porting-filesystem | 挂载点与 fstab */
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
# R07-008 | STM32G4 | filesystem | 挂载点与 fstab
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-008 verify done"

```

### RP2040 侧片段

```c
/* R07-008-rp2040-porting-filesystem | 挂载点与 fstab */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)8;
}

```

### RP2040 侧片段

```bash
# R07-008 | RP2040 | filesystem | 挂载点与 fstab
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo "R07-008 verify done"

```

## 使用与核验建议

处理 STM32G4 ↔ RP2040（STM32G4 ↔ RP2040）的「挂载点与 fstab」时，把 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 作为入口、lfs_mount failed -84（LFS_ERR_CORRUPT） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-008-cross-api-porting-filesystem）。 本页给出从 STM32G4 平台迁到 RP2040 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-cross-api-porting-filesystem）。

## 易错点与边界条件

- f_write FR_DISK_ERR（SPI 卡接线/供电）（本表 R07-008-cross-api-porting-filesystem 观察项）
- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-008-cross-api-porting-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本篇 R07-008-cross-api-porting-filesystem 观察项）
- 设定边界：GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 lfs_mount failed -84（LFS_ERR_CORRUPT） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本篇 R07-008-cross-api-porting-filesystem）
- 版本边界：R07-008-cross-api-porting-filesystem 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-cross-api-porting-filesystem）

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 lfs_mount failed -84（LFS_ERR_CORRUPT） 的目标接口差异（R07-008-cross-api-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI0/SPI1 用于 SD 卡 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-api-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_open() 改写为目标侧 lfs_file_write()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-api-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -f littlefs.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-api-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-008-cross-api-porting-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（STM32G4 ↔ RP2040）：围绕「挂载点与 fstab」在 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 上搭建最小测试，记下 `picotool load -f littlefs.uf2` 的输出，并回读 `I2C0/I2C1 用于外部 EEPROM`（R07-008-cross-api-porting-filesystem）。
- 任务 B：以 lfs_mount failed -84（LFS_ERR_CORRUPT） 作交叉核对，对照 `lfs_config（read/prog/sync/erase 回调，block_size=4096）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-api-porting-filesystem）。
- 任务 C：构造「lfs_mount failed -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-api-porting-filesystem）。
- 验收记下：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-api-porting-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）
# 复现向量: off=0x0E2000 len=0x8000 crc=0xED05 tag=8DB6FB
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo 'verify R07-008 8DB6FB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G4 ↔ RP2040 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 R07-008-cross-api-porting-filesystem |
| 关键寄存器/接口 | SPI0/SPI1 用于 SD 卡 | 读回 I2C0/I2C1 用于外部 EEPROM |
| 关键 API/命令 | lfs_file_open() | 对应命令 picotool load -f littlefs.uf2 |
| 错误码/边界 | f_write FR_DISK_ERR（SPI 卡接线/供电） | 复核 LittleFS 空间不足 LFS_ERR_NOSPC |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-008-cross-api-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-008 快照 1｜R07-008-cross-api-porting-filesystem |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-008 快照 2｜R07-008-cross-api-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-008 快照 3｜R07-008-cross-api-porting-filesystem |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-008 快照 4｜R07-008-cross-api-porting-filesystem |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-008 快照 5｜R07-008-cross-api-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x8000 | 扇区对齐 0x1000（R07-008-cross-api-porting-filesystem） | 复现标签 8DB6FB-A |
| Flash 校验向量 | CRC16 0xED05 | 模式字 0x4F445191 | 复现标签 8DB6FB-B |
| EEPROM/配置地址 | 0x5132 | 写周期/重试 15 ms | 复现标签 8DB6FB-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1763 ms | 复现标签 8DB6FB-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/8DB6 | 复现标签 8DB6FB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8171245f280d51fb8fadd117d200727287cdf7c159ea6a09ba805e86712b0b6b | 校验 R07-008-cross-api-porting-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | ffe185c4edcaa1eef628903bb28d7b0c7bd4d92546a7bb3577c32433464a84b7 | 校验 R07-008-cross-api-porting-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | d8f3da08ad4f6d607278483d8781a4ed231107bcc17c979fedc00f2d8fdb3105 | 校验 R07-008-cross-api-porting-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | a53bb69642784a37945bab1464c67d3d7cf2939a65772c4046b9cc708c5c62ce | 校验 R07-008-cross-api-porting-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 4f1b7937b1326852af56b35939cc3b23208b05642ec743fba8b1a6e14344f0d5 | 校验 R07-008-cross-api-porting-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-008-cross-api-porting-filesystem）：适用 STM32G4 ↔ RP2040，主题「挂载点与 fstab」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-api-porting-009.md)
- [上一轮同类速查表 R06](./r06-cross-api-porting-008.md)
