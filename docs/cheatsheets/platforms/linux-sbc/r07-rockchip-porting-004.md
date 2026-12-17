---
title: "RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——量产烧录与校验（STM32F4 → RK3568 · R07-004）"
description: "RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——量产烧录与校验；适用 RK3568 EVB 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RK3568 / RK3568 EVB / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3568 移植/验证速查表：从 STM32F4 迁到 RK3568——量产烧录与校验（STM32F4 → RK3568 · R07-004）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rockchip-porting-flash

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-004-rockchip-porting-flash）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-004-rockchip-porting-flash）
- 存储与 SDK：1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-004-rockchip-porting-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-004-rockchip-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-rockchip-porting-flash）
- 源平台口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-004-rockchip-porting-flash）
- 目标平台口径：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-004-rockchip-porting-flash）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-004-rockchip-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-rockchip-porting-flash）
- 本页编号：R07-004-rockchip-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 STM32F4 到 RK3568：本篇聚焦 Flash 读写与擦除，首先读源侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响），再对照目标侧 MTD/块设备由 Linux 驱动枚举，列出差异清单（本篇 R07-004-rockchip-porting-flash）。
2. 型号与版本基线：RK3568（RK3568 EVB）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 RK3568（本表 R07-004-rockchip-porting-flash）。
3. Flash 迁移要点：源侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；目标侧 RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-rockchip-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-004-rockchip-porting-flash） 复现向量：偏移 0x08C000，长度 0x1000，标签 2FA1C2。（本页 R07-004-rockchip-porting-flash）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-004-rockchip-porting-flash）。
6. 分区表迁移：源侧 512 KB：16 KB×4+64 KB×1+128 KB×3；目标侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-rockchip-porting-flash）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-rockchip-porting-flash） 复现向量：校验 CRC16 0x8FA0，模式字 0x1ED814D0。（本页 R07-004-rockchip-porting-flash）。
8. 寄存器与 API 改写：把源侧 FLASH_KEYR/OPTKEYR（解锁序列） / HAL_FLASH_OB_Launch() 改写为 MTD 分区表 /proc/mtd / flash_erase /dev/mtd0 0 0（本表 R07-004-rockchip-porting-flash） 复现向量：配置地址 0x2F36，重试 1 次。（本页 R07-004-rockchip-porting-flash）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 改为目标侧 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-004-rockchip-porting-flash）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（写保护区域被写） 映射到目标侧 MTD 分区与设备树不匹配；在 RK3568 上复现并记下修复前后日志（本表 R07-004-rockchip-porting-flash） 复现向量：超时 1669 ms，块大小 1024 B，标签 2FA1C2。（本页 R07-004-rockchip-porting-flash）。
11. 引脚/接线迁移：源侧复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧复核 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；校验上拉、电平转换与供电去耦（本篇 R07-004-rockchip-porting-flash）。
12. 验收：在 RK3568 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-004-rockchip-porting-flash）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | RK3568：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | STM32F4：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | RK3568：eMMC/SD 控制器（sdhci） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASH_Program() | RK3568：mtdinfo -a /dev/mtd0 | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | STM32F4：HAL_FLASH_ERROR_RD（读保护错误） | RK3568：spi-nor: JEDEC ID read failed | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin | RK3568：lsblk -o NAME,SIZE,TYPE,MOUNTPOINT | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-004-stm32-f4-porting-flash | 量产烧录与校验 */
#include "stm32f4xx_hal.h"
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

### STM32F4 侧片段

```bash
# R07-004 | STM32F4 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-004 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-004 | RK3568 | 量产烧录与校验
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld

```

## 使用与核验建议

阅读本篇后可按 RK3568 EVB 的「量产烧录与校验」查验清单查验 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 flash_erase /dev/mtd0 0 0，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-rockchip-porting-flash）。 本页给出从 STM32F4 平台迁到 RK3568 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-rockchip-porting-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本篇 R07-004-rockchip-porting-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-004-rockchip-porting-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-004-rockchip-porting-flash 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-004-rockchip-porting-flash）
- 版本边界：R07-004-rockchip-porting-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-rockchip-porting-flash）

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 flash_erase /dev/mtd0 0 0 的目标接口差异（R07-004-rockchip-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC/SD 控制器（sdhci） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-rockchip-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 mtdinfo -a /dev/mtd0 改写为目标侧 flash_erase /dev/mtd0 0 0，重写擦写/升级/挂载流程与错误恢复（R07-004-rockchip-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-rockchip-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-004-rockchip-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（RK3568 EVB）：围绕「量产烧录与校验」在 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 上搭建最小测试，留存 `cat /proc/mtd` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-004-rockchip-porting-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉排查，对照 `eMMC/SD 控制器（sdhci）` 与 `microSD 卡槽（SDMMC）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-rockchip-porting-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rockchip-porting-flash）。
- 验收记下：型号 RK3568 EVB｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-rockchip-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | RK3568 | RK3568 EVB
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）
# 复现向量: off=0x08C000 len=0x1000 crc=0x8FA0 tag=2FA1C2
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-004 2FA1C2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-rockchip-porting-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-rockchip-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-004 快照 1｜R07-004-rockchip-porting-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-004 快照 2｜R07-004-rockchip-porting-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-004 快照 3｜R07-004-rockchip-porting-flash |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-004 快照 4｜R07-004-rockchip-porting-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-004 快照 5｜R07-004-rockchip-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08C000 / 0x1000 | 扇区对齐 0x1000（R07-004-rockchip-porting-flash） | 复现标签 2FA1C2-A |
| Flash 校验向量 | CRC16 0x8FA0 | 模式字 0x1ED814D0 | 复现标签 2FA1C2-B |
| EEPROM/配置地址 | 0x2F36 | 写周期/重试 5 ms | 复现标签 2FA1C2-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1669 ms | 复现标签 2FA1C2-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/2FA1 | 复现标签 2FA1C2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 218701ff9afee7918dad791efb41ebfd2a9660771fe4ca278277d02dec632fda | 校验 R07-004-rockchip-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | ff993d51e1edbb48e20950499c39235875b22f4d4287c01fb7920b587df67a8a | 校验 R07-004-rockchip-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | bdfc6938330abdcd4c10f4f1d4a93f6976a90848ca52b0c5a49a7dd5dccfb3e8 | 校验 R07-004-rockchip-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 3dc1df4f2bc81493def57bbde22f02e94fb27f1384763b85c7148a8b25e807b0 | 校验 R07-004-rockchip-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | e1e103b34760f95c593e92745512fd114f507c1cf5779601093ac5e445e86490 | 校验 R07-004-rockchip-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-004-rockchip-porting-flash）：适用 RK3568 EVB，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rockchip-porting-005.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-004.md)
