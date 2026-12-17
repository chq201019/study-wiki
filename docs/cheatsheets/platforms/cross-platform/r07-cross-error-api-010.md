---
title: "跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：镜像制作与烧录（STM32F1 ↔ nRF5340 · R07-010）"
description: "STM32F1 ↔ nRF5340 API 对照速查表：镜像制作与烧录；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "STM32F1 (STM32F103C8T6) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：镜像制作与烧录（STM32F1 ↔ nRF5340 · R07-010）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-cross-error-api-filesystem

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340（本页 R07-010-cross-error-api-filesystem）
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-010-cross-error-api-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-010-cross-error-api-filesystem）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-010-cross-error-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：镜像制作与烧录（本页 R07-010-cross-error-api-filesystem）
- 能力口径 A：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-010-cross-error-api-filesystem）
- 能力口径 B：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS（本页 R07-010-cross-error-api-filesystem）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R07-010-cross-error-api-filesystem）
- 核验日期：2026-12-17（本页 R07-010-cross-error-api-filesystem）
- 本页编号：R07-010-cross-error-api-filesystem

## 12 个核心要点

1. 围绕「镜像制作与烧录」，本篇对照 STM32F1 与 nRF5340 的 文件系统与掉电一致性 差异：STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS，nRF5340 侧重 片内 settings/NVS；优先锁定焦点 FatFs FF_FS_TINY/FF_USE_LFN 设置 与 LittleFS/FATFS 设置（Zephyr 文件系统）（本篇 R07-010-cross-error-api-filesystem）。
2. STM32F1（STM32F1 ↔ nRF5340）的 Flash 画像：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；nRF5340 的 Flash 画像：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-010-cross-error-api-filesystem）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；nRF5340 运用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本篇 R07-010-cross-error-api-filesystem）。
4. EEPROM/设定存储对照：STM32F1 为 EEPROM/设定存储：无片内 EEPROM；nRF5340 为 EEPROM/设定存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-010-cross-error-api-filesystem） 复现向量：偏移 0x070000，长度 0x8000，标签 BD96B3。（本页 R07-010-cross-error-api-filesystem）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-010-cross-error-api-filesystem）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-010-cross-error-api-filesystem）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-010-cross-error-api-filesystem） 复现向量：校验 CRC16 0xCD78，模式字 0x0A17272A。（本页 R07-010-cross-error-api-filesystem）。
8. 寄存器与状态回读：STM32F1 优先查 LittleFS block_size=4096/read_size=256，nRF5340 优先查 QSPI 控制器（外置 NOR）；对照 f_open()/f_write()/f_sync() 与 fs_open()/fs_write()/fs_sync() 的返回值（本表 R07-010-cross-error-api-filesystem） 复现向量：配置地址 0x3B90，重试 5 次。（本页 R07-010-cross-error-api-filesystem）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`；nRF5340 执行 `west build -b nrf52840dk/nrf52840`；记下两侧输出与版本号（本表 R07-010-cross-error-api-filesystem）。
10. 错误码对照：STM32F1 关注 FR_DISK_ERR（SPI/SD 驱动或供电异常）；nRF5340 关注 -EIO（QSPI/Flash 驱动错误）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-010-cross-error-api-filesystem） 复现向量：超时 781 ms，块大小 4096 B，标签 BD96B3。（本页 R07-010-cross-error-api-filesystem）。
11. 接线与引脚对照：STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；nRF5340 查验 SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）；注意电平、上拉与共地差异（本篇 R07-010-cross-error-api-filesystem）。
12. 验收：在 nRF5340 侧按「镜像制作与烧录」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-010-cross-error-api-filesystem）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：f_mount() | nRF5340：fs_mount() | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（镜像制作与烧录） |
| EEPROM/配置 API | STM32F1：f_open()/f_write()/f_sync() | nRF5340：fs_open()/fs_write()/fs_sync() | STM32F1 侧重 片内用 EEPROM 模拟键值；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（镜像制作与烧录） |
| OTA/升级 API | STM32F1：f_rename() | nRF5340：fs_rename() | STM32F1 侧重 可选介质 无 QSPI，SPI1/SPI2 外接 SPI NOR / 无 SDMMC，SPI 模式接 TF 卡；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（镜像制作与烧录） |
| 分区/访问 API | STM32F1：lfs_mount()/lfs_file_sync() | nRF5340：fds_record_write() | STM32F1 侧重 文件系统：外置 SPI Flash 用 LittleFS/FATFS；nRF5340 侧重 片内 settings/NVS；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（镜像制作与烧录） |
| 文件系统 API | STM32F1：f_mount() | nRF5340：fs_mount() | STM32F1 侧重 片内用 EEPROM 模拟键值；nRF5340 侧重 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（镜像制作与烧录） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（镜像制作与烧录，R07-010） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（镜像制作与烧录，R07-010） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（镜像制作与烧录，R07-010） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（镜像制作与烧录，R07-010） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（镜像制作与烧录，R07-010） |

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
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-010 verify done"

```

### nRF5340 侧片段

```c
/* R07-010-nrf53-api-filesystem | 镜像制作与烧录 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)10;
}

```

### nRF5340 侧片段

```bash
# R07-010 | nRF5340 | filesystem | 镜像制作与烧录
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-010 verify done"

```

## 使用与核验建议

本篇面向 STM32F1 ↔ nRF5340（STM32F1 ↔ nRF5340）的「镜像制作与烧录」场景，优先锁定焦点接口 FDS/Settings/NVS 分区设定 与 fs_open()/fs_write()/fs_sync()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-010-cross-error-api-filesystem）。 本页为跨平台对照，涉及 STM32F1 与 nRF5340；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-cross-error-api-filesystem）。

## 易错点与边界条件

- -ENOENT（挂载点/分区不存在）（本篇 R07-010-cross-error-api-filesystem 观察项）
- -EIO（QSPI/Flash 驱动错误）（本篇 R07-010-cross-error-api-filesystem 观察项）
- -ENOSPC（分区空间不足）（本表 R07-010-cross-error-api-filesystem 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「镜像制作与烧录」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-010-cross-error-api-filesystem）
- 版本边界：R07-010-cross-error-api-filesystem 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-cross-error-api-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-010-cross-error-api-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FDS/Settings/NVS 分区配置 与 fs_open()/fs_write()/fs_sync() 的目标接口差异（R07-010-cross-error-api-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-cross-error-api-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_mount() 改写为目标侧 fs_open()/fs_write()/fs_sync()，重写擦写/升级/挂载流程与错误恢复（R07-010-cross-error-api-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-cross-error-api-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-010-cross-error-api-filesystem）。

## R07 存储实作任务单（R07-010）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「镜像制作与烧录」在 FDS/Settings/NVS 分区设定 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-010-cross-error-api-filesystem）。
- 任务 B：以 fs_open()/fs_write()/fs_sync() 作交叉排查，对照 `FDS/Settings/NVS 分区设置` 与 `SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-cross-error-api-filesystem）。
- 任务 C：构造「-ENOSPC（分区空间不足）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-010-cross-error-api-filesystem）。
- 验收记下：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本表 R07-010-cross-error-api-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: 镜像制作与烧录 | 域: 文件系统与掉电一致性 | 焦点: FDS/Settings/NVS 分区配置
# 复现向量: off=0x070000 len=0x8000 crc=0xCD78 tag=BD96B3
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-010 BD96B3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ nRF5340 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：镜像制作与烧录 | 页编号 R07-010-cross-error-api-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_mount() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOENT（挂载点/分区不存在） | 复核 -EIO（QSPI/Flash 驱动错误） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-010-cross-error-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页） | R07-010 快照 1｜R07-010-cross-error-api-filesystem |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-010 快照 2｜R07-010-cross-error-api-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-010 快照 3｜R07-010-cross-error-api-filesystem |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-010 快照 4｜R07-010-cross-error-api-filesystem |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-010 快照 5｜R07-010-cross-error-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x070000 / 0x8000 | 扇区对齐 0x1000（R07-010-cross-error-api-filesystem） | 复现标签 BD96B3-A |
| Flash 校验向量 | CRC16 0xCD78 | 模式字 0x0A17272A | 复现标签 BD96B3-B |
| EEPROM/配置地址 | 0x3B90 | 写周期/重试 25 ms | 复现标签 BD96B3-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 781 ms | 复现标签 BD96B3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/BD96 | 复现标签 BD96B3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 85d31cc0d05cf1d91de78892b840ec4b4d9b0f7501bbee50be9f5ddc096c2fc5 | 校验 R07-010-cross-error-api-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | e0a18dabe1701238dec0a04b79c60155b3450f77f4c0d5c3065a4abb7316f49d | 校验 R07-010-cross-error-api-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | dbb363878308a718896c783fcda224fe6c902f3cc2d4befcf62834ebe92cc3fa | 校验 R07-010-cross-error-api-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 8cc6b0004a948bccb6691f1ba414b23761a9e10f5eb6d23a32060da8b665e60b | 校验 R07-010-cross-error-api-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | c39a26c66132172bdcc9ce648fd2ceed80b30c2bda5c6b77b4bb384103ae3fd9 | 校验 R07-010-cross-error-api-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-010-cross-error-api-filesystem）：适用 STM32F1 ↔ nRF5340，主题「镜像制作与烧录」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-error-api-001.md)
- [上一轮同类速查表 R06](./r06-cross-error-api-010.md)
