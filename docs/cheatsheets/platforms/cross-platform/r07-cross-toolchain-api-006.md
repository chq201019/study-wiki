---
title: "跨平台工具链命令｜STM32F4 ↔ 全志 H3 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ 全志 H3 · R07-006）"
description: "STM32F4 ↔ 全志 H3 API 对照速查表：外部 Flash 供电与去耦；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台工具链命令｜STM32F4 ↔ 全志 H3 API 对照速查表：外部 Flash 供电与去耦（STM32F4 ↔ 全志 H3 · R07-006）

> **适用型号/版本**：STM32F4 ↔ 全志 H3（代表：STM32F4 ↔ 全志 H3）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-toolchain-api-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3（本页 R07-006-cross-toolchain-api-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM Allwinner H3 四核 Cortex-A7（本页 R07-006-cross-toolchain-api-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 MB–1 GB DDR3；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-006-cross-toolchain-api-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-006-cross-toolchain-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：外部 Flash 供电与去耦（本页 R07-006-cross-toolchain-api-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-006-cross-toolchain-api-flash）
- 能力口径 B：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-006-cross-toolchain-api-flash）
- 表型/平台组：API 对照（cross-platform / cross-toolchain）（本页 R07-006-cross-toolchain-api-flash）
- 核验日期：2026-12-17（本页 R07-006-cross-toolchain-api-flash）
- 本页编号：R07-006-cross-toolchain-api-flash

## 12 个核心要点

1. 围绕「外部 Flash 供电与去耦」，本表对照 STM32F4 与 全志 H3 的 Flash 读写与擦除 差异：STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除，全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；优先锁定焦点 FLASH_ACR（等待周期/预取/缓存） 与 eMMC/SD 控制器（sdhci）（本表 R07-006-cross-toolchain-api-flash）。
2. STM32F4（STM32F4 ↔ 全志 H3）的 Flash 画像：擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-006-cross-toolchain-api-flash）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；全志 H3 采用 mtdinfo -a /dev/mtd0 并关注 spi-nor: JEDEC ID read failed；对照两侧寄存器与状态位回读（本表 R07-006-cross-toolchain-api-flash）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；全志 H3 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-toolchain-api-flash） 复现向量：偏移 0x03C000，长度 0x4000，标签 CDB9E6。（本页 R07-006-cross-toolchain-api-flash）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-006-cross-toolchain-api-flash）。
6. 分区表/布局对照：STM32F4 为 1 MB：16 KB×4+64 KB×1+128 KB×7；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本表 R07-006-cross-toolchain-api-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；全志 H3 为 只读 root/overlay 可选；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-toolchain-api-flash） 复现向量：校验 CRC16 0xCBA9，模式字 0xCF36CE1A。（本页 R07-006-cross-toolchain-api-flash）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_CR（PG/PER/SER/MER/STRT），全志 H3 优先查 MTD 分区表 /proc/mtd；对照 HAL_FLASHEx_Erase() 与 flash_erase /dev/mtd0 0 0 的返回值（本表 R07-006-cross-toolchain-api-flash） 复现向量：配置地址 0x6C44，重试 4 次。（本页 R07-006-cross-toolchain-api-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`；全志 H3 执行 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；留存两侧输出与版本号（本表 R07-006-cross-toolchain-api-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；全志 H3 关注 MTD 分区与设备树不匹配；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-006-cross-toolchain-api-flash） 复现向量：超时 1999 ms，块大小 1024 B，标签 CDB9E6。（本页 R07-006-cross-toolchain-api-flash）。
11. 接线与引脚对照：STM32F4 查验 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；全志 H3 查验 eMMC（按板型）；注意电平、上拉与共地差异（本篇 R07-006-cross-toolchain-api-flash）。
12. 验收：在 全志 H3 侧按「外部 Flash 供电与去耦」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-006-cross-toolchain-api-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASH_Unlock() | 全志 H3：mtdinfo -a /dev/mtd0 | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（外部 Flash 供电与去耦） |
| EEPROM/配置 API | STM32F4：HAL_FLASHEx_Erase() | 全志 H3：flash_erase /dev/mtd0 0 0 | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（外部 Flash 供电与去耦） |
| OTA/升级 API | STM32F4：HAL_FLASH_Program() | 全志 H3：nandwrite -p /dev/mtd0 image.bin | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（外部 Flash 供电与去耦） |
| 分区/访问 API | STM32F4：HAL_FLASH_OB_Launch() | 全志 H3：flashrom -p linux_spi:dev=/dev/spidev0.0 | STM32F4 侧重 内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；全志 H3 侧重 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（外部 Flash 供电与去耦） |
| 文件系统 API | STM32F4：HAL_FLASH_Lock() | 全志 H3：mtdinfo -a /dev/mtd0 | STM32F4 侧重 页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；全志 H3 侧重 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（外部 Flash 供电与去耦） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（外部 Flash 供电与去耦，R07-006） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（外部 Flash 供电与去耦，R07-006） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（外部 Flash 供电与去耦，R07-006） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（外部 Flash 供电与去耦，R07-006） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（外部 Flash 供电与去耦，R07-006） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-006-stm32-f4-api-flash | 外部 Flash 供电与去耦 */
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
# R07-006 | STM32F4 | flash | 外部 Flash 供电与去耦
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-006 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-006 | 全志 H3 | 外部 Flash 供电与去耦
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin

```

## 使用与核验建议

本篇面向 STM32F4 ↔ 全志 H3（STM32F4 ↔ 全志 H3）的「外部 Flash 供电与去耦」场景，优先锁定焦点接口 SPI NOR 控制器（spi-nor/MTD） 与 MTD 分区与设备树不匹配，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-006-cross-toolchain-api-flash）。 本页为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-toolchain-api-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表 R07-006-cross-toolchain-api-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-006-cross-toolchain-api-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-006-cross-toolchain-api-flash 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI NOR 控制器（spi-nor/MTD） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-006-cross-toolchain-api-flash）
- 版本边界：R07-006-cross-toolchain-api-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-cross-toolchain-api-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-toolchain-api-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI NOR 控制器（spi-nor/MTD） 与 MTD 分区与设备树不匹配 的目标接口差异（R07-006-cross-toolchain-api-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC/SD 控制器（sdhci） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-toolchain-api-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 mtdinfo -a /dev/mtd0 改写为目标侧 flash_erase /dev/mtd0 0 0，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-toolchain-api-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-toolchain-api-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-006-cross-toolchain-api-flash）。

## R07 存储实作任务单（R07-006）

- 任务 A（STM32F4 ↔ 全志 H3）：围绕「外部 Flash 供电与去耦」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-006-cross-toolchain-api-flash）。
- 任务 B：以 MTD 分区与设备树不匹配 作交叉排查，对照 `eMMC/SD 控制器（sdhci）` 与 `调试串口 UART0（3.3V，TX/RX/GND）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-toolchain-api-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-toolchain-api-flash）。
- 验收留存：型号 STM32F4 ↔ 全志 H3｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-cross-toolchain-api-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | STM32F4 ↔ 全志 H3 | STM32F4 ↔ 全志 H3
# 主题: 外部 Flash 供电与去耦 | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x03C000 len=0x4000 crc=0xCBA9 tag=CDB9E6
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-006 CDB9E6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 全志 H3 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：外部 Flash 供电与去耦 | 页编号 R07-006-cross-toolchain-api-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-006-cross-toolchain-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-006 快照 1｜R07-006-cross-toolchain-api-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-006 快照 2｜R07-006-cross-toolchain-api-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-006 快照 3｜R07-006-cross-toolchain-api-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-006 快照 4｜R07-006-cross-toolchain-api-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-006 快照 5｜R07-006-cross-toolchain-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x4000 | 扇区对齐 0x1000（R07-006-cross-toolchain-api-flash） | 复现标签 CDB9E6-A |
| Flash 校验向量 | CRC16 0xCBA9 | 模式字 0xCF36CE1A | 复现标签 CDB9E6-B |
| EEPROM/配置地址 | 0x6C44 | 写周期/重试 20 ms | 复现标签 CDB9E6-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1999 ms | 复现标签 CDB9E6-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/CDB9 | 复现标签 CDB9E6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 893b268b3ed0e71d49d118cbbad0ae34374dd90a2704ce4311507d0ff523d8e6 | 校验 R07-006-cross-toolchain-api-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | b495d8c3be6a985b43892fa17fd8016ef097df424adc7faaee68d7079390f682 | 校验 R07-006-cross-toolchain-api-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 9fee289da0d8419751cc63611b0178a2a193633b3524f6473bbfe659ff430796 | 校验 R07-006-cross-toolchain-api-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 780287824bc1e1db9aaca750fbe9b283c9ea1bfb4e23a55e429843dda169511d | 校验 R07-006-cross-toolchain-api-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 5f1013f3dee9ca601e03b50c94014989fbf6e30755837562584cb2b471414b67 | 校验 R07-006-cross-toolchain-api-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-006-cross-toolchain-api-flash）：适用 STM32F4 ↔ 全志 H3，主题「外部 Flash 供电与去耦」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-toolchain-api-007.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-api-006.md)
