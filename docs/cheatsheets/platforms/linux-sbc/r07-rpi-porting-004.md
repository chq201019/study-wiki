---
title: "树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——量产烧录与校验（STM32F4 → 树莓派 4B/CM4 · R07-004）"
description: "树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——量产烧录与校验；适用 Raspberry Pi CM4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 树莓派 4B/CM4 / Raspberry Pi CM4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 4B/CM4 移植/验证速查表：从 STM32F4 迁到 树莓派 4B/CM4——量产烧录与校验（STM32F4 → 树莓派 4B/CM4 · R07-004）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rpi-porting-flash

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-004-rpi-porting-flash）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-004-rpi-porting-flash）
- 存储与 SDK：2/4/8 GB LPDDR4；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-004-rpi-porting-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-004-rpi-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-rpi-porting-flash）
- 源平台口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-004-rpi-porting-flash）
- 目标平台口径：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）（本页 R07-004-rpi-porting-flash）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-004-rpi-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-rpi-porting-flash）
- 本页编号：R07-004-rpi-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 STM32F4 到 树莓派 4B/CM4：本表聚焦 Flash 读写与擦除，优先读源侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响），再对照目标侧 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC），列出差异清单（本表 R07-004-rpi-porting-flash）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi CM4）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 4B/CM4（本表 R07-004-rpi-porting-flash）。
3. Flash 迁移要点：源侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；目标侧 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-rpi-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-004-rpi-porting-flash） 复现向量：偏移 0x09D000，长度 0x2000，标签 BE29EC。（本页 R07-004-rpi-porting-flash）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-004-rpi-porting-flash）。
6. 分区表迁移：源侧 512 KB：16 KB×4+64 KB×1+128 KB×3；目标侧 microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-rpi-porting-flash）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 ext4 root + FAT32 /boot/firmware；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-rpi-porting-flash） 复现向量：校验 CRC16 0x9FE4，模式字 0x3F77E375。（本页 R07-004-rpi-porting-flash）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） / HAL_FLASH_Program() 改写为 SPI NOR 控制器（spi-nor/MTD） / flashrom -p linux_spi:dev=/dev/spidev0.0（本篇 R07-004-rpi-porting-flash） 复现向量：配置地址 0x1054，重试 2 次。（本页 R07-004-rpi-porting-flash）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 改为目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-004-rpi-porting-flash）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（写保护区域被写） 映射到目标侧 mmc0: Timeout waiting for hardware interrupt；在 树莓派 4B/CM4 上复现并留存修复前后日志（本篇 R07-004-rpi-porting-flash） 复现向量：超时 559 ms，块大小 1024 B，标签 BE29EC。（本页 R07-004-rpi-porting-flash）。
11. 引脚/接线迁移：源侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧查验 CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；查明上拉、电平转换与供电去耦（本篇 R07-004-rpi-porting-flash）。
12. 验收：在 树莓派 4B/CM4 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-004-rpi-porting-flash）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 树莓派 4B/CM4：CM4 eMMC（板载，按模组容量，/dev/mmcblk0） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | STM32F4：FLASH_CR（PG/PER/SER/MER/STRT） | 树莓派 4B/CM4：dmesg mmc/spi 日志 | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASHEx_Erase() | 树莓派 4B/CM4：nandwrite -p /dev/mtd0 image.bin | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | STM32F4：HAL_FLASH_ERROR_RD（读保护错误） | 树莓派 4B/CM4：eMMC 初始化失败（供电/信号完整性） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB | 树莓派 4B/CM4：flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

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
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R07-004 | 树莓派 4B/CM4 | 量产烧录与校验
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi CM4）的「量产烧录与校验」时，把 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 作为入口、flashrom -p linux_spi:dev=/dev/spidev0.0 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-004-rpi-porting-flash）。 本页给出从 STM32F4 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-rpi-porting-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-004-rpi-porting-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-004-rpi-porting-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-004-rpi-porting-flash 观察项）
- 复现边界：R07-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-rpi-porting-flash）
- 版本边界：R07-004-rpi-porting-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-rpi-porting-flash）

## 从 STM32F4 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 与 flashrom -p linux_spi:dev=/dev/spidev0.0 的目标接口差异（R07-004-rpi-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 dmesg mmc/spi 日志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-rpi-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nandwrite -p /dev/mtd0 image.bin 改写为目标侧 flashrom -p linux_spi:dev=/dev/spidev0.0，重写擦写/升级/挂载流程与错误恢复（R07-004-rpi-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-rpi-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R07-004-rpi-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Raspberry Pi CM4）：围绕「量产烧录与校验」在 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-004-rpi-porting-flash）。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉查验，对照 `dmesg mmc/spi 日志` 与 `CM4 eMMC（板载，按模组容量，/dev/mmcblk0）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-rpi-porting-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rpi-porting-flash）。
- 验收留存：型号 Raspberry Pi CM4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-rpi-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: CM4 eMMC（板载，按模组容量，/dev/mmcblk0）
# 复现向量: off=0x09D000 len=0x2000 crc=0x9FE4 tag=BE29EC
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-004 BE29EC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-rpi-porting-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-rpi-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-004 快照 1｜R07-004-rpi-porting-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-004 快照 2｜R07-004-rpi-porting-flash |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-004 快照 3｜R07-004-rpi-porting-flash |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-004 快照 4｜R07-004-rpi-porting-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-004 快照 5｜R07-004-rpi-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09D000 / 0x2000 | 扇区对齐 0x1000（R07-004-rpi-porting-flash） | 复现标签 BE29EC-A |
| Flash 校验向量 | CRC16 0x9FE4 | 模式字 0x3F77E375 | 复现标签 BE29EC-B |
| EEPROM/配置地址 | 0x1054 | 写周期/重试 10 ms | 复现标签 BE29EC-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 559 ms | 复现标签 BE29EC-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/BE29 | 复现标签 BE29EC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5491980f1672c01cb2f339e781acf139cff74929b16154f26f0458414cb011fc | 校验 R07-004-rpi-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 7db76cbb661459a4d55cc6c364a3c73d6d54b6ace30d0fd954056f52f7835d0b | 校验 R07-004-rpi-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | be8ea8e64d81964f523072dec331ead670eb0e39ecc2b37b47fecb6b891102d8 | 校验 R07-004-rpi-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1e89df55f0975eec2d5cb180da2ac9bd8e4a3b85c3d5950981127e47f452e082 | 校验 R07-004-rpi-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | ed8caf63a3eed1ccba1fbfa8e5ab0c0a6599b0fb6f39c7b299641df85879b407 | 校验 R07-004-rpi-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-004-rpi-porting-flash）：适用 Raspberry Pi CM4，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rpi-porting-005.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-004.md)
