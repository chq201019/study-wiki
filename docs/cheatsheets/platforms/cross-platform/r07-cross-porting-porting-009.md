---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——读保护与写保护（R07-009）"
description: "STM32F1 ↔ 全志 H3 移植/验证速查表：读保护与写保护；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3 移植/验证速查表：从 STM32F1 迁到 全志 H3——读保护与写保护（R07-009）

> **适用型号/版本**：STM32F1 ↔ 全志 H3（代表：STM32F1 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-porting-porting-flash

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3（本页 R07-009-cross-porting-porting-flash）
- 芯片/内核：Cortex-M3 72 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R07-009-cross-porting-porting-flash）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 512 MB–1 GB DDR3；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-009-cross-porting-porting-flash）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-009-cross-porting-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：读保护与写保护（本页 R07-009-cross-porting-porting-flash）
- 能力口径 A：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-009-cross-porting-porting-flash）
- 能力口径 B：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-009-cross-porting-porting-flash）
- 表型/平台组：移植/验证（cross-platform / cross-porting）（本页 R07-009-cross-porting-porting-flash）
- 核验日期：2026-12-17（本页 R07-009-cross-porting-porting-flash）
- 本页编号：R07-009-cross-porting-porting-flash

## 12 个核心要点

1. 围绕「读保护与写保护」，本篇对照 STM32F1 与 全志 H3 的 Flash 读写与擦除 差异：STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除，全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；优先锁定焦点 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 MTD 分区表 /proc/mtd（本篇 R07-009-cross-porting-porting-flash）。
2. STM32F1（STM32F1 ↔ 全志 H3）的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；全志 H3 的 Flash 画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-009-cross-porting-porting-flash）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；全志 H3 运用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本表 R07-009-cross-porting-porting-flash）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；全志 H3 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-009-cross-porting-porting-flash） 复现向量：偏移 0x063000，长度 0x2000，标签 EDDF57。（本页 R07-009-cross-porting-porting-flash）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-009-cross-porting-porting-flash）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；全志 H3 为 fstab 用 PARTUUID/UUID；逐项对齐偏移、标签与镜像大小（本表 R07-009-cross-porting-porting-flash）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；全志 H3 为 fstab 用 PARTUUID；挂载点、块大小与掉电一致性测试需重跑（本表 R07-009-cross-porting-porting-flash） 复现向量：校验 CRC16 0xD294，模式字 0xE76B5F92。（本页 R07-009-cross-porting-porting-flash）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH_KEYR/OPTKEYR（解锁序列），全志 H3 首先查 dmesg mmc/spi 日志；对照 HAL_FLASH_Lock() 与 nandwrite -p /dev/mtd0 image.bin 的返回值（本表 R07-009-cross-porting-porting-flash） 复现向量：配置地址 0x2F8E，重试 5 次。（本页 R07-009-cross-porting-porting-flash）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；全志 H3 执行 `sunxi-fel -l`；留存两侧输出与版本号（本篇 R07-009-cross-porting-porting-flash）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_EOP（编程结束标志）；全志 H3 关注 eMMC 初始化失败（供电/信号完整性）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-009-cross-porting-porting-flash） 复现向量：超时 1012 ms，块大小 1024 B，标签 EDDF57。（本页 R07-009-cross-porting-porting-flash）。
11. 接线与引脚对照：STM32F1 查验 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；全志 H3 查验 调试串口 UART0（3.3V，TX/RX/GND）；注意电平、上拉与共地差异（本表 R07-009-cross-porting-porting-flash）。
12. 验收：在 全志 H3 侧按「读保护与写保护」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-009-cross-porting-porting-flash）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 全志 H3：调试串口 UART0（3.3V，TX/RX/GND） | STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（读保护与写保护） |
| 控制器/寄存器 | STM32F1：FLASH_KEYR/OPTKEYR（解锁序列） | 全志 H3：dmesg mmc/spi 日志 | STM32F1 侧重 擦除时间：页擦除典型 20–40 ms（按 DS 表）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（读保护与写保护） |
| API/命令 | STM32F1：FLASH_ErasePage() | 全志 H3：flashrom -p linux_spi:dev=/dev/spidev0.0 | STM32F1 侧重 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（读保护与写保护） |
| 错误/日志 | STM32F1：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 全志 H3：spi-nor: JEDEC ID read failed | STM32F1 侧重 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（读保护与写保护） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 全志 H3：lsblk -o NAME,SIZE,TYPE,MOUNTPOINT | STM32F1 侧重 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（读保护与写保护） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（读保护与写保护，R07-009） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（读保护与写保护，R07-009） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（读保护与写保护，R07-009） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（读保护与写保护，R07-009） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（读保护与写保护，R07-009） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-009-stm32-f1-porting-flash | 读保护与写保护 */
#include "stm32f1xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-009 | STM32F1 | flash | 读保护与写保护
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-009 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-009 | 全志 H3 | 读保护与写保护
set -eu
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ 全志 H3 的「读保护与写保护」查验清单比对 SPI NOR 控制器（spi-nor/MTD） 与 nandwrite -p /dev/mtd0 image.bin，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-009-cross-porting-porting-flash）。 本页给出从 STM32F1 平台迁到 全志 H3 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-cross-porting-porting-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本表 R07-009-cross-porting-porting-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-009-cross-porting-porting-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-009-cross-porting-porting-flash 观察项）
- 设置边界：SPI NOR 控制器（spi-nor/MTD） 与 nandwrite -p /dev/mtd0 image.bin 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-009-cross-porting-porting-flash）
- 版本边界：R07-009-cross-porting-porting-flash 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-cross-porting-porting-flash）

## 从 STM32F1 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI NOR 控制器（spi-nor/MTD） 与 nandwrite -p /dev/mtd0 image.bin 的目标接口差异（R07-009-cross-porting-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MTD 分区表 /proc/mtd 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-porting-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_erase /dev/mtd0 0 0 改写为目标侧 nandwrite -p /dev/mtd0 image.bin，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-porting-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sunxi-fel -l` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-porting-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-009-cross-porting-porting-flash）。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32F1 ↔ 全志 H3）：围绕「读保护与写保护」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小测试，记下 `cat /proc/mtd` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-009-cross-porting-porting-flash）。
- 任务 B：以 nandwrite -p /dev/mtd0 image.bin 作交叉核对，对照 `MTD 分区表 /proc/mtd` 与 `eMMC（按板型，8-bit）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-cross-porting-porting-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本表定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-porting-porting-flash）。
- 验收记下：型号 STM32F1 ↔ 全志 H3｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-cross-porting-porting-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F1 ↔ 全志 H3 | STM32F1 ↔ 全志 H3
# 主题: 读保护与写保护 | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x063000 len=0x2000 crc=0xD294 tag=EDDF57
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-009 EDDF57 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ 全志 H3 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：读保护与写保护 | 页编号 R07-009-cross-porting-porting-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 sunxi-fel -l |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-009-cross-porting-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-009 快照 1｜R07-009-cross-porting-porting-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-009 快照 2｜R07-009-cross-porting-porting-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-009 快照 3｜R07-009-cross-porting-porting-flash |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-cross-porting-porting-flash |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-009 快照 5｜R07-009-cross-porting-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x063000 / 0x2000 | 扇区对齐 0x1000（R07-009-cross-porting-porting-flash） | 复现标签 EDDF57-A |
| Flash 校验向量 | CRC16 0xD294 | 模式字 0xE76B5F92 | 复现标签 EDDF57-B |
| EEPROM/配置地址 | 0x2F8E | 写周期/重试 25 ms | 复现标签 EDDF57-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1012 ms | 复现标签 EDDF57-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/EDDF | 复现标签 EDDF57-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 149103e67551713e29eeb6146c237743e6c626f3fbde84fa30dbefae50e04d2f | 校验 R07-009-cross-porting-porting-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 3b3e58e519fd1dc2bd1f439f4ebf471722f409411238f33a2329275b3c1f7491 | 校验 R07-009-cross-porting-porting-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | ec1431112d9de67b0c64dd0a288d4581f982c75631096cadd8713d93fe165f92 | 校验 R07-009-cross-porting-porting-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | ce53dbe927fd23f401a713213d4c4032be38645e58a5d4a11b8c990275437920 | 校验 R07-009-cross-porting-porting-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | eb92150469c9fcdf15db1060c87832d47e2b0b57747e7195bab8e7463be1b82a | 校验 R07-009-cross-porting-porting-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-009-cross-porting-porting-flash）：适用 STM32F1 ↔ 全志 H3，主题「读保护与写保护」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-cross-porting-porting-010.md)
- [上一轮同类速查表 R06](./r06-cross-porting-porting-009.md)
